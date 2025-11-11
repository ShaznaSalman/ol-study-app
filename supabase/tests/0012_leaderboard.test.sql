-- Stage 12: weekly leaderboard scoring, exclusions, privacy, timezone, badges.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(22);

insert into public.curricula values ('LB', 'Leaderboard test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('LB.SCI', 'LB', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('LB.SCI.G10', 'LB.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values ('LB_CH', 'LB.SCI.G10', 1, 'Board', true);
insert into public.questions (id, chapter_id, kind) select 'LB_Q' || lpad(i::text, 3, '0'), 'LB_CH', 'mcq' from generate_series(1, 150) i;

-- users: u1..u5 named, f1..f6 fillers, all in grade LB.SCI.G10
create temp table who (k text primary key, id uuid, handle text);
insert into who values
 ('u1', 'a1200000-0000-0000-0000-000000000001', 'LBUA1'), ('u2', 'a1200000-0000-0000-0000-000000000002', 'LBUA2'),
 ('u3', 'a1200000-0000-0000-0000-000000000003', 'LBUA3'), ('u4', 'a1200000-0000-0000-0000-000000000004', 'LBUA4'),
 ('u5', 'a1200000-0000-0000-0000-000000000005', 'LBUA5'), ('u6', 'a1200000-0000-0000-0000-000000000006', 'LBUA6');
insert into who select 'f' || i, ('a1200000-0000-0000-0000-0000000001' || lpad(i::text, 2, '0'))::uuid, 'LBF' || lpad(i::text, 2, '0') from generate_series(1, 6) i;
insert into auth.users (instance_id, id, aud, role, email)
  select '00000000-0000-0000-0000-000000000000', id, 'authenticated', 'authenticated', k || '@lb.test' from who;
update public.profiles p set handle = w.handle, grade_id = 'LB.SCI.G10' from who w where w.id = p.user_id;
grant select on who to authenticated;

-- answers: (user, session, n answered, n correct, first question number, flagged?, mode, at)
create function pg_temp.answer(p_user text, p_n int, p_correct int, p_first int, p_flagged boolean default false,
                               p_mode text default 'quick', p_at timestamptz default now()) returns void language plpgsql as $$
declare v_s uuid := gen_random_uuid(); v_u uuid := (select id from who where k = p_user);
begin
  insert into public.sessions (id, user_id, mode, question_ids, started_at, flagged, flag_reason)
    values (v_s, v_u, p_mode, array['x'], p_at - interval '1 hour', p_flagged, case when p_flagged then 'too_fast' end);
  insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
    select v_s, v_u, 'LB_Q' || lpad((p_first + i - 1)::text, 3, '0'), i <= p_correct, p_at - interval '10 seconds' - i * interval '1 second', p_at - i * interval '1 second'
    from generate_series(1, p_n) i;
end $$;

select pg_temp.answer('u1', 100, 50, 1);                       -- 50 * 0.5 = 25
select pg_temp.answer('u2', 60, 48, 1);                        -- 48 * 0.8 = 38.4
select pg_temp.answer('u3', 15, 15, 1);                        -- under 20: not ranked
select pg_temp.answer('u4', 30, 30, 1, true);                  -- flagged: ignored
select pg_temp.answer('u4', 20, 10, 31);                       -- -> 10 * 0.5 = 5
select pg_temp.answer('u5', 1, 1, 1, false, 'quick', now() - interval '20 days');   -- Q001 right, weeks ago
select pg_temp.answer('u5', 21, 11, 1);                        -- Q001 again (not a first attempt) + 20 new, 10 right
select pg_temp.answer('u5', 10, 10, 60, false, 'review');      -- review sessions never score
select pg_temp.answer('f' || i, 20, 20 - i, 1) from generate_series(1, 6) i;
select app.refresh_leaderboard();

create temp table lb as select * from app.leaderboard_rows(app.monday(app.colombo_today())) where scope_kind = 'grade';
grant select on lb to authenticated;
select is((select points from lb where user_id = (select id from who where k = 'u1')), 25.00, '100 answered, 50 correct -> 25 points');
select is((select points from lb where user_id = (select id from who where k = 'u2')), 38.40, '60 answered, 48 correct -> 38.4 points');
select is((select rank from lb where user_id = (select id from who where k = 'u3')), null, '15 answered -> not ranked');
select is((select answered || '/' || points from lb where user_id = (select id from who where k = 'u4')), '20/5.00',
          'attempts in a flagged session change neither points nor accuracy');
select is((select answered || '/' || correct from lb where user_id = (select id from who where k = 'u5')), '20/10',
          'a second attempt at a question answered before adds nothing; review sessions never score');
select is((select rank from lb where user_id = (select id from who where k = 'u2')), 1, 'the highest points rank first');

-- timezone: Sunday 23:30 Colombo counts for that week, Monday 00:10 for the next
create temp table wk as select app.monday(app.colombo_today()) - 14 as w;
select pg_temp.answer('u6', 20, 20, 1, false, 'quick', (((select w from wk) + 6) + time '23:30') at time zone 'Asia/Colombo');
select pg_temp.answer('u6', 20, 20, 21, false, 'quick', (((select w from wk) + 7) + time '00:10') at time zone 'Asia/Colombo' + interval '25 seconds');
select is((select answered from app.leaderboard_rows((select w from wk)) where user_id = (select id from who where k = 'u6') and scope_kind = 'grade'), 20,
          'an answer at Sunday 23:30 (Colombo) counts for that week');
select is((select answered from app.leaderboard_rows((select w from wk) + 7) where user_id = (select id from who where k = 'u6') and scope_kind = 'grade'), 20,
          'an answer at Monday 00:10 counts for the next week');

-- privacy: only handles, never user_id, never opted-out players
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1200000-0000-0000-0000-000000000001","role":"authenticated"}';
create temp table r (k text primary key, v jsonb);
insert into r select 'g', public.my_leaderboard('grade');
select is((select (v->>'enough_players')::bool from r where k = 'g'), true, 'grade board with 10 or more ranked players is shown');
select ok(not jsonb_path_exists((select v from r where k = 'g'), '$.**.user_id'), 'my_leaderboard never returns user_id');
select is((select v->'top'->0->>'handle' from r where k = 'g'), 'LBUA2', 'the top row is the best handle');
select is((select (v->'me'->>'rank')::int from r where k = 'g'), (select rank from lb where user_id = 'a1200000-0000-0000-0000-000000000001'), 'and the caller''s own rank');
select throws_ok($$select * from public.leaderboard_week$$, '42501', null, 'clients cannot read the view directly');
select throws_ok($$select * from public.leaderboard_history$$, '42501', null, 'or the history');
reset role;

update public.profiles set leaderboard_opt_in = false where user_id = (select id from who where k = 'u2');
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1200000-0000-0000-0000-000000000001","role":"authenticated"}';
select ok(not (public.my_leaderboard('grade')::text like '%LBUA2%'), 'an opted-out player disappears at once');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1200000-0000-0000-0000-000000000002","role":"authenticated"}';
insert into r select 'u2', public.my_leaderboard('grade');
select is((select v->'me'->>'rank' from r where k = 'u2'), null, 'an opted-out caller is not ranked on the board');
select is((select (v->>'private_rank')::int from r where k = 'u2'), 1, 'but still sees their private rank');
reset role;

-- small grade boards are hidden; class boards
delete from public.profiles where false;
update public.profiles set grade_id = null where user_id in (select id from who where k like 'f%');
select app.refresh_leaderboard();
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1200000-0000-0000-0000-000000000001","role":"authenticated"}';
select is((public.my_leaderboard('grade')->>'enough_players')::bool, false, 'a grade with under 10 ranked players shows "not enough players"');
select is(jsonb_array_length(public.my_leaderboard('grade')->'top'), 0, 'and no rows');
select throws_ok($$select public.my_leaderboard('class', 'e1200000-0000-0000-0000-000000000001')$$, 'P0001', 'not_in_class',
                 'a class the caller is not in is refused');
reset role;

-- badges
select is((select count(*)::int from public.user_badges where user_id = (select id from who where k = 'u1') and badge = 'first_100'), 1,
          '100 answers earn First 100');
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1200000-0000-0000-0000-000000000002","role":"authenticated"}';
select is((select count(*)::int from public.user_badges where user_id = (select id from who where k = 'u1')), 0, 'badges are private');
reset role;

select * from finish();
rollback;
