-- Stage 8: progress views, notes/activities support, and an answer-leak fix.
--
-- LEAK FIX: question_texts.explanation was readable for every published question, and explanations
-- usually give the answer away. Clients now read only (question_id, medium, stem, options);
-- explanations reach a student only through SECURITY DEFINER functions, after they have answered.

revoke select on public.question_texts from anon, authenticated;
grant select (question_id, medium, stem, options) on public.question_texts to authenticated;
comment on column public.question_texts.explanation is
  'Never readable by clients directly (column privilege). Served by mark_answer, get_session_state, submit_session, my_repeated_mistakes after answering.';

-- ---------------------------------------------------------------------------------------------
-- Activities ticked as done (owner only)
-- ---------------------------------------------------------------------------------------------
create table public.activity_done (
  user_id     uuid not null references public.profiles(user_id) on delete cascade,
  activity_id uuid not null references public.activities(id) on delete cascade,
  done_at     timestamptz not null default now(),
  primary key (user_id, activity_id)
);
comment on table public.activity_done is 'Activities a student has ticked as done.';
alter table public.activity_done enable row level security;
create policy activity_done_own on public.activity_done for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
comment on policy activity_done_own on public.activity_done is 'Owner only: select/insert/delete own ticks.';

-- ---------------------------------------------------------------------------------------------
-- Progress views (security_invoker: the attempts policy limits rows to the caller, or a teacher's class)
-- ---------------------------------------------------------------------------------------------
create view public.topic_progress with (security_invoker = true) as
  select a.user_id, q.chapter_id, q.topic_id, t.title as topic_title, t.position,
         count(*)::int as attempts, count(*) filter (where a.is_correct)::int as correct
  from public.attempts a
  join public.questions q on q.id = a.question_id
  left join public.topics t on t.id = q.topic_id
  group by a.user_id, q.chapter_id, q.topic_id, t.title, t.position;
comment on view public.topic_progress is 'Attempts and correct answers per user, chapter and topic. Invoker-secured.';

create view public.chapter_recent with (security_invoker = true) as
  select user_id, chapter_id, count(*)::int as n, count(*) filter (where is_correct)::int as correct
  from (select a.user_id, q.chapter_id, a.is_correct,
               row_number() over (partition by a.user_id, q.chapter_id order by a.answered_at desc) as rn
        from public.attempts a join public.questions q on q.id = a.question_id) x
  where rn <= 40
  group by user_id, chapter_id;
comment on view public.chapter_recent is 'The last 40 answers per user and chapter (all if fewer): the basis of the estimated grade. Invoker-secured.';

create view public.chapter_daily with (security_invoker = true) as
  select a.user_id, q.chapter_id, (a.answered_at at time zone 'Asia/Colombo')::date as day,
         count(*)::int as attempts, count(*) filter (where a.is_correct)::int as correct
  from public.attempts a join public.questions q on q.id = a.question_id
  group by a.user_id, q.chapter_id, (a.answered_at at time zone 'Asia/Colombo')::date;
comment on view public.chapter_daily is 'Attempts per user, chapter and Sri Lankan calendar day (for the 30-day sparkline). Invoker-secured.';

revoke all on public.topic_progress, public.chapter_recent, public.chapter_daily from anon, public;
grant select on public.topic_progress, public.chapter_recent, public.chapter_daily to authenticated;

create index attempts_question on public.attempts (question_id);
comment on index public.attempts_question is 'Joins from attempts to questions by chapter (progress views).';

-- ---------------------------------------------------------------------------------------------
-- Weekly stats: a materialized view (no RLS possible), so clients never read it directly.
-- ---------------------------------------------------------------------------------------------
create materialized view public.weekly_user_stats as
  select a.user_id,
         date_trunc('week', a.answered_at at time zone 'Asia/Colombo')::date as week_start,
         count(*)::int as attempts,
         count(*) filter (where a.is_correct)::int as correct
  from public.attempts a
  group by a.user_id, date_trunc('week', a.answered_at at time zone 'Asia/Colombo')::date
with data;
create unique index weekly_user_stats_pk on public.weekly_user_stats (user_id, week_start);
comment on materialized view public.weekly_user_stats is
  'Answers per user per Monday-start week (Asia/Colombo). Refreshed every 10 minutes by pg_cron. No client access: read through my_week_summary().';
revoke all on public.weekly_user_stats from anon, authenticated, public;

-- Refresh every 10 minutes where pg_cron is available (Supabase); skipped elsewhere.
do $$
begin
  if exists (select 1 from pg_available_extensions where name = 'pg_cron') then
    create extension if not exists pg_cron;
    perform cron.schedule('refresh-weekly-user-stats', '*/10 * * * *',
                          'refresh materialized view concurrently public.weekly_user_stats');
  end if;
end;
$$;

-- ---------------------------------------------------------------------------------------------
-- Functions for the caller only
-- ---------------------------------------------------------------------------------------------
create or replace function public.my_week_summary() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  v_uid   uuid := app.signed_in_user();
  v_today date := (now() at time zone 'Asia/Colombo')::date;
  v_week  date := date_trunc('week', v_today)::date;
  this_w  weekly_user_stats%rowtype;
  last_w  weekly_user_stats%rowtype;
  v_streak int := 0;
  d date;
begin
  select * into this_w from weekly_user_stats where user_id = v_uid and week_start = v_week;
  select * into last_w from weekly_user_stats where user_id = v_uid and week_start = v_week - 7;

  -- Streak: consecutive days (Colombo) with at least 10 answers, ending today, or yesterday if
  -- today has not reached 10 yet. Computed live from the caller's own recent attempts.
  d := v_today;
  if (select count(*) from attempts a where a.user_id = v_uid
        and (a.answered_at at time zone 'Asia/Colombo')::date = v_today) < 10 then
    d := v_today - 1;
  end if;
  loop
    exit when (select count(*) from attempts a where a.user_id = v_uid
                 and a.answered_at >= (d::timestamp at time zone 'Asia/Colombo')
                 and a.answered_at < ((d + 1)::timestamp at time zone 'Asia/Colombo')) < 10;
    v_streak := v_streak + 1;
    d := d - 1;
    exit when v_streak >= 366;
  end loop;

  return jsonb_build_object(
    'week_start', v_week,
    'this_week_answered', coalesce(this_w.attempts, 0),
    'this_week_accuracy', case when coalesce(this_w.attempts, 0) > 0 then round(this_w.correct::numeric / this_w.attempts, 3) end,
    'last_week_answered', coalesce(last_w.attempts, 0),
    'last_week_accuracy', case when coalesce(last_w.attempts, 0) > 0 then round(last_w.correct::numeric / last_w.attempts, 3) end,
    'streak_days', v_streak);
end;
$$;
comment on function public.my_week_summary() is 'This week vs last week (from weekly_user_stats) and the current streak of 10-answer days, for the caller only.';

create or replace function public.my_repeated_mistakes(p_chapter_id text) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := app.signed_in_user();
  v_medium text;
begin
  select medium into v_medium from profiles where user_id = v_uid;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'question_id', w.question_id, 'wrong_count', w.wrong_count, 'stem', t.stem, 'options', t.options,
             'correct_index', k.correct_index, 'correct_text', k.correct_text, 'explanation', t.explanation)
           order by w.wrong_count desc, w.question_id)
    from (select a.question_id, count(*) filter (where not a.is_correct)::int as wrong_count
          from attempts a join questions q on q.id = a.question_id
          where a.user_id = v_uid and q.chapter_id = p_chapter_id
          group by a.question_id
          having count(*) filter (where not a.is_correct) > 1) w
    join answer_keys k on k.question_id = w.question_id
    join lateral (select x.stem, x.options, x.explanation from question_texts x
                  where x.question_id = w.question_id and x.medium in (v_medium, 'en')
                  order by (x.medium = v_medium) desc limit 1) t on true), '[]'::jsonb);
end;
$$;
comment on function public.my_repeated_mistakes(text) is
  'Questions in a chapter the caller has answered wrong more than once, with the correct answer and explanation (already seen).';

revoke all on function public.my_week_summary(), public.my_repeated_mistakes(text) from public, anon;
grant execute on function public.my_week_summary(), public.my_repeated_mistakes(text) to authenticated;
