-- Stage 2: database schema.
-- Every table the product needs through phase 3. Row-level security is ENABLED on every table here;
-- the policies themselves arrive in stage 3, so until then no client can read or write anything.
-- Content rows use text primary keys (the IDs from the content JSON); user-created rows use uuid.

create extension if not exists pgcrypto with schema extensions;

create schema if not exists app;
comment on schema app is 'Private helpers (triggers, functions). Not exposed through the API.';

-- ---------------------------------------------------------------------------------------------
-- Shared trigger: keep updated_at current on edited rows.
-- ---------------------------------------------------------------------------------------------
create or replace function app.set_updated_at() returns trigger
language plpgsql as $$
begin
  new.updated_at := now();
  return new;
end;
$$;
comment on function app.set_updated_at() is 'BEFORE UPDATE trigger: stamps updated_at.';

-- =============================================================================================
-- CONTENT TABLES (written by admin / the import service only)
-- =============================================================================================

create table public.curricula (
  id   text primary key,
  name text not null
);
comment on table public.curricula is 'An examination system, e.g. SL_OL (Sri Lanka G.C.E. O/L). Edexcel would be another row.';

create table public.subjects (
  id            text primary key,
  curriculum_id text not null references public.curricula(id) on delete restrict,
  code          text not null,
  name          text not null,
  basket        smallint null check (basket between 1 and 3),
  unique (curriculum_id, code)
);
comment on table public.subjects is 'A subject within a curriculum, e.g. SL_OL.SCI.';
comment on column public.subjects.code is 'Short code used in IDs, e.g. SCI, ICT.';
comment on column public.subjects.basket is 'O/L basket number (1-3) for optional subjects; null for core subjects.';

create table public.grades (
  id               text primary key,
  subject_id       text not null references public.subjects(id) on delete restrict,
  label            text not null,
  syllabus_version text not null default '2016',
  unique (subject_id, label)
);
comment on table public.grades is 'A grade (school year) of a subject, e.g. SL_OL.SCI.G10.';
comment on column public.grades.syllabus_version is 'NIE syllabus edition the content follows, so a new syllabus can live beside the old one.';

create table public.chapters (
  id        text primary key,
  grade_id  text not null references public.grades(id) on delete restrict,
  number    int  not null check (number > 0),
  title     text not null,
  part      text null,
  strands   text null,
  summary   text null,
  published boolean not null default false,
  unique (grade_id, number)
);
comment on table public.chapters is 'One textbook chapter/lesson, e.g. SL_OL.SCI.G10.C09.';
comment on column public.chapters.part is 'Textbook volume, e.g. "Part I" or "Part II"; null when the book is one volume.';
comment on column public.chapters.strands is 'Discipline label shown to students, e.g. Biology, Physics.';
comment on column public.chapters.published is 'Students only see published chapters (enforced by stage 3 policies).';

create table public.topics (
  id         uuid primary key default gen_random_uuid(),
  chapter_id text not null references public.chapters(id) on delete cascade,
  title      text not null,
  position   int  not null default 0,
  unique (chapter_id, title)
);
comment on table public.topics is 'A section of a chapter used to group questions and report weak areas.';

create table public.questions (
  id            text primary key,
  chapter_id    text not null references public.chapters(id) on delete cascade,
  topic_id      uuid null references public.topics(id) on delete set null,
  kind          text not null check (kind in ('mcq', 'one_word', 'structured', 'diagram')),
  difficulty    smallint not null default 2 check (difficulty between 1 and 3),
  image_path    text null,
  image_caption text null,
  source        text not null default 'original' check (source in ('original', 'past_paper')),
  year          smallint null check (year between 1990 and 2100),
  active        boolean not null default true,
  check (source = 'past_paper' or year is null)
);
comment on table public.questions is 'Language-independent part of a question. Wording lives in question_texts; the answer in answer_keys.';
comment on column public.questions.image_path is 'Path in the content-images storage bucket.';
comment on column public.questions.year is 'O/L year for past-paper questions; must be null for original questions.';
comment on column public.questions.active is 'Inactive questions are never served (retired or under review).';

create table public.question_texts (
  question_id text not null references public.questions(id) on delete cascade,
  medium      text not null check (medium in ('en', 'si', 'ta')),
  stem        text not null check (length(stem) > 0),
  options     jsonb null check (options is null or (jsonb_typeof(options) = 'array' and jsonb_array_length(options) between 2 and 5)),
  explanation text null,
  primary key (question_id, medium)
);
comment on table public.question_texts is 'Question wording per medium (English, Sinhala, Tamil). Never contains the answer.';
comment on column public.question_texts.options is 'JSON array of option strings for MCQs; null for other kinds.';
comment on column public.question_texts.explanation is 'Worked explanation shown only after the student answers (served by SECURITY DEFINER functions).';

