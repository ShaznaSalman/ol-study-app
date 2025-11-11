-- Stage 11: rule-based study planner (see docs/planner.md for the algorithm and worked examples).
--
-- A plan has weekly items: a chapter with a target number of questions, or (in the final week) a
-- timed Paper I. "Done" is never typed in: it is counted from the student's attempts in that week
-- (Asia/Colombo), so it is always current. Each Monday app.replan_week stores last week's done
-- counts, carries undone work forward (capped at 150% of capacity) and rebuilds later weeks.

alter table public.plans
  add column minutes_per_day     int  null check (minutes_per_day between 10 and 240),
  add column capacity_per_week   int  null check (capacity_per_week > 0),
  add column overflow_questions  int  not null default 0 check (overflow_questions >= 0),
  add column excluded_chapters   text[] not null default '{}',
  add column last_replan_week    date null;
comment on column public.plans.capacity_per_week is 'minutes_per_day * 7 / 0.75: questions per week at 45 s each.';
comment on column public.plans.overflow_questions is 'How many questions the full need exceeds the time available (shown to the student).';
comment on column public.plans.excluded_chapters is 'Chapters the student dropped; the plan rebalances without them.';

alter table public.plan_items
  alter column chapter_id drop not null,
  add column kind        text  not null default 'chapter' check (kind in ('chapter', 'paper1')),
  add column grade_id    text  null references public.grades(id) on delete cascade,
  add column reason      jsonb not null default '{}'::jsonb,
  add column carried_in  int   not null default 0 check (carried_in >= 0),
  add column position    int   not null default 0,
  add constraint plan_items_kind_target check ((kind = 'chapter' and chapter_id is not null)
                                            or (kind = 'paper1' and grade_id is not null and chapter_id is null));
create unique index plan_items_paper1 on public.plan_items (plan_id, week_start, grade_id) where kind = 'paper1';
comment on column public.plan_items.reason is 'The need components behind this item (never_attempted, accuracy, answers, days_since_last, maintenance, need, final, carried).';
comment on column public.plan_items.carried_in is 'Questions carried in from the previous week (part of target_questions).';
comment on column public.plan_items.done_questions is 'Stored by replan_week for past weeks; current numbers are counted live from attempts.';

-- Unsubscribe tokens for the weekly email (no client access; read by the service role only).
alter table public.profiles add column plan_email boolean not null default true;
comment on column public.profiles.plan_email is 'Weekly plan email wanted (opt-out link or /me).';
create table public.email_tokens (
  user_id uuid primary key references public.profiles(user_id) on delete cascade,
  token   uuid not null unique default gen_random_uuid()
);
comment on table public.email_tokens is 'Opaque unsubscribe tokens for emails. No client policies: service role and functions only.';
alter table public.email_tokens enable row level security;
revoke all on public.email_tokens from anon, authenticated;

-- ---------------------------------------------------------------------------------------------
-- Helpers
-- ---------------------------------------------------------------------------------------------
create or replace function app.colombo_today() returns date
language sql stable as $$ select (now() at time zone 'Asia/Colombo')::date $$;

create or replace function app.monday(p_day date) returns date
language sql immutable as $$ select p_day - (extract(isodow from p_day)::int - 1) $$;

-- Need per chapter for a user (rule b of the algorithm).
create or replace function app.chapter_needs(p_user uuid, p_chapter_ids text[], p_today date)
returns table (chapter_id text, subject_id text, grade_id text, number int, need numeric, reason jsonb)
language sql stable security definer set search_path = public, pg_temp as $$
  select c.id, g.subject_id, c.grade_id, c.number, x.need,
         jsonb_build_object('never_attempted', s.n = 0,
                            'accuracy', case when s.n > 0 then round(s.correct::numeric / s.n, 2) end,
                            'answers', s.n, 'days_since_last', s.days,
                            'maintenance', s.n >= 60 and s.correct::numeric / greatest(s.n, 1) >= 0.85,
                            'need', round(x.need, 3))
  from chapters c
  join grades g on g.id = c.grade_id
  cross join lateral (
    select count(*)::int as n, count(*) filter (where a.is_correct)::int as correct,
           (p_today - max((a.answered_at at time zone 'Asia/Colombo')::date))::int as days
    from attempts a join questions q on q.id = a.question_id
    where a.user_id = p_user and q.chapter_id = c.id) s
  cross join lateral (
    select case when s.n = 0 then 1.0
                when s.n >= 60 and s.correct::numeric / s.n >= 0.85 then 0.1
                else (1 - s.correct::numeric / s.n) * (0.5 + 0.5 * least(1.0, greatest(s.days, 0) / 30.0)) end as need) x
  where c.id = any (p_chapter_ids)
