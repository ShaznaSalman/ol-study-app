-- Stage 14 (migration 0015): teacher and class accounts.
--
-- Teachers see students only by handle (never email or user_id), strictly within their own
-- classes; every function below checks class ownership first. Nobody promotes themselves: a
-- teacher request is approved by an admin. Teachers cannot alter attempts; they can mark a flag
-- as reviewed and ask for a retake (an in-app notice).

-- ---------------------------------------------------------------------------------------------
-- Tables
-- ---------------------------------------------------------------------------------------------
alter table public.assignments add column created_at timestamptz not null default now();
alter table public.assignments add constraint assignments_target_max check (target_questions <= 500);

create table public.teacher_requests (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references public.profiles(user_id) on delete cascade,
  school      text not null check (length(school) between 2 and 120),
  note        text not null default '' check (length(note) <= 500),
  status      text not null default 'pending' check (status in ('pending', 'approved', 'rejected')),
  created_at  timestamptz not null default now(),
  decided_at  timestamptz null,
  decided_by  uuid null references public.profiles(user_id) on delete set null
);
create unique index teacher_requests_one_pending on public.teacher_requests (user_id) where status = 'pending';
comment on table public.teacher_requests is 'Applications to become a teacher; an admin approves or rejects them.';
alter table public.teacher_requests enable row level security;
create policy teacher_requests_own on public.teacher_requests for select to authenticated
  using (user_id = (select auth.uid()) or (select app.current_role()) = 'admin');
comment on policy teacher_requests_own on public.teacher_requests is 'Own requests; admins see all. Writes only through functions.';
revoke all on public.teacher_requests from anon;
grant select on public.teacher_requests to authenticated;

create table public.notifications (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references public.profiles(user_id) on delete cascade,
  kind       text not null check (kind in ('assignment', 'retake', 'badge', 'teacher_approved')),
  payload    jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  read_at    timestamptz null
);
create index notifications_user on public.notifications (user_id, created_at desc);
comment on table public.notifications is 'In-app notices (bell on Home): assignments, retake requests, badges. Owner only.';
alter table public.notifications enable row level security;
create policy notifications_own on public.notifications for select to authenticated using (user_id = (select auth.uid()));
comment on policy notifications_own on public.notifications is 'Owner select only; written by functions and triggers.';
revoke all on public.notifications from anon;
grant select on public.notifications to authenticated;

create table public.assignment_reminders (
  assignment_id uuid not null references public.assignments(id) on delete cascade,
  user_id       uuid not null references public.profiles(user_id) on delete cascade,
  sent_at       timestamptz not null default now(),
  primary key (assignment_id, user_id)
);
comment on table public.assignment_reminders is 'Reminder emails already sent (one per assignment and student). No client access.';
alter table public.assignment_reminders enable row level security;
revoke all on public.assignment_reminders from anon, authenticated;

alter table public.sessions
  add column flag_reviewed_at timestamptz null,
  add column retake_requested_at timestamptz null;
comment on column public.sessions.flag_reviewed_at is 'Set when the teacher has looked at a flagged session (they cannot change attempts).';

-- badges become notifications
create or replace function app.notify_badge() returns trigger
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  insert into notifications (user_id, kind, payload) values (new.user_id, 'badge', jsonb_build_object('badge', new.badge));
  return null;
end;
$$;
create trigger user_badges_notify after insert on public.user_badges for each row execute function app.notify_badge();

-- ---------------------------------------------------------------------------------------------
-- Helpers
-- ---------------------------------------------------------------------------------------------
create or replace function app.require_class_teacher(p_class_id uuid) returns void
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if not exists (select 1 from classes c where c.id = p_class_id
                 and (c.teacher_id = app.signed_in_user() or app.current_role() = 'admin')) then
    raise exception 'not_owner';
  end if;
end;
$$;
revoke all on function app.require_class_teacher(uuid) from public, anon, authenticated;

-- 6 characters without look-alikes (no 0/O, 1/I)
create or replace function app.new_class_code() returns text
language plpgsql volatile security definer set search_path = public, pg_temp as $$
declare
  chars text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  v text;
begin
  loop
    v := (select string_agg(substr(chars, 1 + floor(random() * 32)::int, 1), '') from generate_series(1, 6));
    exit when not exists (select 1 from classes where code = v);
  end loop;
  return v;
end;
$$;
revoke all on function app.new_class_code() from public, anon, authenticated;

