"""Stage 18: the deletion job removes files, deletes the auth user, emails a confirmation."""

from __future__ import annotations

import json

import httpx

from content_service.accounts import process_deletions
from content_service.settings import Settings
from content_service.supabase_client import SupabaseClient

UID = "a1800000-0000-0000-0000-0000000000aa"


def test_process_deletions():
    calls: list[tuple[str, str]] = []
    finished: list[dict] = []
    emails: list[dict] = []

    def supabase(req: httpx.Request) -> httpx.Response:
        calls.append((req.method, req.url.path))
        if req.url.path == "/rest/v1/rpc/due_account_deletions":
            return httpx.Response(200, json=[{"user_id": UID, "email": "gone@example.com"}])
        if req.url.path == "/rest/v1/rpc/finish_account_deletion":
            finished.append(json.loads(req.content))
            return httpx.Response(204)
        if req.url.path == "/storage/v1/object/list/uploads":
            return httpx.Response(200, json=[{"name": "a.pdf", "id": "1"}, {"name": "a.thumb.webp", "id": "2"}])
        if req.url.path == "/storage/v1/object/uploads" and req.method == "DELETE":
            assert json.loads(req.content)["prefixes"] == [f"{UID}/a.pdf", f"{UID}/a.thumb.webp"]
            return httpx.Response(200, json=[])
        if req.url.path == f"/auth/v1/admin/users/{UID}" and req.method == "DELETE":
            return httpx.Response(200, json={})
        return httpx.Response(404)

    def resend(req: httpx.Request) -> httpx.Response:
        emails.append(json.loads(req.content))
        return httpx.Response(200, json={"id": "e"})

    settings = Settings(supabase_url="http://s.test", supabase_service_role_key="k", admin_api_token="x" * 24,
                        resend_api_key="re_x")
    with SupabaseClient("http://s.test", "k", transport=httpx.MockTransport(supabase)) as client:
        report = process_deletions(client, settings, transport=httpx.MockTransport(resend))
    assert (report.deleted, report.failed, report.files_removed) == (1, 0, 2)
    assert ("DELETE", f"/auth/v1/admin/users/{UID}") in calls
    assert finished == [{"p_user_id": UID, "p_error": None}]
    assert emails[0]["to"] == ["gone@example.com"] and "deleted" in emails[0]["subject"]
