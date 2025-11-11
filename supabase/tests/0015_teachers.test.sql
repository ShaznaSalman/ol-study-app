-- Stage 14: teachers, classes, assignments, flagged sessions, notifications.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(31);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1400000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'sa@tc.test'),
 ('00000000-0000-0000-0000-000000000000', 'b1400000-0000-0000-0000-0000000000bb', 'authenticated', 'authenticated', 'sb@tc.test'),
 ('00000000-0000-0000-0000-000000000000', 'c1400000-0000-0000-0000-0000000000cc', 'authenticated', 'authenticated', 'tx@tc.test'),
 ('00000000-0000-0000-0000-000000000000', 'd1400000-0000-0000-0000-0000000000dd', 'authenticated', 'authenticated', 'ty@tc.test'),
 ('00000000-0000-0000-0000-000000000000', 'e1400000-0000-0000-0000-0000000000ee', 'authenticated', 'authenticated', 'admin@tc.test'),
 ('00000000-0000-0000-0000-000000000000', 'f1400000-0000-0000-0000-0000000000ff', 'authenticated', 'authenticated', 'new@tc.test');
update public.profiles set handle = 'TCSA1' where user_id = 'a1400000-0000-0000-0000-0000000000aa';
update public.profiles set handle = 'TCSB1' where user_id = 'b1400000-0000-0000-0000-0000000000bb';
update public.profiles set handle = 'TCTX1', role = 'teacher' where user_id = 'c1400000-0000-0000-0000-0000000000cc';
update public.profiles set handle = 'TCTY1', role = 'teacher' where user_id = 'd1400000-0000-0000-0000-0000000000dd';
update public.profiles set role = 'admin' where user_id = 'e1400000-0000-0000-0000-0000000000ee';
insert into public.curricula values ('TC', 'Teacher test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('TC.SCI', 'TC', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('TC.SCI.G10', 'TC.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values ('TC_CH', 'TC.SCI.G10', 1, 'Class chapter', true);
insert into public.questions (id, chapter_id, kind) select 'TC_Q' || lpad(i::text, 2, '0'), 'TC_CH', 'mcq' from generate_series(1, 40) i;

create temp table r (k text primary key, v jsonb);
grant all on r to authenticated;

-- teacher X creates a class; a student cannot
set local role authenticated;
set local request.jwt.claims = '{"sub":"c1400000-0000-0000-0000-0000000000cc","role":"authenticated"}';
insert into r select 'x', public.create_class('Grade 10 A', 'TC.SCI.G10');
select matches((select v->>'code' from r where k = 'x'), '^[A-HJ-NP-Z2-9]{6}$', 'class codes are 6 characters without 0, O, 1 or I');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"d1400000-0000-0000-0000-0000000000dd","role":"authenticated"}';
insert into r select 'y', public.create_class('Other class', 'TC.SCI.G10');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1400000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select throws_ok($$select public.create_class('Mine', 'TC.SCI.G10')$$, 'P0001', 'not_teacher', 'students cannot create classes');

-- joining: preview, wrong code, join, archived
select is((public.class_preview((select v->>'code' from r where k = 'x'))->>'teacher_handle'), 'TCTX1',
          'the preview shows the class name and the teacher''s handle before joining');
select throws_ok($$select public.class_preview('ZZZZZZ')$$, 'P0001', 'invalid_code', 'a wrong code: invalid_code');
select throws_ok($$select public.join_class('ZZZZZZ')$$, 'P0001', 'invalid_code', 'join_class with a wrong code raises invalid_code');
select lives_ok(format($$select public.join_class(%L)$$, (select v->>'code' from r where k = 'x')), 'A joins class X');
select is(public.my_classes()->0->>'teacher', 'TCTX1', 'my_classes shows the teacher''s handle');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"b1400000-0000-0000-0000-0000000000bb","role":"authenticated"}';
select lives_ok(format($$select public.join_class(%L)$$, (select v->>'code' from r where k = 'y')), 'B joins class Y');
reset role;

-- A answers 10 questions this week
insert into public.sessions (id, user_id, mode, question_ids) values
 ('e1400000-0000-0000-0000-000000000001', 'a1400000-0000-0000-0000-0000000000aa', 'quick', array['TC_Q01']);
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
  select 'e1400000-0000-0000-0000-000000000001', 'a1400000-0000-0000-0000-0000000000aa', 'TC_Q' || lpad(i::text, 2, '0'), i <= 8,
         now() - interval '1 minute', now() - interval '30 seconds' + i * interval '1 second' from generate_series(1, 10) i;
-- B: a flagged session
insert into public.sessions (id, user_id, mode, question_ids, flagged, flag_reason) values
 ('e1400000-0000-0000-0000-000000000002', 'b1400000-0000-0000-0000-0000000000bb', 'timed', array['TC_Q01'], true, 'too_fast');

