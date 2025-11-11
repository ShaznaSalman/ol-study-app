-- Stage 10: timed Paper I across a grade, server-side closing of expired sessions, and speed and
-- accuracy statistics.
--
-- Timing rules:
--  * In timed modes every question is "served" at the start, so time_ms would be time since the
--    start. Instead an attempt's served_at is the student's previous answer in that sitting (or
--    the start): time_ms is then the time spent on that question.
--  * Answers may be changed until the paper closes (mark for review). Changing an answer keeps
--    its original time.
--  * A paper closes at submit, or automatically at ends_at: answers after ends_at + 10 s are
--    rejected, a late submit returns the auto-submitted result, and pg_cron closes any paper left
--    open (applying the stage 4 too_fast rule).

alter table public.sessions add column auto_submitted boolean not null default false;
comment on column public.sessions.auto_submitted is 'True when the paper was closed at ends_at by the server, not by the student.';

-- ---------------------------------------------------------------------------------------------
-- Chapter weights for Paper I
-- ---------------------------------------------------------------------------------------------
create table public.chapter_weights (
  chapter_id    text primary key references public.chapters(id) on delete cascade,
  paper1_share  numeric not null check (paper1_share > 0)
);
comment on table public.chapter_weights is
  'Relative share of Paper I questions per chapter (from the official paper pattern). Chapters without a row weigh 1.';
alter table public.chapter_weights enable row level security;
create policy chapter_weights_read on public.chapter_weights for select to authenticated
  using (exists (select 1 from public.chapters c where c.id = chapter_id));
comment on policy chapter_weights_read on public.chapter_weights is 'Matrix: content select - published chapters only.';
create policy chapter_weights_admin_all on public.chapter_weights for all to authenticated
  using ((select app.current_role()) = 'admin') with check ((select app.current_role()) = 'admin');
comment on policy chapter_weights_admin_all on public.chapter_weights is 'Matrix: content write - admin only.';
revoke all on public.chapter_weights from anon;
grant select, insert, update, delete on public.chapter_weights to authenticated;

-- ---------------------------------------------------------------------------------------------
-- Shared: open a session for already chosen questions (rate limit, rows, payload without answers)
-- ---------------------------------------------------------------------------------------------
create or replace function app.open_session(
  p_uid uuid, p_mode text, p_chapter_id text, p_paper_id uuid, p_ids text[], p_now timestamptz)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_count   int := cardinality(p_ids);
  v_served  int;
  v_oldest  timestamptz;
  v_session uuid;
  v_ends    timestamptz;
  v_medium  text;
