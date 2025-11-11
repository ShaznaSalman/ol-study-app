-- Stage 10: Paper I quotas and draw, timed answering, closing (submit, late submit, pg_cron job),
-- the too_fast flag, and speed statistics.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(31);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1000000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'a@tm.test'),
 ('00000000-0000-0000-0000-000000000000', 'b1000000-0000-0000-0000-0000000000bb', 'authenticated', 'authenticated', 'b@tm.test');
insert into public.curricula values ('T_CUR', 'Timed test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('T_CUR.SCI', 'T_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('T_CUR.SCI.G10', 'T_CUR.SCI', 'Grade 10'), ('T_CUR.SCI.G11', 'T_CUR.SCI', 'Grade 11');
insert into public.chapters (id, grade_id, number, title, published) values
 ('T1', 'T_CUR.SCI.G10', 1, 'One', true), ('T2', 'T_CUR.SCI.G10', 2, 'Two', true),
 ('T3', 'T_CUR.SCI.G10', 3, 'Three', true), ('T4', 'T_CUR.SCI.G10', 4, 'Draft', false);
insert into public.chapter_weights values ('T1', 2), ('T2', 1);           -- T3 has no row: weight 1
insert into public.questions (id, chapter_id, kind)
  select c || '_Q' || lpad(i::text, 2, '0'), c, 'mcq'
  from (values ('T1', 60), ('T2', 60), ('T3', 5), ('T4', 20)) v(c, n), generate_series(1, v.n) i;
insert into public.question_texts (question_id, medium, stem, options, explanation)
  select id, 'en', 'Stem ' || id, '["right","wrong","no","none"]', 'Because' from public.questions where chapter_id like 'T_';
insert into public.answer_keys (question_id, correct_index) select id, 0 from public.questions where chapter_id like 'T_';

-- quotas: 40 * 2/4 = 20, 10, 10 -> T3 capped at 5; the spare 5 go 2:1 -> 23, 12, 5
select is((select sum(quota)::int from app.paper1_quotas(array['T1','T2','T3'])), 40, 'quotas add up to 40');
select is((select quota from app.paper1_quotas(array['T1','T2','T3']) where chapter_id = 'T3'), 5, 'a chapter with 5 MCQs gives at most 5');
select is((select quota from app.paper1_quotas(array['T1','T2','T3']) where chapter_id = 'T1'), 23, 'weight 2 gets about twice weight 1');
select is((select quota from app.paper1_quotas(array['T1','T2','T3']) where chapter_id = 'T2'), 12, 'and the remainder goes to the largest fraction');
select is((select array_agg(quota order by chapter_id) from app.paper1_quotas(array['T2','T3'])), array[35, 5],
          'restricted to two chapters, still 40 when possible');

create temp table r (k text primary key, v jsonb);
grant all on r to authenticated;

set local role authenticated;
set local request.jwt.claims = '{"sub":"a1000000-0000-0000-0000-0000000000aa","role":"authenticated"}';
insert into r select 'p', public.start_timed_paper('T_CUR.SCI.G10');
select is(jsonb_array_length((select v->'questions' from r where k = 'p')), 40, 'Paper I has 40 questions');
select ok((select (v->>'ends_at')::timestamptz - (v->>'server_now')::timestamptz between interval '59 minutes 59 seconds' and interval '60 minutes'
           from r where k = 'p'), 'it ends 60 minutes after the server time it reports');
select is((select count(*)::int from r, jsonb_array_elements(v->'questions') q where k = 'p' and q->>'id' like 'T4%'), 0,
          'no questions from unpublished chapters');
select is((select count(*)::int from r, jsonb_array_elements(v->'questions') q where k = 'p' and q->>'id' like 'T3%'), 5,
          'the draw follows the quotas');
select ok(not (select v::text like '%correct_index%' or v::text like '%Because%' from r where k = 'p'), 'no answers or explanations are served');
insert into r select 'p2', public.start_timed_paper('T_CUR.SCI.G10', array['T2']);
select is((select count(*)::int from r, jsonb_array_elements(v->'questions') q where k = 'p2' and q->>'id' like 'T2%'), 40,
          'a paper can be restricted to chosen chapters');
select throws_ok($$select public.start_timed_paper('T_CUR.SCI.G11')$$, 'P0001', 'chapter_not_found', 'a grade with no published chapters is rejected');

-- answering: per-question time, changes allowed, no feedback
select is(public.mark_answer((select (v->>'session_id')::uuid from r where k = 'p'), (select v->'questions'->0->>'id' from r where k = 'p'), 1),
          '{"recorded": true}'::jsonb, 'timed answers give no feedback');
select is(public.mark_answer((select (v->>'session_id')::uuid from r where k = 'p'), (select v->'questions'->0->>'id' from r where k = 'p'), 0),
          '{"recorded": true}'::jsonb, 'an answer can be changed before submitting');
select public.mark_answer((select (v->>'session_id')::uuid from r where k = 'p'), (select v->'questions'->1->>'id' from r where k = 'p'), 1);
reset role;
select is((select count(*)::int from public.attempts where session_id = (select (v->>'session_id')::uuid from r where k = 'p')), 2,
          'a changed answer is one attempt, not two');
select is((select is_correct from public.attempts where question_id = (select v->'questions'->0->>'id' from r where k = 'p')
           and session_id = (select (v->>'session_id')::uuid from r where k = 'p')), true, 'and is marked by the latest choice');
select ok((select a2.served_at = a1.answered_at
           from public.attempts a1, public.attempts a2
           where a1.question_id = (select v->'questions'->0->>'id' from r where k = 'p')
             and a2.question_id = (select v->'questions'->1->>'id' from r where k = 'p')
             and a1.session_id = a2.session_id and a1.session_id = (select (v->>'session_id')::uuid from r where k = 'p')),
          'the second answer''s time runs from the first answer');

-- submitting: score out of 40, per-chapter counts add to 40
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1000000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select throws_ok(format($$select public.get_session_result(%L)$$, (select v->>'session_id' from r where k = 'p')),
                 'P0001', 'not_submitted', 'no result while the paper is open');
insert into r select 'res', public.submit_session((select (v->>'session_id')::uuid from r where k = 'p'));
select is((select (v->>'score')::int || '/' || (v->>'total') from r where k = 'res'), '1/40', 'unanswered questions count as wrong');
select is((select sum((c->>'total')::int)::int from r, jsonb_array_elements(v->'per_chapter') c where k = 'res'), 40,
          'per-chapter totals add up to 40');
select is((select sum((c->>'attempted')::int)::int from r, jsonb_array_elements(v->'per_chapter') c where k = 'res'), 2,
          'and per-chapter attempted counts the answers');
select is((select v->'per_question'->0->>'explanation' from r where k = 'res'), 'Because', 'explanations come after submitting');
reset role;

-- the too_fast rule on 40-answer timed papers (fixtures written as postgres)
create function pg_temp.fast_paper(p_id uuid, p_fast int, p_ends timestamptz) returns void language sql as $$
  insert into public.sessions (id, user_id, mode, question_ids, started_at, ends_at)
    values (p_id, 'b1000000-0000-0000-0000-0000000000bb', 'timed',
            (select array_agg(id order by id) from public.questions where chapter_id = 'T1' and id <= 'T1_Q40'),
            p_ends - interval '60 minutes', p_ends);
  insert into public.session_questions (session_id, question_id, position, served_at)
    select p_id, 'T1_Q' || lpad(i::text, 2, '0'), i, p_ends - interval '60 minutes' from generate_series(1, 40) i;
  insert into public.attempts (session_id, user_id, question_id, chosen_index, is_correct, served_at, answered_at)
    select p_id, 'b1000000-0000-0000-0000-0000000000bb', 'T1_Q' || lpad(i::text, 2, '0'), 0, true,
           p_ends - interval '50 minutes' + i * interval '1 minute',
           p_ends - interval '50 minutes' + i * interval '1 minute' + case when i <= p_fast then interval '2 seconds' else interval '20 seconds' end
    from generate_series(1, 40) i;
$$;
select pg_temp.fast_paper('f1000000-0000-0000-0000-000000000010', 10, clock_timestamp() + interval '5 minutes');
select pg_temp.fast_paper('f1000000-0000-0000-0000-000000000025', 25, clock_timestamp() + interval '5 minutes');
select pg_temp.fast_paper('f1000000-0000-0000-0000-0000000000c0', 25, clock_timestamp() - interval '1 minute');
select pg_temp.fast_paper('f1000000-0000-0000-0000-0000000000ad', 0, clock_timestamp() - interval '11 seconds');

set local role authenticated;
set local request.jwt.claims = '{"sub":"b1000000-0000-0000-0000-0000000000bb","role":"authenticated"}';
select is((public.submit_session('f1000000-0000-0000-0000-000000000010')->>'flagged')::bool, false, '40 answers, 10 under 3 s: not flagged');
select is((public.submit_session('f1000000-0000-0000-0000-000000000025')->>'flagged')::bool, true, '40 answers, 25 under 3 s: flagged');
reset role;
select is((select flag_reason from public.sessions where id = 'f1000000-0000-0000-0000-000000000025'), 'too_fast', 'with reason too_fast');

-- the pg_cron job closes expired papers and applies the same rule
select ok(app.close_expired_sessions() >= 1, 'close_expired_sessions closes papers past ends_at + 10 s');
select is((select flagged::text || ' ' || flag_reason || ' ' || auto_submitted::text from public.sessions where id = 'f1000000-0000-0000-0000-0000000000c0'),
          'true too_fast true', 'an expired paper is auto-submitted and flagged by the job');

-- a late submit returns the auto-submitted result (closed at ends_at)
update public.sessions set submitted_at = null, auto_submitted = false where id = 'f1000000-0000-0000-0000-0000000000ad';
set local role authenticated;
set local request.jwt.claims = '{"sub":"b1000000-0000-0000-0000-0000000000bb","role":"authenticated"}';
select ok((select (x->>'auto_submitted')::bool and (x->>'submitted_at')::timestamptz = (x->>'ends_at')::timestamptz
           from (select public.submit_session('f1000000-0000-0000-0000-0000000000ad') x) y),
          'submitting after ends_at + 10 s gives the result auto-submitted at ends_at');

-- speed statistics: own rows only
select is((select n from public.user_recent_speed where chapter_id is null), 50, 'the last-50 view stops at 50 answers');
select ok((select median_time_ms from public.user_speed_stats where chapter_id is null and window_days = 7) is not null,
          'user_speed_stats has an overall 7-day row');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1000000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select is((select count(*)::int from public.user_recent_speed where user_id = 'b1000000-0000-0000-0000-0000000000bb'), 0,
          'another student''s speed is not visible');
reset role;

select * from finish();
rollback;
