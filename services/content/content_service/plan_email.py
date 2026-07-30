"""Monday plan email: last week's summary and this week's chapters, plain text and HTML, via Resend.

    python -m content_service.plan_email [--dry-run]

Also POST /admin/plan-emails (admin token), called by .github/workflows/plan-email.yml every
Monday after the 00:30 re-plan. Addresses come from Supabase Auth (service role) and are never
logged. Without RESEND_API_KEY it runs as a dry run.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import sys
from dataclasses import dataclass, field
from typing import Any

import httpx

from .settings import Settings, load_settings
from .supabase_client import SupabaseClient, SupabaseError

RESEND_URL = "https://api.resend.com/emails"


@dataclass
class EmailReport:
    sent: int = 0
    skipped: int = 0
    failed: int = 0
    dry_run: bool = False
    errors: list[str] = field(default_factory=list)


def _fmt_day(iso: str) -> str:
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d:%B}"


def _title(item: dict[str, Any]) -> str:
    if item["kind"] == "paper1":
        return f"Paper I: {item['subject_name']} {item['grade_label']}"
    return f"{item['subject_name']} {item['chapter_number']}. {item['chapter_title']}"


def build_email(entry: dict[str, Any], web_url: str) -> tuple[str, str, str]:
    """(subject, text, html) for one student. Uses only their own plan and handle."""
    plan = entry["plan"]
    this_week = plan["this_week"]
    last_week = (dt.date.fromisoformat(this_week) - dt.timedelta(days=7)).isoformat()
    last = [i for i in plan["items"] if i["week_start"] == last_week]
    now = [i for i in plan["items"] if i["week_start"] == this_week]
    done, target = sum(i["done"] for i in last), sum(i["target"] for i in last)
    plan_url = f"{web_url.rstrip('/')}/plan"
    unsub = f"{web_url.rstrip('/')}/unsubscribe?token={entry['token']}"
    status = "You are on track." if plan["behind_by"] == 0 else f"You are behind by {plan['behind_by']} questions."

    subject = f"Your plan for the week of {_fmt_day(this_week)}"
    lines = [f"Hi {entry['handle']},", ""]
    if last:
        lines.append(f"Last week you answered {done} of the {target} planned questions. {status}")
    else:
        lines.append(status)
    lines += ["", "This week:"]
    lines += [f"- {_title(i)}: {i['target']} questions" for i in now] or ["- Nothing planned this week."]
    lines += ["", f"Open your plan: {plan_url}", "", f"Stop these emails: {unsub}"]
    text = "\n".join(lines)

    e = html.escape
    items_html = "".join(f"<li>{e(_title(i))}: <strong>{i['target']}</strong> questions</li>" for i in now) \
        or "<li>Nothing planned this week.</li>"
    summary = (f"Last week you answered <strong>{done}</strong> of the {target} planned questions. {e(status)}"
               if last else e(status))
    body = f"""<!doctype html><html><body style="font-family:Arial,sans-serif;font-size:16px;line-height:1.5;color:#14202e">
