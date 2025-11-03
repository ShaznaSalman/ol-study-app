-- Stage 5: content import.
-- public.import_chapter(payload) makes the database match one chapter file exactly, in one
-- transaction (a function call is a transaction). Only the service role may call it.
-- Idempotent: chapters.content_hash = md5 of the payload; an unchanged chapter is skipped, and every
-- upsert writes only rows whose values differ, so the returned counts are real changes.
-- Questions missing from the payload are deactivated, never deleted (attempts reference them).

alter table public.chapters add column content_hash text null;
comment on column public.chapters.content_hash is 'md5 of the last imported chapter payload; equal hash = nothing to do.';

create table public.content_files (
  path        text primary key,
  sha256      text not null check (sha256 ~ '^[0-9a-f]{64}$'),
  size_bytes  int  not null check (size_bytes > 0),
  uploaded_at timestamptz not null default now()
);
comment on table public.content_files is 'Images uploaded to the content-images bucket, with their hash, so unchanged files are not re-uploaded. Service role only.';
alter table public.content_files enable row level security;

create or replace function public.import_chapter(p_payload jsonb, p_publish boolean default false, p_dry_run boolean default false)
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  c        jsonb := p_payload -> 'chapter';
  k        jsonb := p_payload -> 'answer_keys';
  v_id     text  := c ->> 'id';
  v_cur    text  := c ->> 'curriculum';
  v_subj   text;
  v_grade  text;
  v_medium text  := coalesce(c ->> 'medium', 'en');
  v_hash   text  := md5(p_payload::text);
  v_old_hash text;
  v_old_pub  boolean;
  v_ids    text[];
  n        int;
  s        jsonb := '{}'::jsonb;   -- per-table change counts
  v_total  int := 0;
