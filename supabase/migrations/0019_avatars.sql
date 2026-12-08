-- Customisable pixel avatars. An avatar is a short code of part numbers (skin, hair, eyes, outfit...), one
-- base-36 character per part, drawn by the app. It holds no personal data, so it may appear wherever the
-- handle does: the leaderboard and class lists.

alter table public.profiles add column avatar text null
  constraint profiles_avatar_format check (avatar ~ '^[0-9a-z]{10,16}$');
comment on column public.profiles.avatar is
  'Pixel avatar as part numbers, one base-36 character per part (10-16 characters). Null: the app draws one from the handle.';

-- Class lists: class-mates and teachers see the avatar next to the handle (new column added last).
create or replace view public.public_profiles with (security_barrier = true) as
  select p.user_id, p.handle, p.grade_id, p.role, p.avatar
  from public.profiles p
  where p.deleted_at is null and (
        p.user_id = (select auth.uid())
     or exists (select 1 from public.class_members me join public.class_members them on them.class_id = me.class_id
                where me.user_id = (select auth.uid()) and them.user_id = p.user_id)
     or exists (select 1 from public.class_members me join public.classes c on c.id = me.class_id
                where me.user_id = (select auth.uid()) and c.teacher_id = p.user_id)
     or exists (select 1 from public.classes c join public.class_members m on m.class_id = c.id
                where c.teacher_id = (select auth.uid()) and m.user_id = p.user_id));
comment on view public.public_profiles is 'Matrix: profiles - handle, grade_id, role and avatar of class-mates, class teachers and taught students. Never exposes other columns.';

-- Leaderboard: same as 0012, plus each row's avatar.
create or replace function public.my_leaderboard(p_scope_kind text, p_scope_id text default null, p_week text default 'this')
returns jsonb
language plpgsql security definer set search_path = public, pg_temp as $$
declare
  v_uid    uuid := app.signed_in_user();
  v_scope  text;
  v_week   date := app.monday(app.colombo_today()) - case when p_week = 'last' then 7 else 0 end;
  v_ranked int;
  v_me_points numeric;
  v_me_answered int;
  v_me_accuracy numeric;
  v_me_rank int;
  v_private int;
  v_top    jsonb;
begin
  if p_scope_kind = 'grade' then
    select grade_id into v_scope from profiles where user_id = v_uid;
    if v_scope is null then raise exception 'no_grade'; end if;
  elsif p_scope_kind = 'class' then
    if p_scope_id is null or not exists (select 1 from class_members m where m.user_id = v_uid and m.class_id::text = p_scope_id) then
      raise exception 'not_in_class';
    end if;
    v_scope := p_scope_id;
  else
    raise exception 'invalid_scope';
  end if;
  if p_week not in ('this', 'last') then raise exception 'invalid_week'; end if;

  -- this week from the view, last week from history; opt-out and deletion apply immediately
  with rows as (
    select l.user_id, l.points, l.answered, l.accuracy, l.rank from leaderboard_week l
    where p_week = 'this' and l.scope_kind = p_scope_kind and l.scope_id = v_scope
    union all
    select h.user_id, h.points, h.answered, h.accuracy, h.rank from leaderboard_history h
    where p_week = 'last' and h.scope_kind = p_scope_kind and h.scope_id = v_scope and h.week_start = v_week),
  live as (
    select r.*, p.handle, p.avatar from rows r join profiles p on p.user_id = r.user_id
    where p.leaderboard_opt_in and p.deleted_at is null)
  select count(*) filter (where rank is not null),
         coalesce(jsonb_agg(jsonb_build_object('handle', handle, 'avatar', avatar, 'points', points, 'answered', answered,
                                               'accuracy', accuracy, 'rank', rank, 'me', user_id = v_uid)
                            order by rank, handle) filter (where rank <= 20), '[]'::jsonb),
         (select r.points from rows r where r.user_id = v_uid),
         (select r.answered from rows r where r.user_id = v_uid),
         (select r.accuracy from rows r where r.user_id = v_uid),
         (select r.rank from rows r where r.user_id = v_uid),
         -- private rank: where the caller would be among the ranked players (also when opted out)
         1 + count(*) filter (where rank is not null and user_id <> v_uid
                              and points > coalesce((select r.points from rows r where r.user_id = v_uid), 1e9))
    into v_ranked, v_top, v_me_points, v_me_answered, v_me_accuracy, v_me_rank, v_private
  from live;
  if coalesce(v_me_answered, 0) < 20 then v_private := null; end if;
  if p_scope_kind = 'grade' and v_ranked < 10 then v_top := '[]'::jsonb; end if;

  return jsonb_build_object(
    'scope_kind', p_scope_kind, 'scope_id', v_scope, 'week_start', v_week,
    'enough_players', not (p_scope_kind = 'grade' and v_ranked < 10), 'ranked_players', v_ranked,
    'top', v_top,
    'me', case when v_me_answered is null then null else jsonb_build_object(
             'handle', (select handle from profiles where user_id = v_uid),
             'avatar', (select avatar from profiles where user_id = v_uid),
             'points', v_me_points, 'answered', v_me_answered, 'accuracy', v_me_accuracy,
             'rank', case when (select leaderboard_opt_in from profiles where user_id = v_uid) then v_me_rank end) end,
    'private_rank', v_private,
    'opted_in', (select leaderboard_opt_in from profiles where user_id = v_uid));
end;
$$;
comment on function public.my_leaderboard(text, text, text) is
  'Top 20 of a scope (grade, or a class the caller is in) plus the caller''s own row and private rank. Handles and avatars only; opted-out users never appear.';
