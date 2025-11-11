-- Stage 9: papers bucket closed to clients, textbooks readable, paper_access for the service only.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(14);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a9000000-0000-0000-0000-00000000000a', 'authenticated', 'authenticated', 'a@pp.test'),
 ('00000000-0000-0000-0000-000000000000', 'c9000000-0000-0000-0000-00000000000c', 'authenticated', 'authenticated', 't@pp.test');
update public.profiles set handle = 'TEST1' where user_id = 'a9000000-0000-0000-0000-00000000000a';
update public.profiles set role = 'teacher' where user_id = 'c9000000-0000-0000-0000-00000000000c';
insert into public.curricula values ('PP_CUR', 'Papers test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('PP_CUR.SCI', 'PP_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('PP_CUR.SCI.G10', 'PP_CUR.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values
 ('PP_PUB', 'PP_CUR.SCI.G10', 1, 'Published', true), ('PP_UNP', 'PP_CUR.SCI.G10', 2, 'Draft', false);
insert into public.questions (id, chapter_id, kind) select 'PP_Q' || i, 'PP_PUB', 'mcq' from generate_series(1, 6) i;
insert into public.papers (id, chapter_id, kind, storage_path, content_hash, size_bytes) values
 ('f9000000-0000-0000-0000-000000000001', 'PP_PUB', 'answers', 'PP_PUB/answers-en-vaaaaaaaa.pdf', 'aaaa', 1000),
 ('f9000000-0000-0000-0000-000000000002', 'PP_UNP', 'questions', 'PP_UNP/questions-en-vbbbbbbbb.pdf', 'bbbb', 1000);
insert into public.textbooks (chapter_id, storage_path, first_page, last_page, size_bytes, source) values
 ('PP_PUB', 'PP_PUB.pdf', 10, 25, 5000, 'g10-science-part1.pdf'), ('PP_UNP', 'PP_UNP.pdf', 26, 40, 5000, 'g10-science-part1.pdf');
insert into storage.objects (bucket_id, name) values ('papers', 'PP_PUB/answers-en-vaaaaaaaa.pdf'), ('textbooks', 'PP_PUB.pdf');
insert into public.sessions (id, user_id, mode, question_ids) values
 ('e9000000-0000-0000-0000-000000000001', 'a9000000-0000-0000-0000-00000000000a', 'quick', array['PP_Q1']),
 ('e9000000-0000-0000-0000-000000000002', 'a9000000-0000-0000-0000-00000000000a', 'review', array['PP_Q1']);
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at)
  select 'e9000000-0000-0000-0000-000000000001', 'a9000000-0000-0000-0000-00000000000a', 'PP_Q' || i, true, now() - interval '5 seconds'
  from generate_series(1, 5) i;
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at) values
 ('e9000000-0000-0000-0000-000000000002', 'a9000000-0000-0000-0000-00000000000a', 'PP_Q1', true, now() - interval '5 seconds');

select has_table('public', 'textbooks', 'textbooks table exists');

-- paper_access, as the service role
set local role service_role;
select is((public.paper_access('a9000000-0000-0000-0000-00000000000a', 'f9000000-0000-0000-0000-000000000001')->>'answered')::int, 5,
          'paper_access counts distinct questions answered in the chapter (6 attempts, 5 questions)');
select is(public.paper_access('a9000000-0000-0000-0000-00000000000a', 'f9000000-0000-0000-0000-000000000001')->>'handle', 'TEST1', 'and returns the handle');
select is(public.paper_access('c9000000-0000-0000-0000-00000000000c', 'f9000000-0000-0000-0000-000000000001')->>'role', 'teacher', 'and the role');
select is((public.paper_access('a9000000-0000-0000-0000-00000000000a', 'f9000000-0000-0000-0000-000000000002')->>'published')::bool, false,
          'and whether the chapter is published');
select is(public.paper_access('a9000000-0000-0000-0000-00000000000a', 'f9000000-0000-0000-0000-0000000000ff'), null, 'null for an unknown paper');
reset role;

-- one current generated paper per chapter, kind and medium
select throws_ok($$insert into public.papers (chapter_id, kind, storage_path) values ('PP_PUB', 'answers', 'PP_PUB/answers-en-vcccccccc.pdf')$$,
                 '23505', null, 'a second current answers paper for the same chapter and medium is rejected');
select lives_ok($$insert into public.papers (kind, storage_path, year) values ('past_paper', 'past/2023-a.pdf', 2023),
                                                                         ('past_paper', 'past/2023-b.pdf', 2023)$$,
                'whole-syllabus past papers are not limited');

-- as a student
set local role authenticated;
set local request.jwt.claims = '{"sub":"a9000000-0000-0000-0000-00000000000a","role":"authenticated"}';
select throws_ok($$select public.paper_access('a9000000-0000-0000-0000-00000000000a', 'f9000000-0000-0000-0000-000000000001')$$,
                 '42501', null, 'students cannot call paper_access');
select is((select count(*)::int from storage.objects where bucket_id = 'papers'), 0, 'students cannot read the papers bucket directly');
select is((select count(*)::int from storage.objects where bucket_id = 'textbooks'), 1, 'but can read textbooks');
select is((select count(*)::int from public.textbooks), 1, 'textbook rows only for published chapters');
select is((select count(*)::int from public.papers where chapter_id like 'PP_%'), 1, 'paper rows only for published chapters');
select throws_ok($$insert into public.textbooks (chapter_id, storage_path, first_page, last_page, size_bytes, source)
                   values ('PP_PUB', 'x.pdf', 1, 2, 1, 'x')$$, '42501', null, 'students cannot write textbooks');
reset role;

select * from finish();
rollback;
