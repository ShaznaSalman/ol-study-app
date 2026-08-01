"""Student uploads (stage 15): byte checks of new files and the nightly reconcile.

    python -m content_service.uploads verify      # check pending uploads now
    python -m content_service.uploads reconcile   # rows without files, files without rows, deleted users

The service also runs `verify` every VERIFY_UPLOADS_INTERVAL seconds (default 20), so a fake file is
rejected within a minute. Nothing here reads file contents beyond the first 16 bytes, and nothing is
ever shared, listed to others or processed (no OCR, no AI).
"""

from __future__ import annotations

import datetime as dt
import sys
from dataclasses import dataclass, field

from .settings import load_settings
from .supabase_client import SupabaseClient

BUCKET = "uploads"
MAX_FILE = 25 * 1024 * 1024
GRACE = dt.timedelta(hours=1)          # an upload in progress has this long to appear


def sniff(head: bytes) -> str | None:
    """The real type from the first bytes: PDF, JPEG, PNG or WebP; None for anything else."""
    if head.startswith(b"%PDF-"):
        return "application/pdf"
    if head.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return "image/webp"
    return None


def check(head: bytes, size: int, declared: str) -> str | None:
    """None when the file is acceptable, else a reason code shown to the student."""
    real = sniff(head)
    if real is None:
        return "not_allowed_type"          # e.g. an executable renamed notes.pdf
    if real != declared:
        return "type_mismatch"
    if size > MAX_FILE:
        return "too_large"
    return None


def _ts(value: str) -> dt.datetime:
    return dt.datetime.fromisoformat(value)          # Python 3.11+ accepts a trailing Z


@dataclass
class VerifyReport:
    ok: int = 0
    rejected: int = 0
    waiting: int = 0
    reasons: dict[str, int] = field(default_factory=dict)


def verify_pending(client: SupabaseClient, now: dt.datetime | None = None) -> VerifyReport:
    now = now or dt.datetime.now(dt.UTC)
    report = VerifyReport()
    rows = client.select("uploads", {"status": "eq.pending", "select": "id,storage_path,thumb_path,mime_type,size_bytes,created_at",
                                     "order": "created_at", "limit": "200"})
    for row in rows:
        got = client.download_head(BUCKET, row["storage_path"])
        if got is None:
            if now - _ts(row["created_at"]) < GRACE:
                report.waiting += 1
                continue
            reason = "incomplete"
        else:
            head, size = got
            reason = check(head, size, row["mime_type"])
        if reason is None:
            client.update("uploads", {"id": f"eq.{row['id']}"},
                          {"status": "ok", "checked_at": now.isoformat(), "size_bytes": got[1] if got else row["size_bytes"]})
            report.ok += 1
            continue
        client.remove(BUCKET, [p for p in (row["storage_path"], row.get("thumb_path")) if p])
        client.update("uploads", {"id": f"eq.{row['id']}"},
                      {"status": "rejected", "reject_reason": reason, "checked_at": now.isoformat()})
        report.rejected += 1
        report.reasons[reason] = report.reasons.get(reason, 0) + 1
    return report


@dataclass
class ReconcileReport:
    objects_removed: int = 0
    rows_removed: int = 0
    deleted_users_cleaned: int = 0


def reconcile(client: SupabaseClient, now: dt.datetime | None = None) -> ReconcileReport:
    """Nightly: files without rows, rows without files, and every file of deleted accounts."""
    now = now or dt.datetime.now(dt.UTC)
    report = ReconcileReport()
    rows = client.select("uploads", {"select": "id,user_id,storage_path,thumb_path,status,created_at"})
    known = {r["storage_path"] for r in rows if r["status"] != "rejected"} | {r["thumb_path"] for r in rows if r.get("thumb_path")}
    live_users = {p["user_id"] for p in client.select("profiles", {"select": "user_id", "deleted_at": "is.null"})}

    seen: set[str] = set()
    for folder in client.list_objects(BUCKET):
        if folder.get("id") is not None:           # a stray file at the top level
            client.remove(BUCKET, [folder["name"]])
            report.objects_removed += 1
            continue
        user = folder["name"]
        files = client.list_objects(BUCKET, user)
        paths = [f"{user}/{f['name']}" for f in files if f.get("id") is not None]
        if user not in live_users:
            client.remove(BUCKET, paths)
            report.objects_removed += len(paths)
            report.deleted_users_cleaned += 1
            continue
        stale = []
        for f in files:
            if f.get("id") is None:
                continue
            path = f"{user}/{f['name']}"
            seen.add(path)
            created = _ts(f.get("created_at") or now.isoformat())
            if path not in known and now - created > GRACE:
                stale.append(path)
        client.remove(BUCKET, stale)
        report.objects_removed += len(stale)

    for r in rows:
        if r["status"] != "rejected" and r["storage_path"] not in seen and now - _ts(r["created_at"]) > GRACE:
            client.delete_rows("uploads", {"id": f"eq.{r['id']}"})
            report.rows_removed += 1
    return report


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if args not in (["verify"], ["reconcile"]):
        print("usage: python -m content_service.uploads verify|reconcile")
        return 2
    settings = load_settings()
    with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
        print(verify_pending(client) if args == ["verify"] else reconcile(client))
    return 0


if __name__ == "__main__":
    sys.exit(main())
