-- Stage 4: core functions. The only doors through which a student receives questions and submits
-- answers. Marking, timing and anti-abuse happen here, inside the database.
-- Every function: SECURITY DEFINER, search_path = public, pg_temp, executable by authenticated only.
-- Errors use short stable messages the UI maps to text: not_signed_in, not_owner, session_closed,
-- already_answered, not_in_session, rate_limited, invalid_*, handle_*, class_*, too_soon.
-- No dynamic SQL. Times use clock_timestamp() (real time), not now() (transaction start).

-- =============================================================================================
-- New tables
-- =============================================================================================
create table public.session_questions (
  session_id  uuid not null references public.sessions(id) on delete cascade,
  question_id text not null references public.questions(id) on delete cascade,
  position    int  not null check (position > 0),
  served_at   timestamptz not null,
  primary key (session_id, question_id),
  unique (session_id, position)
);
comment on table public.session_questions is 'When each question of a session was served; timing starts here, not on the client.';
alter table public.session_questions enable row level security;
create policy session_questions_read on public.session_questions for select to authenticated
  using (exists (select 1 from public.sessions s where s.id = session_id));
comment on policy session_questions_read on public.session_questions is 'Visible exactly when the session is visible (sessions policy applies inside). No client writes.';

create table public.paper_questions (
  paper_id    uuid not null references public.papers(id) on delete cascade,
  question_id text not null references public.questions(id) on delete cascade,
  position    int  not null check (position > 0),
  primary key (paper_id, question_id),
  unique (paper_id, position)
);
comment on table public.paper_questions is 'Fixed, ordered question list of a past paper (used by past_paper sessions).';
alter table public.paper_questions enable row level security;
create policy paper_questions_read on public.paper_questions for select to authenticated
  using (exists (select 1 from public.papers p where p.id = paper_id));
comment on policy paper_questions_read on public.paper_questions is 'Matrix: content select - visible when the paper is visible.';
create policy paper_questions_admin_write on public.paper_questions for all to authenticated
  using ((select app.current_role()) = 'admin') with check ((select app.current_role()) = 'admin');
comment on policy paper_questions_admin_write on public.paper_questions is 'Matrix: content insert/update/delete - admin only.';

create table public.banned_handles (
  word text primary key check (word ~ '^[A-Z0-9]{3,5}$')
);
comment on table public.banned_handles is 'Words a handle may not contain (English, Sinhala and Tamil transliterations). No client access.';
alter table public.banned_handles enable row level security;

insert into public.banned_handles (word) values
 -- English
 ('FUCK'), ('FUK'), ('SHIT'), ('DICK'), ('COCK'), ('CUNT'), ('SLUT'), ('WHORE'), ('PORN'), ('SEX'), ('SEXY'),
 ('NAZI'), ('RAPE'), ('KILL'), ('BITCH'), ('ASS'), ('TITS'), ('PENIS'), ('NUDE'), ('XXX'), ('DIE'),
 -- impersonation
 ('ADMIN'), ('STAFF'), ('NIE'), ('EXAM'),
 -- Sinhala transliteration
 ('PAKA'), ('HUTTA'), ('HUKA'), ('KARIY'), ('PONNA'), ('BALLA'), ('PUKA'), ('KELLA'), ('GONA'), ('BELLI'),
 -- Tamil transliteration
 ('PUNDA'), ('OOMBU'), ('THEVD'), ('KUNJI'), ('POOL'), ('SUNNI'), ('MAYIR'), ('LOOSU'), ('KENA');

create table public.account_deletion_jobs (
  user_id       uuid primary key,
  requested_at  timestamptz not null default now(),
  process_after timestamptz not null default now(),
  done_at       timestamptz null,
  error         text null
);
comment on table public.account_deletion_jobs is 'Queue for the service role: delete the user''s storage objects and auth user within 24 h. No client access.';
alter table public.account_deletion_jobs enable row level security;

alter table public.sessions add column fast_answer_count int not null default 0 check (fast_answer_count >= 0);
comment on column public.sessions.fast_answer_count is 'Answers given less than 1.5 s after the previous one in this session.';

-- =============================================================================================
-- Helpers (private)
-- =============================================================================================
create or replace function app.random_handle() returns text
language plpgsql volatile as $$
declare
  alphabet constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';  -- no 0/O or 1/I
  candidate text;
begin
  loop
    candidate := '';
    for i in 1..5 loop
      candidate := candidate || substr(alphabet, 1 + floor(random() * length(alphabet))::int, 1);
    end loop;
    exit when not exists (select 1 from public.profiles where handle = candidate)
          and not exists (select 1 from public.banned_handles b where position(b.word in candidate) > 0);
  end loop;
  return candidate;