$$;
comment on function app.chapter_needs(uuid, text[], date) is
  'need = 1 if never attempted; 0.1 (maintenance) at >= 85% over >= 60 answers; else (1 - accuracy) * (0.5 + 0.5 * min(1, days_since_last / 30)).';
revoke all on function app.chapter_needs(uuid, text[], date) from public, anon, authenticated;

-- Fill (or refill) a plan from week p_from onwards: chapter weeks, then the final revision week.
create or replace function app.plan_fill(p_plan_id uuid, p_from date, p_today date) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  p          plans%rowtype;
  v_weeks    date[];
  v_caps     int[];
  v_final    date;
  v_all      date[];
  v_total_cap int := 0;
  v_sum      int;
  v_factor   numeric := 1;
  v_overflow int := 0;
  r          record;
  subj       record;
  k          int;
  v_left_total int;
  allot      int;
  room       int;
  put        int;
  pos        int := 0;
  n          int;
  v_chapters text[];
begin
  select * into p from plans where id = p_plan_id;
  -- full weeks that end on or before the exam, starting with the current (possibly partial) week
  select array_agg(d::date order by d) into v_all
  from generate_series(app.monday(p_today)::timestamp, (p.exam_date - 7)::timestamp, interval '7 days') d;
  if v_all is null or cardinality(v_all) < 2 then
    raise exception 'exam_too_soon';
  end if;
  v_final := v_all[cardinality(v_all)];
  select array_agg(w order by w) into v_weeks from unnest(v_all) w where w >= p_from and w < v_final;
  n := coalesce(cardinality(v_weeks), 0);
  v_caps := array_fill(0, array[greatest(n, 1)]);
  for i in 1 .. n loop
    v_caps[i] := case when v_weeks[i] < p_today
                      then greatest(1, round(p.capacity_per_week * (v_weeks[i] + 7 - p_today) / 7.0))::int
                      else p.capacity_per_week end;
    v_total_cap := v_total_cap + v_caps[i];
  end loop;

  delete from plan_items where plan_id = p_plan_id and week_start >= p_from;

  select array_agg(c.id) into v_chapters
  from chapters c join grades g on g.id = c.grade_id
  where c.published and g.subject_id = any (p.subject_ids) and not (c.id = any (p.excluded_chapters));
  if v_chapters is null then
    raise exception 'chapter_not_found';
  end if;

  create temp table if not exists pg_temp.plan_need (chapter_id text, subject_id text, grade_id text, number int,
                                                     need numeric, reason jsonb, target int, rn int, left_n int) on commit drop;
  truncate pg_temp.plan_need;
  insert into pg_temp.plan_need (chapter_id, subject_id, grade_id, number, need, reason, target, rn)
  select n0.chapter_id, n0.subject_id, n0.grade_id, n0.number, n0.need, n0.reason,
         -- rule c, minus what is already planned in earlier weeks still in the plan (current week on replan)
         greatest(20, round(n0.need * 100))::int - coalesce((select sum(i.target_questions) from plan_items i
                                                            where i.plan_id = p_plan_id and i.chapter_id = n0.chapter_id
                                                              and i.week_start >= app.monday(p_today)), 0)::int,
         row_number() over (partition by n0.subject_id order by n0.need desc, n0.chapter_id)::int
  from app.chapter_needs(p.user_id, v_chapters, p_today) n0;
  delete from pg_temp.plan_need where target < 10;

  -- rule d: too much work for the time left -> scale down, never below 10, and say by how much
  select coalesce(sum(target), 0) into v_sum from pg_temp.plan_need;
  if n > 0 and v_sum > v_total_cap then
    v_overflow := v_sum - v_total_cap;
    v_factor := v_total_cap::numeric / v_sum;
    update pg_temp.plan_need set target = greatest(10, floor(target * v_factor))::int;
  end if;

  -- spread the work evenly over the weeks left rather than front-loading and leaving weeks empty
  select coalesce(sum(target), 0) into v_sum from pg_temp.plan_need;
  if n > 0 and v_sum < v_total_cap then
    for i in 1 .. n loop
      v_caps[i] := greatest(20, ceil(v_sum::numeric * v_caps[i] / v_total_cap))::int;
    end loop;
  end if;

  -- rule d: fill week by week in descending need, sharing each week's capacity between the subjects
  -- that still have work, so no week is one subject only (a chapter can continue into the next week)
  update pg_temp.plan_need set left_n = target;
  for wi in 1 .. n loop
    room := v_caps[wi];
    select count(distinct subject_id) into k from pg_temp.plan_need where left_n > 0;
    exit when k = 0;
    -- pass 1: each subject's share is proportional to the work it has left, so subjects run side by
    -- side to the end (a subject with fewer chapters does not finish early); most needy subject first
    select sum(left_n) into v_left_total from pg_temp.plan_need where left_n > 0;
    for subj in select subject_id, sum(left_n) as left_s from pg_temp.plan_need where left_n > 0
                group by subject_id order by max(need) desc, subject_id loop
      allot := greatest(1, floor(v_caps[wi]::numeric * subj.left_s / v_left_total))::int;
      for r in select * from pg_temp.plan_need where subject_id = subj.subject_id and left_n > 0 order by rn loop
        exit when allot <= 0;
        put := least(r.left_n, allot);
        pos := pos + 1;
        insert into plan_items (plan_id, week_start, chapter_id, kind, target_questions, reason, position)
        values (p_plan_id, v_weeks[wi], r.chapter_id, 'chapter', put, r.reason, pos)
        on conflict (plan_id, week_start, chapter_id) do update
          set target_questions = plan_items.target_questions + excluded.target_questions;
        update pg_temp.plan_need set left_n = left_n - put where chapter_id = r.chapter_id;
        allot := allot - put; room := room - put;
      end loop;
    end loop;
    -- pass 2: any room left goes to the next most needed work, whatever the subject
    for r in select * from pg_temp.plan_need where left_n > 0 order by rn, need desc, chapter_id loop
      exit when room <= 0;
      put := least(r.left_n, room);
      pos := pos + 1;
      insert into plan_items (plan_id, week_start, chapter_id, kind, target_questions, reason, position)
      values (p_plan_id, v_weeks[wi], r.chapter_id, 'chapter', put, r.reason, pos)
      on conflict (plan_id, week_start, chapter_id) do update
        set target_questions = plan_items.target_questions + excluded.target_questions;
      update pg_temp.plan_need set left_n = left_n - put where chapter_id = r.chapter_id;
      room := room - put;
    end loop;
  end loop;
  -- rounding leftovers (only when targets were scaled to the minimum of 10) go to the last study week
  if n > 0 then
    for r in select * from pg_temp.plan_need where left_n > 0 order by rn, chapter_id loop
      pos := pos + 1;
      insert into plan_items (plan_id, week_start, chapter_id, kind, target_questions, reason, position)
      values (p_plan_id, v_weeks[n], r.chapter_id, 'chapter', r.left_n, r.reason, pos)
      on conflict (plan_id, week_start, chapter_id) do update
        set target_questions = plan_items.target_questions + excluded.target_questions;
    end loop;
  end if;

  -- rule e: final revision week = a timed Paper I per subject + the five weakest chapters at 20
  if v_final >= p_from then
    insert into plan_items (plan_id, week_start, kind, grade_id, target_questions, reason, position)
    select p_plan_id, v_final, 'paper1', gr.grade_id, 40, jsonb_build_object('final', true, 'paper1', true), 1000 + row_number() over (order by gr.subject_id)
    from (select distinct on (g.subject_id) g.subject_id, g.id as grade_id
          from grades g join chapters c on c.grade_id = g.id and c.published
          where g.subject_id = any (p.subject_ids)
          order by g.subject_id, (g.id = (select pr.grade_id from profiles pr where pr.user_id = p.user_id)) desc, g.id desc) gr;
    insert into plan_items (plan_id, week_start, chapter_id, kind, target_questions, reason, position)
    select p_plan_id, v_final, w.chapter_id, 'chapter', 20, w.reason || jsonb_build_object('final', true),
           2000 + row_number() over (order by w.need desc, w.chapter_id)
    from (select * from app.chapter_needs(p.user_id, v_chapters, p_today) order by need desc, chapter_id limit 5) w;
  end if;

  update plans set overflow_questions = v_overflow, updated_at = now() where id = p_plan_id;
