-- Stage 4 acceptance tests: start_session, mark_answer, submit_session, join_class,
-- change_handle, delete_my_account.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(48);

-- ------------------------------------------------------------------ fixtures (as postgres) ----
insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a4000000-0000-0000-0000-00000000000a', 'authenticated', 'authenticated', 'a@fn.test'),
 ('00000000-0000-0000-0000-000000000000', 'b4000000-0000-0000-0000-00000000000b', 'authenticated', 'authenticated', 'b@fn.test'),
 ('00000000-0000-0000-0000-000000000000', 'c4000000-0000-0000-0000-00000000000c', 'authenticated', 'authenticated', 't@fn.test');
update public.profiles set handle = 'BBBB4' where user_id = 'b4000000-0000-0000-0000-00000000000b';
update public.profiles set role = 'teacher' where user_id = 'c4000000-0000-0000-0000-00000000000c';

insert into public.curricula values ('F_CUR', 'Function test curriculum');
insert into public.subjects (id, curriculum_id, code, name) values ('F_CUR.SCI', 'F_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('F_CUR.SCI.G11', 'F_CUR.SCI', 'Grade 11');
insert into public.chapters (id, grade_id, number, title, published) values
 ('F_CH', 'F_CUR.SCI.G11', 1, 'Published', true), ('F_HIDDEN', 'F_CUR.SCI.G11', 2, 'Hidden', false);
-- 12 MCQs; the correct answer is always option 0 so the test can answer right (0) or wrong (1).
insert into public.questions (id, chapter_id, kind) select 'F_Q' || lpad(i::text, 2, '0'), 'F_CH', 'mcq' from generate_series(1, 12) i;
insert into public.question_texts (question_id, medium, stem, options, explanation)
  select 'F_Q' || lpad(i::text, 2, '0'), 'en', 'Question ' || i || '?', '["right","wrong","no","none"]', 'Because ' || i
  from generate_series(1, 12) i;
insert into public.answer_keys (question_id, correct_index) select 'F_Q' || lpad(i::text, 2, '0'), 0 from generate_series(1, 12) i;
insert into public.questions (id, chapter_id, kind) values ('F_OW', 'F_CH', 'one_word'), ('F_HQ', 'F_HIDDEN', 'mcq');
insert into public.question_texts (question_id, medium, stem) values ('F_OW', 'en', 'Green pigment in leaves?'), ('F_HQ', 'en', 'Hidden?');
insert into public.answer_keys (question_id, correct_text) values ('F_OW', 'chlorophyll / chlorophyl');
insert into public.answer_keys (question_id, correct_index) values ('F_HQ', 0);

insert into public.classes (id, teacher_id, name, code, grade_id, archived) values
 ('e4000000-0000-0000-0000-000000000001', 'c4000000-0000-0000-0000-00000000000c', 'Open', 'OPEN44', 'F_CUR.SCI.G11', false),
 ('e4000000-0000-0000-0000-000000000002', 'c4000000-0000-0000-0000-00000000000c', 'Old', 'OLD444', 'F_CUR.SCI.G11', true),
 ('e4000000-0000-0000-0000-000000000003', 'c4000000-0000-0000-0000-00000000000c', 'Full', 'FULL44', 'F_CUR.SCI.G11', false);
insert into auth.users (instance_id, id, aud, role, email)
  select '00000000-0000-0000-0000-000000000000', gen_random_uuid(), 'authenticated', 'authenticated', 'filler' || i || '@fn.test'
  from generate_series(1, 60) i;
insert into public.class_members (class_id, user_id)
  select 'e4000000-0000-0000-0000-000000000003', id from auth.users where email like 'filler%@fn.test';

create temp table r (k text primary key, v jsonb);
grant all on r to authenticated;

-- ------------------------------------------------------------------ student A -----------------
set local role authenticated;
set local request.jwt.claims = '{"sub":"a4000000-0000-0000-0000-00000000000a","role":"authenticated"}';

insert into r select 's1', public.start_session('quick', 'F_CH', 10);
select is(jsonb_array_length((select v->'questions' from r where k = 's1')), 10, 'quick session serves 10 questions');
select ok(not jsonb_path_exists((select v from r where k = 's1'), '$.**.correct_index'), 'no correct_index anywhere in the served JSON');
select ok(not jsonb_path_exists((select v from r where k = 's1'), '$.**.explanation'), 'no explanation in the served JSON');
select ok((select v->'ends_at' from r where k = 's1') = 'null'::jsonb, 'quick sessions have no deadline');
select throws_ok($$select public.start_session('quick', 'F_HIDDEN', 5)$$, 'P0001', 'chapter_not_found', 'an unpublished chapter cannot be served');
select throws_ok($$select public.start_session('cram', 'F_CH', 5)$$, 'P0001', 'invalid_mode', 'unknown modes are rejected');
select throws_ok($$select public.start_session('quick', 'F_CH', 101)$$, 'P0001', 'invalid_count', 'more than 100 questions is rejected');

-- answer the first question right and the second wrong
insert into r select 'm1', public.mark_answer((select (v->>'session_id')::uuid from r where k = 's1'),
                                             (select v->'questions'->0->>'id' from r where k = 's1'), 0);
insert into r select 'm2', public.mark_answer((select (v->>'session_id')::uuid from r where k = 's1'),
                                             (select v->'questions'->1->>'id' from r where k = 's1'), 1);
select is((select (v->>'is_correct')::boolean from r where k = 'm1'), true, 'choosing the stored correct index is marked correct');
select is((select (v->>'is_correct')::boolean from r where k = 'm2'), false, 'a wrong choice is marked wrong');
select is((select (v->>'correct_index')::int from r where k = 'm2'), 0, 'the result reveals the correct index after answering');
select is((select v->>'explanation' from r where k = 'm2') like 'Because %', true, 'the result includes the explanation after answering');
select throws_ok(format($$select public.mark_answer(%L, %L, 0)$$, (select v->>'session_id' from r where k = 's1'), (select v->'questions'->0->>'id' from r where k = 's1')),
                 'P0001', 'already_answered', 'marking the same question twice is rejected');
select throws_ok(format($$select public.mark_answer(%L, 'F_HQ', 0)$$, (select v->>'session_id' from r where k = 's1')),
                 'P0001', 'not_in_session', 'a question not in the session is rejected');

-- timing: real clock between serving and marking
insert into r select 's2', public.start_session('quick', 'F_CH', 1);
select pg_sleep(0.2);
insert into r select 'm3', public.mark_answer((select (v->>'session_id')::uuid from r where k = 's2'),
                                             (select v->'questions'->0->>'id' from r where k = 's2'), 0);
select ok((select (v->>'time_ms')::int from r where k = 'm3') between 200 and 2000, 'time_ms measures the real gap between serving and marking (about 200 ms)');

-- preference for never-answered questions: 3 of 12 answered so far, so 9 remain unseen
insert into r select 's3', public.start_session('quick', 'F_CH', 9);
select is((select count(*)::int from jsonb_array_elements((select v->'questions' from r where k = 's3')) q
           where q->>'id' in (select a.question_id from public.attempts a)), 0, 'never-answered questions are served first');

-- review mode serves the question answered wrongly
insert into r select 's4', public.start_session('review', 'F_CH', 10);
select is((select v->'questions'->0->>'id' from r where k = 's4'), (select v->'questions'->1->>'id' from r where k = 's1'),
          'review mode serves the question answered wrong');

-- one-word marking: trimmed, case-insensitive, alternatives separated by " / "
insert into r select 's5', public.start_session('quick', 'F_CH', 5, '{one_word}');
insert into r select 'm5', public.mark_answer((select (v->>'session_id')::uuid from r where k = 's5'), 'F_OW', null, '  Chlorophyl ');
select is((select (v->>'is_correct')::boolean from r where k = 'm5'), true, 'one-word answers accept a listed alternative, ignoring case and spaces');

-- submit: 3 of 4 correct = 75% = A
insert into r select 's6', public.start_session('quick', 'F_CH', 4);
select public.mark_answer((select (v->>'session_id')::uuid from r where k = 's6'), (select v->'questions'->i->>'id' from r where k = 's6'), case when i < 3 then 0 else 1 end)
from generate_series(0, 3) i;
insert into r select 'sub6', public.submit_session((select (v->>'session_id')::uuid from r where k = 's6'));
select is((select (v->>'score')::int from r where k = 'sub6'), 3, 'submit_session counts the correct answers');
select is((select v->>'grade_letter' from r where k = 'sub6'), 'A', '75% gives grade A');
select is((select (v->>'flagged')::boolean from r where k = 'sub6'), false, 'fewer than 10 answers are never flagged too fast');
select ok(jsonb_path_exists((select v from r where k = 'sub6'), '$.per_question[*].correct_index'), 'after submitting, correct answers are released');
select throws_ok(format($$select public.mark_answer(%L, %L, 0)$$, (select v->>'session_id' from r where k = 's6'), 'F_Q01'),
                 'P0001', 'session_closed', 'a submitted session accepts no more answers');

-- submit with an unanswered question: 1 of 2 answered correctly = 50% = C
insert into r select 's7', public.start_session('quick', 'F_CH', 2);
select public.mark_answer((select (v->>'session_id')::uuid from r where k = 's7'), (select v->'questions'->0->>'id' from r where k = 's7'), 0);
select is((select public.submit_session((select (v->>'session_id')::uuid from r where k = 's7'))->>'percent')::numeric, 50.0,
          'unanswered questions count as wrong');

-- 10 instant answers: flagged too_fast
insert into r select 's8', public.start_session('quick', 'F_CH', 10);
select public.mark_answer((select (v->>'session_id')::uuid from r where k = 's8'), (select v->'questions'->i->>'id' from r where k = 's8'), 0)
from generate_series(0, 9) i;
select is((select (public.submit_session((select (v->>'session_id')::uuid from r where k = 's8'))->>'flagged')::boolean), true,
          'a session of 10+ answers with median under 3 s is flagged');
reset role;
select is((select flag_reason from public.sessions where id = (select (v->>'session_id')::uuid from r where k = 's8')), 'too_fast', 'the flag reason is too_fast');

-- timed session: results withheld until submit; closed after ends_at + 10 s
set local role authenticated;
set local request.jwt.claims = '{"sub":"a4000000-0000-0000-0000-00000000000a","role":"authenticated"}';
insert into r select 't1', public.start_session('timed', 'F_CH');
select ok((select v->>'ends_at' from r where k = 't1') is not null, 'timed sessions have a deadline');
insert into r select 'tm1', public.mark_answer((select (v->>'session_id')::uuid from r where k = 't1'), (select v->'questions'->0->>'id' from r where k = 't1'), 1);
select is((select v from r where k = 'tm1'), '{"recorded": true}'::jsonb, 'timed answers return only {recorded: true}');
reset role;
update public.sessions set started_at = clock_timestamp() - interval '2 hours', ends_at = clock_timestamp() - interval '11 seconds'
 where id = (select (v->>'session_id')::uuid from r where k = 't1');
set local role authenticated;
set local request.jwt.claims = '{"sub":"a4000000-0000-0000-0000-00000000000a","role":"authenticated"}';
select throws_ok(format($$select public.mark_answer(%L, %L, 0)$$, (select v->>'session_id' from r where k = 't1'), (select v->'questions'->1->>'id' from r where k = 't1')),
                 'P0001', 'session_closed', 'answers after ends_at + 10 s are rejected');

-- handles
select throws_ok($$select public.change_handle('abcde')$$, 'P0001', 'invalid_handle', 'a lower-case handle is rejected');
select throws_ok($$select public.change_handle('BBBB4')$$, 'P0001', 'handle_taken', 'a taken handle is rejected');
select throws_ok($$select public.change_handle('XSEXY')$$, 'P0001', 'handle_not_allowed', 'a handle containing a banned word is rejected');
select is(public.change_handle('ZZ9ZZ'), 'ZZ9ZZ', 'a valid free handle is accepted');
select throws_ok($$select public.change_handle('ZZ8ZZ')$$, 'P0001', 'too_soon', 'a second change within 30 days is rejected');

-- classes
select throws_ok($$select public.join_class('ZZZZZZ')$$, 'P0001', 'invalid_code', 'an unknown class code is rejected');
select throws_ok($$select public.join_class('OLD444')$$, 'P0001', 'class_archived', 'an archived class cannot be joined');
select throws_ok($$select public.join_class('FULL44')$$, 'P0001', 'class_full', 'the 61st member is rejected');
select is(public.join_class('OPEN44'), 'e4000000-0000-0000-0000-000000000001'::uuid, 'an open class can be joined');
reset role;

-- ------------------------------------------------------------------ student B -----------------
set local role authenticated;
set local request.jwt.claims = '{"sub":"b4000000-0000-0000-0000-00000000000b","role":"authenticated"}';
select throws_ok(format($$select public.mark_answer(%L, %L, 0)$$, (select v->>'session_id' from r where k = 's3'), (select v->'questions'->0->>'id' from r where k = 's3')),
                 'P0001', 'not_owner', 'B cannot answer in A''s session');
select throws_ok(format($$select public.submit_session(%L)$$, (select v->>'session_id' from r where k = 's3')),
                 'P0001', 'not_owner', 'B cannot submit A''s session');
select lives_ok($$select public.delete_my_account()$$, 'B can delete their account');
select throws_ok($$select public.start_session('quick', 'F_CH', 1)$$, '42501', 'not_signed_in', 'a deleted account cannot start sessions');
reset role;
select ok((select deleted_at is not null and handle like 'DEL%' and not leaderboard_opt_in from public.profiles
           where user_id = 'b4000000-0000-0000-0000-00000000000b'), 'deletion anonymises the handle and opts out of leaderboards');
select is((select count(*)::int from public.account_deletion_jobs where user_id = 'b4000000-0000-0000-0000-00000000000b'), 1, 'deletion queues the hard delete');

-- ------------------------------------------------------------------ rate limit -----------------
delete from public.rate_limits where user_id = 'a4000000-0000-0000-0000-00000000000a';
insert into public.rate_limits (user_id, window_start, questions_served)
  values ('a4000000-0000-0000-0000-00000000000a', date_trunc('hour', now()) - interval '2 hours', 591);
set local role authenticated;
set local request.jwt.claims = '{"sub":"a4000000-0000-0000-0000-00000000000a","role":"authenticated"}';
select throws_ok($$select public.start_session('quick', 'F_CH', 10)$$, 'P0001', 'rate_limited', 'serving the 601st question in 24 h is rate limited');
select lives_ok($$select public.start_session('quick', 'F_CH', 9)$$, 'up to 600 questions in 24 h are allowed');
reset role;

-- ------------------------------------------------------------------ anon and grades ------------
set local role anon;
select throws_ok($$select public.start_session('quick', 'F_CH', 1)$$, '42501', null, 'anon cannot call start_session');
reset role;
select is(app.grade_letter(74), 'B', '74% is B');
select is(app.grade_letter(34), 'W', '34% is W');

select * from finish();
rollback;