end;
$$;
comment on function app.random_handle() is 'Random unused 5-character handle containing no banned word.';

create or replace function app.grade_letter(p_percent numeric) returns text
language sql immutable as $$
  select case when p_percent >= 75 then 'A' when p_percent >= 65 then 'B' when p_percent >= 50 then 'C'
              when p_percent >= 35 then 'S' else 'W' end
$$;
comment on function app.grade_letter(numeric) is 'O/L grade from a percentage: A >= 75, B >= 65, C >= 50, S >= 35, else W.';

-- Profile guard, now SECURITY INVOKER: it checks the real caller (current_user). Clients
-- (authenticated/anon) cannot change role, user_id, created_at or deleted_at unless admin;
-- trusted SECURITY DEFINER functions (running as the owner) such as delete_my_account can.
create or replace function app.protect_profile_columns() returns trigger
language plpgsql security invoker set search_path = '' as $$
begin
  if current_user in ('authenticated', 'anon') and app.current_role() <> 'admin'
     and (new.role is distinct from old.role or new.user_id is distinct from old.user_id
          or new.created_at is distinct from old.created_at or new.deleted_at is distinct from old.deleted_at) then
    raise exception 'only an admin can change role, user_id, created_at or deleted_at' using errcode = '42501';
  end if;
  return new;
end;
$$;
grant execute on function app.protect_profile_columns() to anon, authenticated;

create or replace function app.signed_in_user() returns uuid
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_uid uuid := auth.uid();
begin
  if v_uid is null or not exists (select 1 from profiles p where p.user_id = v_uid and p.deleted_at is null) then
    raise exception 'not_signed_in' using errcode = '42501';
  end if;
  return v_uid;
end;
$$;
comment on function app.signed_in_user() is 'auth.uid() of a live (not deleted) profile, or raises not_signed_in.';