end;
$$;
comment on function app.plan_fill(uuid, date, date) is 'Internal: (re)builds plan_items from week p_from (rules b-e of docs/planner.md).';
revoke all on function app.plan_fill(uuid, date, date) from public, anon, authenticated;

-- ---------------------------------------------------------------------------------------------
-- Public functions
-- ---------------------------------------------------------------------------------------------
create or replace function public.build_plan(p_exam_date date, p_subject_ids text[], p_minutes_per_day int,
                                             p_today date default null)
returns uuid
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid   uuid := app.signed_in_user();
  v_today date := coalesce(p_today, app.colombo_today());
  v_plan  uuid;
begin
  if p_minutes_per_day is null or p_minutes_per_day not between 10 and 240 then
    raise exception 'invalid_minutes';
  end if;
  if p_subject_ids is null or cardinality(p_subject_ids) = 0
     or exists (select 1 from unnest(p_subject_ids) s where not exists (select 1 from subjects x where x.id = s)) then
    raise exception 'invalid_subjects';
  end if;
  if p_exam_date is null or p_exam_date < v_today + 14 then
    raise exception 'exam_too_soon';
  end if;
  update plans set active = false, updated_at = now() where user_id = v_uid and active;
  insert into plans (user_id, exam_date, subject_ids, minutes_per_day, capacity_per_week, last_replan_week)
  values (v_uid, p_exam_date, p_subject_ids, p_minutes_per_day, floor(p_minutes_per_day * 7 / 0.75)::int, app.monday(v_today))
  returning id into v_plan;
  perform app.plan_fill(v_plan, app.monday(v_today), v_today);
  return v_plan;
