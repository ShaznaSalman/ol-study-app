-- Stage 18 (migration 0016): abuse controls, admin two-factor, account deletion support.

-- ---------------------------------------------------------------------------------------------
-- Admins must have signed in with two factors (TOTP) for admin functions.
-- ---------------------------------------------------------------------------------------------
create or replace function app.require_admin() returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if app.current_role() <> 'admin' then raise exception 'not_admin'; end if;
  if coalesce((select (value #>> '{}')::boolean from app_settings where key = 'admin_requires_mfa'), true)
     and coalesce(current_setting('request.jwt.claims', true)::jsonb ->> 'aal', 'aal1') <> 'aal2' then
    raise exception 'mfa_required';
  end if;
end;
$$;
comment on function app.require_admin() is 'Admin role AND a two-factor session (JWT aal = aal2), unless app_settings.admin_requires_mfa is false.';
revoke all on function app.require_admin() from public, anon, authenticated;
insert into public.app_settings values ('admin_requires_mfa', 'true'::jsonb), ('signups_enabled', 'true'::jsonb)
on conflict (key) do nothing;

-- stage 14 admin functions now also require two factors
create or replace function public.admin_teacher_requests() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform app.require_admin();
  return coalesce((select jsonb_agg(jsonb_build_object('id', r.id, 'handle', p.handle, 'email', u.email, 'school', r.school,
                                                       'note', r.note, 'created_at', r.created_at) order by r.created_at)
                   from teacher_requests r join profiles p on p.user_id = r.user_id join auth.users u on u.id = r.user_id
                   where r.status = 'pending'), '[]'::jsonb);
end;
$$;

create or replace function public.decide_teacher_request(p_request_id uuid, p_approve boolean) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare r teacher_requests%rowtype;
begin
  perform app.require_admin();
  select * into r from teacher_requests where id = p_request_id and status = 'pending' for update;
  if not found then raise exception 'not_found'; end if;
  update teacher_requests set status = case when p_approve then 'approved' else 'rejected' end,
         decided_at = now(), decided_by = app.signed_in_user() where id = p_request_id;
  if p_approve then
    update profiles set role = 'teacher' where user_id = r.user_id and role = 'student';
    insert into notifications (user_id, kind, payload) values (r.user_id, 'teacher_approved', '{}'::jsonb);
  end if;
end;
$$;

create or replace function public.admin_set_teacher(p_email text, p_teacher boolean default true) returns text
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_uid uuid; v_handle text;
begin
  perform app.require_admin();
  select u.id into v_uid from auth.users u where lower(u.email) = lower(btrim(p_email));
  if v_uid is null then raise exception 'not_found'; end if;
  update profiles set role = case when p_teacher then 'teacher' else 'student' end
   where user_id = v_uid and role <> 'admin' and deleted_at is null
  returning handle into v_handle;
  if v_handle is null then raise exception 'not_found'; end if;
  return v_handle;
end;
$$;

-- ---------------------------------------------------------------------------------------------
-- Kill switch: sign-ups can be paused without touching the auth settings
-- ---------------------------------------------------------------------------------------------
create or replace function app.handle_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if not coalesce((select (s.value #>> '{}')::boolean from public.app_settings s where s.key = 'signups_enabled'), true) then
    raise exception 'signups_disabled';
  end if;
  insert into public.profiles (user_id, handle) values (new.id, app.random_handle());
  return new;
end;
$$;
comment on function app.handle_new_user() is 'AFTER INSERT on auth.users: refuses new accounts while app_settings.signups_enabled is false, else creates the profile.';

create or replace function public.signups_open() returns boolean
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select (value #>> '{}')::boolean from app_settings where key = 'signups_enabled'), true)
$$;
revoke all on function public.signups_open() from public;
grant execute on function public.signups_open() to anon, authenticated;

-- ---------------------------------------------------------------------------------------------
-- Report a question (any signed-in user); admins review
-- ---------------------------------------------------------------------------------------------
create table public.content_reports (
  id          bigint generated always as identity primary key,
  user_id     uuid null references public.profiles(user_id) on delete set null,
  question_id text not null references public.questions(id) on delete cascade,
  reason      text not null check (reason in ('wrong_answer', 'typo', 'unclear', 'offensive', 'other')),
  note        text not null default '' check (length(note) <= 500),
  status      text not null default 'open' check (status in ('open', 'resolved')),
  created_at  timestamptz not null default now(),
  resolved_at timestamptz null
);
create unique index content_reports_once on public.content_reports (user_id, question_id) where status = 'open';
comment on table public.content_reports is 'Problems students report with a question, for admin review.';
alter table public.content_reports enable row level security;
create policy content_reports_read on public.content_reports for select to authenticated
  using (user_id = (select auth.uid()) or (select app.current_role()) = 'admin');
revoke all on public.content_reports from anon;
grant select on public.content_reports to authenticated;

create or replace function public.report_question(p_question_id text, p_reason text, p_note text default '') returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from questions where id = p_question_id) then raise exception 'not_found'; end if;
  if (select count(*) from content_reports where user_id = app.signed_in_user() and created_at > now() - interval '1 day') >= 20 then
    raise exception 'rate_limited';
  end if;
  insert into content_reports (user_id, question_id, reason, note)
  values (app.signed_in_user(), p_question_id, p_reason, left(btrim(coalesce(p_note, '')), 500))
  on conflict do nothing;
end;
$$;

create or replace function public.admin_content_reports() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform app.require_admin();
  return coalesce((select jsonb_agg(jsonb_build_object('id', r.id, 'question_id', r.question_id, 'reason', r.reason, 'note', r.note,
                                                       'stem', t.stem, 'created_at', r.created_at) order by r.created_at)
                   from content_reports r left join question_texts t on t.question_id = r.question_id and t.medium = 'en'
                   where r.status = 'open'), '[]'::jsonb);
end;
$$;

create or replace function public.resolve_content_report(p_id bigint) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform app.require_admin();
  update content_reports set status = 'resolved', resolved_at = now() where id = p_id;
end;
$$;

revoke all on function public.report_question(text, text, text), public.admin_content_reports(), public.resolve_content_report(bigint) from public, anon;
grant execute on function public.report_question(text, text, text), public.admin_content_reports(), public.resolve_content_report(bigint) to authenticated;

-- ---------------------------------------------------------------------------------------------
-- Account deletion queue (service role): due jobs, and marking them done
-- ---------------------------------------------------------------------------------------------
create or replace function public.due_account_deletions() returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(jsonb_agg(jsonb_build_object('user_id', j.user_id, 'email', u.email) order by j.requested_at), '[]'::jsonb)
  from account_deletion_jobs j left join auth.users u on u.id = j.user_id
  where j.done_at is null and j.process_after <= now()
$$;
create or replace function public.finish_account_deletion(p_user_id uuid, p_error text default null) returns void
language sql security definer set search_path = public, pg_temp as $$
  update account_deletion_jobs set done_at = case when p_error is null then now() end, error = p_error where user_id = p_user_id
$$;
revoke all on function public.due_account_deletions(), public.finish_account_deletion(uuid, text) from public, anon, authenticated;
grant execute on function public.due_account_deletions(), public.finish_account_deletion(uuid, text) to service_role;
