-- Stage 16: mistakes notebook (review_queue trigger, review sessions, notebook functions).
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(20);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1600000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'a@nb.test'),
 ('00000000-0000-0000-0000-000000000000', 'b1600000-0000-0000-0000-0000000000bb', 'authenticated', 'authenticated', 'b@nb.test');
insert into public.curricula values ('NB', 'Notebook test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('NB.SCI', 'NB', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('NB.SCI.G10', 'NB.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values ('NB_CH', 'NB.SCI.G10', 1, 'Notebook', true);
insert into public.questions (id, chapter_id, kind) select 'NB_Q' || lpad(i::text, 3, '0'), 'NB_CH', 'mcq' from generate_series(1, 520) i;
insert into public.question_texts (question_id, medium, stem, options, explanation)
  select id, 'en', 'Stem ' || id, '["right","wrong","no","none"]', 'Because ' || id from public.questions where chapter_id = 'NB_CH';
insert into public.answer_keys (question_id, correct_index) select id, 0 from public.questions where chapter_id = 'NB_CH';

-- one answer in its own session: (user, question, right?, mode, at)
create function pg_temp.ans(p_user uuid, p_q text, p_ok boolean, p_mode text default 'quick', p_at timestamptz default now())
returns void language plpgsql as $$
declare v_s uuid := gen_random_uuid();
begin
  insert into public.sessions (id, user_id, mode, question_ids, started_at) values (v_s, p_user, p_mode, array[p_q], p_at - interval '1 minute');
  insert into public.attempts (session_id, user_id, question_id, chosen_index, is_correct, served_at, answered_at)
    values (v_s, p_user, p_q, case when p_ok then 0 else 2 end, p_ok, p_at - interval '10 seconds', p_at);
end $$;
create temp table a as select 'a1600000-0000-0000-0000-0000000000aa'::uuid as id;

-- wrong -> due in 1 day; right in review -> 3, then 7; wrong again -> 1
select pg_temp.ans((select id from a), 'NB_Q001', false);
select is((select interval_days || '/' || streak || '/' || times_wrong || '/' || last_wrong_index from public.review_queue where question_id = 'NB_Q001'),
          '1/0/1/2', 'a wrong answer enters the queue: interval 1, streak 0, the wrong choice kept');
select ok((select due_at between now() + interval '23 hours 59 minutes' and now() + interval '1 day 1 minute' from public.review_queue where question_id = 'NB_Q001'),
          'due in 1 day');
select pg_temp.ans((select id from a), 'NB_Q001', true, 'review');
select is((select interval_days from public.review_queue where question_id = 'NB_Q001'), 3, 'right in review: due in 3 days');
select ok((select due_at > now() + interval '2 days 23 hours' from public.review_queue where question_id = 'NB_Q001'), 'and due_at moves 3 days on');
select pg_temp.ans((select id from a), 'NB_Q001', true, 'review');
select is((select interval_days || '/' || streak from public.review_queue where question_id = 'NB_Q001'), '7/2', 'right again: 7 days');
select pg_temp.ans((select id from a), 'NB_Q001', false, 'review');
select is((select interval_days || '/' || streak || '/' || times_wrong from public.review_queue where question_id = 'NB_Q001'), '1/0/2',
          'wrong again resets to 1 day');

-- two successes in a row at 30 days or more: out of the queue
select pg_temp.ans((select id from a), 'NB_Q002', false);
update public.review_queue set interval_days = 30, streak = 0 where question_id = 'NB_Q002';
select pg_temp.ans((select id from a), 'NB_Q002', true, 'review');
select is((select count(*)::int from public.review_queue where question_id = 'NB_Q002'), 1, 'one success at 30 days keeps it');
select pg_temp.ans((select id from a), 'NB_Q002', true, 'quick');
select is((select count(*)::int from public.review_queue where question_id = 'NB_Q002'), 0, 'the second success in a row at 30 days removes it');

-- review sessions: due first, oldest due first, topped up when fewer than 5 are due
select pg_temp.ans((select id from a), 'NB_Q0' || i, false) from generate_series(10, 14) i;
update public.review_queue set due_at = now() - (i * interval '1 hour')
  from generate_series(10, 12) i where question_id = 'NB_Q0' || i;     -- Q010..Q012 due, Q012 oldest
create temp table r (k text primary key, v jsonb);
grant all on r to authenticated;
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1600000-0000-0000-0000-0000000000aa","role":"authenticated"}';
insert into r select 'rv', public.start_session('review', null, 10);
select is((select array(select q->>'id' from r, jsonb_array_elements(v->'questions') q where k = 'rv' limit 3)),
          array['NB_Q012', 'NB_Q011', 'NB_Q010'], 'due questions come first, oldest due first');
select is((select (v->>'due')::int || '+' || (v->>'topped_up')::int from r where k = 'rv'), '3+3',
          'fewer than 5 due: topped up with the most missed and the response says so');
select ok(not jsonb_path_exists((select v from r where k = 'rv'), '$.**.correct_index'), 'review sessions serve no answers');

-- notebook
select is((public.my_notebook()->>'due_today')::int, 3, 'the notebook counts what is due today');
select is(jsonb_array_length(public.my_notebook('NB_CH')->'cards'), 6, 'cards for one chapter');
select is((public.my_notebook('NB_CH')->'cards'->0->>'last_wrong_index')::int, 2, 'a card shows the last wrong choice');
select ok(public.mark_understood('NB_Q013'), 'mark as understood');
select is((public.my_notebook()->>'total')::int, 5, 'and it leaves the notebook');
select ok(public.mark_understood('NB_Q013', true), 'undo within 10 seconds restores it');
reset role;
update public.review_queue set understood_at = now() - interval '11 seconds' where question_id = 'NB_Q014';
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1600000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select ok(not public.mark_understood('NB_Q014', true), 'but not after 10 seconds');
reset role;

-- privacy and the 500 cap
set local role authenticated;
set local request.jwt.claims = '{"sub":"b1600000-0000-0000-0000-0000000000bb","role":"authenticated"}';
select is((select count(*)::int from public.review_queue), 0, 'another student cannot see the queue');
reset role;
select pg_temp.ans((select id from a), 'NB_Q' || lpad(i::text, 3, '0'), false) from generate_series(20, 520) i;
select is((select count(*)::int from public.review_queue where user_id = (select id from a)), 500, 'the queue never exceeds 500 rows');

select * from finish();
rollback;
