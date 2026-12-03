# Security review (stage 18)

Every attempted exploit must fail. Automated checks run in CI on every pull request; manual checks
are recorded here with date, tester and outcome. **Run the manual part against the preview before the
pilot and again before public launch.**

## Automated (CI)

| Attempt | Where | Expected outcome |
|---|---|---|
| Read `answer_keys` through PostgREST as anon and as a student | `apps/web/e2e/security.spec.ts`, `supabase/tests/0003_policies.test.sql` | 401/403 or no rows |
| Read `question_texts.explanation` directly | `e2e/security.spec.ts`, `tests/0008_progress.test.sql` | permission denied (column privilege) |
| `mark_answer` on another student's session | `e2e/security.spec.ts`, `tests/0004_functions.test.sql` | `not_owner` |
| Upload into another user's `uploads/<id>/` prefix | `e2e/security.spec.ts`, `tests/0014_uploads.test.sql` | refused by Storage policy / `invalid_path` |
| Enumerate `/papers/{id}/download` with other ids, path tricks, no token | `e2e/security.spec.ts`, `services/content/tests/test_papers.py` | 404 / 401 |
| Expired, tampered or wrong-key JWT on the content service | `services/content/tests/test_papers.py` | 401 |
| IDOR on `/teach/[classId]` and `class_roster` for someone else's class | `e2e/security.spec.ts`, `tests/0015_teachers.test.sql` | `not_owner`, 404 |
| Teacher reads attempts outside their classes | `tests/0003_policies.test.sql`, `tests/0015_teachers.test.sql` | no rows |
| Student promotes themselves to teacher or edits upload size/status | `tests/0015_teachers.test.sql`, `tests/0014_uploads.test.sql` | refused by trigger |
| Admin function without two-factor session | `tests/0016_hardening.test.sql` | `mfa_required` |
| Executable renamed `notes.pdf` | `e2e/library.spec.ts`, `services/content/tests/test_uploads.py` | rejected and deleted within one minute |
| Security headers (CSP nonce, HSTS, Permissions-Policy, nosniff, Referrer-Policy) | `apps/web/scripts/check-headers.mjs` (CI e2e job) | all present |
| No service-role key in web code; no committed JWT-shaped strings | `ci.yml` secrets-scan job, `src/lib/env.test.ts` | none found |
| Leaderboard never exposes user ids or opted-out players | `tests/0012_leaderboard.test.sql` | none |

## Manual (fill in before each launch gate)

| Date | Tester | Check | Outcome |
|---|---|---|---|
| | | OWASP ZAP baseline against the preview URL (`zap-baseline.py -t <preview>`), no high/medium alerts | |
| | | Sign in as student A in one browser, B in another; try every URL of A's (quiz, exam result, library file, notebook) from B | |
| | | Replay a magic link after 10 minutes (expired) and after use (refused) | |
| | | Sign out everywhere (`/me`), then use an old tab: redirected to /login | |
| | | Rate limits: 601st question in 24 h refused; sign-in requests throttled per email | |
| | | Supabase dashboard: Security Advisor shows zero warnings | |
| | | `git log -p \| grep -iE "service_role\|eyJ[A-Za-z0-9_-]{20,}\\."` on the whole history finds nothing | |