end;
$$;
comment on function public.build_plan(date, text[], int, date) is
  'Builds the caller''s plan (deactivating the previous one). Deterministic for the same inputs and attempts. p_today is for tests.';

-- Done questions for a plan item in its week, counted from attempts (Asia/Colombo week).
create or replace function app.item_done(p_user uuid, p_kind text, p_chapter_id text, p_grade_id text, p_week date)
returns int
language sql stable security definer set search_path = public, pg_temp as $$
  select count(*)::int
  from attempts a
  join questions q on q.id = a.question_id
  join chapters c on c.id = q.chapter_id
  left join sessions s on s.id = a.session_id
  where a.user_id = p_user
    and a.answered_at >= (p_week::timestamp at time zone 'Asia/Colombo')
    and a.answered_at < ((p_week + 7)::timestamp at time zone 'Asia/Colombo')
    and case when p_kind = 'paper1' then s.mode in ('timed', 'past_paper') and c.grade_id = p_grade_id
             else q.chapter_id = p_chapter_id end
$$;
revoke all on function app.item_done(uuid, text, text, text, date) from public, anon, authenticated;

create or replace function app.replan_week(p_plan_id uuid, p_today date default null) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  p        plans%rowtype;
  v_today  date := coalesce(p_today, app.colombo_today());
  v_this   date := app.monday(coalesce(p_today, app.colombo_today()));
  v_room   int;
  v_carry  int;
  r        record;
