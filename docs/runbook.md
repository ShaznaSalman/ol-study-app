# Runbook

Operations for the OL Study App: where things run, what runs on a schedule, and what to do when
something breaks.

## What runs where

| Part | Host | Health |
|---|---|---|
| Web app | Vercel (`apps/web`) | `/login` returns 200 |
| Content service | Railway (`services/content`, Dockerfile) | `/health` returns `{"status":"ok"}` |
| Database, auth, storage | Supabase, ap-southeast-1 (Singapore) | Dashboard > Reports |

## Scheduled jobs

| Job | Schedule (Asia/Colombo) | Runs in |
|---|---|---|
| `close-expired-sessions` | every minute | pg_cron |
| `refresh-leaderboard` (and badges, week rollover) | every 5 minutes | pg_cron |
| `refresh-weekly-user-stats` | every 10 minutes | pg_cron |
| `replan-weekly` | Monday 00:30 | pg_cron |
| Weekly plan email | Monday 01:30 | `.github/workflows/plan-email.yml` |
| Assignment reminders | daily 07:00 | `.github/workflows/assignment-reminders.yml` |
| Account deletions | every 6 hours | `.github/workflows/nightly.yml` |
| Upload reconcile | daily 02:00 | `.github/workflows/nightly.yml` |
| Upload byte checks | every 20 s | content service background loop |

Check pg_cron: `select jobname, schedule, active from cron.job;` and failures:
`select * from cron.job_run_details where status <> 'succeeded' order by start_time desc limit 20;`

## Backups and the restore drill (monthly, and before each launch gate)

1. Supabase keeps daily backups (Pro plan: 7 days; PITR if enabled). Backups expire within 30 days.
2. Create a scratch Supabase project in the same region.
3. Restore the latest backup into it (Dashboard > Database > Backups > Restore to new project).
4. Compare row counts: run on both and diff:
   ```sql
   select relname, n_live_tup from pg_stat_user_tables where schemaname = 'public' order by relname;
   ```
5. Record the date, the backup used, and any differences in `docs/launch.md`. Delete the scratch project.

## Monitoring

- **Sentry**: both apps, user identifiers stripped. Alert rule: email when the error rate exceeds 1% of
  events for 5 minutes, and on any new issue in production.
- **Uptime**: an external checker (e.g. UptimeRobot, free) on `https://<web>/login` and
  `https://<service>/health` every 5 minutes, alerting by email.
- **Supabase Advisors**: Security and Performance advisors at zero warnings; check weekly.

## Incidents

1. **Acknowledge** in the team channel; one person leads.
2. **Contain**:
   - Abuse or a sign-up flood: `update app_settings set value = 'false' where key = 'signups_enabled';`
     (existing users can still sign in).
   - A leaked key: rotate it in Supabase (service-role key, JWT signing key) and update Railway, Vercel
     and GitHub secrets; rotate `ADMIN_API_TOKEN`.
   - A bad deployment: roll back in Vercel / Railway to the previous deployment.
3. **Communicate**: a short notice on the login page if users are affected.
4. **Fix and verify**, then write a short note (what happened, impact, fix, follow-ups) in `docs/incidents/`.
5. **Personal data breach**: if personal data may have been exposed, inform affected users and follow the
   Personal Data Protection Act No. 9 of 2022 requirements without delay.

## Content reports

Students report problems with questions (`/admin/reports`). Fix the chapter's content file, merge (the
content workflow imports it and regenerates papers), then mark the report resolved.