<p>Hi {e(entry['handle'])},</p>
<p>{summary}</p>
<p><strong>This week:</strong></p>
<ul>{items_html}</ul>
<p><a href="{e(plan_url)}" style="color:#1a5287">Open your plan</a></p>
<p style="font-size:13px;color:#4a5868"><a href="{e(unsub)}" style="color:#4a5868">Stop these emails</a></p>
</body></html>"""
    return subject, text, body


def send_all(client: SupabaseClient, settings: Settings, dry_run: bool = False,
             transport: httpx.BaseTransport | None = None) -> EmailReport:
    dry_run = dry_run or not settings.resend_api_key
    report = EmailReport(dry_run=dry_run)
    digest = client.rpc("plan_email_digest", {}) or []
    with httpx.Client(transport=transport, timeout=30.0) as http:
        for entry in digest:
            try:
                email = client.auth_email(entry["user_id"])
            except SupabaseError:
                report.failed += 1
                report.errors.append("could not read an address")
                continue
            if not email:
                report.skipped += 1
                continue
            subject, text, body = build_email(entry, settings.web_url)
            if dry_run:
                report.sent += 1
                continue
            unsub = f"{settings.web_url.rstrip('/')}/unsubscribe?token={entry['token']}"
            resp = http.post(RESEND_URL, headers={"Authorization": f"Bearer {settings.resend_api_key}"}, json={
                "from": settings.email_from, "to": [email], "subject": subject, "text": text, "html": body,
                "headers": {"List-Unsubscribe": f"<{unsub}>", "List-Unsubscribe-Post": "List-Unsubscribe=One-Click"},
            })
            if resp.status_code < 300:
                report.sent += 1
            else:
                report.failed += 1
                report.errors.append(f"Resend HTTP {resp.status_code}")   # never the address
    return report


def build_reminder(entry: dict[str, Any], web_url: str) -> tuple[str, str, str]:
    """Assignment reminder (stage 14): two days before the due date, under half done."""
    due = _fmt_day(str(entry["due_date"]))
    left = max(0, entry["target"] - entry["done"])
    subject = f"Reminder: {entry['chapter_title']} is due on {due}"
    url = f"{web_url.rstrip('/')}/"
    text = "\n".join([
        f"Hi {entry['handle']},", "",
        f"Your teacher set {entry['target']} questions on {entry['chapter_title']} for {entry['class_name']}, due on {due}.",
        f"You have done {entry['done']}, so {left} are left.", "",
        f"Open the app: {url}", "", "You can turn these emails off on the Me page."])
    e = html.escape
    body = f"""<!doctype html><html><body style="font-family:Arial,sans-serif;font-size:16px;line-height:1.5;color:#14202e">
<p>Hi {e(entry['handle'])},</p>
<p>Your teacher set <strong>{entry['target']}</strong> questions on <strong>{e(entry['chapter_title'])}</strong>
for {e(entry['class_name'])}, due on {e(due)}. You have done {entry['done']}, so <strong>{left}</strong> are left.</p>
<p><a href="{e(url)}" style="color:#1a5287">Open the app</a></p>
<p style="font-size:13px;color:#4a5868">You can turn these emails off on the Me page.</p>
</body></html>"""
    return subject, text, body


def send_reminders(client: SupabaseClient, settings: Settings, dry_run: bool = False,
                   transport: httpx.BaseTransport | None = None) -> EmailReport:
    dry_run = dry_run or not settings.resend_api_key
    report = EmailReport(dry_run=dry_run)
    with httpx.Client(transport=transport, timeout=30.0) as http:
        for entry in client.rpc("assignment_reminder_digest", {}) or []:
            try:
                email = client.auth_email(entry["user_id"])
            except SupabaseError:
                report.failed += 1
                continue
            if not email:
                report.skipped += 1
                continue
            subject, text, body = build_reminder(entry, settings.web_url)
            if dry_run:
                report.sent += 1
                continue
            resp = http.post(RESEND_URL, headers={"Authorization": f"Bearer {settings.resend_api_key}"},
                             json={"from": settings.email_from, "to": [email], "subject": subject, "text": text, "html": body})
            if resp.status_code < 300:
                report.sent += 1
            else:
                report.failed += 1
                report.errors.append(f"Resend HTTP {resp.status_code}")
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Send the Monday plan emails.")
    ap.add_argument("--dry-run", action="store_true", help="build the emails, send nothing")
    args = ap.parse_args(argv)
    settings = load_settings()
    with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
        report = send_all(client, settings, dry_run=args.dry_run)
    mode = "would send" if report.dry_run else "sent"
    print(f"{mode} {report.sent}, skipped {report.skipped}, failed {report.failed}")
    return 1 if report.failed else 0


if __name__ == "__main__":
    sys.exit(main())
