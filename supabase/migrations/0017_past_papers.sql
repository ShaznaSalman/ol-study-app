-- Stage 13 (migration 0017): past papers.
--
-- Official Paper I papers are imported as 40 questions with source = 'past_paper' and the year,
-- each tagged by hand to a chapter (reviewed by a second person, recorded in the file), so they
-- also count for chapter practice and progress. Their text is reproduced exactly as published.
-- Paper II and marking schemes are PDFs in the papers bucket (kinds past_paper / marking_scheme).

create table public.past_papers (
  id                 text primary key check (id ~ '^[A-Z_]+\.[A-Z]+\.PP\d{4}\.(EN|SI|TA)$'),
  subject_id         text not null references public.subjects(id) on delete restrict,
  year               smallint not null check (year between 1990 and 2100),
  medium             text not null check (medium in ('en', 'si', 'ta')),
  duration_min       int not null default 60 check (duration_min between 10 and 240),
  question_ids       text[] not null check (cardinality(question_ids) = 40),
  paper2_pdf         uuid null references public.papers(id) on delete set null,
  marking_scheme_pdf uuid null references public.papers(id) on delete set null,
  attribution        text not null default 'Department of Examinations, Sri Lanka',
  reviewed_by        text not null,
  published          boolean not null default false,
  unique (subject_id, year, medium)
);
comment on table public.past_papers is 'Official O/L Paper I papers: 40 question ids in official order; Paper II and marking scheme PDFs. Public examination material, attributed.';
alter table public.past_papers enable row level security;
create policy past_papers_read on public.past_papers for select to authenticated
  using (published or (select app.current_role()) = 'admin');
comment on policy past_papers_read on public.past_papers is 'Matrix: content select - published papers only (admin sees all).';
revoke all on public.past_papers from anon;
grant select on public.past_papers to authenticated;

alter table public.papers add column attribution text null;
comment on column public.papers.attribution is 'Who published the original (e.g. Department of Examinations, Sri Lanka) for past papers and marking schemes.';
alter table public.sessions add column past_paper_id text null references public.past_papers(id) on delete set null;
create index questions_chapter_source on public.questions (chapter_id, source) where active;

-- ---------------------------------------------------------------------------------------------
-- Import (service role): questions, texts, keys and the paper row, in one transaction
-- ---------------------------------------------------------------------------------------------
create or replace function public.import_past_paper(p_payload jsonb, p_publish boolean default false) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  p   jsonb := p_payload->'paper';
  q   jsonb;
  k   jsonb;
  ids text[] := '{}';
  n   int := 0;
begin
  if jsonb_array_length(p_payload->'questions') <> 40 then raise exception 'past paper must have 40 questions'; end if;
  for q in select * from jsonb_array_elements(p_payload->'questions') loop
    if not exists (select 1 from chapters where id = q->>'chapter_id') then
      raise exception 'unknown chapter % for %', q->>'chapter_id', q->>'id';
    end if;
    k := p_payload->'answer_keys'->(q->>'id');
    if k is null or k->'correct_index' is null then raise exception 'no answer key for %', q->>'id'; end if;
    insert into questions (id, chapter_id, kind, difficulty, image_path, image_caption, source, year, active)
    values (q->>'id', q->>'chapter_id', 'mcq', 2, q->>'image', q->>'image_caption', 'past_paper', (p->>'year')::smallint, true)
    on conflict (id) do update set chapter_id = excluded.chapter_id, image_path = excluded.image_path,
      image_caption = excluded.image_caption, source = 'past_paper', year = excluded.year, active = true;
    insert into question_texts (question_id, medium, stem, options, explanation)
    values (q->>'id', p->>'medium', q->>'stem', q->'options', k->>'explanation')
    on conflict (question_id, medium) do update set stem = excluded.stem, options = excluded.options, explanation = excluded.explanation;
    insert into answer_keys (question_id, correct_index) values (q->>'id', (k->>'correct_index')::smallint)
    on conflict (question_id) do update set correct_index = excluded.correct_index;
    ids := ids || (q->>'id');
    n := n + 1;
  end loop;
  insert into past_papers (id, subject_id, year, medium, duration_min, question_ids, reviewed_by, published)
  values (p->>'id', p->>'subject', (p->>'year')::smallint, p->>'medium', coalesce((p->>'duration_min')::int, 60), ids,
          p_payload->>'reviewed_by', p_publish)
  on conflict (id) do update set question_ids = excluded.question_ids, duration_min = excluded.duration_min,
    reviewed_by = excluded.reviewed_by, published = past_papers.published or excluded.published;
  return jsonb_build_object('paper_id', p->>'id', 'questions', n, 'published', p_publish);
