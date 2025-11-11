-- Stage 15 (migration 0014): student uploads (own books and notes).
--
-- Files go straight from the browser to Storage at uploads/<user_id>/<uuid>.<ext> with a signed
-- upload URL; the row is then inserted with the student's own session (RLS). The database enforces
-- the quota and the path, and blocks clients from editing anything but title and subject. The
-- content service checks each new file's first bytes (PDF, JPEG, PNG, WebP), deletes anything else
-- and marks the row rejected with a reason, and nightly reconciles rows and objects.

create table public.app_settings (
  key   text primary key,
  value jsonb not null
);
comment on table public.app_settings is 'Operational settings (e.g. upload_quota_bytes). Readable by signed-in users; admin writes.';
alter table public.app_settings enable row level security;
create policy app_settings_read on public.app_settings for select to authenticated using (true);
create policy app_settings_admin on public.app_settings for all to authenticated
  using ((select app.current_role()) = 'admin') with check ((select app.current_role()) = 'admin');
revoke all on public.app_settings from anon;
grant select, insert, update, delete on public.app_settings to authenticated;
insert into public.app_settings values ('upload_quota_bytes', '104857600'::jsonb);   -- 100 MB

alter table public.uploads
  add column status       text not null default 'pending' check (status in ('pending', 'ok', 'rejected')),
  add column reject_reason text null,
  add column thumb_path   text null,
  add column checked_at   timestamptz null,
  add column updated_at   timestamptz not null default now();
comment on column public.uploads.status is 'pending until the content service has checked the file''s bytes; rejected files are deleted from Storage.';
comment on column public.uploads.thumb_path is 'Client-made thumbnail next to the file, under the same user prefix.';
create index uploads_user on public.uploads (user_id, created_at desc);
create index uploads_pending on public.uploads (created_at) where status = 'pending';

create or replace function app.upload_quota() returns bigint
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce((select (value #>> '{}')::bigint from app_settings where key = 'upload_quota_bytes'), 104857600)
$$;

create or replace function app.uploads_guard() returns trigger
language plpgsql security invoker set search_path = '' as $$
declare v_used bigint;
begin
  -- the service role (content service) and admins may change anything
  if current_user not in ('authenticated', 'anon') or app.current_role() = 'admin' then
    new.updated_at := now();
    return new;
  end if;
  if tg_op = 'INSERT' then
    if new.storage_path !~ ('^' || new.user_id::text || '/[0-9a-f-]{36}\.(pdf|jpg|png|webp)$') then
      raise exception 'invalid_path';
    end if;
    if new.mime_type not in ('application/pdf', 'image/jpeg', 'image/png', 'image/webp') then
      raise exception 'invalid_type';
    end if;
    if new.thumb_path is not null and new.thumb_path <> regexp_replace(new.storage_path, '\.[a-z]+$', '.thumb.webp') then
      raise exception 'invalid_path';
    end if;
    select coalesce(sum(size_bytes), 0) into v_used from public.uploads
    where user_id = new.user_id and status <> 'rejected';
    if v_used + new.size_bytes > app.upload_quota() then
      raise exception 'quota_exceeded' using detail = 'remaining=' || greatest(0, app.upload_quota() - v_used);
    end if;
    new.status := 'pending';
    new.reject_reason := null;
    new.checked_at := null;
  else
    -- clients may rename and move between subjects only
    if new.user_id is distinct from old.user_id or new.storage_path is distinct from old.storage_path
       or new.size_bytes is distinct from old.size_bytes or new.mime_type is distinct from old.mime_type
       or new.status is distinct from old.status or new.reject_reason is distinct from old.reject_reason
       or new.thumb_path is distinct from old.thumb_path or new.checked_at is distinct from old.checked_at
       or new.created_at is distinct from old.created_at then
      raise exception 'not_allowed';
    end if;
  end if;
  new.updated_at := now();
  return new;
end;
$$;
comment on function app.uploads_guard() is 'Clients: path must be <own id>/<uuid>.<ext>, type PDF/JPEG/PNG/WebP, within quota, status forced to pending; only title/subject may change later.';
create trigger uploads_guard before insert or update on public.uploads
  for each row execute function app.uploads_guard();

create or replace function public.my_upload_usage() returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('used', coalesce(sum(size_bytes), 0), 'quota', app.upload_quota(),
                            'remaining', greatest(0, app.upload_quota() - coalesce(sum(size_bytes), 0)),
                            'max_file', 26214400)
  from uploads where user_id = app.signed_in_user() and status <> 'rejected'
$$;
comment on function public.my_upload_usage() is 'The caller''s storage use against the quota (rejected files do not count).';
revoke all on function public.my_upload_usage() from public, anon;
grant execute on function public.my_upload_usage() to authenticated;

-- Bucket limits where the Storage schema has them (Supabase); config.toml sets them locally.
do $$
begin
  if exists (select 1 from information_schema.columns where table_schema = 'storage' and table_name = 'buckets'
             and column_name = 'allowed_mime_types') then
    execute $q$update storage.buckets set file_size_limit = 26214400,
               allowed_mime_types = array['application/pdf', 'image/jpeg', 'image/png', 'image/webp']
             where id = 'uploads'$q$;
  end if;
end;
$$;
