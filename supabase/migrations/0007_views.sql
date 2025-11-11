-- Stage 7: quick-quiz support.
-- * my_chapters: published chapters with their MCQ count and the caller's own progress. It is a
--   SECURITY INVOKER view, so the chapters/questions/attempts policies apply to the caller.
-- * chapter_progress: per-user, per-chapter answered/correct counts (also invoker-secured).
-- * get_session_state(): everything a quiz page needs to resume, revealing answers ONLY for
--   questions already answered in that session.
-- * mark_answer(): sessions older than 24 h are closed.

create view public.chapter_progress with (security_invoker = true) as
  select a.user_id, q.chapter_id,
         count(distinct a.question_id)::int                               as answered,
         count(distinct a.question_id) filter (where a.is_correct)::int    as correct,
         count(*)::int                                                     as attempts,
         count(*) filter (where a.is_correct)::int                        as correct_attempts,
         max(a.answered_at)                                               as last_answered_at
  from public.attempts a
  join public.questions q on q.id = a.question_id
  group by a.user_id, q.chapter_id;
comment on view public.chapter_progress is
  'Per user and chapter: distinct questions answered and answered correctly at least once, attempts, last activity. Invoker-secured: a student sees only their own rows.';

create view public.my_chapters with (security_invoker = true) as
  select c.id as chapter_id, c.grade_id, g.label as grade_label, g.subject_id, s.name as subject_name,
         c.number, c.title, c.part, c.strands,
         (select count(*)::int from public.questions q where q.chapter_id = c.id and q.kind = 'mcq' and q.active) as mcq_count,
         coalesce(p.answered, 0) as answered,
         coalesce(p.correct, 0) as correct,
         coalesce(p.attempts, 0) as attempts,
         coalesce(p.correct_attempts, 0) as correct_attempts,
         p.last_answered_at
  from public.chapters c
  join public.grades g on g.id = c.grade_id
  join public.subjects s on s.id = g.subject_id
  left join public.chapter_progress p on p.chapter_id = c.id and p.user_id = (select auth.uid())
  where c.published;
comment on view public.my_chapters is 'Chapter list for /practise with the caller''s progress. Invoker-secured.';

revoke all on public.chapter_progress, public.my_chapters from anon, public;
grant select on public.chapter_progress, public.my_chapters to authenticated;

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
    'questions', (
      select jsonb_agg(jsonb_build_object(
               'id', q.id, 'kind', q.kind, 'stem', t.stem, 'options', t.options,
               'image_url', q.image_path, 'image_caption', q.image_caption,
               'position', sq.position, 'fallback', t.medium <> v_medium,
               'answer', case when a.id is null then null
                              when not v_reveal then jsonb_build_object('recorded', true)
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
  'Resume data for a session. Answers (correct_index/correct_text/explanation) appear only for questions already answered, and in timed modes only after submit.';
revoke all on function public.get_session_state(uuid) from public, anon;
grant execute on function public.get_session_state(uuid) to authenticated;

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
  -- Closed when submitted, past a timed deadline (+10 s grace), or older than 24 h (untimed quizzes
  -- can be resumed for a day, then they lapse).
  if s.submitted_at is not null or (s.ends_at is not null and v_now > s.ends_at + interval '10 seconds')
     or v_now > s.started_at + interval '24 hours' then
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
  'Records and marks one answer. Quick/review: returns the result at once. Timed/past_paper: returns {recorded:true} only. Sessions close after 24 h.';
