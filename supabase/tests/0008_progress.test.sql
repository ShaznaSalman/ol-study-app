-- Stage 8: progress views and functions, activity ticks, and the explanation-leak fix.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(17);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a8000000-0000-0000-0000-00000000000a', 'authenticated', 'authenticated', 'a@p.test'),
 ('00000000-0000-0000-0000-000000000000', 'b8000000-0000-0000-0000-00000000000b', 'authenticated', 'authenticated', 'b@p.test');
insert into public.curricula values ('P_CUR', 'Progress test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('P_CUR.SCI', 'P_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('P_CUR.SCI.G10', 'P_CUR.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values ('P_CH', 'P_CUR.SCI.G10', 1, 'Progress chapter', true);
insert into public.topics (id, chapter_id, title, position) values
 ('c8000000-0000-0000-0000-000000000001', 'P_CH', 'Cells', 1), ('c8000000-0000-0000-0000-000000000002', 'P_CH', 'Tissues', 2);
insert into public.questions (id, chapter_id, kind, topic_id)
  select 'P_Q' || i, 'P_CH', 'mcq', case when i <= 3 then 'c8000000-0000-0000-0000-000000000001'::uuid else 'c8000000-0000-0000-0000-000000000002'::uuid end
  from generate_series(1, 6) i;
insert into public.question_texts (question_id, medium, stem, options, explanation)
  select 'P_Q' || i, 'en', 'Stem ' || i, '["a","b","c","d"]', 'The answer is a, because ' || i from generate_series(1, 6) i;
insert into public.answer_keys (question_id, correct_index) select 'P_Q' || i, 0 from generate_series(1, 6) i;
insert into public.activities (id, chapter_id, medium, position, title, aim) values
 ('d8000000-0000-0000-0000-000000000001', 'P_CH', 'en', 1, 'Observe cells', 'To see cells');

-- A: one session with answers over several days (as postgres, to control dates)
insert into public.sessions (id, user_id, mode, question_ids, started_at) values
 ('e8000000-0000-0000-0000-000000000001', 'a8000000-0000-0000-0000-00000000000a', 'quick', array['P_Q1'], now() - interval '3 days');
insert into public.session_questions (session_id, question_id, position, served_at)
  select 'e8000000-0000-0000-0000-000000000001', 'P_Q' || i, i, now() - interval '3 days' from generate_series(1, 6) i;
-- 3 sessions per question are not needed: attempts are unique per (session, question), so use extra sessions
insert into public.sessions (id, user_id, mode, question_ids, started_at)
  select ('e8000000-0000-0000-0000-00000000010' || i)::uuid, 'a8000000-0000-0000-0000-00000000000a', 'review', array['P_Q1'], now() - interval '3 days'
  from generate_series(1, 2) i;
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
  select 'e8000000-0000-0000-0000-000000000001', 'a8000000-0000-0000-0000-00000000000a', 'P_Q' || i, i <> 4,
         now() - interval '3 days', now() - interval '3 days' + i * interval '1 minute'
  from generate_series(1, 6) i;                                   -- 5 of 6 right; P_Q4 wrong
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
  select ('e8000000-0000-0000-0000-00000000010' || i)::uuid, 'a8000000-0000-0000-0000-00000000000a', 'P_Q4', false,
         now() - interval '2 days', now() - interval '2 days' + i * interval '1 minute'
  from generate_series(1, 2) i;                                   -- P_Q4 wrong twice more
refresh materialized view public.weekly_user_stats;

set local role authenticated;
set local request.jwt.claims = '{"sub":"a8000000-0000-0000-0000-00000000000a","role":"authenticated"}';

-- the leak fix
select throws_ok($$select explanation from public.question_texts limit 1$$, '42501', null,
                 'students cannot read explanations directly');
select is((select count(*)::int from public.question_texts where question_id like 'P_Q%'), 6, 'stems and options are still readable');
select throws_ok($$select * from public.weekly_user_stats$$, '42501', null, 'the materialized view is not readable by clients');

-- progress views
select is((select attempts from public.topic_progress where topic_title = 'Tissues'), 5, 'topic_progress counts attempts per topic');
select is((select correct from public.topic_progress where topic_title = 'Tissues'), 2, 'topic_progress counts correct answers per topic');
select is((select n from public.chapter_recent where chapter_id = 'P_CH'), 8, 'chapter_recent uses all answers when fewer than 40');
select is((select correct from public.chapter_recent where chapter_id = 'P_CH'), 5, 'chapter_recent counts the correct ones');
select is((select count(*)::int from public.chapter_daily where chapter_id = 'P_CH'), 2, 'chapter_daily groups by Sri Lankan day');

-- repeated mistakes: P_Q4 wrong 3 times, with its answer and explanation
select is(jsonb_array_length(public.my_repeated_mistakes('P_CH')), 1, 'one question was answered wrong more than once');
select is(public.my_repeated_mistakes('P_CH')->0->>'question_id', 'P_Q4', 'it is P_Q4');
select is((public.my_repeated_mistakes('P_CH')->0->>'wrong_count')::int, 3, 'with its wrong count');
select ok(public.my_repeated_mistakes('P_CH')->0->>'explanation' like 'The answer is a%', 'and its explanation (already seen)');

-- weekly summary for the caller only
select ok((public.my_week_summary()->>'this_week_answered')::int + (public.my_week_summary()->>'last_week_answered')::int = 8,
          'the week summary counts the caller''s 8 answers across this week and last');

-- activity ticks
select lives_ok($$insert into public.activity_done (user_id, activity_id) values ('a8000000-0000-0000-0000-00000000000a', 'd8000000-0000-0000-0000-000000000001')$$,
                'a student can tick an activity');
select throws_ok($$insert into public.activity_done (user_id, activity_id) values ('b8000000-0000-0000-0000-00000000000b', 'd8000000-0000-0000-0000-000000000001')$$,
                 '42501', null, 'but not for someone else');
reset role;

set local role authenticated;
set local request.jwt.claims = '{"sub":"b8000000-0000-0000-0000-00000000000b","role":"authenticated"}';
select is((select count(*)::int from public.activity_done), 0, 'B cannot see A''s ticks');
select is((public.my_week_summary()->>'this_week_answered')::int, 0, 'B''s week summary does not include A''s answers');
reset role;

select * from finish();
rollback;
