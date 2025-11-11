-- Stage 16 (migration 0013): mistakes notebook with spaced re-asking.
--
-- Every wrong answer puts the question in review_queue, due in 1 day. Correct answers advance it
-- through intervals 1 -> 3 -> 7 -> 14 -> 30 days; a wrong answer resets it to 1. A question leaves
-- the queue after a second success in a row at an interval of 30 days or more. All queue logic is
-- in this trigger and these functions, so the planner, progress and leaderboard see the same data.
-- (Timed papers: the trigger sees an answer when it is first given; a later change of answer
-- before submitting does not move the queue.)

create table public.review_queue (
  user_id            uuid not null references public.profiles(user_id) on delete cascade,
  question_id        text not null references public.questions(id) on delete cascade,
  due_at             timestamptz not null,
  interval_days      int not null default 1 check (interval_days in (1, 3, 7, 14, 30)),
  streak             int not null default 0 check (streak >= 0),
  last_result        boolean not null default false,
  times_wrong        int not null default 1 check (times_wrong >= 0),
  last_wrong_index   smallint null,
  last_wrong_text    text null,
  understood_at      timestamptz null,
  updated_at         timestamptz not null default now(),
  primary key (user_id, question_id)
);
comment on table public.review_queue is 'Questions a student got wrong, re-asked at growing intervals. Owner can read; written only by the attempts trigger and notebook functions.';
comment on column public.review_queue.understood_at is 'Set by "mark as understood"; the row then leaves the queue (undo possible for 10 seconds).';
create index review_queue_due on public.review_queue (user_id, due_at) where understood_at is null;
alter table public.review_queue enable row level security;
create policy review_queue_own on public.review_queue for select to authenticated using (user_id = (select auth.uid()));
comment on policy review_queue_own on public.review_queue is 'Owner select only; no client writes.';
revoke all on public.review_queue from anon;
grant select on public.review_queue to authenticated;

create or replace function app.next_interval(p_days int) returns int
language sql immutable as $$
  select case when p_days < 3 then 3 when p_days < 7 then 7 when p_days < 14 then 14 else 30 end
$$;

create or replace function app.review_queue_on_attempt() returns trigger
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  r review_queue%rowtype;
  v_streak int;
  v_next int;
begin
  if not new.is_correct then
    insert into review_queue (user_id, question_id, due_at, interval_days, streak, last_result, times_wrong,
                              last_wrong_index, last_wrong_text, understood_at, updated_at)
    values (new.user_id, new.question_id, new.answered_at + interval '1 day', 1, 0, false, 1,
            new.chosen_index, new.chosen_text, null, now())
    on conflict (user_id, question_id) do update
      set due_at = excluded.due_at, interval_days = 1, streak = 0, last_result = false,
          times_wrong = review_queue.times_wrong + 1, last_wrong_index = excluded.last_wrong_index,
          last_wrong_text = excluded.last_wrong_text, understood_at = null, updated_at = now();
    -- keep at most 500 rows per student: drop the oldest understood ones first, then the oldest updated
    delete from review_queue q
    where q.user_id = new.user_id and (q.user_id, q.question_id) in (
      select x.user_id, x.question_id from review_queue x where x.user_id = new.user_id
      order by (x.understood_at is null), coalesce(x.understood_at, x.updated_at)
      offset 500);
    return null;
  end if;

  select * into r from review_queue where user_id = new.user_id and question_id = new.question_id and understood_at is null for update;
  if not found then return null; end if;
  -- a correct answer (in review or any other session) advances the streak and the interval;
  -- the row leaves only after two successes in a row at 30 days or more
  v_streak := r.streak + 1;
  if v_streak >= 2 and r.interval_days >= 30 then
    delete from review_queue where user_id = r.user_id and question_id = r.question_id;
    return null;
  end if;
  v_next := app.next_interval(r.interval_days);
  update review_queue
     set streak = v_streak, interval_days = v_next, due_at = new.answered_at + make_interval(days => v_next),
         last_result = true, updated_at = now()
   where user_id = r.user_id and question_id = r.question_id;
  return null;
end;
$$;
comment on function app.review_queue_on_attempt() is 'AFTER INSERT on attempts: wrong -> due in 1 day (interval 1, streak 0); right -> next interval of 1,3,7,14,30; removed after 2 in a row at 30+.';

create trigger attempts_review_queue after insert on public.attempts
  for each row execute function app.review_queue_on_attempt();

-- Backfill from existing answers: questions whose latest answer was wrong are due a day after it.
insert into public.review_queue (user_id, question_id, due_at, interval_days, streak, last_result, times_wrong,
                                 last_wrong_index, last_wrong_text)
select l.user_id, l.question_id, l.answered_at + interval '1 day', 1, 0, false, w.n, l.chosen_index, l.chosen_text
from (select distinct on (a.user_id, a.question_id) a.user_id, a.question_id, a.is_correct, a.answered_at, a.chosen_index, a.chosen_text
      from public.attempts a order by a.user_id, a.question_id, a.answered_at desc) l
join (select user_id, question_id, count(*) filter (where not is_correct)::int as n
      from public.attempts group by 1, 2) w on w.user_id = l.user_id and w.question_id = l.question_id
where not l.is_correct
on conflict do nothing;

-- ---------------------------------------------------------------------------------------------
-- start_session review: due questions first (oldest due, then most missed), topped up with the
-- most-missed not-yet-due questions when fewer than 5 are due. Chapter optional.
-- ---------------------------------------------------------------------------------------------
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

  return app.open_session(v_uid, p_mode, case when p_mode = 'past_paper' then null else p_chapter_id end,
                          p_paper_id, v_ids, v_now)
         || case when p_mode = 'review' then jsonb_build_object('due', v_due, 'topped_up', v_top) else '{}'::jsonb end;