-- =============================================================================================
-- 1. start_session
-- =============================================================================================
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
  v_served  int;
  v_oldest  timestamptz;
  v_session uuid;
  v_ends    timestamptz;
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
      -- questions whose most recent attempt by this user was wrong, most recent first
      select array_agg(id order by last_at desc) into v_ids from (
        select q.id, la.last_at
        from questions q
        join lateral (select a.is_correct, a.answered_at as last_at from attempts a
                      where a.user_id = v_uid and a.question_id = q.id
                      order by a.answered_at desc limit 1) la on true
        where q.chapter_id = p_chapter_id and q.active and q.kind = any (p_kinds) and not la.is_correct
        order by la.last_at desc limit v_count) w;
    else
      -- never answered first, then least recently answered; random within ties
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

  if v_ids is null or cardinality(v_ids) = 0 then
    raise exception 'no_questions';
  end if;
  v_count := cardinality(v_ids);

  -- Rate limit: at most 600 questions served in any 24 hours.
  select coalesce(sum(r.questions_served), 0), min(r.window_start) into v_served, v_oldest
  from rate_limits r where r.user_id = v_uid and r.window_start > v_now - interval '24 hours';
  if v_served + v_count > 600 then
    raise exception 'rate_limited'
      using detail = 'retry_after=' || to_char((coalesce(v_oldest, v_now) + interval '24 hours') at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"');
  end if;
  insert into rate_limits (user_id, window_start, questions_served)
  values (v_uid, date_trunc('hour', v_now), v_count)
  on conflict (user_id, window_start) do update set questions_served = rate_limits.questions_served + excluded.questions_served;

  v_ends := case when p_mode in ('timed', 'past_paper') then v_now + interval '60 minutes' end;
  insert into sessions (user_id, mode, chapter_id, paper_id, question_ids, started_at, ends_at)
  values (v_uid, p_mode, p_chapter_id, p_paper_id, v_ids, v_now, v_ends)
  returning id into v_session;

  insert into session_questions (session_id, question_id, position, served_at)
  select v_session, u.id, u.ord, v_now from unnest(v_ids) with ordinality as u(id, ord);

  -- Never touches answer_keys. Options are returned in stored order; the client may shuffle them
  -- and must send back the stored index (0-based).
  return jsonb_build_object(
    'session_id', v_session,
    'ends_at', v_ends,
    'questions', (
      select jsonb_agg(jsonb_build_object(
               'id', q.id, 'kind', q.kind, 'stem', t.stem, 'options', t.options,
               'image_url', q.image_path, 'image_caption', q.image_caption,
               'position', u.ord, 'fallback', t.medium <> v_medium)
             order by u.ord)
      from unnest(v_ids) with ordinality as u(id, ord)
      join questions q on q.id = u.id
      join lateral (select x.stem, x.options, x.medium from question_texts x
                    where x.question_id = q.id and x.medium in (v_medium, 'en')
                    order by (x.medium = v_medium) desc limit 1) t on true));
end;
$$;
comment on function public.start_session(text, text, int, text[], uuid) is
  'Serves questions (never answers) for a new session: quick, timed (40, 60 min), past_paper (40, 60 min) or review. Enforces the 600-per-24h rate limit.';

-- =============================================================================================
-- 2. mark_answer
-- =============================================================================================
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
begin
  select * into s from sessions where id = p_session_id for update;
  if not found or s.user_id <> v_uid then
    raise exception 'not_owner';
  end if;
  if s.submitted_at is not null or (s.ends_at is not null and v_now > s.ends_at + interval '10 seconds') then
    raise exception 'session_closed';
  end if;
  select sq.served_at into v_served from session_questions sq
  where sq.session_id = p_session_id and sq.question_id = p_question_id;
  if not found then
    raise exception 'not_in_session';
  end if;
  if exists (select 1 from attempts a where a.session_id = p_session_id and a.question_id = p_question_id) then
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

  select max(a.answered_at) into v_last from attempts a where a.session_id = p_session_id;
  if v_last is not null and v_now - v_last < interval '1.5 seconds' then
    update sessions set fast_answer_count = fast_answer_count + 1 where id = p_session_id;
  end if;

  insert into attempts (session_id, user_id, question_id, chosen_index, chosen_text, is_correct, served_at, answered_at)
  values (p_session_id, v_uid, p_question_id, p_chosen_index, p_chosen_text, v_correct, v_served, v_now)
  returning time_ms into v_time;

  if s.mode in ('timed', 'past_paper') then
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
  'Records and marks one answer. Quick/review: returns the result at once. Timed/past_paper: returns {recorded:true} only.';

-- =============================================================================================
-- 3. submit_session
-- =============================================================================================
create or replace function public.submit_session(p_session_id uuid)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid     uuid := app.signed_in_user();
  s         sessions%rowtype;
  v_total   int;
  v_score   int;
  v_answered int;
  v_median  numeric;
  v_percent numeric;
  v_medium  text;
begin
  select * into s from sessions where id = p_session_id for update;
  if not found or s.user_id <> v_uid then
    raise exception 'not_owner';
  end if;

  v_total := cardinality(s.question_ids);
  select count(*) filter (where a.is_correct), count(*),
         percentile_cont(0.5) within group (order by a.time_ms)
    into v_score, v_answered, v_median
  from attempts a where a.session_id = p_session_id;

  if s.submitted_at is null then
    update sessions
       set submitted_at = clock_timestamp(),
           flagged      = flagged or (v_answered >= 10 and v_median < 3000),
           flag_reason  = case when flagged then flag_reason
                               when v_answered >= 10 and v_median < 3000 then 'too_fast' end
     where id = p_session_id
     returning * into s;
  end if;

  v_percent := round(100.0 * v_score / v_total, 1);
  select p.medium into v_medium from profiles p where p.user_id = v_uid;

  return jsonb_build_object(
    'score', v_score, 'total', v_total, 'percent', v_percent,
    'grade_letter', app.grade_letter(v_percent),
    'median_time_ms', case when v_median is null then null else round(v_median)::int end,
    'flagged', s.flagged,
    'per_question', (
      select jsonb_agg(jsonb_build_object(
               'question_id', sq.question_id,
               'is_correct', coalesce(a.is_correct, false),
               'answered', a.id is not null,
               'correct_index', k.correct_index, 'correct_text', k.correct_text,
               'explanation', ex.explanation, 'time_ms', a.time_ms)
             order by sq.position)
      from session_questions sq
      left join attempts a on a.session_id = sq.session_id and a.question_id = sq.question_id
      left join answer_keys k on k.question_id = sq.question_id
      left join lateral (select x.explanation from question_texts x
                         where x.question_id = sq.question_id and x.medium in (v_medium, 'en')
                         order by (x.medium = v_medium) desc limit 1) ex on true
      where sq.session_id = p_session_id));
end;
$$;
comment on function public.submit_session(uuid) is
  'Closes a session (idempotent), flags it too_fast when the median answer time over 10+ answers is under 3 s, and returns the full result.';

-- =============================================================================================
-- 4. join_class (replaces the stage 3 version with stable error codes and caps)
-- =============================================================================================
create or replace function public.join_class(p_code text) returns uuid
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid   uuid := app.signed_in_user();
  c       classes%rowtype;
begin
  if p_code is null or p_code !~ '^[A-Z0-9]{6}$' then
    raise exception 'invalid_code';
  end if;
  select * into c from classes where code = p_code for update;
  if not found then
    raise exception 'invalid_code';
  end if;
  if c.archived then
    raise exception 'class_archived';
  end if;
  if exists (select 1 from class_members m where m.class_id = c.id and m.user_id = v_uid) then
    return c.id;
  end if;
  if (select count(*) from class_members m where m.class_id = c.id) >= 60 then
    raise exception 'class_full';
  end if;
  if (select count(*) from class_members m where m.user_id = v_uid) >= 10 then
    raise exception 'too_many_classes';
  end if;
  insert into class_members (class_id, user_id) values (c.id, v_uid);
  return c.id;
end;
$$;
comment on function public.join_class(text) is 'Matrix: class_members insert - join the open class with this code (max 60 members, max 10 classes per student).';

-- =============================================================================================
-- 5. change_handle
-- =============================================================================================
create or replace function public.change_handle(p_handle text) returns text
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := app.signed_in_user();
  p     profiles%rowtype;
begin
  if p_handle is null or p_handle !~ '^[A-Z0-9]{5}$' then
    raise exception 'invalid_handle';
  end if;
  if exists (select 1 from banned_handles b where position(b.word in p_handle) > 0) then
    raise exception 'handle_not_allowed';
  end if;
  select * into p from profiles where user_id = v_uid for update;
  if p.handle = p_handle then
    return p_handle;
  end if;
  if p.handle_changed_at is not null and p.handle_changed_at > clock_timestamp() - interval '30 days' then
    raise exception 'too_soon'
      using detail = 'retry_after=' || to_char((p.handle_changed_at + interval '30 days') at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"');
  end if;
  if exists (select 1 from profiles o where o.handle = p_handle) then
    raise exception 'handle_taken';
  end if;
  begin
    update profiles set handle = p_handle, handle_changed_at = clock_timestamp() where user_id = v_uid;
  exception when unique_violation then
    raise exception 'handle_taken';
  end;
  return p_handle;
end;
$$;
comment on function public.change_handle(text) is 'Changes the caller''s handle: 5 capital letters/digits, no banned word, not taken, at most once per 30 days.';

-- =============================================================================================
-- 6. delete_my_account
-- =============================================================================================
create or replace function public.delete_my_account() returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := app.signed_in_user();
  v_alphabet constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  v_handle text;
  v_tries int := 0;
begin
  loop
    v_handle := 'DEL' || substr(v_alphabet, 1 + floor(random() * 32)::int, 1)
                      || substr(v_alphabet, 1 + floor(random() * 32)::int, 1);
    exit when not exists (select 1 from profiles where handle = v_handle);
    v_tries := v_tries + 1;
    if v_tries > 200 then
      raise exception 'try_again';
    end if;
  end loop;

  update profiles
     set deleted_at = clock_timestamp(), handle = v_handle, leaderboard_opt_in = false
   where user_id = v_uid;
  delete from class_members where user_id = v_uid;
  delete from uploads where user_id = v_uid;
  -- Stored files and the auth user are removed by the service role from this queue within 24 h
  -- (Supabase does not allow deleting storage objects with plain SQL).
  insert into account_deletion_jobs (user_id) values (v_uid) on conflict (user_id) do nothing;
end;
$$;
comment on function public.delete_my_account() is 'Soft-deletes the caller: anonymised handle, leaves classes, removes upload records, queues hard deletion within 24 h.';

-- =============================================================================================
-- Execute rights: authenticated only.
-- =============================================================================================
revoke all on function public.start_session(text, text, int, text[], uuid) from public, anon;
revoke all on function public.mark_answer(uuid, text, int, text) from public, anon;
revoke all on function public.submit_session(uuid) from public, anon;
revoke all on function public.join_class(text) from public, anon;
revoke all on function public.change_handle(text) from public, anon;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.start_session(text, text, int, text[], uuid) to authenticated;
grant execute on function public.mark_answer(uuid, text, int, text) to authenticated;
grant execute on function public.submit_session(uuid) to authenticated;
grant execute on function public.join_class(text) to authenticated;
grant execute on function public.change_handle(text) to authenticated;
grant execute on function public.delete_my_account() to authenticated;
revoke all on function app.signed_in_user(), app.grade_letter(numeric), app.random_handle() from public;
