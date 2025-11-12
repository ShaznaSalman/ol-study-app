-- Stage 13: past paper import, sitting in official order, and mixing into chapter quizzes.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(11);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1300000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'pp@pp.test');
insert into public.curricula values ('PX', 'Past paper test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('PX.SCI', 'PX', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('PX.SCI.G11', 'PX.SCI', 'Grade 11');
insert into public.chapters (id, grade_id, number, title, published) values
 ('PX.SCI.G11.C01', 'PX.SCI.G11', 1, 'One', true), ('PX.SCI.G11.C02', 'PX.SCI.G11', 2, 'Two', true);
-- 20 original questions in chapter 1
insert into public.questions (id, chapter_id, kind) select 'PX_O' || lpad(i::text, 2, '0'), 'PX.SCI.G11.C01', 'mcq' from generate_series(1, 20) i;
insert into public.question_texts (question_id, medium, stem, options) select id, 'en', 'Original ' || id, '["a","b","c","d"]'
  from public.questions where id like 'PX_O%';

-- a 40-question paper: questions 1-10 tagged to chapter 1, 11-40 to chapter 2
create temp table pay as select jsonb_build_object(
  'paper', jsonb_build_object('id', 'PX.SCI.PP2022.EN', 'subject', 'PX.SCI', 'year', 2022, 'medium', 'en', 'duration_min', 60),
  'reviewed_by', 'Two teachers',
  'questions', (select jsonb_agg(jsonb_build_object('id', 'PX.SCI.PP2022.EN.Q' || lpad(i::text, 2, '0'),
                  'stem', 'Official question ' || i, 'options', jsonb_build_array('1', '2', '3', '4'),
                  'chapter_id', case when i <= 10 then 'PX.SCI.G11.C01' else 'PX.SCI.G11.C02' end) order by i)
                from generate_series(1, 40) i),
  'answer_keys', (select jsonb_object_agg('PX.SCI.PP2022.EN.Q' || lpad(i::text, 2, '0'), jsonb_build_object('correct_index', i % 4))
                  from generate_series(1, 40) i)) as v;

grant select on pay to service_role;
set local role service_role;
select throws_ok($$select public.import_past_paper(jsonb_set((select v from pay), '{questions}', ((select v from pay)->'questions') - 39), true)$$,
                 'P0001', 'past paper must have 40 questions', 'a paper with 39 questions is refused');
select is((public.import_past_paper((select v from pay), true)->>'questions')::int, 40, 'the paper imports 40 questions');
reset role;
select is((select count(*)::int from public.questions where source = 'past_paper' and year = 2022), 40, 'stored as past-paper questions with the year');
select is((select count(*)::int from public.questions where id like 'PX.SCI.PP2022%' and chapter_id = 'PX.SCI.G11.C01'), 10,
          'each tagged to its chapter');

create temp table r (k text primary key, v jsonb);
grant all on r to authenticated;
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1300000-0000-0000-0000-0000000000aa","role":"authenticated"}';
insert into r select 'pp', public.start_past_paper('PX.SCI.PP2022.EN');
select is((select array(select q->>'id' from r, jsonb_array_elements(v->'questions') q where k = 'pp')),
          (select array_agg('PX.SCI.PP2022.EN.Q' || lpad(i::text, 2, '0') order by i) from generate_series(1, 40) i),
          'a past_paper session returns exactly the 40 ids in official order');
select ok(not jsonb_path_exists((select v from r where k = 'pp'), '$.**.correct_index'), 'and no answers');
select is((select v->'questions'->0->>'source' || ' ' || (v->'questions'->0->>'year') from r where k = 'pp'), 'past_paper 2022',
          'questions say they are from the 2022 paper');
select is(jsonb_array_length(public.my_past_sittings()), 1, 'the sitting is listed');

-- quick quizzes: no past questions unless asked; then at most 3 in 10
insert into r select 'q1', public.start_session('quick', 'PX.SCI.G11.C01', 10);
select is((select count(*)::int from r, jsonb_array_elements(v->'questions') q where k = 'q1' and q->>'source' = 'past_paper'), 0,
          'a normal quick quiz has no past-paper questions');
insert into r select 'q2', public.start_session('quick', 'PX.SCI.G11.C01', 10, '{mcq}', null, true);
select ok((select count(*) between 1 and 3 from r, jsonb_array_elements(v->'questions') q where k = 'q2' and q->>'source' = 'past_paper'),
          'with include_past, a 10-question set has at most 3 of the 10 tagged past questions');
select is((select jsonb_array_length(v->'questions') from r where k = 'q2'), 10, 'and still 10 questions');
reset role;

select * from finish();
rollback;
