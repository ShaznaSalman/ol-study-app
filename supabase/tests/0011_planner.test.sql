-- Stage 11: study planner.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(24);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1100000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'a@pl.test'),
 ('00000000-0000-0000-0000-000000000000', 'b1100000-0000-0000-0000-0000000000bb', 'authenticated', 'authenticated', 'b@pl.test');
insert into public.curricula values ('PL', 'Planner test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('PL.SCI', 'PL', 'SCI', 'Science'), ('PL.ICT', 'PL', 'ICT', 'ICT');
insert into public.grades (id, subject_id, label) values ('PL.SCI.G10', 'PL.SCI', 'Grade 10'), ('PL.ICT.G10', 'PL.ICT', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published)
  select 'PL.SCI.G10.C0' || i, 'PL.SCI.G10', i, 'Science ' || i, true from generate_series(1, 6) i
  union all
  select 'PL.ICT.G10.C0' || i, 'PL.ICT.G10', i, 'ICT ' || i, true from generate_series(1, 4) i;
insert into public.questions (id, chapter_id, kind)
  select c.id || '.Q' || lpad(n::text, 3, '0'), c.id, 'mcq' from public.chapters c, generate_series(1, 80) n where c.id like 'PL.%';

-- B: chapter SCI.C01 at 90% over 80 answers (maintenance); SCI.C02 at 50% over 40 answers today
insert into public.sessions (id, user_id, mode, question_ids) values
 ('e1100000-0000-0000-0000-000000000001', 'b1100000-0000-0000-0000-0000000000bb', 'quick', array['x']),
 ('e1100000-0000-0000-0000-000000000002', 'b1100000-0000-0000-0000-0000000000bb', 'quick', array['x']);
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
  select 'e1100000-0000-0000-0000-000000000001', 'b1100000-0000-0000-0000-0000000000bb', 'PL.SCI.G10.C01.Q' || lpad(n::text, 3, '0'),
         n <= 72, now() - interval '1 minute', now() from generate_series(1, 80) n;
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
  select 'e1100000-0000-0000-0000-000000000002', 'b1100000-0000-0000-0000-0000000000bb', 'PL.SCI.G10.C02.Q' || lpad(n::text, 3, '0'),
         n <= 20, now() - interval '1 minute', now() from generate_series(1, 40) n;

create temp table v (k text primary key, d date, id uuid);
grant all on v to authenticated;
insert into v (k, d) values ('mon', app.monday(app.colombo_today()) + 7);   -- next Monday: a full first week

-- A: no attempts, 12 study weeks + 1 revision week, 20 minutes a day
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1100000-0000-0000-0000-0000000000aa","role":"authenticated"}';
insert into v (k, id) select 'a', public.build_plan((select d from v where k = 'mon') + 7 * 13, array['PL.SCI', 'PL.ICT'], 20, (select d from v where k = 'mon'));
reset role;

select is((select capacity_per_week from public.plans where id = (select id from v where k = 'a')), 186, 'capacity = 20 * 7 / 0.75 questions a week');
select is((select count(distinct week_start)::int from public.plan_items where plan_id = (select id from v where k = 'a')), 13, '12 study weeks and a revision week');
select is((select count(distinct chapter_id)::int from public.plan_items where plan_id = (select id from v where k = 'a')
           and kind = 'chapter' and not (reason ? 'final')), 10, 'every chapter is planned at least once');
select ok((select max(t) <= 186 * 1.1 from (select sum(target_questions) t from public.plan_items
           where plan_id = (select id from v where k = 'a') and not (reason ? 'final') group by week_start) w),
          'no study week is more than 10% over capacity');
select is((select count(distinct c.grade_id)::int from public.plan_items i join public.chapters c on c.id = i.chapter_id
           where i.plan_id = (select id from v where k = 'a') and i.week_start = (select d from v where k = 'mon')), 2,
          'the first week mixes both subjects');
select is((select count(*)::int from public.plan_items where plan_id = (select id from v where k = 'a') and kind = 'paper1'), 2,
          'the final week has a Paper I per subject');
select is((select count(*)::int from public.plan_items where plan_id = (select id from v where k = 'a') and kind = 'chapter'
           and reason ? 'final'), 5, 'and the five weakest chapters');
select is((select sum(target_questions)::int from public.plan_items where plan_id = (select id from v where k = 'a') and chapter_id = 'PL.ICT.G10.C01'
           and not (reason ? 'final')), 100, 'a never-attempted chapter targets 100 questions');

-- deterministic: the same inputs give the same plan
create temp table snap as select week_start, chapter_id, kind, target_questions from public.plan_items where plan_id = (select id from v where k = 'a');
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1100000-0000-0000-0000-0000000000aa","role":"authenticated"}';
insert into v (k, id) select 'a2', public.build_plan((select d from v where k = 'mon') + 7 * 13, array['PL.SCI', 'PL.ICT'], 20, (select d from v where k = 'mon'));
reset role;
select is((select count(*)::int from (
             (select week_start, chapter_id, kind, target_questions from public.plan_items where plan_id = (select id from v where k = 'a2')
              except select * from snap)
             union all
             (select * from snap except select week_start, chapter_id, kind, target_questions from public.plan_items where plan_id = (select id from v where k = 'a2'))) x),
          0, 'building again with the same inputs gives the same plan');
select is((select active from public.plans where id = (select id from v where k = 'a')), false, 'the previous plan is deactivated');

-- B: maintenance and heaviest first
set local role authenticated;
set local request.jwt.claims = '{"sub":"b1100000-0000-0000-0000-0000000000bb","role":"authenticated"}';
insert into v (k, id) select 'b', public.build_plan((select d from v where k = 'mon') + 7 * 13, array['PL.SCI'], 20, (select d from v where k = 'mon'));
reset role;
select ok((select sum(target_questions) between 10 and 20 from public.plan_items where plan_id = (select id from v where k = 'b')
           and chapter_id = 'PL.SCI.G10.C01' and not (reason ? 'final')), 'a chapter at 90% over 80 answers is maintenance only (10-20)');
select is((select (reason->>'maintenance')::bool from public.plan_items where plan_id = (select id from v where k = 'b')
           and chapter_id = 'PL.SCI.G10.C01' limit 1), true, 'and is marked as maintenance');
select is((select sum(target_questions)::int from public.plan_items where plan_id = (select id from v where k = 'b')
           and chapter_id = 'PL.SCI.G10.C02' and not (reason ? 'final')),
          round(0.5 * (0.5 + 0.5 * ((select d from v where k = 'mon') - app.colombo_today()) / 30.0) * 100)::int,
          '50% accuracy: need = 0.5 * recency weight, x 100 questions');
select ok((select (reason->>'never_attempted')::bool from public.plan_items where plan_id = (select id from v where k = 'b')
           order by week_start, position limit 1), 'heaviest (never attempted) chapters come first');

-- replan after a week with no activity: a tight plan (4 weeks, 10 min/day: every study week full)
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1100000-0000-0000-0000-0000000000aa","role":"authenticated"}';
insert into v (k, id) select 'a3', public.build_plan((select d from v where k = 'mon') + 7 * 4, array['PL.SCI', 'PL.ICT'], 10, (select d from v where k = 'mon'));
reset role;
select is((select overflow_questions from public.plans where id = (select id from v where k = 'a3')) > 0, true,
          'a plan with too little time says by how much');
select app.replan_week((select id from v where k = 'a3'), (select d from v where k = 'mon') + 7);
select is((select sum(target_questions)::int from public.plan_items where plan_id = (select id from v where k = 'a3')
           and week_start = (select d from v where k = 'mon') + 7), floor(93 * 1.5)::int,
          'undone work is carried into the new week, capped at 150% of capacity');
select ok((select sum(carried_in) > 0 from public.plan_items where plan_id = (select id from v where k = 'a3')
           and week_start = (select d from v where k = 'mon') + 7), 'carried questions are recorded');
select is((select sum(done_questions)::int from public.plan_items where plan_id = (select id from v where k = 'a3')
           and week_start = (select d from v where k = 'mon')), 0, 'last week''s done counts are stored');
select app.replan_week((select id from v where k = 'a3'), (select d from v where k = 'mon') + 8);
select is((select sum(target_questions)::int from public.plan_items where plan_id = (select id from v where k = 'a3')
           and week_start = (select d from v where k = 'mon') + 7), floor(93 * 1.5)::int, 'carrying happens once per week');

-- drop and add back a chapter
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1100000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select public.plan_set_chapter('PL.ICT.G10.C04', false);
select is((select count(*)::int from public.plan_items where plan_id = (select id from v where k = 'a3') and chapter_id = 'PL.ICT.G10.C04'
           and week_start > app.monday(app.colombo_today())), 0, 'a dropped chapter leaves the later weeks');
select ok((public.my_plan()->>'behind_by') is not null and jsonb_array_length(public.my_plan()->'items') > 0, 'my_plan returns the plan with items');
select throws_ok($$select public.build_plan(current_date + 3, array['PL.SCI'], 20)$$, 'P0001', 'exam_too_soon', 'an exam under two weeks away is rejected');
select throws_ok($$select token from public.email_tokens$$, '42501', null, 'students cannot read unsubscribe tokens');
reset role;

set local role anon;
select is(public.unsubscribe_plan_email('00000000-0000-0000-0000-000000000000'), false, 'an unknown unsubscribe token does nothing');
reset role;

select * from finish();
rollback;
