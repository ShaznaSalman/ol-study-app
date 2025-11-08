-- Stage 6: onboarding, handle availability, and the direct-update loophole.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(18);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a6000000-0000-0000-0000-00000000000a', 'authenticated', 'authenticated', 'new@onb.test'),
 ('00000000-0000-0000-0000-000000000000', 'b6000000-0000-0000-0000-00000000000b', 'authenticated', 'authenticated', 'other@onb.test');
update public.profiles set handle = 'TAKEN' where user_id = 'b6000000-0000-0000-0000-00000000000b';
insert into public.curricula values ('O_CUR', 'Onboarding test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('O_CUR.SCI', 'O_CUR', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('O_CUR.SCI.G11', 'O_CUR.SCI', 'Grade 11');

set local role authenticated;
set local request.jwt.claims = '{"sub":"a6000000-0000-0000-0000-00000000000a","role":"authenticated"}';

select is((select onboarded_at from public.profiles where user_id = 'a6000000-0000-0000-0000-00000000000a'), null, 'a new user starts not onboarded');
select is(public.handle_available('TEST1'), 'ok', 'a free valid handle is available');
select is(public.handle_available('test1'), 'invalid_handle', 'lower case is invalid');
select is(public.handle_available('TAKEN'), 'handle_taken', 'a used handle is reported taken');
select is(public.handle_available('XSEXY'), 'handle_not_allowed', 'a banned word is reported');
select matches(public.suggest_handle(), '^[A-HJ-NP-Z2-9]{5}$', 'suggestions avoid look-alike characters');

select throws_ok($$update public.profiles set handle = 'XSEXY' where user_id = 'a6000000-0000-0000-0000-00000000000a'$$,
                 '42501', null, 'the handle cannot be changed by a direct update (would skip the banned list)');
select throws_ok($$update public.profiles set onboarded_at = now() where user_id = 'a6000000-0000-0000-0000-00000000000a'$$,
                 '42501', null, 'onboarding cannot be marked done by a direct update');
select lives_ok($$update public.profiles set leaderboard_opt_in = false where user_id = 'a6000000-0000-0000-0000-00000000000a'$$,
                'ordinary settings can still be updated directly');

select throws_ok($$select public.complete_onboarding('NOPE', '{O_CUR.SCI}', 'en', extract(year from now())::int + 1, 'TEST1')$$,
                 'P0001', 'invalid_grade', 'an unknown grade is rejected');
select throws_ok($$select public.complete_onboarding('O_CUR.SCI.G11', '{}', 'en', extract(year from now())::int + 1, 'TEST1')$$,
                 'P0001', 'invalid_subjects', 'at least one subject is required');
select throws_ok($$select public.complete_onboarding('O_CUR.SCI.G11', '{O_CUR.SCI}', 'fr', extract(year from now())::int + 1, 'TEST1')$$,
                 'P0001', 'invalid_medium', 'medium must be en, si or ta');
select throws_ok($$select public.complete_onboarding('O_CUR.SCI.G11', '{O_CUR.SCI}', 'en', 1999, 'TEST1')$$,
                 'P0001', 'invalid_exam_year', 'a past exam year is rejected');
select throws_ok($$select public.complete_onboarding('O_CUR.SCI.G11', '{O_CUR.SCI}', 'en', extract(year from now())::int + 1, 'TAKEN')$$,
                 'P0001', 'handle_taken', 'a taken handle is rejected at onboarding');
select lives_ok($$select public.complete_onboarding('O_CUR.SCI.G11', '{O_CUR.SCI}', 'si', extract(year from now())::int + 1, 'TEST1')$$,
                'valid onboarding succeeds');
select ok((select onboarded_at is not null and handle = 'TEST1' and handle_changed_at is null and medium = 'si'
           from public.profiles where user_id = 'a6000000-0000-0000-0000-00000000000a'),
          'onboarding sets the handle without starting the 30-day timer');
select lives_ok($$select public.change_handle('TEST2')$$, 'the first change after onboarding is allowed');
select throws_ok($$select public.complete_onboarding('O_CUR.SCI.G11', '{O_CUR.SCI}', 'en', extract(year from now())::int + 1, 'TEST3')$$,
                 'P0001', 'already_onboarded', 'onboarding cannot be repeated');
reset role;

select * from finish();
rollback;