end;
$$;
comment on function public.start_session(text, text, int, text[], uuid) is
  'Serves questions (never answers): quick, timed (40, 60 min), past_paper, or review (due questions from review_queue first, topped up with the most missed when fewer than 5 are due; chapter optional). 600-per-24h rate limit.';

-- ---------------------------------------------------------------------------------------------
-- Notebook functions (the caller's own rows; answers here are of questions they already got wrong)
-- ---------------------------------------------------------------------------------------------
create or replace function public.my_notebook(p_chapter_id text default null) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  v_uid    uuid := app.signed_in_user();
  v_today  date := app.colombo_today();
  v_end_today timestamptz := ((v_today + 1)::timestamp at time zone 'Asia/Colombo');
  v_end_week  timestamptz := ((app.monday(v_today) + 7)::timestamp at time zone 'Asia/Colombo');
  v_medium text;
begin
  select medium into v_medium from profiles where user_id = v_uid;
  return jsonb_build_object(
    'due_today', (select count(*) from review_queue where user_id = v_uid and understood_at is null and due_at < v_end_today),
    'due_week',  (select count(*) from review_queue where user_id = v_uid and understood_at is null and due_at < v_end_week),
    'total',     (select count(*) from review_queue where user_id = v_uid and understood_at is null),
    'chapters', coalesce((
      select jsonb_agg(jsonb_build_object('chapter_id', c.id, 'title', c.title, 'number', c.number,
                                          'subject', s.name, 'grade', g.label, 'due', x.due, 'total', x.total)
                       order by x.due desc, s.name, g.id, c.number)
      from (select q.chapter_id, count(*) filter (where r.due_at < v_end_today)::int as due, count(*)::int as total
            from review_queue r join questions q on q.id = r.question_id
            where r.user_id = v_uid and r.understood_at is null group by q.chapter_id) x
      join chapters c on c.id = x.chapter_id and c.published
      join grades g on g.id = c.grade_id join subjects s on s.id = g.subject_id), '[]'::jsonb),
    'cards', case when p_chapter_id is null then '[]'::jsonb else coalesce((
      select jsonb_agg(jsonb_build_object(
               'question_id', r.question_id, 'stem', t.stem, 'options', t.options,
               'last_wrong_index', r.last_wrong_index, 'last_wrong_text', r.last_wrong_text,
               'correct_index', k.correct_index, 'correct_text', k.correct_text, 'explanation', t.explanation,
               'times_wrong', r.times_wrong, 'due_at', r.due_at, 'interval_days', r.interval_days)
             order by r.due_at, r.times_wrong desc)
      from review_queue r
      join questions q on q.id = r.question_id and q.chapter_id = p_chapter_id
      join answer_keys k on k.question_id = r.question_id
      join lateral (select x.stem, x.options, x.explanation from question_texts x
                    where x.question_id = r.question_id and x.medium in (v_medium, 'en')
                    order by (x.medium = v_medium) desc limit 1) t on true
      where r.user_id = v_uid and r.understood_at is null), '[]'::jsonb) end);
end;
$$;
comment on function public.my_notebook(text) is 'The caller''s notebook: due today / this week / total, per chapter, and cards for one chapter.';

create or replace function public.mark_understood(p_question_id text, p_undo boolean default false) returns boolean
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_uid uuid := app.signed_in_user(); n int;
begin
  if p_undo then
    update review_queue set understood_at = null, updated_at = now()
     where user_id = v_uid and question_id = p_question_id and understood_at > clock_timestamp() - interval '10 seconds';
  else
    update review_queue set understood_at = clock_timestamp(), updated_at = now()
     where user_id = v_uid and question_id = p_question_id and understood_at is null;
  end if;
  get diagnostics n = row_count;
  return n = 1;
end;
$$;
comment on function public.mark_understood(text, boolean) is 'Removes a question from the caller''s notebook; p_undo restores it within 10 seconds.';

-- /progress/[chapter] "answered wrong more than once" now reads the queue (stage 8 shape kept)
create or replace function public.my_repeated_mistakes(p_chapter_id text) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  v_uid uuid := app.signed_in_user();
  v_medium text;
begin
  select medium into v_medium from profiles where user_id = v_uid;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'question_id', r.question_id, 'wrong_count', r.times_wrong, 'stem', t.stem, 'options', t.options,
             'correct_index', k.correct_index, 'correct_text', k.correct_text, 'explanation', t.explanation)
           order by r.times_wrong desc, r.question_id)
    from review_queue r
    join questions q on q.id = r.question_id and q.chapter_id = p_chapter_id
    join answer_keys k on k.question_id = r.question_id
    join lateral (select x.stem, x.options, x.explanation from question_texts x
                  where x.question_id = r.question_id and x.medium in (v_medium, 'en')
                  order by (x.medium = v_medium) desc limit 1) t on true
    where r.user_id = v_uid and r.understood_at is null and r.times_wrong > 1), '[]'::jsonb);
end;
$$;
comment on function public.my_repeated_mistakes(text) is
  'Most missed (wrong more than once, still in the notebook) for a chapter, with the answer and explanation (already seen).';

revoke all on function public.my_notebook(text), public.mark_understood(text, boolean) from public, anon;
grant execute on function public.my_notebook(text), public.mark_understood(text, boolean) to authenticated;
