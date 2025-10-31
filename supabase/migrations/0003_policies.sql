-- Stage 3: row-level security policies.
-- Anything not granted by a policy below is denied. Every policy carries a comment naming its row of
-- the stage 3 policy matrix. auth.uid() is always wrapped as (select auth.uid()) so Postgres evaluates
-- it once per statement instead of once per row.

-- =============================================================================================
-- Documented helpers. These are the ONLY functions policies may call that read tables without RLS.
-- They are SECURITY DEFINER, STABLE, have an empty search_path, and return booleans or a role name.
-- =============================================================================================

grant usage on schema app to anon, authenticated;
revoke execute on all functions in schema app from public;

create or replace function app.current_role() returns text
language sql stable security definer set search_path = '' as $$
  select coalesce(
    (select p.role from public.profiles p where p.user_id = (select auth.uid()) and p.deleted_at is null),
    'anon')
$$;
comment on function app.current_role() is 'Role (student/teacher/admin) of the signed-in user, or anon. Used by policies.';

create or replace function app.is_class_member(p_class uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.class_members m where m.class_id = p_class and m.user_id = (select auth.uid()))
$$;
comment on function app.is_class_member(uuid) is 'True when the signed-in user is a member of the class. Avoids classes/class_members policy recursion.';

create or replace function app.is_class_teacher(p_class uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.classes c where c.id = p_class and c.teacher_id = (select auth.uid()))
$$;
comment on function app.is_class_teacher(uuid) is 'True when the signed-in user owns (teaches) the class.';

create or replace function app.is_teacher_of(p_student uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1 from public.classes c join public.class_members m on m.class_id = c.id
    where c.teacher_id = (select auth.uid()) and m.user_id = p_student)
$$;
comment on function app.is_teacher_of(uuid) is 'True when the signed-in user teaches a class that the given user belongs to.';

grant execute on function app.current_role(), app.is_class_member(uuid), app.is_class_teacher(uuid),
  app.is_teacher_of(uuid) to anon, authenticated;

-- =============================================================================================
-- Content tables: read published content; admin writes.
-- =============================================================================================

-- Matrix row "content: select any authenticated user" (no chapter to check on these three).
create policy curricula_read on public.curricula for select to authenticated using (true);
comment on policy curricula_read on public.curricula is 'Matrix: content select - any authenticated user.';
create policy subjects_read on public.subjects for select to authenticated using (true);
comment on policy subjects_read on public.subjects is 'Matrix: content select - any authenticated user.';
create policy grades_read on public.grades for select to authenticated using (true);
comment on policy grades_read on public.grades is 'Matrix: content select - any authenticated user.';

create policy chapters_read on public.chapters for select to authenticated
  using (published or (select app.current_role()) = 'admin');
comment on policy chapters_read on public.chapters is 'Matrix: content select - published chapters only (admin sees all).';

create policy topics_read on public.topics for select to authenticated
  using (exists (select 1 from public.chapters c where c.id = chapter_id));
comment on policy topics_read on public.topics is 'Matrix: content select - only when the chapter is visible (chapters policy applies inside).';

create policy questions_read on public.questions for select to authenticated
  using ((active or (select app.current_role()) = 'admin') and exists (select 1 from public.chapters c where c.id = chapter_id));
comment on policy questions_read on public.questions is 'Matrix: content select - active questions of published chapters (admin sees all).';

create policy question_texts_read on public.question_texts for select to authenticated
  using (exists (select 1 from public.questions q where q.id = question_id));
comment on policy question_texts_read on public.question_texts is 'Matrix: content select - only when the question is visible.';

create policy notes_read on public.notes for select to authenticated
  using (exists (select 1 from public.chapters c where c.id = chapter_id));
comment on policy notes_read on public.notes is 'Matrix: content select - published chapters only.';
create policy activities_read on public.activities for select to authenticated
  using (exists (select 1 from public.chapters c where c.id = chapter_id));
comment on policy activities_read on public.activities is 'Matrix: content select - published chapters only.';
create policy practicals_read on public.practicals for select to authenticated
  using (exists (select 1 from public.chapters c where c.id = chapter_id));
comment on policy practicals_read on public.practicals is 'Matrix: content select - published chapters only.';
create policy papers_read on public.papers for select to authenticated
  using (chapter_id is null or exists (select 1 from public.chapters c where c.id = chapter_id));
comment on policy papers_read on public.papers is 'Matrix: content select - whole-syllabus papers, or papers of published chapters.';

do $$
declare t text;
begin
  foreach t in array array['curricula','subjects','grades','chapters','topics','questions','question_texts',
                           'notes','activities','practicals','papers'] loop
    execute format($f$create policy %I on public.%I for all to authenticated
                      using ((select app.current_role()) = 'admin')
                      with check ((select app.current_role()) = 'admin')$f$, t || '_admin_write', t);
    execute format($f$comment on policy %I on public.%I is 'Matrix: content insert/update/delete - admin only.'$f$, t || '_admin_write', t);
  end loop;