begin
  select * into p from plans where id = p_plan_id and active for update;
  if not found or p.exam_date <= v_today then return; end if;

  -- 1. store done counts for past weeks
  update plan_items i set done_questions = app.item_done(p.user_id, i.kind, i.chapter_id, i.grade_id, i.week_start)
  where i.plan_id = p_plan_id and i.week_start < v_this;

  -- 2. carry last week's undone chapter work into this week, once, capped at 150% of capacity
  if p.last_replan_week is distinct from v_this then
    select floor(p.capacity_per_week * 1.5)::int - coalesce(sum(target_questions), 0)::int into v_room
    from plan_items where plan_id = p_plan_id and week_start = v_this;
    for r in select chapter_id, reason, target_questions - done_questions as undone
             from plan_items
             where plan_id = p_plan_id and week_start = v_this - 7 and kind = 'chapter' and target_questions > done_questions
             order by position loop
      exit when v_room <= 0;
      v_carry := least(r.undone, v_room);
      insert into plan_items (plan_id, week_start, chapter_id, kind, target_questions, carried_in, reason, position)
      values (p_plan_id, v_this, r.chapter_id, 'chapter', v_carry, v_carry, r.reason || jsonb_build_object('carried', v_carry), 0)
      on conflict (plan_id, week_start, chapter_id) do update
        set target_questions = plan_items.target_questions + excluded.target_questions,
            carried_in = plan_items.carried_in + excluded.carried_in,
            reason = plan_items.reason || jsonb_build_object('carried', plan_items.carried_in + excluded.carried_in);
      v_room := v_room - v_carry;
    end loop;
    update plans set last_replan_week = v_this where id = p_plan_id;
  end if;

  -- 3. recompute need for the remaining weeks with the same rules
  if v_this + 7 <= p.exam_date - 7 then
    perform app.plan_fill(p_plan_id, v_this + 7, v_today);
  end if;
end;
$$;
comment on function app.replan_week(uuid, date) is
  'Monday re-plan: stores done counts, carries undone work into this week (cap 150% of capacity, once per week), rebuilds later weeks from fresh need.';
revoke all on function app.replan_week(uuid, date) from public, anon, authenticated;

create or replace function app.replan_all() returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare r record; n int := 0;
begin
  for r in select id from plans where active and exam_date > app.colombo_today() loop
    begin
      perform app.replan_week(r.id);
      n := n + 1;
    exception when others then
      raise warning 'replan % failed: %', r.id, sqlerrm;   -- one bad plan never stops the others
    end;
  end loop;
  return n;
end;
$$;
revoke all on function app.replan_all() from public, anon, authenticated;

do $$
begin
  if exists (select 1 from pg_available_extensions where name = 'pg_cron') then
    create extension if not exists pg_cron;
    -- Monday 00:30 Asia/Colombo = Sunday 19:00 UTC
    perform cron.schedule('replan-weekly', '0 19 * * 0', 'select app.replan_all()');
  end if;
end;
$$;

-- Drop a chapter from the plan, or add it back; later weeks rebalance, done counts are kept.
create or replace function public.plan_set_chapter(p_chapter_id text, p_include boolean) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid   uuid := app.signed_in_user();
  v_today date := app.colombo_today();
  p       plans%rowtype;
begin
  select * into p from plans where user_id = v_uid and active for update;
  if not found then raise exception 'no_plan'; end if;
  if p_include then
    update plans set excluded_chapters = array_remove(excluded_chapters, p_chapter_id) where id = p.id;
  else
    update plans set excluded_chapters = array_append(array_remove(excluded_chapters, p_chapter_id), p_chapter_id) where id = p.id;
    delete from plan_items where plan_id = p.id and chapter_id = p_chapter_id and week_start = app.monday(v_today);
  end if;
  if app.monday(v_today) + 7 <= p.exam_date - 7 then
    perform app.plan_fill(p.id, app.monday(v_today) + 7, v_today);
  end if;
end;
$$;
comment on function public.plan_set_chapter(text, boolean) is 'Drops or restores a chapter in the caller''s plan; later weeks rebalance without resetting progress.';

