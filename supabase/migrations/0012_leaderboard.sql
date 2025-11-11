-- Stage 12: weekly leaderboard and badges.
--
-- Scoring (exactly): weekly_points = correct_first_attempts_this_week * weekly_accuracy, where
-- weekly_accuracy = correct / answered over the user's FIRST attempts this week, excluding attempts
-- in flagged sessions and in review sessions; at least 20 answered to be ranked.
-- Week = Monday 00:00 to Sunday 23:59:59 Asia/Colombo.
--
-- The board never reads attempts live: leaderboard_week is a materialized view refreshed every
-- 5 minutes; finished weeks are copied to leaderboard_history. Clients read neither directly:
-- my_leaderboard returns handles only, never user_id, and never opted-out users.

create index attempts_answered_at on public.attempts (answered_at);
comment on index public.attempts_answered_at is 'Weekly leaderboard window scans.';

create or replace function app.leaderboard_rows(p_week date)
returns table (week_start date, user_id uuid, scope_kind text, scope_id text, points numeric, answered int,
               correct int, accuracy numeric, opted_in boolean, rank int)
language sql stable security definer set search_path = public, pg_temp as $$
  with a as (
    select a.user_id, count(*)::int as answered, count(*) filter (where a.is_correct)::int as correct
    from attempts a
    join sessions s on s.id = a.session_id
    where a.first_attempt and not s.flagged and s.mode <> 'review'
      and a.answered_at >= (p_week::timestamp at time zone 'Asia/Colombo')
      and a.answered_at <  ((p_week + 7)::timestamp at time zone 'Asia/Colombo')
    group by a.user_id),
  u as (
    select a.*, round(a.correct * a.correct::numeric / a.answered, 2) as points,
           round(a.correct::numeric / a.answered, 3) as accuracy, pr.grade_id, pr.leaderboard_opt_in
    from a join profiles pr on pr.user_id = a.user_id and pr.deleted_at is null),
  scoped as (
    select 'grade'::text as kind, u.grade_id as sid, u.* from u where u.grade_id is not null
    union all
    select 'class', cm.class_id::text, u.*
    from u join class_members cm on cm.user_id = u.user_id join classes c on c.id = cm.class_id and not c.archived)
  select p_week, s.user_id, s.kind, s.sid, s.points, s.answered, s.correct, s.accuracy, s.leaderboard_opt_in,
         case when s.answered >= 20 and s.leaderboard_opt_in
              then (rank() over (partition by s.kind, s.sid, (s.answered >= 20 and s.leaderboard_opt_in)
                                 order by s.points desc))::int end
  from scoped s
$$;
comment on function app.leaderboard_rows(date) is
  'Scores for one week: points = correct first attempts * accuracy (no flagged or review sessions); ranked if >= 20 answered and opted in.';
revoke all on function app.leaderboard_rows(date) from public, anon, authenticated;

create materialized view public.leaderboard_week as
  select * from app.leaderboard_rows(app.monday(app.colombo_today()))
with data;
create unique index leaderboard_week_pk on public.leaderboard_week (scope_kind, scope_id, user_id);
create index leaderboard_week_rank on public.leaderboard_week (scope_kind, scope_id, rank);
comment on materialized view public.leaderboard_week is 'This week''s scores per scope (grade, class). Refreshed every 5 minutes. No client access.';
revoke all on public.leaderboard_week from public, anon, authenticated;

create table public.leaderboard_history (
  week_start date not null,
  user_id    uuid not null references public.profiles(user_id) on delete cascade,
  scope_kind text not null check (scope_kind in ('grade', 'class')),
  scope_id   text not null,
  points     numeric not null,
  answered   int not null,
  correct    int not null,
  accuracy   numeric not null,
  opted_in   boolean not null,
  rank       int null,
  primary key (week_start, scope_kind, scope_id, user_id)
);
comment on table public.leaderboard_history is 'Final scores of past weeks (copied at rollover). Deleted accounts cascade away. No client access.';
alter table public.leaderboard_history enable row level security;
revoke all on public.leaderboard_history from anon, authenticated;

-- ---------------------------------------------------------------------------------------------
-- Badges (shown on /me only)
-- ---------------------------------------------------------------------------------------------
create table public.user_badges (
  user_id    uuid not null references public.profiles(user_id) on delete cascade,
  badge      text not null check (badge in ('first_100', 'week_streak_4', 'chapter_mastered')),
  detail     jsonb not null default '{}'::jsonb,
  awarded_at timestamptz not null default now(),
  primary key (user_id, badge)
);
comment on table public.user_badges is 'Badges: first_100 (100 answers), week_streak_4 (20+ answers in 4 weeks in a row), chapter_mastered (>= 85% over 60 answers in a chapter).';
alter table public.user_badges enable row level security;
create policy user_badges_own on public.user_badges for select to authenticated using (user_id = (select auth.uid()));
comment on policy user_badges_own on public.user_badges is 'Owner reads own badges; written only by app.award_badges.';
revoke all on public.user_badges from anon;
grant select on public.user_badges to authenticated;

