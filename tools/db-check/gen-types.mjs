// Generate apps/web/src/lib/database.types.ts from the migrations, in the shape of
// `supabase gen types typescript` (so supabase-js typing works), without Docker.
// Usage: pnpm db:types        CI: pnpm db:types && git diff --exit-code (drift check)
import { writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { fresh } from './lib.mjs';

const root = process.argv[2] || path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const out = path.join(root, 'apps/web/src/lib/database.types.ts');
const { db } = await fresh(root, { seed: false });

const SCALAR = {
  text: 'string', varchar: 'string', bpchar: 'string', uuid: 'string', name: 'string', citext: 'string',
  timestamptz: 'string', timestamp: 'string', date: 'string', time: 'string', interval: 'string',
  int2: 'number', int4: 'number', int8: 'number', float4: 'number', float8: 'number', numeric: 'number',
  bool: 'boolean', json: 'Json', jsonb: 'Json', void: 'undefined', record: 'Json',
};
const tsType = (udt) => (udt.startsWith('_') ? `${SCALAR[udt.slice(1)] ?? 'unknown'}[]` : SCALAR[udt] ?? 'unknown');
const q = (s) => (/^[A-Za-z_][A-Za-z0-9_]*$/.test(s) ? s : JSON.stringify(s));

const cols = (await db.query(`
  select c.table_name, c.column_name, c.udt_name, c.is_nullable = 'YES' as nullable,
         c.column_default is not null as has_default, c.is_identity = 'YES' as identity,
         (c.is_generated = 'ALWAYS' or c.identity_generation = 'ALWAYS') as generated, t.table_type
  from information_schema.columns c
  join information_schema.tables t on t.table_schema = c.table_schema and t.table_name = c.table_name
  where c.table_schema = 'public'
  order by c.table_name, c.column_name`)).rows;

const fks = (await db.query(`
  select con.conname as name, src.relname as table_name, dst.relname as ref_table,
         (select array_agg(a.attname order by k.ord) from unnest(con.conkey) with ordinality k(n, ord)
            join pg_attribute a on a.attrelid = con.conrelid and a.attnum = k.n) as columns,
         (select array_agg(a.attname order by k.ord) from unnest(con.confkey) with ordinality k(n, ord)
            join pg_attribute a on a.attrelid = con.confrelid and a.attnum = k.n) as ref_columns,
         exists (select 1 from pg_index i where i.indrelid = con.conrelid and i.indisunique
                 and (i.indkey::int2[])::int2[] @> con.conkey and cardinality(i.indkey::int2[]) = cardinality(con.conkey)) as one_to_one
  from pg_constraint con
  join pg_class src on src.oid = con.conrelid join pg_namespace sn on sn.oid = src.relnamespace
  join pg_class dst on dst.oid = con.confrelid join pg_namespace dn on dn.oid = dst.relnamespace
  where con.contype = 'f' and sn.nspname = 'public' and dn.nspname = 'public'
  order by src.relname, con.conname`)).rows;

const fns = (await db.query(`
  select p.proname as name, pg_get_function_identity_arguments(p.oid) as ident,
         p.proargnames as arg_names, p.pronargdefaults as n_defaults,
         (select array_agg(t.typname order by k.ord) from unnest(p.proargtypes::oid[]) with ordinality k(oid, ord)
            join pg_type t on t.oid = k.oid) as arg_types,
         rt.typname as ret, p.proretset as setof
  from pg_proc p join pg_namespace n on n.oid = p.pronamespace join pg_type rt on rt.oid = p.prorettype
  where n.nspname = 'public' and p.prokind = 'f'
    and not exists (select 1 from pg_depend d where d.objid = p.oid and d.deptype = 'e')
  order by p.proname`)).rows;

const byTable = new Map();
for (const c of cols) {
  if (!byTable.has(c.table_name)) byTable.set(c.table_name, { type: c.table_type, cols: [] });
  byTable.get(c.table_name).cols.push(c);
}

const indent = (n) => ' '.repeat(n);
function rel(table) {
  const rows = fks.filter((f) => f.table_name === table);
  if (!rows.length) return '[]';
  return '[\n' + rows.map((f) => [
    `${indent(10)}{`,
    `${indent(12)}foreignKeyName: ${JSON.stringify(f.name)}`,
    `${indent(12)}columns: [${f.columns.map((c) => JSON.stringify(c)).join(', ')}]`,
    `${indent(12)}isOneToOne: ${f.one_to_one}`,
    `${indent(12)}referencedRelation: ${JSON.stringify(f.ref_table)}`,
    `${indent(12)}referencedColumns: [${f.ref_columns.map((c) => JSON.stringify(c)).join(', ')}]`,
    `${indent(10)}},`].join('\n')).join('\n') + `\n${indent(8)}]`;
}

function tableBlock(name, info) {
  const row = info.cols.map((c) => `${indent(10)}${q(c.column_name)}: ${tsType(c.udt_name)}${c.nullable ? ' | null' : ''}`);
  const ins = info.cols.map((c) => {
    if (c.generated) return `${indent(10)}${q(c.column_name)}?: never`;
    const opt = c.nullable || c.has_default || c.identity;
    return `${indent(10)}${q(c.column_name)}${opt ? '?' : ''}: ${tsType(c.udt_name)}${c.nullable ? ' | null' : ''}`;
  });
  const upd = info.cols.map((c) => c.generated
    ? `${indent(10)}${q(c.column_name)}?: never`
    : `${indent(10)}${q(c.column_name)}?: ${tsType(c.udt_name)}${c.nullable ? ' | null' : ''}`);
  return [`${indent(6)}${q(name)}: {`,
    `${indent(8)}Row: {`, ...row, `${indent(8)}}`,
    `${indent(8)}Insert: {`, ...ins, `${indent(8)}}`,
    `${indent(8)}Update: {`, ...upd, `${indent(8)}}`,
    `${indent(8)}Relationships: ${rel(name)}`,
    `${indent(6)}}`].join('\n');
}

function viewBlock(name, info) {
  const row = info.cols.map((c) => `${indent(10)}${q(c.column_name)}: ${tsType(c.udt_name)} | null`);
  return [`${indent(6)}${q(name)}: {`, `${indent(8)}Row: {`, ...row, `${indent(8)}}`,
    `${indent(8)}Relationships: []`, `${indent(6)}}`].join('\n');
}

function fnBlock(f) {
  const names = f.arg_names || [];
  const types = f.arg_types || [];
  const firstOptional = types.length - f.n_defaults;
  const args = types.map((t, i) => `${indent(10)}${q(names[i])}${i >= firstOptional ? '?' : ''}: ${tsType(t)}`);
  const ret = tsType(f.ret) + (f.setof ? '[]' : '');
  return [`${indent(6)}${q(f.name)}: {`,
    args.length ? [`${indent(8)}Args: {`, ...args, `${indent(8)}}`].join('\n') : `${indent(8)}Args: Record<PropertyKey, never>`,
    `${indent(8)}Returns: ${ret}`,
    `${indent(6)}}`].join('\n');
}

const tables = [...byTable].filter(([, i]) => i.type === 'BASE TABLE').map(([n, i]) => tableBlock(n, i));
const views = [...byTable].filter(([, i]) => i.type === 'VIEW').map(([n, i]) => viewBlock(n, i));
const functions = fns.map(fnBlock);

const text = `// Generated by \`pnpm db:types\` (tools/db-check/gen-types.mjs) from supabase/migrations.
// Do not edit by hand: CI regenerates this file and fails if it differs.
export type Json = string | number | boolean | null | { [key: string]: Json | undefined } | Json[]

export type Database = {
  public: {
    Tables: {
${tables.join('\n')}
    }
    Views: {
${views.join('\n')}
    }
    Functions: {
${functions.join('\n')}
    }
    Enums: {
      [_ in never]: never
    }
    CompositeTypes: {
      [_ in never]: never
    }
  }
}

type PublicSchema = Database["public"]

export type Tables<T extends keyof PublicSchema["Tables"]> = PublicSchema["Tables"][T]["Row"]
export type TablesInsert<T extends keyof PublicSchema["Tables"]> = PublicSchema["Tables"][T]["Insert"]
export type TablesUpdate<T extends keyof PublicSchema["Tables"]> = PublicSchema["Tables"][T]["Update"]
export type Views<T extends keyof PublicSchema["Views"]> = PublicSchema["Views"][T]["Row"]
export type FunctionArgs<T extends keyof PublicSchema["Functions"]> = PublicSchema["Functions"][T]["Args"]
export type FunctionReturns<T extends keyof PublicSchema["Functions"]> = PublicSchema["Functions"][T]["Returns"]
`;
writeFileSync(out, text);
console.log(`wrote ${path.relative(root, out)}: ${tables.length} tables, ${views.length} views, ${functions.length} functions`);
process.exit(0);