begin
  if p_ids is null or v_count = 0 then
    raise exception 'no_questions';
  end if;
  select medium into v_medium from profiles where user_id = p_uid;

  -- Rate limit: at most 600 questions served in any 24 hours.
  select coalesce(sum(r.questions_served), 0), min(r.window_start) into v_served, v_oldest
  from rate_limits r where r.user_id = p_uid and r.window_start > p_now - interval '24 hours';
  if v_served + v_count > 600 then
    raise exception 'rate_limited'
      using detail = 'retry_after=' || to_char((coalesce(v_oldest, p_now) + interval '24 hours') at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"');
  end if;
  insert into rate_limits (user_id, window_start, questions_served)
  values (p_uid, date_trunc('hour', p_now), v_count)
  on conflict (user_id, window_start) do update set questions_served = rate_limits.questions_served + excluded.questions_served;

  v_ends := case when p_mode in ('timed', 'past_paper') then p_now + interval '60 minutes' end;
  insert into sessions (user_id, mode, chapter_id, paper_id, question_ids, started_at, ends_at)
  values (p_uid, p_mode, p_chapter_id, p_paper_id, p_ids, p_now, v_ends)
  returning id into v_session;

  insert into session_questions (session_id, question_id, position, served_at)
  select v_session, u.id, u.ord, p_now from unnest(p_ids) with ordinality as u(id, ord);

  -- Never touches answer_keys. Options are returned in stored order.
  return jsonb_build_object(
    'session_id', v_session,
    'ends_at', v_ends,
    'server_now', clock_timestamp(),
    'questions', (
      select jsonb_agg(jsonb_build_object(
               'id', q.id, 'kind', q.kind, 'stem', t.stem, 'options', t.options,
               'image_url', q.image_path, 'image_caption', q.image_caption,
               'position', u.ord, 'fallback', t.medium <> v_medium)
             order by u.ord)
      from unnest(p_ids) with ordinality as u(id, ord)
      join questions q on q.id = u.id
      join lateral (select x.stem, x.options, x.medium from question_texts x
                    where x.question_id = q.id and x.medium in (v_medium, 'en')
                    order by (x.medium = v_medium) desc limit 1) t on true));
end;
$$;
comment on function app.open_session(uuid, text, text, uuid, text[], timestamptz) is
  'Internal: rate limit, session and session_questions rows, and the question payload (no answers).';
revoke all on function app.open_session(uuid, text, text, uuid, text[], timestamptz) from public, anon, authenticated;

-- start_session: same behaviour as stage 4, now built on app.open_session
create or replace function public.start_session(
  p_mode text, p_chapter_id text default null, p_count int default 10,
  p_kinds text[] default '{mcq}', p_paper_id uuid default null)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid     uuid := app.signed_in_user();
  v_now     timestamptz := clock_timestamp();
  v_medium  text;
  v_count   int;
  v_ids     text[];
begin
  select medium into v_medium from profiles where user_id = v_uid;

  if p_mode is null or p_mode not in ('quick', 'timed', 'past_paper', 'review') then
    raise exception 'invalid_mode';
  end if;
  if p_kinds is null or cardinality(p_kinds) = 0
     or not (p_kinds <@ array['mcq', 'one_word', 'structured', 'diagram']) then
    raise exception 'invalid_kinds';
  end if;
  v_count := case when p_mode in ('timed', 'past_paper') then 40 else p_count end;
  if v_count is null or v_count not between 1 and 100 then
    raise exception 'invalid_count';
  end if;

  if p_mode = 'past_paper' then
    if p_paper_id is null or not exists (
         select 1 from papers p where p.id = p_paper_id and p.kind = 'past_paper'
           and (p.chapter_id is null or exists (select 1 from chapters c where c.id = p.chapter_id and c.published))) then
      raise exception 'paper_not_found';
    end if;
    select array_agg(pq.question_id order by pq.position) into v_ids
    from paper_questions pq join questions q on q.id = pq.question_id
    where pq.paper_id = p_paper_id and q.active;
  else
    if p_chapter_id is null or not exists (select 1 from chapters c where c.id = p_chapter_id and c.published) then
      raise exception 'chapter_not_found';
    end if;
    if p_mode = 'review' then
      select array_agg(id order by last_at desc) into v_ids from (
        select q.id, la.last_at
        from questions q
        join lateral (select a.is_correct, a.answered_at as last_at from attempts a
                      where a.user_id = v_uid and a.question_id = q.id
                      order by a.answered_at desc limit 1) la on true
        where q.chapter_id = p_chapter_id and q.active and q.kind = any (p_kinds) and not la.is_correct
        order by la.last_at desc limit v_count) w;
    else
      select array_agg(id) into v_ids from (
        select q.id
        from questions q
        left join lateral (select max(a.answered_at) as last_at from attempts a
                           where a.user_id = v_uid and a.question_id = q.id) la on true
        where q.chapter_id = p_chapter_id and q.active and q.kind = any (p_kinds)
          and exists (select 1 from question_texts t where t.question_id = q.id and t.medium in (v_medium, 'en'))
        order by la.last_at nulls first, random()
        limit v_count) pick;
    end if;
  end if;

  return app.open_session(v_uid, p_mode, case when p_mode = 'past_paper' then null else p_chapter_id end,
                          p_paper_id, v_ids, v_now);
end;
$$;
comment on function public.start_session(text, text, int, text[], uuid) is
  'Serves questions (never answers) for a new session: quick, timed (40, 60 min), past_paper (40, 60 min) or review. Enforces the 600-per-24h rate limit.';

-- ---------------------------------------------------------------------------------------------
-- Paper I quotas: 40 questions shared across chapters by weight (largest remainder), capped by
-- the MCQs each chapter has; spare places go to chapters that still have questions.
-- ---------------------------------------------------------------------------------------------
create or replace function app.paper1_quotas(p_chapter_ids text[], p_total int default 40)
returns table (chapter_id text, quota int)
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  ids    text[];
  w      numeric[];
  avail  int[];
  q      int[];
  left_n int := p_total;
  sum_w  numeric;
  ideal  numeric;
  give   int;
  base   int[];
  frac   numeric[];
  i      int;
  n      int;
begin
  select array_agg(c.id order by c.id), array_agg(coalesce(cw.paper1_share, 1) order by c.id),
         array_agg((select count(*)::int from questions x where x.chapter_id = c.id and x.kind = 'mcq' and x.active) order by c.id)
    into ids, w, avail
  from chapters c left join chapter_weights cw on cw.chapter_id = c.id
  where c.id = any (p_chapter_ids);
  n := coalesce(cardinality(ids), 0);
  if n = 0 then return; end if;
  q := array_fill(0, array[n]);

  -- Largest remainder, repeated while caps leave places over: each round shares the places left
  -- among chapters that still have questions; floors first, then one each by largest fraction.
  loop
    select sum(w[k]) into sum_w from generate_series(1, n) k where q[k] < avail[k];
    exit when left_n = 0 or sum_w is null;
    base := array_fill(0, array[n]);
    frac := array_fill(-1::numeric, array[n]);
    for i in 1 .. n loop
      if q[i] < avail[i] then
        ideal := left_n * w[i] / sum_w;
        base[i] := least(floor(ideal)::int, avail[i] - q[i]);
        frac[i] := ideal - floor(ideal);
      end if;
    end loop;
    give := left_n - (select sum(x) from unnest(base) x);
    for i in (select k from generate_series(1, n) k where frac[k] >= 0 order by frac[k] desc, w[k] desc, k) loop
      exit when give = 0;
      if q[i] + base[i] < avail[i] then
        base[i] := base[i] + 1;
        give := give - 1;
      end if;
    end loop;
    for i in 1 .. n loop
      q[i] := q[i] + base[i];
    end loop;
    exit when give = left_n;          -- nothing could be placed
    left_n := give;
  end loop;

  return query select ids[k], q[k] from generate_series(1, n) k where q[k] > 0;
end;
$$;
comment on function app.paper1_quotas(text[], int) is 'Internal: how many Paper I questions each chapter gets (weights from chapter_weights, default 1).';
revoke all on function app.paper1_quotas(text[], int) from public, anon, authenticated;

create or replace function public.start_timed_paper(p_grade_id text, p_chapter_ids text[] default null)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid     uuid := app.signed_in_user();
  v_now     timestamptz := clock_timestamp();
  v_medium  text;
  v_chapters text[];
  v_ids     text[];
begin
  select medium into v_medium from profiles where user_id = v_uid;
  select array_agg(c.id) into v_chapters
  from chapters c
  where c.grade_id = p_grade_id and c.published
    and (p_chapter_ids is null or cardinality(p_chapter_ids) = 0 or c.id = any (p_chapter_ids));
  if v_chapters is null then
    raise exception 'chapter_not_found';
  end if;

  -- per chapter: never answered first, then least recently answered, random within ties;
  -- the paper keeps syllabus order (chapter number), shuffled inside each chapter
  select array_agg(id order by number, rnd) into v_ids from (
    select pick.id, c.number, random() as rnd
    from app.paper1_quotas(v_chapters, 40) qt
    join chapters c on c.id = qt.chapter_id
    cross join lateral (
      select q.id
      from questions q
      left join lateral (select max(a.answered_at) as last_at from attempts a
                         where a.user_id = v_uid and a.question_id = q.id) la on true
      where q.chapter_id = qt.chapter_id and q.active and q.kind = 'mcq'
        and exists (select 1 from question_texts t where t.question_id = q.id and t.medium in (v_medium, 'en'))
      order by la.last_at nulls first, random()
      limit qt.quota) pick) x;

  return app.open_session(v_uid, 'timed', null, null, v_ids, v_now);
end;
$$;
comment on function public.start_timed_paper(text, text[]) is
  'Paper I: 40 MCQs across the published chapters of a grade (or the chosen ones), in proportion to chapter_weights; 60 minutes.';
revoke all on function public.start_timed_paper(text, text[]) from public, anon;
grant execute on function public.start_timed_paper(text, text[]) to authenticated;

-- ---------------------------------------------------------------------------------------------
-- mark_answer: per-question time in timed modes, and answers can be changed until the paper closes
-- ---------------------------------------------------------------------------------------------
create or replace function public.mark_answer(
  p_session_id uuid, p_question_id text, p_chosen_index int default null, p_chosen_text text default null)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid     uuid := app.signed_in_user();
  v_now     timestamptz := clock_timestamp();
  s         sessions%rowtype;
  v_served  timestamptz;
  v_kind    text;
  k         answer_keys%rowtype;
  v_correct boolean;
  v_last    timestamptz;
  v_time    int;
  v_medium  text;
  v_expl    text;
  v_timed   boolean;
  v_prev    bigint;
begin
  select * into s from sessions where id = p_session_id for update;
  if not found or s.user_id <> v_uid then
    raise exception 'not_owner';
  end if;
  -- Closed when submitted, past a timed deadline (+10 s grace), or older than 24 h (stage 7).
  if s.submitted_at is not null or (s.ends_at is not null and v_now > s.ends_at + interval '10 seconds')
     or v_now > s.started_at + interval '24 hours' then
    raise exception 'session_closed';
  end if;
  v_timed := s.mode in ('timed', 'past_paper');
  select sq.served_at into v_served from session_questions sq
  where sq.session_id = p_session_id and sq.question_id = p_question_id;
  if not found then
    raise exception 'not_in_session';
  end if;
  select a.id into v_prev from attempts a where a.session_id = p_session_id and a.question_id = p_question_id;
  if v_prev is not null and not v_timed then
    raise exception 'already_answered';
  end if;

  select q.kind into v_kind from questions q where q.id = p_question_id;
  select * into k from answer_keys where question_id = p_question_id;   -- the only read of answer_keys
  if not found then
    raise exception 'no_answer_key';
  end if;

  if v_kind = 'mcq' then
    if p_chosen_index is null or p_chosen_index not between 0 and 4 then
      raise exception 'invalid_answer';
    end if;
    v_correct := p_chosen_index = k.correct_index;
  else
    v_correct := p_chosen_text is not null and length(btrim(p_chosen_text)) > 0 and
      lower(btrim(p_chosen_text)) in (select lower(btrim(alt)) from unnest(string_to_array(coalesce(k.correct_text, ''), ' / ')) as alt);
  end if;

  if v_prev is not null then
    -- timed: a changed answer keeps its first answer time
    update attempts set chosen_index = p_chosen_index, chosen_text = p_chosen_text, is_correct = v_correct
     where id = v_prev;
    return jsonb_build_object('recorded', true);
  end if;

  select max(a.answered_at) into v_last from attempts a where a.session_id = p_session_id;
  if v_last is not null and v_now - v_last < interval '1.5 seconds' then
    update sessions set fast_answer_count = fast_answer_count + 1 where id = p_session_id;
  end if;
  if v_timed then
    v_served := greatest(v_served, coalesce(v_last, v_served));   -- time since the previous answer
  end if;

  insert into attempts (session_id, user_id, question_id, chosen_index, chosen_text, is_correct, served_at, answered_at)
  values (p_session_id, v_uid, p_question_id, p_chosen_index, p_chosen_text, v_correct, v_served, v_now)
  returning time_ms into v_time;

  if v_timed then
    return jsonb_build_object('recorded', true);   -- results are released by submit_session
  end if;

  select p.medium into v_medium from profiles p where p.user_id = v_uid;
  select x.explanation into v_expl from question_texts x
  where x.question_id = p_question_id and x.medium in (v_medium, 'en')
  order by (x.medium = v_medium) desc limit 1;

  return jsonb_build_object('is_correct', v_correct, 'correct_index', k.correct_index,
                            'correct_text', k.correct_text, 'explanation', v_expl, 'time_ms', v_time);
end;
$$;
comment on function public.mark_answer(uuid, text, int, text) is
  'Records and marks one answer. Quick/review: returns the result at once. Timed/past_paper: returns {recorded:true}; answers can be changed until the paper closes.';

-- ---------------------------------------------------------------------------------------------
-- Closing and results
-- ---------------------------------------------------------------------------------------------
create or replace function app.close_session(p_session_id uuid, p_at timestamptz, p_auto boolean)
returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_answered int;
  v_median   numeric;
begin
  select count(*), percentile_cont(0.5) within group (order by a.time_ms)
    into v_answered, v_median
  from attempts a where a.session_id = p_session_id;
  -- stage 4 rule: 10 or more answers with a median under 3 s
  update sessions
     set submitted_at   = greatest(p_at, started_at),
         auto_submitted = p_auto,
         flagged        = flagged or (v_answered >= 10 and v_median < 3000),
         flag_reason    = case when flagged then flag_reason
                               when v_answered >= 10 and v_median < 3000 then 'too_fast' end
   where id = p_session_id and submitted_at is null;
end;
$$;
comment on function app.close_session(uuid, timestamptz, boolean) is 'Internal: closes a session once and applies the too_fast flag rule.';
revoke all on function app.close_session(uuid, timestamptz, boolean) from public, anon, authenticated;

create or replace function app.session_result(p_session_id uuid) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  s         sessions%rowtype;
  v_total   int;
  v_score   int;
  v_median  numeric;
  v_percent numeric;
  v_medium  text;
begin
  select * into s from sessions where id = p_session_id;
  select medium into v_medium from profiles where user_id = s.user_id;
  v_total := cardinality(s.question_ids);
  select count(*) filter (where a.is_correct), percentile_cont(0.5) within group (order by a.time_ms)
    into v_score, v_median
  from attempts a where a.session_id = p_session_id;
  v_percent := round(100.0 * v_score / v_total, 1);

  return jsonb_build_object(
    'session_id', s.id, 'mode', s.mode,
    'score', v_score, 'total', v_total, 'percent', v_percent,
    'grade_letter', app.grade_letter(v_percent),
    'median_time_ms', case when v_median is null then null else round(v_median)::int end,
    'flagged', s.flagged, 'auto_submitted', s.auto_submitted,
    'started_at', s.started_at, 'ends_at', s.ends_at, 'submitted_at', s.submitted_at,
    'time_used_ms', (extract(epoch from (s.submitted_at - s.started_at)) * 1000)::bigint,
    'per_chapter', (
      select jsonb_agg(jsonb_build_object('chapter_id', c.id, 'title', c.title, 'number', c.number,
                                          'total', x.total, 'attempted', x.attempted, 'correct', x.correct)
                       order by c.number)
      from (select q.chapter_id, count(*)::int as total, count(a.id)::int as attempted,
                   count(*) filter (where a.is_correct)::int as correct
            from session_questions sq
            join questions q on q.id = sq.question_id
            left join attempts a on a.session_id = sq.session_id and a.question_id = sq.question_id
            where sq.session_id = p_session_id
            group by q.chapter_id) x
      join chapters c on c.id = x.chapter_id),
    'per_question', (
      select jsonb_agg(jsonb_build_object(
               'question_id', sq.question_id, 'chapter_id', q.chapter_id,
               'is_correct', coalesce(a.is_correct, false),
               'answered', a.id is not null,
               'correct_index', k.correct_index, 'correct_text', k.correct_text,
               'explanation', ex.explanation, 'time_ms', a.time_ms)
             order by sq.position)
      from session_questions sq
      join questions q on q.id = sq.question_id
      left join attempts a on a.session_id = sq.session_id and a.question_id = sq.question_id
      left join answer_keys k on k.question_id = sq.question_id
      left join lateral (select x.explanation from question_texts x
                         where x.question_id = sq.question_id and x.medium in (v_medium, 'en')
                         order by (x.medium = v_medium) desc limit 1) ex on true
      where sq.session_id = p_session_id));
end;
$$;
comment on function app.session_result(uuid) is 'Internal: the full result of a closed session (score, per chapter, per question with answers).';
revoke all on function app.session_result(uuid) from public, anon, authenticated;

create or replace function public.submit_session(p_session_id uuid)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := app.signed_in_user();
  v_now timestamptz := clock_timestamp();
  s     sessions%rowtype;
begin
  select * into s from sessions where id = p_session_id for update;
  if not found or s.user_id <> v_uid then
    raise exception 'not_owner';
  end if;
  if s.submitted_at is null then
    if s.ends_at is not null and v_now > s.ends_at + interval '10 seconds' then
      -- too late to submit: the paper is closed as auto-submitted at its deadline
      perform app.close_session(p_session_id, s.ends_at, true);
    else
      perform app.close_session(p_session_id, v_now, false);
    end if;
  end if;
  return app.session_result(p_session_id);
end;
$$;
comment on function public.submit_session(uuid) is
  'Closes a session (idempotent; after ends_at + 10 s it is closed as auto-submitted at ends_at), flags too_fast, and returns the full result.';

create or replace function public.get_session_result(p_session_id uuid)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := app.signed_in_user();
  s     sessions%rowtype;
begin
  select * into s from sessions where id = p_session_id for update;
  if not found or s.user_id <> v_uid then
    raise exception 'not_owner';
  end if;
  if s.submitted_at is null then
    if s.ends_at is not null and clock_timestamp() > s.ends_at + interval '10 seconds' then
      perform app.close_session(p_session_id, s.ends_at, true);
    else
      raise exception 'not_submitted';
    end if;
  end if;
  return app.session_result(p_session_id);
end;
$$;
comment on function public.get_session_result(uuid) is 'The result of a closed session (closes an expired timed paper first). Raises not_submitted while it is open.';
revoke all on function public.get_session_result(uuid) from public, anon;
grant execute on function public.get_session_result(uuid) to authenticated;

create or replace function app.close_expired_sessions() returns int
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  r record;
  n int := 0;
begin
  for r in select id, ends_at from sessions
           where submitted_at is null and ends_at is not null and ends_at < clock_timestamp() - interval '10 seconds'
           for update skip locked loop
    perform app.close_session(r.id, r.ends_at, true);
    n := n + 1;
  end loop;
  return n;
end;
$$;
comment on function app.close_expired_sessions() is 'pg_cron, every minute: closes timed papers past ends_at + 10 s as auto-submitted and applies the too_fast rule.';
revoke all on function app.close_expired_sessions() from public, anon, authenticated;
create index sessions_open_timed on public.sessions (ends_at) where submitted_at is null and ends_at is not null;
comment on index public.sessions_open_timed is 'Finds open timed papers past their deadline (close_expired_sessions).';

do $$
begin
  if exists (select 1 from pg_available_extensions where name = 'pg_cron') then
    create extension if not exists pg_cron;
    perform cron.schedule('close-expired-sessions', '* * * * *', 'select app.close_expired_sessions()');
  end if;
end;
$$;

-- ---------------------------------------------------------------------------------------------
-- Speed and accuracy statistics (invoker-secured views over attempts)
-- ---------------------------------------------------------------------------------------------
-- Last 7 and 30 days, per chapter and overall (chapter_id null). Written as UNION ALL of plain
-- GROUP BYs (not GROUPING SETS) so a user_id filter reaches the attempts_user_answered index.
create view public.user_speed_stats with (security_invoker = true) as
  select a.user_id, q.chapter_id, w.window_days,
         round(percentile_cont(0.5) within group (order by a.time_ms))::int as median_time_ms,
         round(avg(a.is_correct::int), 3) as accuracy,
         count(*)::int as n
  from public.attempts a
  join public.questions q on q.id = a.question_id
  cross join (values (7), (30)) w(window_days)
  where a.answered_at > now() - make_interval(days => w.window_days)
  group by a.user_id, q.chapter_id, w.window_days
  union all
  select a.user_id, null, w.window_days,
         round(percentile_cont(0.5) within group (order by a.time_ms))::int,
         round(avg(a.is_correct::int), 3), count(*)::int
  from public.attempts a
  cross join (values (7), (30)) w(window_days)
  where a.answered_at > now() - make_interval(days => w.window_days)
  group by a.user_id, w.window_days;
comment on view public.user_speed_stats is
  'Median answer time and accuracy per user over the last 7 and 30 days, per chapter and overall (chapter_id null). Invoker-secured.';

-- The last 50 answers per user, per chapter and overall: the basis of the Guessing / Careful / Exam-ready label.
create view public.user_recent_speed with (security_invoker = true) as
  select user_id, chapter_id,
         round(percentile_cont(0.5) within group (order by time_ms))::int as median_time_ms,
         round(avg(is_correct::int), 3) as accuracy, count(*)::int as n
  from (select a.user_id, q.chapter_id, a.time_ms, a.is_correct,
               row_number() over (partition by a.user_id, q.chapter_id order by a.answered_at desc) as rn
        from public.attempts a join public.questions q on q.id = a.question_id) x
  where rn <= 50
  group by user_id, chapter_id
  union all
  select user_id, null,
         round(percentile_cont(0.5) within group (order by time_ms))::int,
         round(avg(is_correct::int), 3), count(*)::int
  from (select a.user_id, a.time_ms, a.is_correct,
               row_number() over (partition by a.user_id order by a.answered_at desc) as rn
        from public.attempts a) y
  where rn <= 50
  group by user_id;
comment on view public.user_recent_speed is 'Median time and accuracy of the last 50 answers per user, per chapter and overall (chapter_id null). Invoker-secured.';

-- Weekly series for the last 12 weeks (Monday-start, Asia/Colombo), per chapter and overall.
create view public.user_weekly_speed with (security_invoker = true) as
  select a.user_id, q.chapter_id,
         date_trunc('week', a.answered_at at time zone 'Asia/Colombo')::date as week_start,
         round(percentile_cont(0.5) within group (order by a.time_ms))::int as median_time_ms,
         round(avg(a.is_correct::int), 3) as accuracy, count(*)::int as n
  from public.attempts a
  join public.questions q on q.id = a.question_id
  where a.answered_at >= (date_trunc('week', now() at time zone 'Asia/Colombo') at time zone 'Asia/Colombo') - interval '11 weeks'
  group by a.user_id, q.chapter_id, date_trunc('week', a.answered_at at time zone 'Asia/Colombo')::date
  union all
  select a.user_id, null,
         date_trunc('week', a.answered_at at time zone 'Asia/Colombo')::date,
         round(percentile_cont(0.5) within group (order by a.time_ms))::int,
         round(avg(a.is_correct::int), 3), count(*)::int
  from public.attempts a
  where a.answered_at >= (date_trunc('week', now() at time zone 'Asia/Colombo') at time zone 'Asia/Colombo') - interval '11 weeks'
  group by a.user_id, date_trunc('week', a.answered_at at time zone 'Asia/Colombo')::date;
comment on view public.user_weekly_speed is 'Median time and accuracy per user and week for the last 12 weeks, per chapter and overall (chapter_id null). Invoker-secured.';

revoke all on public.user_speed_stats, public.user_recent_speed, public.user_weekly_speed from anon, public;
grant select on public.user_speed_stats, public.user_recent_speed, public.user_weekly_speed to authenticated;
-- Backed by attempts_user_answered (user_id, answered_at desc) and attempts_question from earlier stages.

-- ---------------------------------------------------------------------------------------------
-- get_session_state: in an open timed paper, return the student's own choice (so the paper can
-- be resumed after a reload) but never whether it is right, the key, or the explanation.
-- ---------------------------------------------------------------------------------------------
create or replace function public.get_session_state(p_session_id uuid)
returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  v_uid    uuid := app.signed_in_user();
  s        sessions%rowtype;
  v_medium text;
  v_reveal boolean;
