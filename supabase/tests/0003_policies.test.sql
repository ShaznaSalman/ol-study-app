-- Stage 3 acceptance tests: row-level security, tried from every kind of actor.
-- Actors: anon; student A; student B; teacher T (teaches a class containing A but not B); admin.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(76);

-- ------------------------------------------------------------------ fixtures (as postgres) ----
insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a0000000-0000-0000-0000-00000000000a', 'authenticated', 'authenticated', 'a@rls.test'),
 ('00000000-0000-0000-0000-000000000000', 'b0000000-0000-0000-0000-00000000000b', 'authenticated', 'authenticated', 'b@rls.test'),
 ('00000000-0000-0000-0000-000000000000', 'c0000000-0000-0000-0000-00000000000c', 'authenticated', 'authenticated', 't@rls.test'),
 ('00000000-0000-0000-0000-000000000000', 'd0000000-0000-0000-0000-00000000000d', 'authenticated', 'authenticated', 'admin@rls.test');
update public.profiles set role = 'teacher' where user_id = 'c0000000-0000-0000-0000-00000000000c';
update public.profiles set role = 'admin'   where user_id = 'd0000000-0000-0000-0000-00000000000d';

insert into public.curricula values ('R_CUR', 'RLS test curriculum');
insert into public.subjects (id, curriculum_id, code, name) values ('R_CUR.SCI', 'R_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('R_CUR.SCI.G10', 'R_CUR.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values
 ('R_PUB', 'R_CUR.SCI.G10', 1, 'Published chapter', true),
 ('R_UNP', 'R_CUR.SCI.G10', 2, 'Unpublished chapter', false);
insert into public.questions (id, chapter_id, kind, active) values
 ('R_Q_LIVE', 'R_PUB', 'mcq', true), ('R_Q_OFF', 'R_PUB', 'mcq', false), ('R_Q_UNP', 'R_UNP', 'mcq', true);
insert into public.question_texts (question_id, medium, stem, options) values
 ('R_Q_LIVE', 'en', 'Live?', '["a","b"]'), ('R_Q_UNP', 'en', 'Hidden?', '["a","b"]');
insert into public.answer_keys (question_id, correct_index) values ('R_Q_LIVE', 0), ('R_Q_UNP', 1);
insert into public.notes (chapter_id, medium) values ('R_PUB', 'en'), ('R_UNP', 'en');

insert into public.classes (id, teacher_id, name, code, grade_id) values
 ('e0000000-0000-0000-0000-00000000000e', 'c0000000-0000-0000-0000-00000000000c', 'Class 11A', 'RLS11A', 'R_CUR.SCI.G10');
insert into public.class_members (class_id, user_id) values ('e0000000-0000-0000-0000-00000000000e', 'a0000000-0000-0000-0000-00000000000a');

insert into public.sessions (id, user_id, mode, question_ids) values
 ('f000000a-0000-0000-0000-000000000000', 'a0000000-0000-0000-0000-00000000000a', 'quick', array['R_Q_LIVE']),
 ('f000000b-0000-0000-0000-000000000000', 'b0000000-0000-0000-0000-00000000000b', 'quick', array['R_Q_LIVE']);
insert into public.attempts (session_id, user_id, question_id, chosen_index, is_correct, served_at) values
 ('f000000a-0000-0000-0000-000000000000', 'a0000000-0000-0000-0000-00000000000a', 'R_Q_LIVE', 0, true, now() - interval '5 seconds'),
 ('f000000b-0000-0000-0000-000000000000', 'b0000000-0000-0000-0000-00000000000b', 'R_Q_LIVE', 1, false, now() - interval '5 seconds');
insert into public.plans (user_id, exam_date) values
 ('a0000000-0000-0000-0000-00000000000a', '2027-12-01'), ('b0000000-0000-0000-0000-00000000000b', '2027-12-01');
insert into public.uploads (user_id, title, storage_path, size_bytes, mime_type) values
 ('a0000000-0000-0000-0000-00000000000a', 'A notes', 'a0000000-0000-0000-0000-00000000000a/notes.pdf', 100, 'application/pdf'),
 ('b0000000-0000-0000-0000-00000000000b', 'B notes', 'b0000000-0000-0000-0000-00000000000b/notes.pdf', 100, 'application/pdf');
insert into public.rate_limits (user_id, window_start) values ('a0000000-0000-0000-0000-00000000000a', now());
insert into storage.objects (bucket_id, name) values
 ('uploads', 'a0000000-0000-0000-0000-00000000000a/notes.pdf'),
 ('uploads', 'b0000000-0000-0000-0000-00000000000b/notes.pdf'),
 ('content-images', 'sci/g10/c01/cell.png');

-- ------------------------------------------------------------------------------- anon -------
set local role anon;
set local request.jwt.claims = '{"role":"anon"}';
select is((select count(*)::int from public.curricula), 0, 'anon reads no curricula');
select is((select count(*)::int from public.chapters), 0, 'anon reads no chapters');
select is((select count(*)::int from public.questions), 0, 'anon reads no questions');
select throws_ok($$select count(*) from public.question_texts$$, '42501', null, 'anon has no access to question texts at all');
select is((select count(*)::int from public.answer_keys), 0, 'anon reads no answer keys');
select is((select count(*)::int from public.notes), 0, 'anon reads no notes');
select is((select count(*)::int from public.profiles), 0, 'anon reads no profiles');
select is((select count(*)::int from public.sessions), 0, 'anon reads no sessions');
select is((select count(*)::int from public.attempts), 0, 'anon reads no attempts');
select is((select count(*)::int from public.plans), 0, 'anon reads no plans');
select is((select count(*)::int from public.classes), 0, 'anon reads no classes');
select is((select count(*)::int from public.class_members), 0, 'anon reads no class members');
select is((select count(*)::int from public.uploads), 0, 'anon reads no uploads');
select is((select count(*)::int from public.rate_limits), 0, 'anon reads no rate limits');
select is((select count(*)::int from storage.objects where bucket_id = 'uploads'), 0, 'anon reads no uploaded files');
select is((select count(*)::int from storage.objects where bucket_id = 'content-images'), 1, 'anon can read public content images');
select throws_ok($$insert into public.curricula values ('X', 'x')$$, '42501', null, 'anon cannot write content');
reset role;

-- --------------------------------------------------------------------------- student A ------
set local role authenticated;
set local request.jwt.claims = '{"sub":"a0000000-0000-0000-0000-00000000000a","role":"authenticated"}';
select is((select count(*)::int from public.answer_keys), 0, 'A sees zero answer_keys rows (not an error)');
select is((select count(*)::int from public.curricula where id = 'R_CUR'), 1, 'A reads curricula');
select is((select count(*)::int from public.chapters where id = 'R_PUB'), 1, 'A reads a published chapter');
select is((select count(*)::int from public.chapters where id = 'R_UNP'), 0, 'A cannot see an unpublished chapter');
select is((select count(*)::int from public.questions where id = 'R_Q_LIVE'), 1, 'A reads an active question of a published chapter');
select is((select count(*)::int from public.questions where id = 'R_Q_OFF'), 0, 'A cannot see an inactive question');
select is((select count(*)::int from public.questions where id = 'R_Q_UNP'), 0, 'A cannot see questions of an unpublished chapter');
select is((select count(*)::int from public.question_texts where question_id = 'R_Q_UNP'), 0, 'A cannot see texts of unpublished questions');
select is((select count(*)::int from public.notes where chapter_id = 'R_UNP'), 0, 'A cannot see notes of an unpublished chapter');
select is((select count(*)::int from public.profiles), 1, 'A reads only their own profile row');
select is((select count(*)::int from public.sessions where user_id <> 'a0000000-0000-0000-0000-00000000000a'), 0, 'A cannot read B''s sessions');
select is((select count(*)::int from public.attempts where user_id <> 'a0000000-0000-0000-0000-00000000000a'), 0, 'A cannot read B''s attempts');
select is((select count(*)::int from public.attempts), 1, 'A reads their own attempt');
select is((select count(*)::int from public.plans), 1, 'A reads only their own plan');
select is((select count(*)::int from public.uploads), 1, 'A reads only their own upload');
select is((select count(*)::int from public.rate_limits), 0, 'A cannot read rate limits');
select throws_ok($$select email from auth.users$$, '42501', null, 'A cannot read any email address');
select is((select count(*)::int from public.public_profiles where user_id = 'b0000000-0000-0000-0000-00000000000b'), 0, 'A cannot see B''s handle (not a class-mate)');
select is((select count(*)::int from public.public_profiles where user_id = 'c0000000-0000-0000-0000-00000000000c'), 1, 'A sees their teacher''s handle');
select throws_ok($$insert into public.attempts (session_id, user_id, question_id, is_correct, served_at)
                   values ('f000000a-0000-0000-0000-000000000000', 'a0000000-0000-0000-0000-00000000000a', 'R_Q_UNP', true, now())$$,
                 '42501', null, 'A cannot insert attempts directly');
select throws_ok($$insert into public.sessions (user_id, mode, question_ids) values ('a0000000-0000-0000-0000-00000000000a', 'quick', array['R_Q_LIVE'])$$,
                 '42501', null, 'A cannot insert sessions directly');
with u as (update public.attempts set is_correct = true where user_id = 'a0000000-0000-0000-0000-00000000000a' returning 1)
  select is(count(*)::int, 0, 'A cannot change their own attempts') from u;
select throws_ok($$insert into public.answer_keys values ('R_Q_LIVE', 1)$$, '42501', null, 'A cannot write answer keys');
select throws_ok($$update public.profiles set role = 'admin' where user_id = 'a0000000-0000-0000-0000-00000000000a'$$,
                 '42501', null, 'A cannot change their own role');
select lives_ok($$update public.profiles set medium = 'ta', leaderboard_opt_in = false where user_id = 'a0000000-0000-0000-0000-00000000000a'$$,
                'A can update their own medium and leaderboard choice');
with u as (update public.profiles set medium = 'si' where user_id = 'b0000000-0000-0000-0000-00000000000b' returning 1)
  select is(count(*)::int, 0, 'A cannot update B''s profile') from u;
select throws_ok($$insert into public.curricula values ('X', 'x')$$, '42501', null, 'A cannot insert content');
with u as (update public.chapters set published = true where id = 'R_UNP' returning 1)
  select is(count(*)::int, 0, 'A cannot publish a chapter') from u;
with d as (delete from public.questions returning 1)
  select is(count(*)::int, 0, 'A cannot delete questions') from d;
select throws_ok($$insert into public.classes (teacher_id, name, code, grade_id) values ('a0000000-0000-0000-0000-00000000000a', 'Mine', 'AAAAAA', 'R_CUR.SCI.G10')$$,
                 '42501', null, 'a student cannot create a class');
select throws_ok($$insert into public.class_members (class_id, user_id) values ('e0000000-0000-0000-0000-00000000000e', 'b0000000-0000-0000-0000-00000000000b')$$,
                 '42501', null, 'A cannot add someone to a class directly');
select throws_ok($$select public.join_class('NOPE00')$$, 'P0001', 'invalid_code', 'join_class rejects an unknown code');
select is(public.join_class('RLS11A'), 'e0000000-0000-0000-0000-00000000000e'::uuid, 'join_class with a valid code returns the class');
select lives_ok($$insert into public.plans (user_id, exam_date, active) values ('a0000000-0000-0000-0000-00000000000a', '2028-01-01', false)$$,
                'A can create their own plan');
select throws_ok($$insert into public.plans (user_id, exam_date, active) values ('b0000000-0000-0000-0000-00000000000b', '2028-01-01', false)$$,
                 '42501', null, 'A cannot create a plan for B');
select is((select count(*)::int from storage.objects where name like 'b0000000%'), 0, 'A cannot read B''s uploaded file');
select is((select count(*)::int from storage.objects where name like 'a0000000%'), 1, 'A can read their own uploaded file');
select throws_ok($$insert into storage.objects (bucket_id, name) values ('uploads', 'b0000000-0000-0000-0000-00000000000b/evil.pdf')$$,
                 '42501', null, 'A cannot write into B''s upload folder');
select throws_ok($$insert into storage.objects (bucket_id, name) values ('papers', 'x.pdf')$$,
                 '42501', null, 'A cannot write to the papers bucket');
reset role;

-- --------------------------------------------------------------------------- student B ------
set local role authenticated;
set local request.jwt.claims = '{"sub":"b0000000-0000-0000-0000-00000000000b","role":"authenticated"}';
select is((select count(*)::int from public.attempts where user_id = 'a0000000-0000-0000-0000-00000000000a'), 0, 'B cannot read A''s attempts');
select is((select count(*)::int from public.classes), 0, 'B cannot see a class they are not in');
select is((select count(*)::int from public.class_members), 0, 'B cannot see members of other classes');
select is((select count(*)::int from public.uploads where user_id = 'a0000000-0000-0000-0000-00000000000a'), 0, 'B cannot read A''s uploads');
reset role;

-- --------------------------------------------------------------------------- teacher T ------
set local role authenticated;
set local request.jwt.claims = '{"sub":"c0000000-0000-0000-0000-00000000000c","role":"authenticated"}';
select is((select count(*)::int from public.attempts where user_id = 'a0000000-0000-0000-0000-00000000000a'), 1, 'T reads attempts of A (in T''s class)');
select is((select count(*)::int from public.attempts where user_id = 'b0000000-0000-0000-0000-00000000000b'), 0, 'T cannot read attempts of B (not in T''s class)');
select is((select count(*)::int from public.sessions where user_id = 'a0000000-0000-0000-0000-00000000000a'), 1, 'T reads sessions of A');
select is((select count(*)::int from public.class_members), 1, 'T sees the members of their class');
select is((select count(*)::int from public.public_profiles where user_id = 'a0000000-0000-0000-0000-00000000000a'), 1, 'T sees the handle of a student they teach');
select is((select count(*)::int from public.answer_keys), 0, 'T cannot read answer keys');
select lives_ok($$insert into public.assignments (class_id, chapter_id, due_date, target_questions)
                  values ('e0000000-0000-0000-0000-00000000000e', 'R_PUB', '2027-01-31', 20)$$, 'T can set an assignment for their class');
select lives_ok($$insert into public.classes (teacher_id, name, code, grade_id) values ('c0000000-0000-0000-0000-00000000000c', 'Class 11B', 'RLS11B', 'R_CUR.SCI.G10')$$,
                'T can create a class');
select throws_ok($$insert into public.classes (teacher_id, name, code, grade_id) values ('d0000000-0000-0000-0000-00000000000d', 'Fake', 'RLS11C', 'R_CUR.SCI.G10')$$,
                 '42501', null, 'T cannot create a class owned by someone else');
reset role;

-- ------------------------------------------------------------------------------ admin -------
set local role authenticated;
set local request.jwt.claims = '{"sub":"d0000000-0000-0000-0000-00000000000d","role":"authenticated"}';
select is((select count(*)::int from public.questions where id = 'R_Q_UNP'), 1, 'admin sees questions of an unpublished chapter');
select is((select count(*)::int from public.chapters where id = 'R_UNP'), 1, 'admin sees an unpublished chapter');
select is((select count(*)::int from public.attempts where user_id in ('a0000000-0000-0000-0000-00000000000a', 'b0000000-0000-0000-0000-00000000000b')), 2, 'admin reads all attempts');
select lives_ok($$insert into public.curricula values ('R_NEW', 'New curriculum')$$, 'admin can insert content');
select lives_ok($$update public.profiles set role = 'teacher' where user_id = 'b0000000-0000-0000-0000-00000000000b'$$, 'admin can change a role');
select is((select count(*)::int from public.answer_keys), 0, 'even admin cannot read answer keys through the API');
select throws_ok($$insert into public.attempts (session_id, user_id, question_id, is_correct, served_at)
                   values ('f000000b-0000-0000-0000-000000000000', 'b0000000-0000-0000-0000-00000000000b', 'R_Q_OFF', true, now())$$,
                 '42501', null, 'admin cannot insert attempts directly either');
reset role;

select * from finish();
rollback;