create table public.answer_keys (
  question_id    text primary key references public.questions(id) on delete cascade,
  correct_index  smallint null check (correct_index between 0 and 4),
  correct_text   text null,
  check (correct_index is not null or correct_text is not null)
);
comment on table public.answer_keys is 'Correct answers. Stage 3 gives clients NO access at all; only SECURITY DEFINER functions read it.';
comment on column public.answer_keys.correct_index is 'Zero-based option index for MCQs.';
comment on column public.answer_keys.correct_text is 'Accepted answer for one-word/structured questions.';

create table public.notes (
  chapter_id text not null references public.chapters(id) on delete cascade,
  medium     text not null check (medium in ('en', 'si', 'ta')),
  intro      text not null default '',
  sections   jsonb not null default '[]'::jsonb check (jsonb_typeof(sections) = 'array'),
  primary key (chapter_id, medium)
);
comment on table public.notes is 'Short notes for a chapter in one medium.';
comment on column public.notes.sections is 'JSON array of {heading, points[], equations[], images[]} as in the content files.';

create table public.activities (
  id           uuid primary key default gen_random_uuid(),
  chapter_id   text not null references public.chapters(id) on delete cascade,
  medium       text not null check (medium in ('en', 'si', 'ta')),
  position     int  not null default 0,
  title        text not null,
  aim          text not null,
  materials    jsonb not null default '[]'::jsonb check (jsonb_typeof(materials) = 'array'),
  steps        jsonb not null default '[]'::jsonb check (jsonb_typeof(steps) = 'array'),
  observation  text not null default '',
  conclusion   text not null default '',
  setup_image  text null,
  unique (chapter_id, medium, position)
);
comment on table public.activities is 'Science activities (aim, materials, method, observation, conclusion) for a chapter.';
comment on column public.activities.setup_image is 'Path of the apparatus drawing in the content-images bucket.';

create table public.practicals (
  chapter_id text not null references public.chapters(id) on delete cascade,
  medium     text not null check (medium in ('en', 'si', 'ta')),
  intro      text not null default '',
  sections   jsonb not null default '[]'::jsonb check (jsonb_typeof(sections) = 'array'),
  primary key (chapter_id, medium)
);
comment on table public.practicals is 'ICT practical exercises (worked examples and practice with answers) for a chapter.';

create table public.papers (
  id           uuid primary key default gen_random_uuid(),
  chapter_id   text null references public.chapters(id) on delete cascade,
  kind         text not null check (kind in ('questions', 'answers', 'notes', 'activities', 'practical', 'past_paper', 'marking_scheme')),
  medium       text not null default 'en' check (medium in ('en', 'si', 'ta')),
  year         smallint null check (year between 1990 and 2100),
  storage_path text not null unique,
  generated_at timestamptz not null default now(),
  check (kind not in ('past_paper', 'marking_scheme') or year is not null)
);
comment on table public.papers is 'Printable PDFs in the papers bucket. chapter_id is null for whole-syllabus papers.';
comment on column public.papers.year is 'Required for past papers and marking schemes.';

-- =============================================================================================
-- USER TABLES
-- =============================================================================================

create table public.profiles (
  user_id            uuid primary key references auth.users(id) on delete cascade,
  handle             text not null unique check (handle ~ '^[A-Z0-9]{5}$'),
  role               text not null default 'student' check (role in ('student', 'teacher', 'admin')),
  grade_id           text null references public.grades(id) on delete set null,
  medium             text not null default 'en' check (medium in ('en', 'si', 'ta')),
  exam_year          smallint null check (exam_year between 2020 and 2100),
  leaderboard_opt_in boolean not null default true,
  handle_changed_at  timestamptz null,
  created_at         timestamptz not null default now(),
  updated_at         timestamptz not null default now(),
  deleted_at         timestamptz null
);
comment on table public.profiles is 'One row per auth user, created by trigger. Holds no real name or email: only the public 5-character handle.';
comment on column public.profiles.handle is 'Public leaderboard name: exactly 5 capital letters or digits. Never derived from personal data.';
comment on column public.profiles.handle_changed_at is 'Last handle change, to rate-limit changes.';
comment on column public.profiles.deleted_at is 'Soft-delete marker set when a user asks for deletion; hard delete follows.';