begin
  select * into s from sessions where id = p_session_id;
  if not found or s.user_id <> v_uid then
    raise exception 'not_owner';
  end if;
  if s.submitted_at is null and clock_timestamp() > s.started_at + interval '24 hours' then
    raise exception 'session_expired';
  end if;
  select medium into v_medium from profiles where user_id = v_uid;
  -- Untimed modes reveal each answer once it is given; timed modes only after submitting.
  v_reveal := s.mode in ('quick', 'review') or s.submitted_at is not null;

  return jsonb_build_object(
    'session_id', s.id, 'mode', s.mode, 'chapter_id', s.chapter_id,
    'started_at', s.started_at, 'ends_at', s.ends_at, 'submitted', s.submitted_at is not null,
    'server_now', clock_timestamp(),
    'questions', (
      select jsonb_agg(jsonb_build_object(
               'id', q.id, 'kind', q.kind, 'stem', t.stem, 'options', t.options,
               'image_url', q.image_path, 'image_caption', q.image_caption,
               'position', sq.position, 'fallback', t.medium <> v_medium,
               'answer', case when a.id is null then null
                              when not v_reveal then jsonb_build_object(
                                'recorded', true, 'chosen_index', a.chosen_index, 'chosen_text', a.chosen_text)
                              else jsonb_build_object(
                                'chosen_index', a.chosen_index, 'chosen_text', a.chosen_text,
                                'is_correct', a.is_correct, 'correct_index', k.correct_index,
                                'correct_text', k.correct_text, 'explanation', t.explanation,
                                'time_ms', a.time_ms) end)
             order by sq.position)
      from session_questions sq
      join questions q on q.id = sq.question_id
      join lateral (select x.stem, x.options, x.medium, x.explanation from question_texts x
                    where x.question_id = q.id and x.medium in (v_medium, 'en')
                    order by (x.medium = v_medium) desc limit 1) t on true
      left join attempts a on a.session_id = sq.session_id and a.question_id = sq.question_id
      left join answer_keys k on k.question_id = sq.question_id and a.id is not null and v_reveal
      where sq.session_id = p_session_id));
end;
$$;
comment on function public.get_session_state(uuid) is
  'Resume a session: questions in order; answers revealed per question (quick/review) or after submit (timed). Open timed papers show only the student''s own choices.';