end;
$$;

-- answer_keys: deliberately NO policies. Clients can never read or write it; only the import
-- service (service role) writes it and only SECURITY DEFINER functions (stage 4) read it.
comment on table public.answer_keys is 'Correct answers. NO client policies by design (stage 3 matrix): service role writes, SECURITY DEFINER functions read.';

-- =============================================================================================
-- Profiles
-- =============================================================================================
create policy profiles_own_read on public.profiles for select to authenticated
  using (user_id = (select auth.uid()) or (select app.current_role()) = 'admin');
comment on policy profiles_own_read on public.profiles is 'Matrix: profiles select own row; admin all.';

create policy profiles_own_update on public.profiles for update to authenticated
  using (user_id = (select auth.uid()) or (select app.current_role()) = 'admin')
  with check (user_id = (select auth.uid()) or (select app.current_role()) = 'admin');
comment on policy profiles_own_update on public.profiles is 'Matrix: profiles update own row (role/created_at/deleted_at blocked by trigger); admin all.';

create policy profiles_admin_delete on public.profiles for delete to authenticated
  using ((select app.current_role()) = 'admin');
comment on policy profiles_admin_delete on public.profiles is 'Matrix: profiles - admin all.';

-- Non-admin clients may not change their role, identity or audit columns.
create or replace function app.protect_profile_columns() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if current_setting('role', true) in ('authenticated', 'anon') and app.current_role() <> 'admin'
     and (new.role is distinct from old.role or new.user_id is distinct from old.user_id
          or new.created_at is distinct from old.created_at or new.deleted_at is distinct from old.deleted_at) then
    raise exception 'only an admin can change role, user_id, created_at or deleted_at' using errcode = '42501';
  end if;
  return new;
end;
$$;
comment on function app.protect_profile_columns() is 'BEFORE UPDATE on profiles: blocks non-admin clients from changing role, user_id, created_at, deleted_at.';
create trigger profiles_protect_columns before update on public.profiles
  for each row execute function app.protect_profile_columns();

-- Handles of class-mates, of class teachers, and of members of classes the user teaches.
-- A view over limited columns (the table policy above stays own-row only).
create view public.public_profiles with (security_barrier = true) as
  select p.user_id, p.handle, p.grade_id, p.role
  from public.profiles p
  where p.deleted_at is null and (
        p.user_id = (select auth.uid())
     or exists (select 1 from public.class_members me join public.class_members them on them.class_id = me.class_id
                where me.user_id = (select auth.uid()) and them.user_id = p.user_id)
     or exists (select 1 from public.class_members me join public.classes c on c.id = me.class_id
                where me.user_id = (select auth.uid()) and c.teacher_id = p.user_id)
     or exists (select 1 from public.classes c join public.class_members m on m.class_id = c.id
                where c.teacher_id = (select auth.uid()) and m.user_id = p.user_id));
comment on view public.public_profiles is 'Matrix: profiles - handle, grade_id, role of class-mates, class teachers and taught students. Never exposes other columns.';
revoke all on public.public_profiles from anon, public;
grant select on public.public_profiles to authenticated;

-- =============================================================================================
-- Sessions and attempts: read own / taught / admin; written only by SECURITY DEFINER functions.
-- =============================================================================================
create policy sessions_read on public.sessions for select to authenticated
  using (user_id = (select auth.uid()) or (select app.is_teacher_of(user_id)) or (select app.current_role()) = 'admin');
comment on policy sessions_read on public.sessions is 'Matrix: sessions select own; teacher of a class the user is in; admin all. No client writes.';

create policy attempts_read on public.attempts for select to authenticated
  using (user_id = (select auth.uid()) or (select app.is_teacher_of(user_id)) or (select app.current_role()) = 'admin');
comment on policy attempts_read on public.attempts is 'Matrix: attempts select own; teacher of a class the user is in; admin all. No client writes.';

-- =============================================================================================
-- Plans
-- =============================================================================================
create policy plans_own on public.plans for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
comment on policy plans_own on public.plans is 'Matrix: plans select/insert/update/delete own.';

create policy plan_items_own on public.plan_items for all to authenticated
  using (exists (select 1 from public.plans p where p.id = plan_id and p.user_id = (select auth.uid())))
  with check (exists (select 1 from public.plans p where p.id = plan_id and p.user_id = (select auth.uid())));
comment on policy plan_items_own on public.plan_items is 'Matrix: plan_items own via plan ownership.';

-- =============================================================================================
-- Classes, members, assignments
-- =============================================================================================
create policy classes_read on public.classes for select to authenticated
  using (teacher_id = (select auth.uid()) or (select app.is_class_member(id)));
comment on policy classes_read on public.classes is 'Matrix: classes select - owning teacher and members.';
create policy classes_insert on public.classes for insert to authenticated
  with check (teacher_id = (select auth.uid()) and (select app.current_role()) in ('teacher', 'admin'));