-- ---------------------------------------------------------------------------------------------
-- Teacher role: requests and admin decisions
-- ---------------------------------------------------------------------------------------------
create or replace function public.request_teacher(p_school text, p_note text default '') returns uuid
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_uid uuid := app.signed_in_user(); v_id uuid;
begin
  if app.current_role() in ('teacher', 'admin') then raise exception 'already_teacher'; end if;
  if exists (select 1 from teacher_requests where user_id = v_uid and status = 'pending') then raise exception 'already_requested'; end if;
  insert into teacher_requests (user_id, school, note) values (v_uid, btrim(p_school), btrim(coalesce(p_note, '')))
  returning id into v_id;
  return v_id;
end;
$$;

create or replace function public.admin_teacher_requests() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  if app.current_role() <> 'admin' then raise exception 'not_admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', r.id, 'handle', p.handle, 'email', u.email, 'school', r.school,
                                                       'note', r.note, 'created_at', r.created_at) order by r.created_at)
                   from teacher_requests r join profiles p on p.user_id = r.user_id join auth.users u on u.id = r.user_id
                   where r.status = 'pending'), '[]'::jsonb);
end;
$$;
comment on function public.admin_teacher_requests() is 'Admins only: pending teacher requests (admins may see the email to verify the teacher).';

create or replace function public.decide_teacher_request(p_request_id uuid, p_approve boolean) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare r teacher_requests%rowtype;
begin
  if app.current_role() <> 'admin' then raise exception 'not_admin'; end if;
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
  if app.current_role() <> 'admin' then raise exception 'not_admin'; end if;
  select u.id into v_uid from auth.users u where lower(u.email) = lower(btrim(p_email));
  if v_uid is null then raise exception 'not_found'; end if;
  update profiles set role = case when p_teacher then 'teacher' else 'student' end
   where user_id = v_uid and role <> 'admin' and deleted_at is null
  returning handle into v_handle;
  if v_handle is null then raise exception 'not_found'; end if;
  return v_handle;
end;
$$;
comment on function public.admin_set_teacher(text, boolean) is 'Admins only: make the account with this email a teacher (or a student again).';

-- ---------------------------------------------------------------------------------------------
-- Classes
-- ---------------------------------------------------------------------------------------------
create or replace function public.create_class(p_name text, p_grade_id text) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_id uuid; v_code text;
begin
  if app.current_role() not in ('teacher', 'admin') then raise exception 'not_teacher'; end if;
  if p_name is null or length(btrim(p_name)) not between 1 and 80 then raise exception 'invalid_name'; end if;
  if not exists (select 1 from grades where id = p_grade_id) then raise exception 'invalid_grade'; end if;
  v_code := app.new_class_code();
  insert into classes (teacher_id, name, code, grade_id) values (app.signed_in_user(), btrim(p_name), v_code, p_grade_id)
  returning id into v_id;
  return jsonb_build_object('id', v_id, 'code', v_code);
end;
$$;

create or replace function public.archive_class(p_class_id uuid, p_archived boolean default true) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform app.require_class_teacher(p_class_id);
  update classes set archived = p_archived, updated_at = now() where id = p_class_id;
end;
$$;

-- What a student sees before joining: class name, teacher handle, grade.
create or replace function public.class_preview(p_code text) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare c record;
begin
  perform app.signed_in_user();
  if p_code is null or p_code !~ '^[A-Z0-9]{6}$' then raise exception 'invalid_code'; end if;
  select cl.id, cl.name, cl.archived, p.handle as teacher, g.label as grade into c
  from classes cl join profiles p on p.user_id = cl.teacher_id join grades g on g.id = cl.grade_id
  where cl.code = p_code;
  if not found then raise exception 'invalid_code'; end if;
  if c.archived then raise exception 'class_archived'; end if;
  return jsonb_build_object('class_id', c.id, 'name', c.name, 'teacher_handle', c.teacher, 'grade', c.grade);
end;
$$;

create or replace function public.leave_class(p_class_id uuid) returns void
language sql security definer set search_path = public, pg_temp as $$
  delete from class_members where class_id = p_class_id and user_id = app.signed_in_user()
$$;

-- The caller's classes with the teacher's handle (profiles are otherwise private).
create or replace function public.my_classes() returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select coalesce(jsonb_agg(jsonb_build_object('class_id', c.id, 'name', c.name, 'teacher', p.handle) order by c.name), '[]'::jsonb)
  from class_members m join classes c on c.id = m.class_id join profiles p on p.user_id = c.teacher_id
  where m.user_id = app.signed_in_user()