create table app.job_state (job text primary key, last_run timestamptz not null);
comment on table app.job_state is 'Last run time of incremental background jobs.';

create or replace function app.award_badges() returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  n      int := 0;
  k      int;
  v_from timestamptz;
  v_now  timestamptz := clock_timestamp();
begin
  -- incremental: only students who answered something since the last run (all of them the first time)
  select last_run - interval '1 minute' into v_from from app.job_state where job = 'award_badges';
  create temp table if not exists badge_users (user_id uuid primary key) on commit drop;
  truncate badge_users;
  insert into badge_users
  select distinct a.user_id from attempts a
  join profiles p on p.user_id = a.user_id and p.deleted_at is null
  where v_from is null or a.answered_at >= v_from;

  insert into user_badges (user_id, badge)
  select a.user_id, 'first_100' from attempts a join badge_users b on b.user_id = a.user_id
  where not exists (select 1 from user_badges x where x.user_id = a.user_id and x.badge = 'first_100')
  group by a.user_id having count(*) >= 100
  on conflict do nothing;
  get diagnostics k = row_count; n := n + k;

  insert into user_badges (user_id, badge, detail)
  select distinct on (x.user_id) x.user_id, 'chapter_mastered', jsonb_build_object('chapter_id', x.chapter_id)
  from (select a.user_id, q.chapter_id, count(*) as n, count(*) filter (where a.is_correct) as c
        from attempts a join badge_users b on b.user_id = a.user_id join questions q on q.id = a.question_id
        where not exists (select 1 from user_badges x where x.user_id = a.user_id and x.badge = 'chapter_mastered')
        group by a.user_id, q.chapter_id) x
  where x.n >= 60 and x.c >= 0.85 * x.n
  order by x.user_id, x.c::numeric / x.n desc
  on conflict do nothing;
  get diagnostics k = row_count; n := n + k;

  -- four Monday weeks in a row with at least 20 answers
  insert into user_badges (user_id, badge)
  select distinct w.user_id, 'week_streak_4'
  from (select a.user_id, date_trunc('week', a.answered_at at time zone 'Asia/Colombo')::date as wk
        from attempts a join badge_users b on b.user_id = a.user_id
        where not exists (select 1 from user_badges x where x.user_id = a.user_id and x.badge = 'week_streak_4')
        group by 1, 2 having count(*) >= 20) w
  where (select count(*) from (select date_trunc('week', a2.answered_at at time zone 'Asia/Colombo')::date as wk
                               from attempts a2 where a2.user_id = w.user_id group by 1 having count(*) >= 20) v
         where v.wk in (w.wk - 7, w.wk - 14, w.wk - 21)) = 3
  on conflict do nothing;
  get diagnostics k = row_count; n := n + k;

  insert into app.job_state values ('award_badges', v_now)
  on conflict (job) do update set last_run = excluded.last_run;
  return n;
end;
$$;
comment on function app.award_badges() is 'Awards badges that are newly earned (idempotent). Run with the leaderboard refresh.';
revoke all on function app.award_badges() from public, anon, authenticated;

-- ---------------------------------------------------------------------------------------------
-- Refresh (every 5 minutes) and week rollover
-- ---------------------------------------------------------------------------------------------
create or replace function app.refresh_leaderboard() returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_last date := app.monday(app.colombo_today()) - 7;
begin
  -- rollover: the finished week is copied once, computed from attempts (not from the possibly stale view)
  if not exists (select 1 from leaderboard_history where week_start = v_last) then
    insert into leaderboard_history (week_start, user_id, scope_kind, scope_id, points, answered, correct, accuracy, opted_in, rank)
    select * from app.leaderboard_rows(v_last)
    on conflict do nothing;
  end if;
  refresh materialized view concurrently public.leaderboard_week;
  perform app.award_badges();
end;
$$;
comment on function app.refresh_leaderboard() is 'pg_cron every 5 minutes: week rollover into leaderboard_history, view refresh, badges.';
revoke all on function app.refresh_leaderboard() from public, anon, authenticated;

