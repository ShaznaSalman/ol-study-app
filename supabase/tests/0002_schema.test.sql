-- Stage 2 acceptance tests: schema, constraints and triggers.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(71);

-- 1. Every table exists and has row-level security enabled (44 tests) -------------------------
select has_table('public', t, 'table ' || t || ' exists')
from unnest(array['curricula','subjects','grades','chapters','topics','questions','question_texts',
  'answer_keys','notes','activities','practicals','papers','profiles','sessions','attempts','plans',
  'plan_items','classes','class_members','assignments','uploads','rate_limits']) as t;

select ok((select c.relrowsecurity from pg_class c join pg_namespace n on n.oid = c.relnamespace
           where n.nspname = 'public' and c.relname = t), 'RLS enabled on ' || t)
from unnest(array['curricula','subjects','grades','chapters','topics','questions','question_texts',
  'answer_keys','notes','activities','practicals','papers','profiles','sessions','attempts','plans',
  'plan_items','classes','class_members','assignments','uploads','rate_limits']) as t;

-- 2. A new auth user gets a profile with a valid handle -----------------------------------------
insert into auth.users (instance_id, id, aud, role, email)
values ('00000000-0000-0000-0000-000000000000', 'aaaaaaaa-0000-0000-0000-000000000001', 'authenticated', 'authenticated', 't1@test.local'),
       ('00000000-0000-0000-0000-000000000000', 'aaaaaaaa-0000-0000-0000-000000000002', 'authenticated', 'authenticated', 't2@test.local');