create table public.sessions (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null references public.profiles(user_id) on delete cascade,
  mode         text not null check (mode in ('quick', 'timed', 'past_paper', 'review')),
  chapter_id   text null references public.chapters(id) on delete set null,
  paper_id     uuid null references public.papers(id) on delete set null,
  question_ids text[] not null check (cardinality(question_ids) between 1 and 200),
  started_at   timestamptz not null default now(),
  ends_at      timestamptz null,
  submitted_at timestamptz null,
  flagged      boolean not null default false,
  flag_reason  text null,
  check (ends_at is null or ends_at > started_at),
  check (submitted_at is null or submitted_at >= started_at),
  check (flagged or flag_reason is null)
);
comment on table public.sessions is 'A quiz or paper sitting. Created only by start_session (SECURITY DEFINER, stage 4).';
comment on column public.sessions.question_ids is 'The exact questions served, in order, fixed at start.';
comment on column public.sessions.ends_at is 'Deadline for timed modes; answers after it are rejected.';
comment on column public.sessions.flagged is 'Set by anti-cheat checks (e.g. impossibly fast answers); flagged sessions are excluded from leaderboards.';

create table public.attempts (
  id            bigint generated always as identity primary key,
  session_id    uuid not null references public.sessions(id) on delete cascade,
  user_id       uuid not null references public.profiles(user_id) on delete cascade,
  question_id   text not null references public.questions(id) on delete cascade,
  chosen_index  smallint null check (chosen_index between 0 and 4),
  chosen_text   text null,
  is_correct    boolean not null,
  served_at     timestamptz not null,
  answered_at   timestamptz not null default now(),
  time_ms       int generated always as ((extract(epoch from (answered_at - served_at)) * 1000)::int) stored,
  first_attempt boolean not null default false,
  unique (session_id, question_id),
  check (answered_at >= served_at)
);
comment on table public.attempts is 'One answer to one question in one session. Written only by mark_answer (SECURITY DEFINER, stage 4).';
comment on column public.attempts.served_at is 'When the question was shown; used for speed statistics and anti-cheat.';
comment on column public.attempts.time_ms is 'Answer time in milliseconds, computed by the database so clients cannot forge it.';
comment on column public.attempts.first_attempt is 'True when this is the user''s first ever attempt at the question (set by trigger). Accuracy statistics use first attempts.';

create table public.plans (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references public.profiles(user_id) on delete cascade,
  exam_date   date not null,
  subject_ids text[] not null default '{}',
  active      boolean not null default true,
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);
comment on table public.plans is 'A study plan from today to the exam date.';
create unique index plans_one_active_per_user on public.plans (user_id) where active;
comment on index public.plans_one_active_per_user is 'A user has at most one active plan.';

create table public.plan_items (
  id               uuid primary key default gen_random_uuid(),
  plan_id          uuid not null references public.plans(id) on delete cascade,
  week_start       date not null check (extract(isodow from week_start) = 1),
  chapter_id       text not null references public.chapters(id) on delete cascade,
  target_questions int not null check (target_questions > 0),
  done_questions   int not null default 0 check (done_questions >= 0),
  unique (plan_id, week_start, chapter_id)
);
comment on table public.plan_items is 'Weekly target for one chapter inside a plan.';
comment on column public.plan_items.week_start is 'Monday of the plan week.';

create table public.classes (
  id         uuid primary key default gen_random_uuid(),
  teacher_id uuid not null references public.profiles(user_id) on delete cascade,
  name       text not null check (length(name) between 1 and 80),
  code       text not null unique check (code ~ '^[A-Z0-9]{6}$'),
  grade_id   text not null references public.grades(id) on delete restrict,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  archived   boolean not null default false
);
comment on table public.classes is 'A teacher''s class; students join with the 6-character code.';

create table public.class_members (
  class_id  uuid not null references public.classes(id) on delete cascade,
  user_id   uuid not null references public.profiles(user_id) on delete cascade,
  joined_at timestamptz not null default now(),
  primary key (class_id, user_id)
);
comment on table public.class_members is 'Students in a class (joined through join_class, stage 3).';

create table public.assignments (
  id               uuid primary key default gen_random_uuid(),
  class_id         uuid not null references public.classes(id) on delete cascade,
  chapter_id       text not null references public.chapters(id) on delete cascade,
  due_date         date not null,
  target_questions int not null check (target_questions > 0)
);
comment on table public.assignments is 'Practice set by a teacher for a class: a chapter, a number of questions, a due date.';