end;
$$;
revoke all on function public.import_past_paper(jsonb, boolean) from public, anon, authenticated;
grant execute on function public.import_past_paper(jsonb, boolean) to service_role;

-- ---------------------------------------------------------------------------------------------
-- Sitting a paper: the 40 ids in official order, 60 minutes, the stage 10 exam screens
-- ---------------------------------------------------------------------------------------------
create or replace function public.start_past_paper(p_past_paper_id text) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := app.signed_in_user();
  pp    past_papers%rowtype;
  v     jsonb;
begin
  select * into pp from past_papers where id = p_past_paper_id and published;
  if not found then raise exception 'paper_not_found'; end if;
  v := app.open_session(v_uid, 'past_paper', null, null, pp.question_ids, clock_timestamp());
  update sessions set past_paper_id = pp.id,
         ends_at = started_at + make_interval(mins => pp.duration_min)
   where id = (v->>'session_id')::uuid;
  return v || jsonb_build_object('past_paper_id', pp.id, 'year', pp.year,
                                 'ends_at', (select ends_at from sessions where id = (v->>'session_id')::uuid));
end;
$$;
comment on function public.start_past_paper(text) is 'Sit a published past Paper I: its 40 questions in official order, timed by its duration.';

create or replace function public.my_past_sittings() returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'session_id', s.id, 'past_paper_id', s.past_paper_id, 'started_at', s.started_at,
           'submitted', s.submitted_at is not null,
           'score', (select count(*) filter (where a.is_correct) from attempts a where a.session_id = s.id),
           'total', cardinality(s.question_ids)) order by s.started_at desc), '[]'::jsonb)
  from sessions s where s.user_id = app.signed_in_user() and s.past_paper_id is not null
$$;

revoke all on function public.start_past_paper(text), public.my_past_sittings() from public, anon;
grant execute on function public.start_past_paper(text), public.my_past_sittings() to authenticated;