select is((select count(*)::int from public.profiles where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'), 1,
          'creating an auth user creates exactly one profile');
select matches((select handle from public.profiles where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'), '^[A-Z0-9]{5}$',
               'the generated handle is 5 capital letters or digits');
select is((select role from public.profiles where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'), 'student',
          'new users default to the student role');

-- 3. Handle format is enforced ----------------------------------------------------------------
delete from public.profiles where user_id = 'aaaaaaaa-0000-0000-0000-000000000002';
select throws_ok($$insert into public.profiles (user_id, handle) values ('aaaaaaaa-0000-0000-0000-000000000002', 'ab12')$$,
                 '23514', null, 'handle ab12 is rejected');
select throws_ok($$insert into public.profiles (user_id, handle) values ('aaaaaaaa-0000-0000-0000-000000000002', 'ABCDEF')$$,
                 '23514', null, 'handle ABCDEF is rejected');
select throws_ok($$insert into public.profiles (user_id, handle) values ('aaaaaaaa-0000-0000-0000-000000000002', 'ab12c')$$,
                 '23514', null, 'lower-case handle ab12c is rejected');
select lives_ok($$insert into public.profiles (user_id, handle) values ('aaaaaaaa-0000-0000-0000-000000000002', 'AB12C')$$,
                'handle AB12C is accepted');
select throws_ok($$update public.profiles set handle = 'AB12C' where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'$$,
                 '23505', null, 'handles are unique');
select throws_ok($$update public.profiles set role = 'owner' where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'$$,
                 '23514', null, 'role must be student, teacher or admin');

-- 4. Content constraints -----------------------------------------------------------------------
insert into public.curricula (id, name) values ('T_CUR', 'Test curriculum');
insert into public.subjects (id, curriculum_id, code, name) values ('T_CUR.SCI', 'T_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('T_CUR.SCI.G10', 'T_CUR.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title) values ('T_CUR.SCI.G10.C01', 'T_CUR.SCI.G10', 1, 'Test chapter');
insert into public.questions (id, chapter_id, kind) values ('T_Q1', 'T_CUR.SCI.G10.C01', 'mcq'), ('T_Q2', 'T_CUR.SCI.G10.C01', 'mcq');

select is((select published from public.chapters where id = 'T_CUR.SCI.G10.C01'), false, 'chapters are unpublished by default');
select throws_ok($$insert into public.questions (id, chapter_id, kind) values ('T_BAD', 'T_CUR.SCI.G10.C01', 'essay')$$,
                 '23514', null, 'question kind is restricted');
select throws_ok($$insert into public.questions (id, chapter_id, kind, difficulty) values ('T_BAD', 'T_CUR.SCI.G10.C01', 'mcq', 4)$$,
                 '23514', null, 'difficulty must be 1 to 3');
select throws_ok($$insert into public.questions (id, chapter_id, kind, year) values ('T_BAD', 'T_CUR.SCI.G10.C01', 'mcq', 2020)$$,
                 '23514', null, 'an original question cannot carry a past-paper year');
select throws_ok($$insert into public.answer_keys (question_id) values ('T_Q1')$$,
                 '23514', null, 'an answer key needs an index or a text');
select throws_ok($$insert into public.question_texts (question_id, medium, stem) values ('T_Q1', 'fr', 'x')$$,
                 '23514', null, 'medium must be en, si or ta');
select throws_ok($$insert into public.papers (kind, storage_path) values ('past_paper', 'p/x.pdf')$$,
                 '23514', null, 'a past paper needs a year');

-- 5. Attempts: uniqueness, time_ms, first_attempt -----------------------------------------------
insert into public.sessions (id, user_id, mode, question_ids) values
  ('bbbbbbbb-0000-0000-0000-000000000001', 'aaaaaaaa-0000-0000-0000-000000000001', 'quick', array['T_Q1','T_Q2']),
  ('bbbbbbbb-0000-0000-0000-000000000002', 'aaaaaaaa-0000-0000-0000-000000000001', 'quick', array['T_Q1']);

insert into public.attempts (session_id, user_id, question_id, chosen_index, is_correct, served_at, answered_at)
values ('bbbbbbbb-0000-0000-0000-000000000001', 'aaaaaaaa-0000-0000-0000-000000000001', 'T_Q1', 1, true,
        '2026-01-01 10:00:00+00', '2026-01-01 10:00:02.5+00');

select is((select time_ms from public.attempts where session_id = 'bbbbbbbb-0000-0000-0000-000000000001' and question_id = 'T_Q1'),
          2500, 'time_ms is 2500 for a 2.5 s gap');
select is((select first_attempt from public.attempts where session_id = 'bbbbbbbb-0000-0000-0000-000000000001' and question_id = 'T_Q1'),
          true, 'the first attempt at a question is flagged first_attempt');
select throws_ok($$insert into public.attempts (session_id, user_id, question_id, chosen_index, is_correct, served_at)
                   values ('bbbbbbbb-0000-0000-0000-000000000001', 'aaaaaaaa-0000-0000-0000-000000000001', 'T_Q1', 2, false, now() - interval '1 second')$$,
                 '23505', null, 'two attempts for the same session and question are rejected');

insert into public.attempts (session_id, user_id, question_id, chosen_index, is_correct, served_at)
values ('bbbbbbbb-0000-0000-0000-000000000002', 'aaaaaaaa-0000-0000-0000-000000000001', 'T_Q1', 1, true, now() - interval '3 seconds');
select is((select first_attempt from public.attempts where session_id = 'bbbbbbbb-0000-0000-0000-000000000002'),
          false, 'a later attempt at the same question is not a first attempt');
select throws_ok($$insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
                   values ('bbbbbbbb-0000-0000-0000-000000000001', 'aaaaaaaa-0000-0000-0000-000000000001', 'T_Q2', true, '2026-01-01 10:00:05+00', '2026-01-01 10:00:00+00')$$,
                 '23514', null, 'an answer cannot come before the question was served');

-- 6. Other user-table constraints and triggers --------------------------------------------------
select throws_ok($$insert into public.classes (teacher_id, name, code, grade_id) values ('aaaaaaaa-0000-0000-0000-000000000001', 'X', 'abc123', 'T_CUR.SCI.G10')$$,
                 '23514', null, 'class code must be 6 capital letters or digits');
select throws_ok($$insert into public.plan_items (plan_id, week_start, chapter_id, target_questions)
                   values (gen_random_uuid(), '2026-01-07', 'T_CUR.SCI.G10.C01', 10)$$,
                 '23514', null, 'plan weeks start on a Monday');

insert into public.plans (user_id, exam_date) values ('aaaaaaaa-0000-0000-0000-000000000001', '2027-12-01');
select throws_ok($$insert into public.plans (user_id, exam_date) values ('aaaaaaaa-0000-0000-0000-000000000001', '2027-12-02')$$,
                 '23505', null, 'a user has at most one active plan');

update public.profiles set updated_at = '2000-01-01', medium = 'si' where user_id = 'aaaaaaaa-0000-0000-0000-000000000001';
select ok((select updated_at > '2000-01-02' from public.profiles where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'),
          'updated_at is refreshed on update');

select is((select count(*)::int from public.profiles where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'), 1, 'profile exists before user deletion');
delete from auth.users where id = 'aaaaaaaa-0000-0000-0000-000000000001';
select is((select count(*)::int from public.attempts where user_id = 'aaaaaaaa-0000-0000-0000-000000000001'), 0,
          'deleting an auth user removes the profile and all of its attempts');

select * from finish();
rollback;
