-- Stage 17: translations add rows in si/ta only; per-question fallback to English.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(9);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1700000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'si@md.test');
update public.profiles set medium = 'si' where user_id = 'a1700000-0000-0000-0000-0000000000aa';
insert into public.curricula values ('MD', 'Medium test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('MD.SCI', 'MD', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('MD.SCI.G10', 'MD.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values ('MD_CH', 'MD.SCI.G10', 1, 'Medium', true);
insert into public.questions (id, chapter_id, kind) select 'MD_Q' || i, 'MD_CH', 'mcq' from generate_series(1, 4) i;
insert into public.question_texts (question_id, medium, stem, options) select 'MD_Q' || i, 'en', 'English ' || i, '["a","b","c","d"]' from generate_series(1, 4) i;
insert into public.notes (chapter_id, medium, intro, sections) values
 ('MD_CH', 'en', 'Intro', '[{"heading":"Cells","points":["p1"],"equations":[{"lhs":"F","rhs":"ma"}],"images":[]}]');

create temp table r (k text primary key, v jsonb);
grant all on r to authenticated, service_role;

set local role service_role;
select throws_ok($$select public.import_translation('{"chapter_id":"MD_CH","medium":"si","reviewed_by":"T","reviewed_on":"2026-11-28",
  "questions":{"MD_Q1":{"stem":"සිංහල 1","options":["අ","ආ","ඇ"]}}}')$$, 'P0001', 'option count differs from English for MD_Q1',
  'a translation whose option count differs from English is refused');
select throws_ok($$select public.import_translation('{"chapter_id":"MD_CH","medium":"si","questions":{}}')$$, 'P0001',
  'a translation needs reviewed_by and reviewed_on', 'an unreviewed translation is refused');
insert into r select 'imp', public.import_translation('{"chapter_id":"MD_CH","medium":"si","reviewed_by":"Bilingual teacher","reviewed_on":"2026-11-28",
  "questions":{"MD_Q1":{"stem":"සිංහල 1","options":["අ","ආ","ඇ","ඈ"]},"MD_Q2":{"stem":"සිංහල 2","options":["අ","ආ","ඇ","ඈ"]}},
  "notes":{"intro":"හැඳින්වීම","sections":[{"heading":"සෛල","points":["ලක්ෂ්‍යය"]}]}}');
reset role;
select is((select v->>'translated' || '/' || (v->>'total') || ' ' || (v->>'complete') from r where k = 'imp'), '2/4 false', 'the import reports 2 of 4 translated');
select is((select stem from public.question_texts where question_id = 'MD_Q1' and medium = 'en'), 'English 1', 'English is never changed');
select is((select sections->0->'equations'->0->>'rhs' from public.notes where chapter_id = 'MD_CH' and medium = 'si'), 'ma',
          'translated notes keep the English equations and images');
select is((select sections->0->>'heading' from public.notes where chapter_id = 'MD_CH' and medium = 'si'), 'සෛල', 'with translated headings');

set local role authenticated;
set local request.jwt.claims = '{"sub":"a1700000-0000-0000-0000-0000000000aa","role":"authenticated"}';
insert into r select 's', public.start_session('quick', 'MD_CH', 4);
select is((select count(*)::int from r, jsonb_array_elements(v->'questions') q where k = 's' and q->>'stem' like 'සිංහල%' and not (q->>'fallback')::bool), 2,
          'a Sinhala-medium student gets Sinhala stems for translated questions');
select is((select count(*)::int from r, jsonb_array_elements(v->'questions') q where k = 's' and q->>'stem' like 'English%' and (q->>'fallback')::bool), 2,
          'and English with fallback = true for the rest');
select is((select complete from public.chapter_mediums where chapter_id = 'MD_CH' and medium = 'si'), false, 'the chapter is not complete in Sinhala yet');
reset role;

select * from finish();
rollback;
