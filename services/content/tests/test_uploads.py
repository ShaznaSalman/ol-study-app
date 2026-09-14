"""Stage 15: upload byte checks and the nightly reconcile, against a small fake Supabase."""

from __future__ import annotations

import datetime as dt
import json

import httpx

from content_service.supabase_client import SupabaseClient
from content_service.uploads import check, reconcile, sniff, verify_pending

NOW = dt.datetime(2026, 11, 28, 10, 0, tzinfo=dt.UTC)
OLD = (NOW - dt.timedelta(hours=3)).isoformat()
NEW = (NOW - dt.timedelta(seconds=20)).isoformat()
EXE = b"MZ\x90\x00\x03\x00\x00\x00\x04\x00\x00\x00\xff\xff\x00\x00" + b"\x00" * 100   # a Windows executable


class FakeStorage:
    def __init__(self, rows: list[dict], objects: dict[str, bytes], live_users: list[str]) -> None:
        self.rows, self.objects, self.live = rows, objects, live_users
        self.updates: list[tuple[str, dict]] = []
        self.removed: list[str] = []

    def handler(self, req: httpx.Request) -> httpx.Response:
        path, params = req.url.path, dict(req.url.params)
        if path == "/rest/v1/uploads" and req.method == "GET":
            rows = [r for r in self.rows if params.get("status") in (None, f"eq.{r['status']}")]
            return httpx.Response(200, json=rows)
        if path == "/rest/v1/uploads" and req.method == "PATCH":
            rid = params["id"].removeprefix("eq.")
            body = json.loads(req.content)
            self.updates.append((rid, body))
            next(r for r in self.rows if r["id"] == rid).update(body)
            return httpx.Response(204)
        if path == "/rest/v1/uploads" and req.method == "DELETE":
            rid = params["id"].removeprefix("eq.")
            self.rows = [r for r in self.rows if r["id"] != rid]
            return httpx.Response(204)
        if path == "/rest/v1/profiles":
            return httpx.Response(200, json=[{"user_id": u} for u in self.live])
        if path == "/storage/v1/object/list/uploads":
            prefix = json.loads(req.content)["prefix"]
            if not prefix:
                return httpx.Response(200, json=[{"name": u, "id": None} for u in sorted({k.split("/")[0] for k in self.objects})])
            return httpx.Response(200, json=[{"name": k.split("/", 1)[1], "id": "x", "created_at": OLD}
                                             for k in self.objects if k.startswith(prefix + "/")])
        if path == "/storage/v1/object/uploads" and req.method == "DELETE":
            for p in json.loads(req.content)["prefixes"]:
                self.removed.append(p)
                self.objects.pop(p, None)
            return httpx.Response(200, json=[])
        if path.startswith("/storage/v1/object/uploads/"):
            data = self.objects.get(path.removeprefix("/storage/v1/object/uploads/"))
            if data is None:
                return httpx.Response(400, json={"error": "not_found"})
            return httpx.Response(206, content=data[:16], headers={"Content-Range": f"bytes 0-15/{len(data)}"})
        return httpx.Response(404)


def test_sniff_and_check():
    assert sniff(b"%PDF-1.7\n") == "application/pdf"
    assert sniff(b"\xff\xd8\xff\xe0") == "image/jpeg"
    assert sniff(b"RIFF\x00\x00\x00\x00WEBPVP8 ") == "image/webp"
    assert sniff(EXE) is None
    assert check(EXE[:16], 120, "application/pdf") == "not_allowed_type"
    assert check(b"\x89PNG\r\n\x1a\n" + b"\x00" * 8, 100, "application/pdf") == "type_mismatch"
    assert check(b"%PDF-1.4" + b"\x00" * 8, 26 * 1024 * 1024, "application/pdf") == "too_large"
    assert check(b"%PDF-1.4" + b"\x00" * 8, 1000, "application/pdf") is None


def test_an_executable_named_notes_pdf_is_rejected_and_deleted():
    rows = [
        {"id": "1", "user_id": "u", "storage_path": "u/a.pdf", "thumb_path": "u/a.thumb.webp", "mime_type": "application/pdf",
         "size_bytes": 116, "status": "pending", "created_at": NEW},
        {"id": "2", "user_id": "u", "storage_path": "u/b.pdf", "thumb_path": None, "mime_type": "application/pdf",
         "size_bytes": 10, "status": "pending", "created_at": NEW},
        {"id": "3", "user_id": "u", "storage_path": "u/c.pdf", "thumb_path": None, "mime_type": "application/pdf",
         "size_bytes": 10, "status": "pending", "created_at": NEW},      # still uploading
    ]
    fake = FakeStorage(rows, {"u/a.pdf": EXE, "u/a.thumb.webp": b"RIFF....WEBP", "u/b.pdf": b"%PDF-1.7 real pdf here"}, ["u"])
    with SupabaseClient("http://s.test", "k", transport=httpx.MockTransport(fake.handler)) as client:
        report = verify_pending(client, NOW)
    assert (report.ok, report.rejected, report.waiting) == (1, 1, 1)
    assert fake.rows[0]["status"] == "rejected" and fake.rows[0]["reject_reason"] == "not_allowed_type"
    assert "u/a.pdf" in fake.removed and "u/a.thumb.webp" in fake.removed
    assert fake.rows[1]["status"] == "ok" and fake.rows[1]["size_bytes"] == len(b"%PDF-1.7 real pdf here")


def test_reconcile_removes_orphans_both_ways_and_deleted_users_files():
    rows = [
        {"id": "1", "user_id": "u", "storage_path": "u/keep.pdf", "thumb_path": "u/keep.thumb.webp", "status": "ok", "created_at": OLD},
        {"id": "2", "user_id": "u", "storage_path": "u/gone.pdf", "thumb_path": None, "status": "ok", "created_at": OLD},
    ]
    objects = {"u/keep.pdf": b"%PDF", "u/keep.thumb.webp": b"RIFF", "u/orphan.pdf": b"%PDF", "gone-user/x.pdf": b"%PDF"}
    fake = FakeStorage(rows, objects, ["u"])
    with SupabaseClient("http://s.test", "k", transport=httpx.MockTransport(fake.handler)) as client:
        report = reconcile(client, NOW)
    assert sorted(fake.removed) == ["gone-user/x.pdf", "u/orphan.pdf"]
    assert [r["id"] for r in fake.rows] == ["1"]
    assert (report.objects_removed, report.rows_removed, report.deleted_users_cleaned) == (2, 1, 1)
