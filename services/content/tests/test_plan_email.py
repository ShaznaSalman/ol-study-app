"""Stage 11: the Monday plan email (text + HTML, opt-out link, Resend call, no addresses leaked)."""

from __future__ import annotations

import json

import httpx

from content_service.plan_email import build_email, build_reminder, send_all
from content_service.settings import Settings
from content_service.supabase_client import SupabaseClient

ENTRY = {
    "user_id": "u1", "handle": "TEST1", "token": "11111111-2222-3333-4444-555555555555",
    "plan": {"this_week": "2026-11-30", "behind_by": 12, "items": [
        {"week_start": "2026-11-23", "kind": "chapter", "subject_name": "Science", "chapter_number": 9,
         "chapter_title": "Resultant Force", "grade_label": "Grade 10", "target": 50, "done": 38},
        {"week_start": "2026-11-30", "kind": "chapter", "subject_name": "ICT", "chapter_number": 2,
         "chapter_title": "Data <and> Information", "grade_label": "Grade 10", "target": 40, "done": 0},
        {"week_start": "2026-11-30", "kind": "paper1", "subject_name": "Science", "chapter_number": None,
         "chapter_title": None, "grade_label": "Grade 11", "target": 40, "done": 0},
    ]},
}


def settings(**kw) -> Settings:
    return Settings(supabase_url="http://supabase.test", supabase_service_role_key="k",
                    admin_api_token="x" * 24, web_url="https://app.example", **kw)


def test_email_summarises_last_week_and_lists_this_week():
    subject, text, body = build_email(ENTRY, "https://app.example/")
    assert subject == "Your plan for the week of 30 November"
    assert "Last week you answered 38 of the 50 planned questions. You are behind by 12 questions." in text
    assert "- ICT 2. Data <and> Information: 40 questions" in text
    assert "- Paper I: Science Grade 11: 40 questions" in text
    assert "https://app.example/unsubscribe?token=11111111-2222-3333-4444-555555555555" in text
    assert "Data &lt;and&gt; Information" in body and "<and>" not in body        # escaped in HTML
    assert 'href="https://app.example/plan"' in body


def _fake(sent: list[dict]):
    def supabase(req: httpx.Request) -> httpx.Response:
        if req.url.path == "/rest/v1/rpc/plan_email_digest":
            return httpx.Response(200, json=[ENTRY, {**ENTRY, "user_id": "u2", "handle": "NOADR"}])
        if req.url.path == "/auth/v1/admin/users/u1":
            return httpx.Response(200, json={"id": "u1", "email": "student@example.com"})
        if req.url.path == "/auth/v1/admin/users/u2":
            return httpx.Response(200, json={"id": "u2", "email": None})
        return httpx.Response(404)

    def resend(req: httpx.Request) -> httpx.Response:
        sent.append({"auth": req.headers["authorization"], **json.loads(req.content)})
        return httpx.Response(200, json={"id": "e1"})

    return httpx.MockTransport(supabase), httpx.MockTransport(resend)


def test_send_all_posts_to_resend_with_unsubscribe_header():
    sent: list[dict] = []
    sb, rs = _fake(sent)
    with SupabaseClient("http://supabase.test", "k", transport=sb) as client:
        report = send_all(client, settings(resend_api_key="re_test"), transport=rs)
    assert (report.sent, report.skipped, report.failed, report.dry_run) == (1, 1, 0, False)
    assert sent[0]["to"] == ["student@example.com"] and sent[0]["auth"] == "Bearer re_test"
    assert sent[0]["headers"]["List-Unsubscribe"].startswith("<https://app.example/unsubscribe?token=")
    assert "student@example.com" not in json.dumps(report.__dict__)


def test_without_a_key_it_is_a_dry_run():
    sent: list[dict] = []
    sb, rs = _fake(sent)
    with SupabaseClient("http://supabase.test", "k", transport=sb) as client:
        report = send_all(client, settings(), transport=rs)
    assert report.dry_run and report.sent == 1 and sent == []


def test_assignment_reminder_text():
    subject, text, body = build_reminder({"handle": "TEST1", "class_name": "Grade 11 <A>", "chapter_title": "Acids",
                                          "target": 30, "done": 10, "due_date": "2026-12-03"}, "https://app.example")
    assert subject == "Reminder: Acids is due on 3 December"
    assert "You have done 10, so 20 are left." in text
    assert "Grade 11 &lt;A&gt;" in body