$$;
revoke all on function public.my_classes() from public, anon;
grant execute on function public.my_classes() to authenticated;

-- Roster, heat map and grade estimates, by handle only.
create or replace function public.class_roster(p_class_id uuid) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare
  v_week timestamptz := (app.monday(app.colombo_today())::timestamp at time zone 'Asia/Colombo');
  v_grade text;
begin
  perform app.require_class_teacher(p_class_id);
  select grade_id into v_grade from classes where id = p_class_id;
  return jsonb_build_object(
    'students', coalesce((
      select jsonb_agg(jsonb_build_object(
               'handle', p.handle, 'answered_week', w.n, 'accuracy_week', case when w.n > 0 then round(w.c::numeric / w.n, 3) end,
               'last_active', la.at, 'grades', coalesce(gr.g, '{}'::jsonb), 'flagged', fl.n) order by p.handle)
      from class_members m
      join profiles p on p.user_id = m.user_id and p.deleted_at is null
      cross join lateral (select count(*)::int as n, count(*) filter (where a.is_correct)::int as c
                          from attempts a where a.user_id = m.user_id and a.answered_at >= v_week) w
      cross join lateral (select max(a.answered_at) as at from attempts a where a.user_id = m.user_id) la
      cross join lateral (select count(*)::int as n from sessions s where s.user_id = m.user_id and s.flagged and s.flag_reviewed_at is null) fl
      cross join lateral (
        -- estimated grade per subject from the last 40 answers in that subject
        select jsonb_object_agg(x.subject, app.grade_letter(100.0 * x.c / x.n)) as g
        from (select s2.name as subject, count(*) as n, count(*) filter (where r.is_correct) as c
              from (select a.is_correct, g2.subject_id,
                           row_number() over (partition by g2.subject_id order by a.answered_at desc) as rn
                    from attempts a join questions q on q.id = a.question_id join chapters ch on ch.id = q.chapter_id
                    join grades g2 on g2.id = ch.grade_id where a.user_id = m.user_id) r
              join subjects s2 on s2.id = r.subject_id
              where r.rn <= 40 group by s2.name) x) gr
      where m.class_id = p_class_id), '[]'::jsonb),
    'chapters', coalesce((
      select jsonb_agg(jsonb_build_object('chapter_id', c.id, 'number', c.number, 'title', c.title) order by c.number)
      from chapters c where c.grade_id = v_grade and c.published), '[]'::jsonb),
    'heat', coalesce((
      select jsonb_agg(jsonb_build_object('handle', h.handle, 'chapter_id', h.chapter_id, 'answered', h.n, 'accuracy', h.acc))
      from (select p.handle, q.chapter_id, count(*)::int as n, round(avg(a.is_correct::int), 3) as acc
            from class_members m
            join profiles p on p.user_id = m.user_id and p.deleted_at is null
            join attempts a on a.user_id = m.user_id
            join questions q on q.id = a.question_id
            join chapters c on c.id = q.chapter_id and c.grade_id = v_grade
            where m.class_id = p_class_id
            group by p.handle, q.chapter_id) h), '[]'::jsonb));
end;
$$;
comment on function public.class_roster(uuid) is 'Owning teacher only: per student (handle) this week''s answers and accuracy, last active, grade per subject; chapter heat map.';

-- ---------------------------------------------------------------------------------------------
-- Assignments
-- ---------------------------------------------------------------------------------------------
create or replace function public.create_assignment(p_class_id uuid, p_chapter_id text, p_target int, p_due date) returns uuid
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_id uuid;
begin
  perform app.require_class_teacher(p_class_id);
  if not exists (select 1 from chapters where id = p_chapter_id and published) then raise exception 'chapter_not_found'; end if;
  if p_target is null or p_target not between 5 and 500 then raise exception 'invalid_target'; end if;
  if p_due is null or p_due < app.colombo_today() then raise exception 'invalid_due'; end if;
  insert into assignments (class_id, chapter_id, due_date, target_questions) values (p_class_id, p_chapter_id, p_due, p_target)
  returning id into v_id;
  insert into notifications (user_id, kind, payload)
  select m.user_id, 'assignment', jsonb_build_object('assignment_id', v_id, 'chapter_id', p_chapter_id, 'target', p_target, 'due', p_due)
  from class_members m where m.class_id = p_class_id;
  return v_id;
end;
$$;