-- For tests and operations (the service role only): refresh now instead of waiting for the job.
create or replace function public.refresh_leaderboard_now() returns void
language sql security definer set search_path = public, pg_temp as $$ select app.refresh_leaderboard() $$;
revoke all on function public.refresh_leaderboard_now() from public, anon, authenticated;
grant execute on function public.refresh_leaderboard_now() to service_role;

do $$
begin
  if exists (select 1 from pg_available_extensions where name = 'pg_cron') then
    create extension if not exists pg_cron;
    perform cron.schedule('refresh-leaderboard', '*/5 * * * *', 'select app.refresh_leaderboard()');
  end if;
end;
$$;

-- ---------------------------------------------------------------------------------------------
-- my_leaderboard: top 20 + the caller, handles only
-- ---------------------------------------------------------------------------------------------
create or replace function public.my_leaderboard(p_scope_kind text, p_scope_id text default null, p_week text default 'this')
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid    uuid := app.signed_in_user();
  v_scope  text;
  v_week   date := app.monday(app.colombo_today()) - case when p_week = 'last' then 7 else 0 end;
  v_ranked int;
  v_me_points numeric;
  v_me_answered int;
  v_me_accuracy numeric;
  v_me_rank int;
  v_private int;
  v_top    jsonb;
begin
  if p_scope_kind = 'grade' then
    select grade_id into v_scope from profiles where user_id = v_uid;
    if v_scope is null then raise exception 'no_grade'; end if;
  elsif p_scope_kind = 'class' then
    if p_scope_id is null or not exists (select 1 from class_members m where m.user_id = v_uid and m.class_id::text = p_scope_id) then
      raise exception 'not_in_class';
    end if;
    v_scope := p_scope_id;
  else
    raise exception 'invalid_scope';
  end if;
  if p_week not in ('this', 'last') then raise exception 'invalid_week'; end if;

  -- this week from the view, last week from history; opt-out and deletion apply immediately
  with rows as (
    select l.user_id, l.points, l.answered, l.accuracy, l.rank from leaderboard_week l
    where p_week = 'this' and l.scope_kind = p_scope_kind and l.scope_id = v_scope
    union all
    select h.user_id, h.points, h.answered, h.accuracy, h.rank from leaderboard_history h
    where p_week = 'last' and h.scope_kind = p_scope_kind and h.scope_id = v_scope and h.week_start = v_week),
  live as (
    select r.*, p.handle from rows r join profiles p on p.user_id = r.user_id
    where p.leaderboard_opt_in and p.deleted_at is null)
  select count(*) filter (where rank is not null),
         coalesce(jsonb_agg(jsonb_build_object('handle', handle, 'points', points, 'answered', answered,
                                               'accuracy', accuracy, 'rank', rank, 'me', user_id = v_uid)
                            order by rank, handle) filter (where rank <= 20), '[]'::jsonb),
         (select r.points from rows r where r.user_id = v_uid),
         (select r.answered from rows r where r.user_id = v_uid),
         (select r.accuracy from rows r where r.user_id = v_uid),
         (select r.rank from rows r where r.user_id = v_uid),
         -- private rank: where the caller would be among the ranked players (also when opted out)
         1 + count(*) filter (where rank is not null and user_id <> v_uid
                              and points > coalesce((select r.points from rows r where r.user_id = v_uid), 1e9))
    into v_ranked, v_top, v_me_points, v_me_answered, v_me_accuracy, v_me_rank, v_private
  from live;
  if coalesce(v_me_answered, 0) < 20 then v_private := null; end if;
  if p_scope_kind = 'grade' and v_ranked < 10 then v_top := '[]'::jsonb; end if;

  return jsonb_build_object(
    'scope_kind', p_scope_kind, 'scope_id', v_scope, 'week_start', v_week,
    'enough_players', not (p_scope_kind = 'grade' and v_ranked < 10), 'ranked_players', v_ranked,
    'top', v_top,
    'me', case when v_me_answered is null then null else jsonb_build_object(
             'handle', (select handle from profiles where user_id = v_uid),
             'points', v_me_points, 'answered', v_me_answered, 'accuracy', v_me_accuracy,
             'rank', case when (select leaderboard_opt_in from profiles where user_id = v_uid) then v_me_rank end) end,
    'private_rank', v_private,
    'opted_in', (select leaderboard_opt_in from profiles where user_id = v_uid));
end;
$$;
comment on function public.my_leaderboard(text, text, text) is
  'Top 20 of a scope (grade, or a class the caller is in) plus the caller''s own row and private rank. Handles only; opted-out users never appear.';
revoke all on function public.my_leaderboard(text, text, text) from public, anon;
grant execute on function public.my_leaderboard(text, text, text) to authenticated;
