# Launch checklist (stage 18)

Nothing ships with an unchecked box. Run once before the pilot and again before public launch.
"Built" means the code and tests exist in this repository; the box is ticked only when the check has
been done on the real deployment, with an owner and a date.

| # | Item | Built | Owner | Date | ✓ |
|---|---|---|---|---|---|
| 1 | `/privacy` and `/terms` published; contact address set (`NEXT_PUBLIC_PRIVACY_EMAIL`) | English yes; Sinhala/Tamil with stage 17 | | | ☐ |
| 2 | Account deletion end to end (delete on /me, job removes files and auth user, confirmation email); `tests/0016_hardening.test.sql` proves no row references the user | yes | | | ☐ |
| 3 | "Download my data" on /me returns JSON within a minute | yes (`/api/me/export`) | | | ☐ |
| 4 | Security headers on the preview URL: `node apps/web/scripts/check-headers.mjs <preview>` | yes | | | ☐ |
| 5a | Magic link expiry 10 minutes (`otp_expiry = 600`, set the same in the dashboard) | local config yes | | | ☐ |
| 5b | Sign-in rate limits per email and IP (Supabase Auth rate limits) | dashboard | | | ☐ |
| 5c | Admin accounts enrolled in two-step sign-in (`/me/security`); admin pages and functions require it | yes | | | ☐ |
| 5d | Refresh token rotation on; sign out everywhere tested | config yes | | | ☐ |
| 6 | Rotate service-role key and `ADMIN_API_TOKEN`; history scan for keys; leaked-password protection on | manual | | | ☐ |
| 7a | Rate limit 600 questions / 24 h (database) | yes | | | ☐ |
| 7b | Per-IP limit on starting sessions (120 / hour): add a Vercel WAF rate-limit rule on POSTs to `/practise`, `/exam`, `/plan` (server actions) | manual (Vercel) | | | ☐ |
| 7c | Report-a-problem on questions; `/admin/reports` | yes | | | ☐ |
| 7d | Sign-up kill switch (`app_settings.signups_enabled`) | yes | | | ☐ |
| 8a | Restore drill done in the last 30 days (docs/runbook.md) | manual | | | ☐ |
| 8b | Sentry error-rate alerts by email | manual | | | ☐ |
| 8c | Supabase advisors at zero | manual | | | ☐ |
| 8d | Uptime checks on `/login` and `/health` every 5 minutes | manual | | | ☐ |
| 9 | Security review: every row in docs/security-review.md done and failed as expected | automated part yes | | | ☐ |
| 10 | Lighthouse performance ≥ 80 (Moto G4) on /, /practise, /quiz; quiz JS < 200 kB gzipped (`scripts/check-bundle.mjs`: 170 kB) | budget check yes | | | ☐ |
| 11 | CI green on main: policy suite, unit, service and Playwright suites | yes | | | ☐ |
| 12 | Official Paper I chapter weights loaded (`chapter_weights`) | needs data | | | ☐ |
| 13 | Resend domain verified; `EMAIL_FROM`, `RESEND_API_KEY`, `WEB_URL` set on Railway | manual | | | ☐ |