-- The whole plan for display, with live done counts and the on-track figure.
create or replace function app.plan_view(p_plan_id uuid, p_today date) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  with p as (select * from plans where id = p_plan_id),
  items as (
    select i.*, c.title as chapter_title, c.number as chapter_number, s.id as subject_id, s.name as subject_name,
           g.label as grade_label,
           app.item_done(p.user_id, i.kind, i.chapter_id, i.grade_id, i.week_start) as done_live
    from plan_items i
    join p on p.id = i.plan_id
    left join chapters c on c.id = i.chapter_id
    join grades g on g.id = coalesce(c.grade_id, i.grade_id)
    join subjects s on s.id = g.subject_id),
  progress as (
    select sum(case when week_start < app.monday(p_today) then target_questions - carried_in
                    when week_start = app.monday(p_today)
                      then (target_questions - carried_in) * (p_today - week_start + 1) / 7.0 else 0 end) as expected,
           sum(case when week_start <= app.monday(p_today) then least(done_live, target_questions) else 0 end) as done
    from items)
  select jsonb_build_object(
    'plan_id', p.id, 'exam_date', p.exam_date, 'subject_ids', p.subject_ids, 'minutes_per_day', p.minutes_per_day,
    'capacity_per_week', p.capacity_per_week, 'overflow_questions', p.overflow_questions,
    'excluded_chapters', p.excluded_chapters, 'this_week', app.monday(p_today),
    'behind_by', greatest(0, round(coalesce((select expected - done from progress), 0)))::int,
    'items', coalesce((select jsonb_agg(jsonb_build_object(
                'id', id, 'week_start', week_start, 'kind', kind, 'chapter_id', chapter_id, 'grade_id', grade_id,
                'chapter_title', chapter_title, 'chapter_number', chapter_number, 'subject_name', subject_name,
                'grade_label', grade_label, 'target', target_questions, 'done', least(done_live, target_questions),
                'carried_in', carried_in, 'reason', reason)
              order by week_start, position, chapter_id) from items), '[]'::jsonb))
  from p
$$;
revoke all on function app.plan_view(uuid, date) from public, anon, authenticated;

create or replace function public.my_plan() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  v_uid  uuid := app.signed_in_user();
  v_plan uuid;
begin
  select id into v_plan from plans where user_id = v_uid and active;
  if v_plan is null then return null; end if;
  return app.plan_view(v_plan, app.colombo_today());
end;
$$;
comment on function public.my_plan() is 'The caller''s active plan with live done counts, or null.';

-- Weekly email digest for the content service (service role only).
create or replace function public.plan_email_digest() returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  insert into email_tokens (user_id)
  select p.user_id from plans p join profiles pr on pr.user_id = p.user_id
  where p.active and pr.plan_email and pr.deleted_at is null
  on conflict (user_id) do nothing;
  return coalesce((
    select jsonb_agg(jsonb_build_object('user_id', p.user_id, 'handle', pr.handle, 'token', t.token,
                                        'plan', app.plan_view(p.id, app.colombo_today())))
    from plans p
    join profiles pr on pr.user_id = p.user_id
    join email_tokens t on t.user_id = p.user_id
    where p.active and pr.plan_email and pr.deleted_at is null and p.exam_date > app.colombo_today()), '[]'::jsonb);
end;
$$;
comment on function public.plan_email_digest() is 'Service role: every opted-in active plan with its unsubscribe token, for the Monday email.';

create or replace function public.unsubscribe_plan_email(p_token uuid) returns boolean
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_uid uuid;
begin
  select user_id into v_uid from email_tokens where token = p_token;
  if v_uid is null then return false; end if;
  update profiles set plan_email = false where user_id = v_uid;
  return true;
end;
$$;
comment on function public.unsubscribe_plan_email(uuid) is 'One-click opt-out from the weekly email link (no sign-in needed; the token is the secret).';

revoke all on function public.build_plan(date, text[], int, date), public.plan_set_chapter(text, boolean), public.my_plan(),
                       public.plan_email_digest(), public.unsubscribe_plan_email(uuid) from public, anon, authenticated;
grant execute on function public.build_plan(date, text[], int, date), public.plan_set_chapter(text, boolean), public.my_plan()
  to authenticated;
grant execute on function public.plan_email_digest() to service_role;
grant execute on function public.unsubscribe_plan_email(uuid) to anon, authenticated;
