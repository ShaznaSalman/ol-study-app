-- Stage 18: admin two-factor, sign-up kill switch, reports, and full account deletion.
begin;
create extension if not exists pgtap with schema extensions;
set local search_path = public, extensions;

select plan(12);

insert into auth.users (instance_id, id, aud, role, email) values
 ('00000000-0000-0000-0000-000000000000', 'a1800000-0000-0000-0000-0000000000aa', 'authenticated', 'authenticated', 'del@hd.test'),
 ('00000000-0000-0000-0000-000000000000', 'e1800000-0000-0000-0000-0000000000ee', 'authenticated', 'authenticated', 'adm@hd.test');
update public.profiles set role = 'admin' where user_id = 'e1800000-0000-0000-0000-0000000000ee';
insert into public.curricula values ('HD', 'Hardening test') on conflict do nothing;
insert into public.subjects (id, curriculum_id, code, name) values ('HD.SCI', 'HD', 'SCI', 'Science');
insert into public.grades (id, subject_id, label) values ('HD.SCI.G10', 'HD.SCI', 'Grade 10');
insert into public.chapters (id, grade_id, number, title, published) values ('HD_CH', 'HD.SCI.G10', 1, 'Hardening', true);
insert into public.questions (id, chapter_id, kind) values ('HD_Q1', 'HD_CH', 'mcq');

-- admin functions need a two-factor session
set local role authenticated;
set local request.jwt.claims = '{"sub":"e1800000-0000-0000-0000-0000000000ee","role":"authenticated","aal":"aal1"}';
select throws_ok($$select public.admin_teacher_requests()$$, 'P0001', 'mfa_required', 'an admin without two factors is refused');
reset role;
set local role authenticated;
set local request.jwt.claims = '{"sub":"e1800000-0000-0000-0000-0000000000ee","role":"authenticated","aal":"aal2"}';
select lives_ok($$select public.admin_teacher_requests()$$, 'with two factors it works');
reset role;

-- reports
set local role authenticated;
set local request.jwt.claims = '{"sub":"a1800000-0000-0000-0000-0000000000aa","role":"authenticated"}';
select lives_ok($$select public.report_question('HD_Q1', 'wrong_answer', 'Option B is right')$$, 'a student reports a question');
select lives_ok($$select public.report_question('HD_Q1', 'wrong_answer', 'again')$$, 'reporting twice is harmless');
select is((select count(*)::int from public.content_reports), 1, 'one open report per student and question');
select throws_ok($$select public.admin_content_reports()$$, 'P0001', 'not_admin', 'students cannot list reports');
reset role;

-- kill switch
set local role anon;
select is(public.signups_open(), true, 'sign-ups are open by default');
reset role;
update public.app_settings set value = 'false' where key = 'signups_enabled';
select throws_ok($$insert into auth.users (instance_id, id, aud, role, email) values
  ('00000000-0000-0000-0000-000000000000', gen_random_uuid(), 'authenticated', 'authenticated', 'late@hd.test')$$,
  'P0001', 'signups_disabled', 'with the kill switch on, new accounts are refused');
update public.app_settings set value = 'true' where key = 'signups_enabled';

-- full deletion: the student has rows in many tables; deleting the auth user leaves nothing behind
insert into public.sessions (id, user_id, mode, question_ids) values ('e1800000-0000-0000-0000-000000000001', 'a1800000-0000-0000-0000-0000000000aa', 'quick', array['HD_Q1']);
insert into public.attempts (session_id, user_id, question_id, is_correct, served_at) values
 ('e1800000-0000-0000-0000-000000000001', 'a1800000-0000-0000-0000-0000000000aa', 'HD_Q1', false, now() - interval '5 seconds');
insert into public.notifications (user_id, kind) values ('a1800000-0000-0000-0000-0000000000aa', 'badge');
insert into public.uploads (user_id, title, storage_path, size_bytes, mime_type)
  values ('a1800000-0000-0000-0000-0000000000aa', 'x', 'a1800000-0000-0000-0000-0000000000aa/11111111-1111-1111-1111-111111111111.pdf', 10, 'application/pdf');
select ok((select count(*) from public.review_queue where user_id = 'a1800000-0000-0000-0000-0000000000aa') = 1, 'the student has data (review queue from the wrong answer)');
insert into public.account_deletion_jobs (user_id) values ('a1800000-0000-0000-0000-0000000000aa');
set local role service_role;
select is(public.due_account_deletions()->0->>'email', 'del@hd.test', 'the deletion job lists the account to delete');
reset role;
delete from auth.users where id = 'a1800000-0000-0000-0000-0000000000aa';

create temp table leftovers as
  select format('%I.%I', c.table_schema, c.table_name) as tbl, c.column_name
  from information_schema.columns c
  where c.table_schema = 'public' and c.data_type = 'uuid'
    and c.column_name in ('user_id', 'teacher_id', 'decided_by')
    and exists (select 1 from information_schema.tables t where t.table_schema = c.table_schema and t.table_name = c.table_name and t.table_type = 'BASE TABLE');
create function pg_temp.count_refs(p uuid) returns int language plpgsql as $$
declare r record; n int := 0; k int;
begin
  for r in select * from leftovers where tbl <> 'public.account_deletion_jobs' loop
    execute format('select count(*) from %s where %I = $1', r.tbl, r.column_name) into k using p;
    n := n + k;
  end loop;
  return n;
end $$;
select is(pg_temp.count_refs('a1800000-0000-0000-0000-0000000000aa'), 0, 'after deletion no row in any table references the user');
select is((select count(*)::int from public.content_reports where user_id is null), 1, 'their report stays, anonymised (it is about content)');

select * from finish();
rollback;