comment on policy classes_insert on public.classes is 'Matrix: classes insert - teacher or admin, as themself.';
create policy classes_update on public.classes for update to authenticated
  using (teacher_id = (select auth.uid())) with check (teacher_id = (select auth.uid()));
comment on policy classes_update on public.classes is 'Matrix: classes update - owning teacher.';
create policy classes_delete on public.classes for delete to authenticated
  using (teacher_id = (select auth.uid()));
comment on policy classes_delete on public.classes is 'Matrix: classes delete - owning teacher.';

create policy class_members_read on public.class_members for select to authenticated
  using ((select app.is_class_member(class_id)) or (select app.is_class_teacher(class_id)));
comment on policy class_members_read on public.class_members is 'Matrix: class_members select - members of the same class and the teacher.';
create policy class_members_delete on public.class_members for delete to authenticated
  using (user_id = (select auth.uid()) or (select app.is_class_teacher(class_id)));
comment on policy class_members_delete on public.class_members is 'Matrix: class_members delete - self or teacher. Insert only via join_class().';

create policy assignments_read on public.assignments for select to authenticated
  using ((select app.is_class_member(class_id)) or (select app.is_class_teacher(class_id)));
comment on policy assignments_read on public.assignments is 'Matrix: assignments select - class members and teacher.';
create policy assignments_write on public.assignments for all to authenticated
  using ((select app.is_class_teacher(class_id))) with check ((select app.is_class_teacher(class_id)));
comment on policy assignments_write on public.assignments is 'Matrix: assignments insert/update/delete - owning teacher.';

create or replace function public.join_class(p_code text) returns uuid
language plpgsql security definer set search_path = '' as $$
declare v_class uuid;
begin
  if (select auth.uid()) is null then
    raise exception 'sign in to join a class' using errcode = '42501';
  end if;
  if p_code !~ '^[A-Z0-9]{6}$' then
    raise exception 'invalid class code' using errcode = '22023';
  end if;
  select c.id into v_class from public.classes c where c.code = p_code and not c.archived;
  if v_class is null then
    raise exception 'no open class with that code' using errcode = 'P0002';
  end if;
  insert into public.class_members (class_id, user_id) values (v_class, (select auth.uid()))
  on conflict do nothing;
  return v_class;
end;
$$;
comment on function public.join_class(text) is 'Matrix: class_members insert - the signed-in user joins the open class with this code.';
revoke execute on function public.join_class(text) from public, anon;
grant execute on function public.join_class(text) to authenticated;

-- =============================================================================================
-- Uploads (owner only). rate_limits: no client access (no policies).
-- =============================================================================================
create policy uploads_own on public.uploads for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
comment on policy uploads_own on public.uploads is 'Matrix: uploads all operations - owner only.';
comment on table public.rate_limits is 'Questions served per user per window. NO client policies by design (stage 3 matrix).';

-- =============================================================================================
-- Storage buckets and object policies
-- =============================================================================================
insert into storage.buckets (id, name, public) values
  ('content-images', 'content-images', true),
  ('papers', 'papers', false),
  ('textbooks', 'textbooks', false),
  ('uploads', 'uploads', false)
on conflict (id) do nothing;

create policy content_images_read on storage.objects for select to anon, authenticated
  using (bucket_id = 'content-images');
comment on policy content_images_read on storage.objects is 'Matrix: storage content-images - public read; writes service role only.';
create policy papers_textbooks_read on storage.objects for select to authenticated
  using (bucket_id in ('papers', 'textbooks'));
comment on policy papers_textbooks_read on storage.objects is 'Matrix: storage papers, textbooks - authenticated read; writes service role only.';
create policy uploads_owner_select on storage.objects for select to authenticated
  using (bucket_id = 'uploads' and (storage.foldername(name))[1] = (select auth.uid())::text);
comment on policy uploads_owner_select on storage.objects is 'Matrix: storage uploads - owner only (first path segment = user id).';
create policy uploads_owner_insert on storage.objects for insert to authenticated
  with check (bucket_id = 'uploads' and (storage.foldername(name))[1] = (select auth.uid())::text);
comment on policy uploads_owner_insert on storage.objects is 'Matrix: storage uploads - owner only (first path segment = user id).';
create policy uploads_owner_update on storage.objects for update to authenticated
  using (bucket_id = 'uploads' and (storage.foldername(name))[1] = (select auth.uid())::text)
  with check (bucket_id = 'uploads' and (storage.foldername(name))[1] = (select auth.uid())::text);
comment on policy uploads_owner_update on storage.objects is 'Matrix: storage uploads - owner only (first path segment = user id).';
create policy uploads_owner_delete on storage.objects for delete to authenticated
  using (bucket_id = 'uploads' and (storage.foldername(name))[1] = (select auth.uid())::text);
comment on policy uploads_owner_delete on storage.objects is 'Matrix: storage uploads - owner only (first path segment = user id).';
