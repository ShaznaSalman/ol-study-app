-- Stage 7: chapter list/progress views, quiz resume state, 24-hour session lapse.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(17);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a7000000-0000-0000-0000-00000000000a', 'authenticated', 'authenticated', 'a@q.test'),
 ('00000000-0000-0000-0000-000000000000', 'b7000000-0000-0000-0000-00000000000b', 'authenticated', 'authenticated', 'b@q.test');
insert into public.curricula values ('Q_CUR', 'Quiz test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('Q_CUR.SCI', 'Q_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('Q_CUR.SCI.G10', 'Q_CUR.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values
 ('Q_CH', 'Q_CUR.SCI.G10', 1, 'Quiz chapter', true), ('Q_OFF', 'Q_CUR.SCI.G10', 2, 'Unpublished', false);
insert into public.questions (id, chapter_id, kind) select 'Q_Q' || i, 'Q_CH', 'mcq' from generate_series(1, 6) i;
insert into public.questions (id, chapter_id, kind, active) values ('Q_INACTIVE', 'Q_CH', 'mcq', false), ('Q_W1', 'Q_CH', 'one_word', true);
insert into public.question_texts (question_id, medium, stem, options, explanation)
  select 'Q_Q' || i, 'en', 'Stem ' || i, '["a","b","c","d"]', 'Why ' || i from generate_series(1, 6) i;
insert into public.answer_keys (question_id, correct_index) select 'Q_Q' || i, 0 from generate_series(1, 6) i;

create temp table r (k text primary key, v jsonb);
grant all on r to authenticated;

set local role authenticated;
set local request.jwt.claims = '{"sub":"a7000000-0000-0000-0000-00000000000a","role":"authenticated"}';

select is((select mcq_count from public.my_chapters where chapter_id = 'Q_CH'), 6, 'my_chapters counts active MCQs only');
select is((select count(*)::int from public.my_chapters where chapter_id = 'Q_OFF'), 0, 'unpublished chapters are not listed');
select is((select answered from public.my_chapters where chapter_id = 'Q_CH'), 0, 'a new student has answered nothing');

insert into r select 's', public.start_session('quick', 'Q_CH', 4);
select public.mark_answer((select (v->>'session_id')::uuid from r), (select v->'questions'->0->>'id' from r), 0);
select public.mark_answer((select (v->>'session_id')::uuid from r), (select v->'questions'->1->>'id' from r), 2);

insert into r select 'st', public.get_session_state((select (v->>'session_id')::uuid from r where k = 's'));
select is(jsonb_array_length((select v->'questions' from r where k = 'st')), 4, 'resume state lists every question of the session');
select is((select v->'questions'->0->'answer'->>'is_correct' from r where k = 'st'), 'true', 'answered questions carry their result');
select is((select (v->'questions'->1->'answer'->>'correct_index')::int from r where k = 'st'), 0, 'answered questions reveal the correct option');
select ok((select v->'questions'->2->'answer' = 'null'::jsonb from r where k = 'st'), 'unanswered questions carry no answer object');
select ok(not jsonb_path_exists((select v->'questions'->2 from r where k = 'st'), '$.**.correct_index'), 'no correct_index for an unanswered question');
select ok(not jsonb_path_exists((select v->'questions'->3 from r where k = 'st'), '$.**.explanation'), 'no explanation for an unanswered question');

select is((select answered from public.my_chapters where chapter_id = 'Q_CH'), 2, 'progress counts answered questions');
select is((select correct from public.my_chapters where chapter_id = 'Q_CH'), 1, 'progress counts correct questions');

-- timed sessions reveal nothing until submitted
insert into r select 't', public.start_session('timed', 'Q_CH');
select public.mark_answer((select (v->>'session_id')::uuid from r where k = 't'), (select v->'questions'->0->>'id' from r where k = 't'), 1);
select is((select public.get_session_state((select (v->>'session_id')::uuid from r where k = 't'))->'questions'->0->'answer'),
          '{"recorded": true, "chosen_index": 1, "chosen_text": null}'::jsonb,
          'timed sessions show only the student''s own choice, not whether it is right (stage 10)');
reset role;

-- B sees neither A's state nor A's progress
set local role authenticated;
set local request.jwt.claims = '{"sub":"b7000000-0000-0000-0000-00000000000b","role":"authenticated"}';
select throws_ok(format($$select public.get_session_state(%L)$$, (select v->>'session_id' from r where k = 's')),
                 'P0001', 'not_owner', 'another student cannot read the session state');
select is((select answered from public.my_chapters where chapter_id = 'Q_CH'), 0, 'my_chapters shows only the caller''s progress');
select is((select count(*)::int from public.chapter_progress where user_id = 'a7000000-0000-0000-0000-00000000000a'), 0,
          'chapter_progress never shows another student''s rows');
reset role;

-- a quiz older than 24 h lapses
update public.sessions set started_at = clock_timestamp() - interval '25 hours'
 where id = (select (v->>'session_id')::uuid from r where k = 's');
set local role authenticated;
set local request.jwt.claims = '{"sub":"a7000000-0000-0000-0000-00000000000a","role":"authenticated"}';
select throws_ok(format($$select public.get_session_state(%L)$$, (select v->>'session_id' from r where k = 's')),
                 'P0001', 'session_expired', 'an unsubmitted quiz cannot be resumed after 24 h');
select throws_ok(format($$select public.mark_answer(%L, %L, 0)$$, (select v->>'session_id' from r where k = 's'), (select v->'questions'->2->>'id' from r where k = 's')),
                 'P0001', 'session_closed', 'answers are refused after 24 h');
reset role;

select * from finish();
rollback;