-- ---------------------------------------------------------------------------------------------
-- start_session: quick quizzes leave past-paper questions out unless include_past, then mix
-- in up to 30% of the set from past papers tagged to the chapter. Questions carry source/year.
-- ---------------------------------------------------------------------------------------------
drop function public.start_session(text, text, int, text[], uuid);
create function public.start_session(
  p_mode text, p_chapter_id text default null, p_count int default 10,
  p_kinds text[] default '{mcq}', p_paper_id uuid default null, p_include_past boolean default false)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid     uuid := app.signed_in_user();
  v_now     timestamptz := clock_timestamp();
  v_medium  text;
  v_count   int;
  v_ids     text[];
  v_past    text[];
  v_due     int := 0;
  v_top     int := 0;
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
  elsif p_mode = 'review' then
    if p_chapter_id is not null and not exists (select 1 from chapters c where c.id = p_chapter_id and c.published) then
      raise exception 'chapter_not_found';
    end if;
    create temp table if not exists review_pick (id text, ord int, due boolean) on commit drop;
    truncate review_pick;
    insert into review_pick
    select q.id, row_number() over (order by r.due_at, r.times_wrong desc, q.id)::int, true
    from review_queue r join questions q on q.id = r.question_id
    join chapters c on c.id = q.chapter_id and c.published
    where r.user_id = v_uid and r.understood_at is null and r.due_at <= v_now and q.active and q.kind = any (p_kinds)
      and (p_chapter_id is null or q.chapter_id = p_chapter_id)
    order by r.due_at, r.times_wrong desc, q.id
    limit v_count;
    select count(*) into v_due from review_pick;
    if v_due < 5 then
      insert into review_pick
      select q.id, 1000 + row_number() over (order by r.times_wrong desc, r.due_at, q.id)::int, false
      from review_queue r join questions q on q.id = r.question_id
      join chapters c on c.id = q.chapter_id and c.published
      where r.user_id = v_uid and r.understood_at is null and r.due_at > v_now and q.active and q.kind = any (p_kinds)
        and (p_chapter_id is null or q.chapter_id = p_chapter_id)
      order by r.times_wrong desc, r.due_at, q.id
      limit v_count - v_due;
      get diagnostics v_top = row_count;
    end if;
    select array_agg(id order by ord) into v_ids from review_pick;
  else
    if p_chapter_id is null or not exists (select 1 from chapters c where c.id = p_chapter_id and c.published) then
      raise exception 'chapter_not_found';
    end if;
    -- past-paper questions only when asked, and at most 30% of the set
    if p_include_past then
      select array_agg(id) into v_past from (
        select q.id from questions q
        left join lateral (select max(a.answered_at) as last_at from attempts a where a.user_id = v_uid and a.question_id = q.id) la on true
        where q.chapter_id = p_chapter_id and q.active and q.source = 'past_paper' and q.kind = any (p_kinds)
          and exists (select 1 from question_texts t where t.question_id = q.id and t.medium in (v_medium, 'en'))
        order by la.last_at nulls first, random()
        limit floor(v_count * 0.3)::int) x;
    end if;
    select array_agg(id) into v_ids from (
      select q.id
      from questions q
      left join lateral (select max(a.answered_at) as last_at from attempts a
                         where a.user_id = v_uid and a.question_id = q.id) la on true
      where q.chapter_id = p_chapter_id and q.active and q.kind = any (p_kinds) and q.source = 'original'
        and exists (select 1 from question_texts t where t.question_id = q.id and t.medium in (v_medium, 'en'))
      order by la.last_at nulls first, random()
      limit v_count - coalesce(cardinality(v_past), 0)) pick;
    -- mix the past questions in at random positions
    select array_agg(id order by random()) into v_ids from unnest(coalesce(v_ids, '{}') || coalesce(v_past, '{}')) id;
  end if;

  return app.open_session(v_uid, p_mode, case when p_mode = 'past_paper' then null else p_chapter_id end,
                          p_paper_id, v_ids, v_now)
         || case when p_mode = 'review' then jsonb_build_object('due', v_due, 'topped_up', v_top) else '{}'::jsonb end;
end;
$$;
comment on function public.start_session(text, text, int, text[], uuid, boolean) is
  'Serves questions (never answers): quick (optionally up to 30% past-paper questions of the chapter), timed, past_paper or review. 600-per-24h rate limit.';
revoke all on function public.start_session(text, text, int, text[], uuid, boolean) from public, anon;
grant execute on function public.start_session(text, text, int, text[], uuid, boolean) to authenticated;

-- open_session: each question says where it came from (the quiz shows "Past paper 2022")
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

  return jsonb_build_object(
    'session_id', v_session,
    'ends_at', v_ends,
    'server_now', clock_timestamp(),
    'questions', (
      select jsonb_agg(jsonb_build_object(
               'id', q.id, 'kind', q.kind, 'stem', t.stem, 'options', t.options,
               'image_url', q.image_path, 'image_caption', q.image_caption,
               'position', u.ord, 'fallback', t.medium <> v_medium,
               'source', q.source, 'year', q.year)
             order by u.ord)
      from unnest(p_ids) with ordinality as u(id, ord)
      join questions q on q.id = u.id
      join lateral (select x.stem, x.options, x.medium from question_texts x
                    where x.question_id = q.id and x.medium in (v_medium, 'en')
                    order by (x.medium = v_medium) desc limit 1) t on true));
end;
$$;

-- get_session_state: also the question's source and year, and the past paper being sat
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
    'session_id', s.id, 'mode', s.mode, 'chapter_id', s.chapter_id, 'past_paper_id', s.past_paper_id,
    'started_at', s.started_at, 'ends_at', s.ends_at, 'submitted', s.submitted_at is not null,
    'server_now', clock_timestamp(),
    'questions', (
      select jsonb_agg(jsonb_build_object(
               'id', q.id, 'kind', q.kind, 'stem', t.stem, 'options', t.options,
               'image_url', q.image_path, 'image_caption', q.image_caption,
               'position', sq.position, 'fallback', t.medium <> v_medium, 'source', q.source, 'year', q.year,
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