create table public.uploads (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null references public.profiles(user_id) on delete cascade,
  subject_id   text null references public.subjects(id) on delete set null,
  title        text not null check (length(title) between 1 and 200),
  storage_path text not null unique,
  size_bytes   int  not null check (size_bytes between 1 and 26214400),
  mime_type    text not null check (mime_type in ('application/pdf', 'image/png', 'image/jpeg', 'image/webp', 'text/plain', 'text/markdown')),
  created_at   timestamptz not null default now()
);
comment on table public.uploads is 'A student''s own books and notes in the uploads bucket (owner-only access).';
comment on column public.uploads.size_bytes is 'At most 25 MiB, matching the storage file size limit.';

create table public.rate_limits (
  user_id          uuid not null references public.profiles(user_id) on delete cascade,
  window_start     timestamptz not null,
  questions_served int not null default 0 check (questions_served >= 0),
  primary key (user_id, window_start)
);
comment on table public.rate_limits is 'Questions served per user per time window, to stop bulk scraping of the bank. No client access.';

-- ---------------------------------------------------------------------------------------------
-- Indexes
-- ---------------------------------------------------------------------------------------------
create index attempts_user_question on public.attempts (user_id, question_id);
create index attempts_user_answered on public.attempts (user_id, answered_at desc);
create index attempts_session on public.attempts (session_id);
create index sessions_user_started on public.sessions (user_id, started_at desc);
create index questions_chapter_kind_active on public.questions (chapter_id, kind, active);
create index plan_items_plan_week on public.plan_items (plan_id, week_start);
create index class_members_user on public.class_members (user_id);

-- ---------------------------------------------------------------------------------------------
-- updated_at triggers
-- ---------------------------------------------------------------------------------------------
create trigger profiles_updated_at before update on public.profiles for each row execute function app.set_updated_at();
create trigger plans_updated_at    before update on public.plans    for each row execute function app.set_updated_at();
create trigger classes_updated_at  before update on public.classes  for each row execute function app.set_updated_at();

-- ---------------------------------------------------------------------------------------------
-- Profile for every new auth user, with a random unused handle.
-- ---------------------------------------------------------------------------------------------
create or replace function app.random_handle() returns text
language plpgsql volatile as $$
declare
  alphabet constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';  -- no 0/O or 1/I, to avoid look-alikes
  candidate text;
begin
  loop
    candidate := '';
    for i in 1..5 loop
      candidate := candidate || substr(alphabet, 1 + floor(random() * length(alphabet))::int, 1);
    end loop;
    exit when not exists (select 1 from public.profiles where handle = candidate);
  end loop;
  return candidate;
end;
$$;
comment on function app.random_handle() is 'Returns a random 5-character handle not yet used by any profile.';

create or replace function app.handle_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.profiles (user_id, handle) values (new.id, app.random_handle());
  return new;
end;
$$;
comment on function app.handle_new_user() is 'AFTER INSERT on auth.users: creates the profile so no user exists without one.';

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function app.handle_new_user();

-- ---------------------------------------------------------------------------------------------
-- first_attempt flag
-- ---------------------------------------------------------------------------------------------
create or replace function app.set_first_attempt() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  new.first_attempt := not exists (
    select 1 from public.attempts a
    where a.user_id = new.user_id and a.question_id = new.question_id
  );
  return new;
end;
$$;
comment on function app.set_first_attempt() is 'BEFORE INSERT on attempts: true only for the user''s first attempt at a question.';

create trigger attempts_first_attempt
  before insert on public.attempts
  for each row execute function app.set_first_attempt();

-- ---------------------------------------------------------------------------------------------
-- Row-level security: enabled everywhere, policies in stage 3 (until then, deny all to clients).
-- ---------------------------------------------------------------------------------------------
do $$
declare t text;
begin
  foreach t in array array[
    'curricula', 'subjects', 'grades', 'chapters', 'topics', 'questions', 'question_texts',
    'answer_keys', 'notes', 'activities', 'practicals', 'papers', 'profiles', 'sessions',
    'attempts', 'plans', 'plan_items', 'classes', 'class_members', 'assignments', 'uploads',
    'rate_limits'
  ] loop
    execute format('alter table public.%I enable row level security', t);
  end loop;
end;
$$;

-- The private helper schema is never reachable through the API roles.
revoke all on schema app from public;
grant usage on schema app to postgres, service_role;
