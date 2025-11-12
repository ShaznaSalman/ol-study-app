-- Stage 17 (migration 0018): Sinhala and Tamil medium.
--
-- One question id and one progress record across mediums: a translation only adds question_texts,
-- notes and activities rows in 'si' or 'ta'; English rows are never touched. start_session already
-- falls back to English per question (fallback = true). chapter_mediums records how complete each
-- chapter is in each medium and who reviewed the translation.

create table public.chapter_mediums (
  chapter_id  text not null references public.chapters(id) on delete cascade,
  medium      text not null check (medium in ('si', 'ta')),
  translated  int  not null default 0,
  total       int  not null default 0,
  complete    boolean not null default false,
  reviewed_by text not null,
  reviewed_on date not null,
  updated_at  timestamptz not null default now(),
  primary key (chapter_id, medium)
);
comment on table public.chapter_mediums is 'Translation status per chapter and medium; complete when every active question has a text in that medium.';
alter table public.chapter_mediums enable row level security;
create policy chapter_mediums_read on public.chapter_mediums for select to authenticated
  using (exists (select 1 from public.chapters c where c.id = chapter_id));
revoke all on public.chapter_mediums from anon;
grant select on public.chapter_mediums to authenticated;

create or replace function public.import_translation(p_payload jsonb) returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_ch     text := p_payload->>'chapter_id';
  v_medium text := p_payload->>'medium';
  q        record;
  en       question_texts%rowtype;
  v_total  int;
  v_done   int;
  sec      jsonb;
  i        int;
  en_notes notes%rowtype;
  v_sections jsonb := '[]'::jsonb;
  a        record;
begin
  if v_medium not in ('si', 'ta') then raise exception 'invalid medium %', v_medium; end if;
  if coalesce(p_payload->>'reviewed_by', '') = '' or p_payload->>'reviewed_on' is null then
    raise exception 'a translation needs reviewed_by and reviewed_on';
  end if;
  if not exists (select 1 from chapters where id = v_ch) then raise exception 'unknown chapter %', v_ch; end if;

  for q in select key as id, value as t from jsonb_each(coalesce(p_payload->'questions', '{}'::jsonb)) loop
    select * into en from question_texts x
    where x.question_id = q.id and x.medium = 'en'
      and exists (select 1 from questions qq where qq.id = q.id and qq.chapter_id = v_ch);
    if not found then raise exception 'unknown question % in %', q.id, v_ch; end if;
    if coalesce(jsonb_array_length(en.options), 0) <> coalesce(jsonb_array_length(q.t->'options'), 0) then
      raise exception 'option count differs from English for %', q.id;
    end if;
    insert into question_texts (question_id, medium, stem, options, explanation)
    values (q.id, v_medium, q.t->>'stem', q.t->'options', q.t->>'explanation')
    on conflict (question_id, medium) do update
      set stem = excluded.stem, options = excluded.options, explanation = excluded.explanation;
  end loop;

  -- notes: the English structure (equations, images) with translated headings and points
  if p_payload ? 'notes' then
    select * into en_notes from notes where chapter_id = v_ch and medium = 'en';
    if found then
      for i in 0 .. jsonb_array_length(en_notes.sections) - 1 loop
        sec := en_notes.sections->i;
        if (p_payload->'notes'->'sections'->i) is not null then
          sec := sec || jsonb_build_object('heading', p_payload->'notes'->'sections'->i->>'heading',
                                           'points', p_payload->'notes'->'sections'->i->'points');
        end if;
        v_sections := v_sections || jsonb_build_array(sec);
      end loop;
      insert into notes (chapter_id, medium, intro, sections)
      values (v_ch, v_medium, coalesce(p_payload->'notes'->>'intro', en_notes.intro), v_sections)
      on conflict (chapter_id, medium) do update set intro = excluded.intro, sections = excluded.sections;
    end if;
  end if;

  -- activities, by position, keeping the English set-up images
  for a in select x.*, p_payload->'activities'->(x.position - 1) as t
           from activities x where x.chapter_id = v_ch and x.medium = 'en' order by x.position loop
    continue when a.t is null;
    insert into activities (chapter_id, medium, position, title, aim, materials, steps, observation, conclusion, setup_image)
    values (v_ch, v_medium, a.position, a.t->>'title', a.t->>'aim', coalesce(a.t->'materials', '[]'), coalesce(a.t->'steps', '[]'),
            coalesce(a.t->>'observation', ''), coalesce(a.t->>'conclusion', ''), a.setup_image)
    on conflict (chapter_id, medium, position) do update
      set title = excluded.title, aim = excluded.aim, materials = excluded.materials, steps = excluded.steps,
          observation = excluded.observation, conclusion = excluded.conclusion;
  end loop;

  select count(*), count(*) filter (where exists (select 1 from question_texts t where t.question_id = q2.id and t.medium = v_medium))
    into v_total, v_done
  from questions q2 where q2.chapter_id = v_ch and q2.active and q2.source = 'original';
  insert into chapter_mediums (chapter_id, medium, translated, total, complete, reviewed_by, reviewed_on, updated_at)
  values (v_ch, v_medium, v_done, v_total, v_done = v_total and v_total > 0, p_payload->>'reviewed_by', (p_payload->>'reviewed_on')::date, now())
  on conflict (chapter_id, medium) do update
    set translated = excluded.translated, total = excluded.total, complete = excluded.complete,
        reviewed_by = excluded.reviewed_by, reviewed_on = excluded.reviewed_on, updated_at = now();
  return jsonb_build_object('chapter_id', v_ch, 'medium', v_medium, 'translated', v_done, 'total', v_total,
                            'complete', v_done = v_total and v_total > 0);
end;
$$;
comment on function public.import_translation(jsonb) is
  'Service role: writes Sinhala/Tamil question texts, notes and activities for a chapter (English untouched) and updates chapter_mediums.';
revoke all on function public.import_translation(jsonb) from public, anon, authenticated;
grant execute on function public.import_translation(jsonb) to service_role;