-- teacher X: roster by handle only, own class only
set local role authenticated;
set local request.jwt.claims = '{"sub":"c1400000-0000-0000-0000-0000000000cc","role":"authenticated"}';
insert into r select 'roster', public.class_roster((select (v->>'id')::uuid from r where k = 'x'));
select is((select v->'students'->0->>'handle' from r where k = 'roster'), 'TCSA1', 'the roster lists students by handle');
select is((select (v->'students'->0->>'answered_week')::int from r where k = 'roster'), 10, 'with this week''s answers');
select is((select v->'students'->0->'grades'->>'Science' from r where k = 'roster'), 'A', 'and a grade estimate per subject (8/10 -> A)');
select ok(not jsonb_path_exists((select v from r where k = 'roster'), '$.**.user_id') and (select v::text not like '%@tc.test%' from r where k = 'roster'),
          'no user ids or emails in the roster');
select is((select (h->>'accuracy')::numeric from r, jsonb_array_elements(v->'heat') h where k = 'roster'), 0.8, 'the heat map has chapter accuracy');
select throws_ok(format($$select public.class_roster(%L)$$, (select v->>'id' from r where k = 'y')), 'P0001', 'not_owner',
                 'teacher X cannot read class Y''s roster');
select is((select count(*)::int from public.class_members where class_id = (select (v->>'id')::uuid from r where k = 'y')), 0,
          'teacher X cannot read the members of class Y');
select is((select count(*)::int from public.attempts where user_id = 'a1400000-0000-0000-0000-0000000000aa'), 10,
          'teacher X reads the attempts of class members');
select is((select count(*)::int from public.attempts where user_id = 'b1400000-0000-0000-0000-0000000000bb'), 0,
          'but not of students outside the class');

-- assignments
insert into r select 'asg', to_jsonb(public.create_assignment((select (v->>'id')::uuid from r where k = 'x'), 'TC_CH', 30, app.colombo_today() + 7));
select is((select (s->>'done')::int from r, jsonb_array_elements(public.assignment_progress((select (v->>'id')::uuid from r where k = 'x'))->0->'students') s
           where k = 'x'), 0, 'answers before the assignment was set do not count');
select throws_ok(format($$select public.create_assignment(%L, 'TC_CH', 30, current_date + 7)$$, (select v->>'id' from r where k = 'y')),
                 'P0001', 'not_owner', 'a teacher cannot set work for another teacher''s class');
reset role;

insert into public.sessions (id, user_id, mode, question_ids) values
 ('e1400000-0000-0000-0000-000000000003', 'a1400000-0000-0000-0000-0000000000aa', 'quick', array['TC_Q01']);
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
  select 'e1400000-0000-0000-0000-000000000003', 'a1400000-0000-0000-0000-0000000000aa', 'TC_Q' || lpad(i::text, 2, '0'), true,
         now(), now() + i * interval '1 second' from generate_series(1, 30) i;

set local role authenticated;
set local request.jwt.claims = '{"sub":"a1400000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select is((public.my_assignments()->0->>'done')::int, 30, 'the student sees the assignment with 30 done');
select is((select count(*)::int from public.notifications where kind = 'assignment'), 1, 'and got a notification');
select lives_ok($$select public.mark_notifications_read()$$, 'notifications can be marked read');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"c1400000-0000-0000-0000-0000000000cc","role":"authenticated"}';
select is((select (s->>'percent')::int from r, jsonb_array_elements(public.assignment_progress((select (v->>'id')::uuid from r where k = 'x'))->0->'students') s
           where k = 'x'), 100, 'after 30 answers the teacher sees 100%');
reset role;

-- flagged sessions: teacher Y sees B's, can mark reviewed and request a retake; X cannot
set local role authenticated;
set local request.jwt.claims = '{"sub":"d1400000-0000-0000-0000-0000000000dd","role":"authenticated"}';
select is(jsonb_array_length(public.class_flagged_sessions((select (v->>'id')::uuid from r where k = 'y'))), 1, 'the teacher sees the class''s flagged sessions');
select lives_ok($$select public.request_retake('e1400000-0000-0000-0000-000000000002')$$, 'and can request a retake');
select lives_ok($$select public.mark_flag_reviewed('e1400000-0000-0000-0000-000000000002')$$, 'and mark the flag reviewed');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"c1400000-0000-0000-0000-0000000000cc","role":"authenticated"}';
select throws_ok($$select public.mark_flag_reviewed('e1400000-0000-0000-0000-000000000002')$$, 'P0001', 'not_owner',
                 'another teacher cannot');
reset role;
select is((select count(*)::int from public.notifications where user_id = 'b1400000-0000-0000-0000-0000000000bb' and kind = 'retake'), 1,
          'the student gets the retake notice');

-- teacher role: request, admin approves; nobody self-promotes
set local role authenticated;
set local request.jwt.claims = '{"sub":"f1400000-0000-0000-0000-0000000000ff","role":"authenticated"}';
insert into r select 'req', to_jsonb(public.request_teacher('Royal College', 'Science teacher'));
select throws_ok($$update public.profiles set role = 'teacher' where user_id = 'f1400000-0000-0000-0000-0000000000ff'$$, '42501', null,
                 'a student cannot make themselves a teacher');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"e1400000-0000-0000-0000-0000000000ee","role":"authenticated","aal":"aal2"}';
select lives_ok(format($$select public.decide_teacher_request(%L, true)$$, (select v #>> '{}' from r where k = 'req')), 'an admin approves it');
reset role;
select is((select role from public.profiles where user_id = 'f1400000-0000-0000-0000-0000000000ff'), 'teacher', 'and the account is a teacher');

select * from finish();
rollback;
