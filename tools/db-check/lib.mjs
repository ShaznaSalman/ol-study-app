// Shared PGlite setup for db-check (run.mjs) and gen-types (gen-types.mjs).
// Stubs what Supabase provides before migrations run: roles, default grants, auth.uid(), auth and
// storage schemas. pgTAP is replaced by a small plpgsql shim with the same function signatures.
import { PGlite } from '@electric-sql/pglite';
import { readFileSync, readdirSync } from 'node:fs';
import path from 'node:path';

export function makeReader(root) {
  return (p) => readFileSync(path.join(root, p), 'utf8');
}

const prelude = `
create role anon nologin noinherit; create role authenticated nologin noinherit; create role service_role nologin noinherit bypassrls;
grant anon, authenticated, service_role to postgres;
create schema extensions; grant usage on schema extensions to public;
create function extensions.gen_salt(text) returns text language sql as $$ select 'salt' $$;
create function extensions.crypt(text, text) returns text language sql as $$ select md5($1 || $2) $$;
grant usage on schema public to anon, authenticated, service_role;
alter default privileges in schema public grant all on tables to anon, authenticated, service_role;
alter default privileges in schema public grant all on sequences to anon, authenticated, service_role;
alter default privileges in schema public grant execute on functions to anon, authenticated, service_role;
create schema auth; grant usage on schema auth to anon, authenticated, service_role;
create table auth.users (instance_id uuid, id uuid primary key, aud text, role text, email text unique,
  encrypted_password text, email_confirmed_at timestamptz, raw_app_meta_data jsonb, raw_user_meta_data jsonb,
  created_at timestamptz, updated_at timestamptz, confirmation_token text, email_change text,
  email_change_token_new text, recovery_token text);
create table auth.identities (id uuid primary key, user_id uuid references auth.users(id) on delete cascade,
  provider_id text, identity_data jsonb, provider text, last_sign_in_at timestamptz, created_at timestamptz, updated_at timestamptz);
create function auth.uid() returns uuid language sql stable as $$
  select coalesce(nullif(current_setting('request.jwt.claim.sub', true), ''),
                  (nullif(current_setting('request.jwt.claims', true), '')::jsonb ->> 'sub'))::uuid $$;
create schema storage; grant usage on schema storage to anon, authenticated, service_role;
create table storage.buckets (id text primary key, name text not null, public boolean default false);
create table storage.objects (id uuid primary key default gen_random_uuid(), bucket_id text references storage.buckets(id),
  name text not null, owner uuid default auth.uid(), created_at timestamptz default now());
alter table storage.objects enable row level security;
grant all on storage.objects, storage.buckets to anon, authenticated, service_role;
create function storage.foldername(name text) returns text[] language sql immutable as $$
  select (string_to_array(name, '/'))[1:array_length(string_to_array(name, '/'), 1) - 1] $$;
`;

const tapShim = `
create table extensions._tap (n serial, line text);
grant all on extensions._tap to public; grant all on sequence extensions._tap_n_seq to public;
create function extensions._emit(pass boolean, descr text) returns text language plpgsql as $$
declare k int; l text; begin
  select count(*) + 1 into k from extensions._tap;
  l := case when pass then 'ok ' else 'not ok ' end || k || ' - ' || coalesce(descr, '');
  insert into extensions._tap(line) values (l); return l; end $$;
create function extensions.plan(int) returns text language sql as $$ select '1..' || $1 $$;
create function extensions.ok(boolean, text) returns text language sql as $$ select extensions._emit(coalesce($1, false), $2) $$;
create function extensions.is(anyelement, anyelement, text) returns text language sql as $$
  select extensions._emit($1 is not distinct from $2, $3 || case when $1 is distinct from $2 then ' (got ' || coalesce($1::text,'NULL') || ', want ' || coalesce($2::text,'NULL') || ')' else '' end) $$;
create function extensions.matches(text, text, text) returns text language sql as $$ select extensions._emit(coalesce($1 ~ $2, false), $3) $$;
create function extensions.has_table(name, name, text) returns text language sql as $$
  select extensions._emit(exists(select 1 from pg_tables where schemaname = $1 and tablename = $2), $3) $$;
create function extensions.throws_ok(text, text, text, text) returns text language plpgsql as $$
begin execute $1; return extensions._emit(false, $4 || ' (no error raised)');
exception when others then
  return extensions._emit(sqlstate = $2 and ($3 is null or sqlerrm = $3),
    $4 || case when sqlstate <> $2 or ($3 is not null and sqlerrm <> $3) then ' (got ' || sqlstate || ': ' || sqlerrm || ')' else '' end); end $$;
create function extensions.lives_ok(text, text) returns text language plpgsql as $$
begin execute $1; return extensions._emit(true, $2);
exception when others then return extensions._emit(false, $2 || ' (' || sqlstate || ': ' || sqlerrm || ')'); end $$;
create function extensions.finish() returns setof text language sql as $$
  select 'done: ' || count(*) || ' tests, ' || count(*) filter (where line like 'not ok%') || ' failed' from extensions._tap $$;
`;

export async function fresh(root, { seed = true } = {}) {
  const read = makeReader(root);
  const db = new PGlite();
  const run = async (name, sql) => {
    try { return await db.exec(sql); }
    catch (e) { console.log('FAIL', name, '\n   ', e.message); process.exit(1); }
  };
  await run('prelude', prelude);
  for (const f of readdirSync(path.join(root, 'supabase/migrations')).filter((f) => f.endsWith('.sql')).sort()) {
    await run(f, read('supabase/migrations/' + f).replace(/create extension if not exists pgcrypto[^;]*;/i, ''));
  }
  if (seed) {
  // seed files in the order supabase/config.toml lists them
  const cfg = read('supabase/config.toml');
  const seeds = JSON.parse((cfg.match(/sql_paths\s*=\s*(\[[^\]]*\])/) || [, '["./seed/dev_seed.sql"]'])[1]);
  for (const f of seeds) await run(f, read('supabase/' + f.replace(/^\.\//, '')));
  }
  await run('tap shim', tapShim);
  await run('search_path', 'set search_path = public, extensions');
  return { db, run };
}