begin
  -- ---- payload sanity (the Python validator is the main gate; these stop a malformed call) ----
  if c is null or k is null or jsonb_typeof(c -> 'questions') <> 'array' then
    raise exception 'invalid_payload: chapter, answer_keys and questions are required';
  end if;
  v_subj  := v_cur || '.' || (c ->> 'subject');
  v_grade := v_subj || '.' || (c ->> 'grade');
  if v_id is distinct from format('%s.C%s', v_grade, lpad(c ->> 'number', 2, '0')) then
    raise exception 'invalid_payload: chapter id % does not match curriculum/subject/grade/number', v_id;
  end if;
  select array_agg(q ->> 'id') into v_ids from jsonb_array_elements(c -> 'questions') q;
  if exists (select 1 from unnest(v_ids) i where i not like v_id || '.%') then
    raise exception 'invalid_payload: a question id does not belong to %', v_id;
  end if;
  if exists (select 1 from unnest(v_ids) i where not k ? i)
     or exists (select 1 from jsonb_object_keys(k) kk where kk <> all (v_ids)) then
    raise exception 'invalid_payload: questions and answer_keys of % do not match', v_id;
  end if;

  select ch.content_hash, ch.published into v_old_hash, v_old_pub from chapters ch where ch.id = v_id;
  if v_old_hash = v_hash and (not p_publish or v_old_pub) then
    return jsonb_build_object('chapter_id', v_id, 'changed', false, 'changes', 0, 'dry_run', p_dry_run, 'tables', s);
  end if;

  begin
    -- curriculum, subject, grade
    insert into curricula (id, name)
    values (v_cur, case v_cur when 'SL_OL' then 'Sri Lanka G.C.E. Ordinary Level' else v_cur end)
    on conflict (id) do nothing;
    get diagnostics n = row_count; s := s || jsonb_build_object('curricula', n);

    insert into subjects (id, curriculum_id, code, name)
    values (v_subj, v_cur, c ->> 'subject',
            case c ->> 'subject' when 'SCI' then 'Science' when 'ICT' then 'Information & Communication Technology'
                                 when 'MATH' then 'Mathematics' else c ->> 'subject' end)
    on conflict (id) do nothing;
    get diagnostics n = row_count; s := s || jsonb_build_object('subjects', n);

    insert into grades (id, subject_id, label, syllabus_version)
    values (v_grade, v_subj, 'Grade ' || ltrim(c ->> 'grade', 'G'), coalesce(c ->> 'syllabus_version', '2015'))
    on conflict (id) do update set syllabus_version = excluded.syllabus_version
      where grades.syllabus_version is distinct from excluded.syllabus_version;
    get diagnostics n = row_count; s := s || jsonb_build_object('grades', n);

    -- chapter
    insert into chapters (id, grade_id, number, title, part, strands, summary, published, content_hash)
    values (v_id, v_grade, (c ->> 'number')::int, c ->> 'title',
            case when c ->> 'part' is null then null else 'Part ' || (c ->> 'part') end,
            c ->> 'strands', c ->> 'summary', p_publish, v_hash)
    on conflict (id) do update
      set title = excluded.title, part = excluded.part, strands = excluded.strands, summary = excluded.summary,
          number = excluded.number, content_hash = excluded.content_hash,
          published = chapters.published or p_publish
      where (chapters.title, chapters.part, chapters.strands, chapters.summary, chapters.number, chapters.content_hash,
             chapters.published)
            is distinct from
            (excluded.title, excluded.part, excluded.strands, excluded.summary, excluded.number, excluded.content_hash,
             chapters.published or p_publish);
    get diagnostics n = row_count; s := s || jsonb_build_object('chapters', n);

    -- topics, positioned by first appearance
    insert into topics (chapter_id, title, position)
    select v_id, t.topic, t.pos
    from (select q ->> 'topic' as topic, min(o)::int as pos
          from jsonb_array_elements(c -> 'questions') with ordinality as x(q, o)
          where q ->> 'topic' is not null group by q ->> 'topic') t
    on conflict (chapter_id, title) do update set position = excluded.position
      where topics.position is distinct from excluded.position;
    get diagnostics n = row_count; s := s || jsonb_build_object('topics', n);

    -- questions (re-activated if they come back)
    insert into questions (id, chapter_id, topic_id, kind, difficulty, image_path, image_caption, active)
    select q ->> 'id', v_id, tp.id, q ->> 'kind', coalesce((q ->> 'difficulty')::smallint, 2),
           q ->> 'image', q ->> 'image_caption', true
    from jsonb_array_elements(c -> 'questions') q
    left join topics tp on tp.chapter_id = v_id and tp.title = q ->> 'topic'
    on conflict (id) do update
      set chapter_id = excluded.chapter_id, topic_id = excluded.topic_id, kind = excluded.kind,
          difficulty = excluded.difficulty, image_path = excluded.image_path,
          image_caption = excluded.image_caption, active = true
      where (questions.chapter_id, questions.topic_id, questions.kind, questions.difficulty, questions.image_path,
             questions.image_caption, questions.active)
            is distinct from
            (excluded.chapter_id, excluded.topic_id, excluded.kind, excluded.difficulty, excluded.image_path,
             excluded.image_caption, true);
    get diagnostics n = row_count; s := s || jsonb_build_object('questions', n);

    update questions set active = false
    where chapter_id = v_id and active and id <> all (v_ids);
    get diagnostics n = row_count; s := s || jsonb_build_object('deactivated', n);

    -- wording in this medium
    insert into question_texts (question_id, medium, stem, options, explanation)
    select q ->> 'id', v_medium, q ->> 'stem',
           case when jsonb_typeof(q -> 'options') = 'array' then q -> 'options' end,
           k -> (q ->> 'id') ->> 'explanation'
    from jsonb_array_elements(c -> 'questions') q
    on conflict (question_id, medium) do update
      set stem = excluded.stem, options = excluded.options, explanation = excluded.explanation
      where (question_texts.stem, question_texts.options, question_texts.explanation)
            is distinct from (excluded.stem, excluded.options, excluded.explanation);
    get diagnostics n = row_count; s := s || jsonb_build_object('question_texts', n);

    -- answers (never returned or logged)
    insert into answer_keys (question_id, correct_index, correct_text)
    select kk.key, (kk.value ->> 'correct_index')::smallint, kk.value ->> 'correct_text'
    from jsonb_each(k) kk
    on conflict (question_id) do update
      set correct_index = excluded.correct_index, correct_text = excluded.correct_text
      where (answer_keys.correct_index, answer_keys.correct_text)
            is distinct from (excluded.correct_index, excluded.correct_text);
    get diagnostics n = row_count; s := s || jsonb_build_object('answer_keys', n);

    -- notes and practicals (one row per chapter and medium)
    if jsonb_typeof(c -> 'notes') = 'object' then
      insert into notes (chapter_id, medium, intro, sections)
      values (v_id, v_medium, coalesce(c -> 'notes' ->> 'intro', ''), coalesce(c -> 'notes' -> 'sections', '[]'))
      on conflict (chapter_id, medium) do update set intro = excluded.intro, sections = excluded.sections
        where (notes.intro, notes.sections) is distinct from (excluded.intro, excluded.sections);
      get diagnostics n = row_count; s := s || jsonb_build_object('notes', n);
    end if;
    if jsonb_typeof(c -> 'practical') = 'object' then
      insert into practicals (chapter_id, medium, intro, sections)
      values (v_id, v_medium, coalesce(c -> 'practical' ->> 'intro', ''), coalesce(c -> 'practical' -> 'sections', '[]'))
      on conflict (chapter_id, medium) do update set intro = excluded.intro, sections = excluded.sections
        where (practicals.intro, practicals.sections) is distinct from (excluded.intro, excluded.sections);
      get diagnostics n = row_count; s := s || jsonb_build_object('practicals', n);
    end if;

    -- activities: replaced as a set when anything differs
    if (select coalesce(jsonb_agg(jsonb_build_object('title', a.title, 'aim', a.aim, 'materials', a.materials, 'steps', a.steps,
                                                     'observation', a.observation, 'conclusion', a.conclusion,
                                                     'setup_image', a.setup_image) order by a.position), '[]')
        from activities a where a.chapter_id = v_id and a.medium = v_medium)
       is distinct from
       (select coalesce(jsonb_agg(jsonb_build_object('title', x ->> 'title', 'aim', x ->> 'aim',
                                                     'materials', coalesce(x -> 'materials', '[]'), 'steps', coalesce(x -> 'steps', '[]'),
                                                     'observation', coalesce(x ->> 'observation', ''),
                                                     'conclusion', coalesce(x ->> 'conclusion', ''),
                                                     'setup_image', x ->> 'setup_image') order by o), '[]')
        from jsonb_array_elements(coalesce(c -> 'activities', '[]')) with ordinality as y(x, o)) then
      delete from activities where chapter_id = v_id and medium = v_medium;
      insert into activities (chapter_id, medium, position, title, aim, materials, steps, observation, conclusion, setup_image)
      select v_id, v_medium, o::int, x ->> 'title', x ->> 'aim', coalesce(x -> 'materials', '[]'), coalesce(x -> 'steps', '[]'),
             coalesce(x ->> 'observation', ''), coalesce(x ->> 'conclusion', ''), x ->> 'setup_image'
      from jsonb_array_elements(coalesce(c -> 'activities', '[]')) with ordinality as y(x, o);
      get diagnostics n = row_count; s := s || jsonb_build_object('activities', n);
    end if;

    select coalesce(sum(value::int), 0) into v_total from jsonb_each_text(s);

    if p_dry_run then
      raise exception 'dry_run';   -- undo everything above; the counts survive in s / v_total
    end if;
  exception when raise_exception then
    if p_dry_run and sqlerrm = 'dry_run' then
      return jsonb_build_object('chapter_id', v_id, 'changed', v_total > 0, 'changes', v_total, 'dry_run', true, 'tables', s);
    end if;
    raise;
  end;

  return jsonb_build_object('chapter_id', v_id, 'changed', v_total > 0, 'changes', v_total, 'dry_run', false, 'tables', s);
end;
$$;
comment on function public.import_chapter(jsonb, boolean, boolean) is
  'Service role only: upsert one chapter file (questions, texts, keys, notes, activities, practicals). Idempotent; dry_run rolls back and reports.';

revoke all on function public.import_chapter(jsonb, boolean, boolean) from public, anon, authenticated;
grant execute on function public.import_chapter(jsonb, boolean, boolean) to service_role;
