-- Stage 6: onboarding and handle helpers.
-- * profiles.subject_ids and onboarded_at.
-- * complete_onboarding(): sets grade, subjects, medium, exam year and the FIRST handle in one call.
--   The first handle does not start the 30-day change timer, so a typo at sign-up is not punished.
-- * handle_available() for the live check, suggest_handle() for the "suggest one" button.
-- * Closes a gap: clients could UPDATE profiles.handle directly and skip the banned-word list.
--   Handle, handle_changed_at and onboarded_at now change only through these functions.

alter table public.profiles
  add column subject_ids text[] not null default '{}',
  add column onboarded_at timestamptz null;
comment on column public.profiles.subject_ids is 'Subjects the student studies (subjects.id), chosen at onboarding.';
comment on column public.profiles.onboarded_at is 'When onboarding was completed; null sends the user to /onboarding.';

create or replace function app.protect_profile_columns() returns trigger
language plpgsql security invoker set search_path = '' as $$
begin
  if current_user in ('authenticated', 'anon') and app.current_role() <> 'admin'
     and (new.role is distinct from old.role or new.user_id is distinct from old.user_id
          or new.created_at is distinct from old.created_at or new.deleted_at is distinct from old.deleted_at
          or new.handle is distinct from old.handle or new.handle_changed_at is distinct from old.handle_changed_at
          or new.onboarded_at is distinct from old.onboarded_at) then
    raise exception 'use change_handle / complete_onboarding; role, handle and audit columns cannot be set directly'
      using errcode = '42501';
  end if;
  return new;
end;
$$;
comment on function app.protect_profile_columns() is
  'BEFORE UPDATE on profiles: clients cannot change role, user_id, handle, handle_changed_at, onboarded_at, created_at or deleted_at (admins may change role).';

create or replace function app.handle_problem(p_handle text, p_user uuid) returns text
language sql stable security definer set search_path = public, pg_temp as $$
  select case
    when p_handle is null or p_handle !~ '^[A-Z0-9]{5}$' then 'invalid_handle'
    when exists (select 1 from banned_handles b where position(b.word in p_handle) > 0) then 'handle_not_allowed'
    when exists (select 1 from profiles o where o.handle = p_handle and o.user_id <> p_user) then 'handle_taken'
  end
$$;
comment on function app.handle_problem(text, uuid) is 'Null when the handle is usable by this user, else invalid_handle / handle_not_allowed / handle_taken.';
revoke all on function app.handle_problem(text, uuid) from public;

create or replace function public.handle_available(p_handle text) returns text
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_uid uuid := app.signed_in_user();
begin
  return coalesce(app.handle_problem(p_handle, v_uid), 'ok');
end;
$$;
comment on function public.handle_available(text) is 'Live check for the handle field: ok, invalid_handle, handle_not_allowed or handle_taken.';

create or replace function public.suggest_handle() returns text
language plpgsql volatile security definer set search_path = public, pg_temp as $$
begin
  perform app.signed_in_user();
  return app.random_handle();
end;
$$;
comment on function public.suggest_handle() is 'A random free handle with no banned word and no look-alike characters.';

create or replace function public.complete_onboarding(
  p_grade_id text, p_subject_ids text[], p_medium text, p_exam_year int, p_handle text)
returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid  uuid := app.signed_in_user();
  v_year int  := extract(year from now() at time zone 'Asia/Colombo')::int;
  v_problem text;
begin
  if exists (select 1 from profiles where user_id = v_uid and onboarded_at is not null) then
    raise exception 'already_onboarded';
  end if;
  if p_grade_id is null or not exists (select 1 from grades where id = p_grade_id) then
    raise exception 'invalid_grade';
  end if;
  if p_subject_ids is null or cardinality(p_subject_ids) = 0
     or exists (select 1 from unnest(p_subject_ids) s where not exists (select 1 from subjects x where x.id = s)) then
    raise exception 'invalid_subjects';
  end if;
  if p_medium is null or p_medium not in ('en', 'si', 'ta') then
    raise exception 'invalid_medium';
  end if;
  if p_exam_year is null or p_exam_year not between v_year and v_year + 4 then
    raise exception 'invalid_exam_year';
  end if;
  v_problem := app.handle_problem(p_handle, v_uid);
  if v_problem is not null then
    raise exception '%', v_problem;
  end if;
  begin
    update profiles
       set grade_id = p_grade_id, subject_ids = p_subject_ids, medium = p_medium, exam_year = p_exam_year,
           handle = p_handle, onboarded_at = clock_timestamp()
     where user_id = v_uid;
  exception when unique_violation then
    raise exception 'handle_taken';
  end;
end;
$$;
comment on function public.complete_onboarding(text, text[], text, int, text) is
  'Finishes sign-up: grade, subjects, medium, exam year and first handle (does not start the 30-day handle timer).';

revoke all on function public.handle_available(text) from public, anon;
revoke all on function public.suggest_handle() from public, anon;
revoke all on function public.complete_onboarding(text, text[], text, int, text) from public, anon;
grant execute on function public.handle_available(text) to authenticated;
grant execute on function public.suggest_handle() to authenticated;
grant execute on function public.complete_onboarding(text, text[], text, int, text) to authenticated;