-- Answers that count for an assignment: in its chapter, from when it was set to the end of the due day.
create or replace function app.assignment_done(p_assignment_id uuid, p_user uuid) returns int
language sql stable security definer set search_path = public, pg_temp as $$
  select count(*)::int from assignments x
  join attempts a on a.user_id = p_user
  join questions q on q.id = a.question_id and q.chapter_id = x.chapter_id
  where x.id = p_assignment_id and a.answered_at >= x.created_at
    and a.answered_at < ((x.due_date + 1)::timestamp at time zone 'Asia/Colombo')
$$;
revoke all on function app.assignment_done(uuid, uuid) from public, anon, authenticated;

create or replace function public.assignment_progress(p_class_id uuid) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform app.require_class_teacher(p_class_id);
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'id', x.id, 'chapter_id', x.chapter_id, 'chapter_title', c.title, 'target', x.target_questions, 'due_date', x.due_date,
             'students', (select coalesce(jsonb_agg(jsonb_build_object(
                                   'handle', p.handle, 'done', least(d.done, x.target_questions),
                                   'percent', round(100.0 * least(d.done, x.target_questions) / x.target_questions)) order by p.handle), '[]'::jsonb)
                          from class_members m join profiles p on p.user_id = m.user_id and p.deleted_at is null
                          cross join lateral (select app.assignment_done(x.id, m.user_id) as done) d
                          where m.class_id = x.class_id))
           order by x.due_date desc)
    from assignments x join chapters c on c.id = x.chapter_id
    where x.class_id = p_class_id), '[]'::jsonb);
end;
$$;

create or replace function public.my_assignments() returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_uid uuid := app.signed_in_user();
begin
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'id', x.id, 'chapter_id', x.chapter_id, 'chapter_title', c.title, 'chapter_number', c.number,
             'class_name', cl.name, 'teacher_handle', tp.handle, 'target', x.target_questions, 'due_date', x.due_date,
             'done', least(app.assignment_done(x.id, v_uid), x.target_questions)) order by x.due_date)
    from class_members m
    join classes cl on cl.id = m.class_id and not cl.archived
    join profiles tp on tp.user_id = cl.teacher_id
    join assignments x on x.class_id = m.class_id and x.due_date >= app.colombo_today() - 7
    join chapters c on c.id = x.chapter_id
    where m.user_id = v_uid), '[]'::jsonb);
end;
$$;
comment on function public.my_assignments() is 'The caller''s assignments ("Set by your teacher"), due in the future or in the last week, with done counts.';

-- Reminder digest for the content service: due in two days and under 50% done; marked as sent.
create or replace function public.assignment_reminder_digest() returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_rows jsonb;
begin
  with due as (
    select x.id, x.target_questions, x.due_date, c.title as chapter_title, cl.name as class_name, m.user_id, p.handle,
           app.assignment_done(x.id, m.user_id) as done
    from assignments x
    join classes cl on cl.id = x.class_id and not cl.archived
    join chapters c on c.id = x.chapter_id
    join class_members m on m.class_id = x.class_id
    join profiles p on p.user_id = m.user_id and p.deleted_at is null and p.plan_email
    where x.due_date = app.colombo_today() + 2
      and not exists (select 1 from assignment_reminders r where r.assignment_id = x.id and r.user_id = m.user_id)),
  picked as (select * from due where done * 2 < target_questions),
  marked as (insert into assignment_reminders (assignment_id, user_id) select id, user_id from picked returning 1)
  select coalesce(jsonb_agg(jsonb_build_object('user_id', user_id, 'handle', handle, 'class_name', class_name,
                                               'chapter_title', chapter_title, 'target', target_questions, 'done', done,
                                               'due_date', due_date)), '[]'::jsonb)
    into v_rows from picked where (select count(*) from marked) >= 0;
  return v_rows;
end;
$$;

