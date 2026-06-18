"""Account deletion (stage 18): finishes what delete_my_account queued, within 24 hours.

For each due job: remove every stored file under uploads/<user_id>/, delete the Supabase Auth user
(every database row cascades from it: answers, sessions, plans, notebook, upload rows, badges,
notifications, class memberships, a teacher's classes), send a confirmation email, mark the job
done. Decision: answers are deleted, not kept under a tombstone id; no statistic needs them.

    python -m content_service.accounts      # also POST /admin/process-deletions (every 6 hours)
"""

from __future__ import annotations

import sys
from dataclasses import dataclass

import httpx

from .plan_email import RESEND_URL
from .settings import Settings, load_settings
from .supabase_client import SupabaseClient, SupabaseError

CONFIRMATION_SUBJECT = "Your OL Study App account has been deleted"
CONFIRMATION_TEXT = (
    "Your account and everything in it (answers, plans, notes and uploaded files) have been deleted, as you asked.\n\n"
    "Backups expire within 30 days. If you did not ask for this, reply to this email."
)


@dataclass
class DeletionReport:
    deleted: int = 0
    failed: int = 0
    files_removed: int = 0


def process_deletions(client: SupabaseClient, settings: Settings,
                      transport: httpx.BaseTransport | None = None) -> DeletionReport:
    report = DeletionReport()
    with httpx.Client(transport=transport, timeout=30.0) as http:
        for job in client.rpc("due_account_deletions", {}) or []:
            uid = job["user_id"]
            try:
                files = [f"{uid}/{f['name']}" for f in client.list_objects("uploads", uid) if f.get("id") is not None]
                client.remove("uploads", files)
                report.files_removed += len(files)
                client.delete_auth_user(uid)
                client.rpc("finish_account_deletion", {"p_user_id": uid, "p_error": None})
                report.deleted += 1
            except SupabaseError as exc:
                report.failed += 1
                client.rpc("finish_account_deletion", {"p_user_id": uid, "p_error": str(exc)[:200]})
                continue
            if job.get("email") and settings.resend_api_key:
                http.post(RESEND_URL, headers={"Authorization": f"Bearer {settings.resend_api_key}"},
                          json={"from": settings.email_from, "to": [job["email"]],
                                "subject": CONFIRMATION_SUBJECT, "text": CONFIRMATION_TEXT})
    return report


def main() -> int:
    settings = load_settings()
    with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
        print(process_deletions(client, settings))
    return 0


if __name__ == "__main__":
    sys.exit(main())
