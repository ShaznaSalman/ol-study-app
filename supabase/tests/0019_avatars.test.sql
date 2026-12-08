-- Avatars: a short code of part numbers, set by the student on their own row, shown beside the handle.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(7);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1900000-0000-0000-0000-0000000000a1', 'authenticated', 'authenticated', 'av1@av.test'),
 ('00000000-0000-0000-0000-000000000000', 'a1900000-0000-0000-0000-0000000000a2', 'authenticated', 'authenticated', 'av2@av.test');

select has_column('public', 'profiles', 'avatar', 'profiles has an avatar column');
select is((select avatar from public.profiles where user_id = 'a1900000-0000-0000-0000-0000000000a1'), null,
          'a new profile has no avatar (the app draws one from the handle)');
select has_column('public', 'public_profiles', 'avatar', 'class lists can show the avatar');

set local role authenticated;
set local request.jwt.claims = '{"sub":"a1900000-0000-0000-0000-0000000000a1","role":"authenticated"}';
select lives_ok($$update public.profiles set avatar = '2a31004120' where user_id = 'a1900000-0000-0000-0000-0000000000a1'$$,
                'a student can set their own avatar');
select throws_ok($$update public.profiles set avatar = '<script>' where user_id = 'a1900000-0000-0000-0000-0000000000a1'$$,
                 '23514', null, 'an avatar that is not a part code is refused');
select throws_ok($$update public.profiles set avatar = repeat('a', 40) where user_id = 'a1900000-0000-0000-0000-0000000000a1'$$,
                 '23514', null, 'an overlong avatar is refused');
update public.profiles set avatar = '0000000000' where user_id = 'a1900000-0000-0000-0000-0000000000a2';
reset role;
select is((select avatar from public.profiles where user_id = 'a1900000-0000-0000-0000-0000000000a2'), null,
          'nobody can set another student''s avatar');

select * from finish();
rollback;