-- ---------------------------------------------------------------------------------------------
-- Flagged sessions
-- ---------------------------------------------------------------------------------------------
create or replace function public.class_flagged_sessions(p_class_id uuid) returns jsonb
language plpgsql stable security definer set search_path = public, pg_temp as $$
begin
  perform app.require_class_teacher(p_class_id);
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'session_id', s.id, 'handle', p.handle, 'date', coalesce(s.submitted_at, s.started_at), 'mode', s.mode,
             'median_ms', st.median, 'score', st.score, 'total', cardinality(s.question_ids), 'reason', s.flag_reason,
             'reviewed', s.flag_reviewed_at is not null, 'retake_requested', s.retake_requested_at is not null)
           order by coalesce(s.submitted_at, s.started_at) desc)
    from class_members m
    join profiles p on p.user_id = m.user_id and p.deleted_at is null
    join sessions s on s.user_id = m.user_id and s.flagged
    cross join lateral (select round(percentile_cont(0.5) within group (order by a.time_ms))::int as median,
                               count(*) filter (where a.is_correct)::int as score
                        from attempts a where a.session_id = s.id) st
    where m.class_id = p_class_id), '[]'::jsonb);
end;
$$;

create or replace function app.require_teacher_of_session(p_session_id uuid) returns uuid
language plpgsql stable security definer set search_path = public, pg_temp as $$
declare v_user uuid;
begin
  select s.user_id into v_user from sessions s where s.id = p_session_id and s.flagged;
  if v_user is null or not (app.is_teacher_of(v_user) or app.current_role() = 'admin') then raise exception 'not_owner'; end if;
  return v_user;
end;
$$;
revoke all on function app.require_teacher_of_session(uuid) from public, anon, authenticated;

create or replace function public.mark_flag_reviewed(p_session_id uuid) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
begin
  perform app.require_teacher_of_session(p_session_id);
  update sessions set flag_reviewed_at = now() where id = p_session_id;
end;
$$;

create or replace function public.request_retake(p_session_id uuid) returns void
language plpgsql security definer set search_path = public, pg_temp as $$
declare v_user uuid := app.require_teacher_of_session(p_session_id); s sessions%rowtype;
begin
  select * into s from sessions where id = p_session_id;
  update sessions set retake_requested_at = now() where id = p_session_id;
  insert into notifications (user_id, kind, payload)
  values (v_user, 'retake', jsonb_build_object('session_id', s.id, 'mode', s.mode, 'chapter_id', s.chapter_id,
                                               'teacher_handle', (select handle from profiles where user_id = app.signed_in_user())));
end;
$$;

-- ---------------------------------------------------------------------------------------------
-- Notifications
-- ---------------------------------------------------------------------------------------------
create or replace function public.mark_notifications_read() returns void
language sql security definer set search_path = public, pg_temp as $$
  update notifications set read_at = now() where user_id = app.signed_in_user() and read_at is null
$$;

-- For the class-set PDF (content service, service role): class code and size, if the user teaches it.
create or replace function public.class_set_info(p_user_id uuid, p_class_id uuid) returns jsonb
language sql stable security definer set search_path = public, pg_temp as $$
  select jsonb_build_object('code', c.code, 'members', (select count(*) from class_members m where m.class_id = c.id))
  from classes c
  where c.id = p_class_id
    and (c.teacher_id = p_user_id or exists (select 1 from profiles p where p.user_id = p_user_id and p.role = 'admin'))
$$;

-- ---------------------------------------------------------------------------------------------
-- Rights
-- ---------------------------------------------------------------------------------------------
revoke all on function public.request_teacher(text, text), public.admin_teacher_requests(), public.decide_teacher_request(uuid, boolean),
  public.admin_set_teacher(text, boolean), public.create_class(text, text), public.archive_class(uuid, boolean),
  public.class_preview(text), public.leave_class(uuid), public.class_roster(uuid), public.create_assignment(uuid, text, int, date),
  public.assignment_progress(uuid), public.my_assignments(), public.assignment_reminder_digest(),
  public.class_flagged_sessions(uuid), public.mark_flag_reviewed(uuid), public.request_retake(uuid),
  public.mark_notifications_read(), public.class_set_info(uuid, uuid) from public, anon;
grant execute on function public.request_teacher(text, text), public.admin_teacher_requests(), public.decide_teacher_request(uuid, boolean),
  public.admin_set_teacher(text, boolean), public.create_class(text, text), public.archive_class(uuid, boolean),
  public.class_preview(text), public.leave_class(uuid), public.class_roster(uuid), public.create_assignment(uuid, text, int, date),
  public.assignment_progress(uuid), public.my_assignments(), public.class_flagged_sessions(uuid), public.mark_flag_reviewed(uuid),
  public.request_retake(uuid), public.mark_notifications_read() to authenticated;
revoke all on function public.assignment_reminder_digest(), public.class_set_info(uuid, uuid) from authenticated;
grant execute on function public.assignment_reminder_digest(), public.class_set_info(uuid, uuid) to service_role;
