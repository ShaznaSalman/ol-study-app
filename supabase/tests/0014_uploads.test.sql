-- Stage 15: uploads quota, paths, client limits, storage privacy.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(13);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1500000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'a@up.test'),
 ('00000000-0000-0000-0000-000000000000', 'b1500000-0000-0000-0000-0000000000bb', 'authenticated', 'authenticated', 'b@up.test');
insert into storage.objects (bucket_id, name) values
 ('uploads', 'a1500000-0000-0000-0000-0000000000aa/11111111-1111-1111-1111-111111111111.pdf'),
 ('uploads', 'b1500000-0000-0000-0000-0000000000bb/22222222-2222-2222-2222-222222222222.pdf');

set local role authenticated;
set local request.jwt.claims = '{"sub":"a1500000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select lives_ok($$insert into public.uploads (user_id, title, storage_path, size_bytes, mime_type, status)
  values ('a1500000-0000-0000-0000-0000000000aa', 'Notes', 'a1500000-0000-0000-0000-0000000000aa/11111111-1111-1111-1111-111111111111.pdf',
          26214300, 'application/pdf', 'ok'),
         ('a1500000-0000-0000-0000-0000000000aa', 'Book 1', 'a1500000-0000-0000-0000-0000000000aa/11111111-1111-1111-1111-111111111112.pdf',
          26214400, 'application/pdf', 'ok'),
         ('a1500000-0000-0000-0000-0000000000aa', 'Book 2', 'a1500000-0000-0000-0000-0000000000aa/11111111-1111-1111-1111-111111111113.pdf',
          26214400, 'application/pdf', 'ok'),
         ('a1500000-0000-0000-0000-0000000000aa', 'Book 3', 'a1500000-0000-0000-0000-0000000000aa/11111111-1111-1111-1111-111111111114.pdf',
          26214400, 'application/pdf', 'ok')$$, 'a student records uploads under their own prefix');
select is((select status from public.uploads where title = 'Notes'), 'pending', 'a client cannot mark its own file as checked');
select is((public.my_upload_usage()->>'remaining')::bigint, 100::bigint, 'usage shows the bytes left');
select throws_ok($$insert into public.uploads (user_id, title, storage_path, size_bytes, mime_type)
  values ('a1500000-0000-0000-0000-0000000000aa', 'Big', 'a1500000-0000-0000-0000-0000000000aa/33333333-3333-3333-3333-333333333333.pdf', 101, 'application/pdf')$$,
  'P0001', 'quota_exceeded', 'one byte over the quota is refused');
select lives_ok($$insert into public.uploads (user_id, title, storage_path, size_bytes, mime_type)
  values ('a1500000-0000-0000-0000-0000000000aa', 'Fits', 'a1500000-0000-0000-0000-0000000000aa/44444444-4444-4444-4444-444444444444.png', 100, 'image/png')$$,
  'exactly the remaining bytes fit');
select throws_ok($$insert into public.uploads (user_id, title, storage_path, size_bytes, mime_type)
  values ('a1500000-0000-0000-0000-0000000000aa', 'Elsewhere', 'b1500000-0000-0000-0000-0000000000bb/55555555-5555-5555-5555-555555555555.pdf', 1, 'application/pdf')$$,
  'P0001', 'invalid_path', 'a path under someone else''s prefix is refused');
select throws_ok($$insert into public.uploads (user_id, title, storage_path, size_bytes, mime_type)
  values ('a1500000-0000-0000-0000-0000000000aa', 'Script', 'a1500000-0000-0000-0000-0000000000aa/66666666-6666-6666-6666-666666666666.pdf', 1, 'text/plain')$$,
  'P0001', 'invalid_type', 'only PDF, JPEG, PNG and WebP');
select lives_ok($$update public.uploads set title = 'Chemistry notes', subject_id = null where title = 'Notes'$$, 'renaming is allowed');
select throws_ok($$update public.uploads set size_bytes = 1 where title = 'Chemistry notes'$$, 'P0001', 'not_allowed',
                 'shrinking the recorded size to cheat the quota is refused');
select throws_ok($$update public.uploads set status = 'ok' where title = 'Chemistry notes'$$, 'P0001', 'not_allowed',
                 'marking a file as checked is refused');
select is((select count(*)::int from storage.objects where bucket_id = 'uploads' and name like 'b1500000%'), 0,
          'B''s files under uploads/<B>/ are invisible to A');
reset role;

set local role authenticated;
set local request.jwt.claims = '{"sub":"b1500000-0000-0000-0000-0000000000bb","role":"authenticated"}';
select is((select count(*)::int from public.uploads), 0, 'B cannot list A''s uploads');
select is((select count(*)::int from storage.objects where bucket_id = 'uploads' and name like 'a1500000%'), 0,
          'or read A''s objects');
reset role;

select * from finish();
rollback;
