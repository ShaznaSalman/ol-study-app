// Local check of supabase/migrations, seed and tests on PGlite (Postgres in WASM), for machines
// without Docker. CI still runs the real thing (supabase db reset + supabase test db).
// Usage: pnpm db:check   (or: node tools/db-check/run.mjs [repo root])
// Stubs what Supabase provides before migrations run: roles, default grants, auth.uid(), auth and
// storage schemas. pgTAP is replaced by a small plpgsql shim with the same function signatures.
import { readdirSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { fresh as freshDb, makeReader } from './lib.mjs';

const root = process.argv[2] || path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const read = makeReader(root);
const fresh = (opts) => freshDb(root, opts);

const { db: d0 } = await fresh();
console.log('migrations + seed OK; profiles:',
  (await d0.query('select handle, role from public.profiles order by handle')).rows.map((r) => r.handle + '/' + r.role).join(', '));

let failures = 0;
for (const f of readdirSync(path.join(root, 'supabase/tests')).filter((f) => f.endsWith('.sql')).sort()) {
  const { run } = await fresh();
  const sql = read('supabase/tests/' + f).replace(/create extension if not exists pgtap[^;]*;/i, '');
  const results = await run(f, sql);
  const lines = results.flatMap((r) => r.rows.map((row) => Object.values(row)[0])).filter((v) => typeof v === 'string');
  const tests = lines.filter((l) => /^(not )?ok \d+/.test(l));
  const bad = tests.filter((l) => l.startsWith('not ok'));
  const plan = (sql.match(/select plan\((\d+)\)/) || [])[1];
  failures += bad.length + (plan && +plan !== tests.length ? 1 : 0);
  console.log(`${f}: ${tests.length} tests, ${bad.length} failed, plan ${plan}${plan && +plan !== tests.length ? ' (MISMATCH)' : ''}`);
  bad.forEach((l) => console.log('   ', l));
}
// ---------------------------------------------------------------------------------------------
// Import check: load the real question bank through public.import_chapter (stage 5).
// ---------------------------------------------------------------------------------------------
{
  const { db } = await fresh();
  const manifest = JSON.parse(read('content/manifest.json'));
  const check = (ok, msg) => { if (!ok) failures++; console.log(`${ok ? 'ok' : 'not ok'} - import: ${msg}`); };
  const payloads = manifest.chapters.map((c) => [c, read('content/' + c.file)]);
  const t0 = Date.now();
  let changed1 = 0;
  for (const [, text] of payloads) {
    const r = await db.query('select public.import_chapter($1::jsonb, true, false) as r', [text]);
    changed1 += r.rows[0].r.changes;
  }
  console.log(`import: ${payloads.length} chapters, ${changed1} row changes, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
  let countsOk = true;
  for (const [c] of payloads) {
    const r = await db.query(`select kind, count(*)::int n from public.questions where chapter_id = $1 and active group by kind`, [c.id]);
    const got = Object.fromEntries(r.rows.map((x) => [x.kind, x.n]));
    for (const kind of ['mcq', 'one_word', 'structured', 'diagram']) {
      if ((got[kind] || 0) !== c.counts[kind]) { countsOk = false; console.log('   ', c.id, kind, got[kind] || 0, '!=', c.counts[kind]); }
    }
  }
  check(countsOk, 'active question counts per chapter equal manifest.json');
  const keys = (await db.query('select count(*)::int n from public.answer_keys')).rows[0].n;
  const qs = (await db.query('select count(*)::int n from public.questions')).rows[0].n;
  check(keys === qs && qs > 0, `answer_keys (${keys}) = questions (${qs})`);
  let changed2 = 0;
  for (const [, text] of payloads) changed2 += (await db.query('select public.import_chapter($1::jsonb, true, false) as r', [text])).rows[0].r.changes;
  check(changed2 === 0, `second run changes nothing (got ${changed2})`);
  await db.exec('update public.chapters set content_hash = null');
  let changed3 = 0;
  for (const [, text] of payloads) changed3 += (await db.query('select public.import_chapter($1::jsonb, true, false) as r', [text])).rows[0].r.changes;
  check(changed3 === payloads.length, `with hashes cleared, re-import touches only the ${payloads.length} chapter rows (got ${changed3})`);
  // remove one question: it is deactivated, its attempts survive
  const [c0, t0text] = payloads.find(([c]) => c.id === 'SL_OL.SCI.G11.C15');
  const p = JSON.parse(t0text); const gone = p.chapter.questions.pop(); delete p.answer_keys[gone.id];
  await db.exec(`insert into auth.users (id, email) values ('99999999-0000-0000-0000-000000000009', 'imp@test');
    insert into public.sessions (id, user_id, mode, question_ids) values ('99999999-0000-0000-0000-00000000000a', '99999999-0000-0000-0000-000000000009', 'quick', array['${gone.id}']);
    insert into public.attempts (session_id, user_id, question_id, is_correct, served_at) values ('99999999-0000-0000-0000-00000000000a', '99999999-0000-0000-0000-000000000009', '${gone.id}', true, now());`);
  const dry = (await db.query('select public.import_chapter($1::jsonb, false, true) as r', [JSON.stringify(p)])).rows[0].r;
  const stillActive = (await db.query('select active from public.questions where id = $1', [gone.id])).rows[0].active;
  check(dry.dry_run && dry.tables.deactivated === 1 && stillActive, 'dry run reports the deactivation and changes nothing');
  const real = (await db.query('select public.import_chapter($1::jsonb, false, false) as r', [JSON.stringify(p)])).rows[0].r;
  const after = (await db.query('select q.active, (select count(*)::int from public.attempts a where a.question_id = q.id) n from public.questions q where q.id = $1', [gone.id])).rows[0];
  check(real.tables.deactivated === 1 && after.active === false && after.n === 1, 'a removed question becomes inactive and keeps its attempts');
  const pub = (await db.query("select count(*)::int n from public.chapters where published and content_hash is not null")).rows[0].n;
  check(pub === payloads.length, `--publish published all ${payloads.length} chapters`);
  // students still cannot read answer keys after import
  await db.exec(`insert into auth.users (id, email) values ('99999999-0000-0000-0000-00000000000b', 'stu@test')`);
  const leak = await db.transaction(async (tx) => {
    await tx.exec(`set local role authenticated; set local request.jwt.claims = '{"sub":"99999999-0000-0000-0000-00000000000b"}'`);
    return (await tx.query('select count(*)::int n from public.answer_keys')).rows[0].n;
  });
  check(leak === 0, 'a student reads 0 answer_keys rows after import');
  let denied = false;
  try { await db.transaction(async (tx) => { await tx.exec('set local role authenticated'); await tx.query("select public.import_chapter('{}'::jsonb)"); }); }
  catch (e) { denied = /permission denied/.test(e.message); }
  check(denied, 'students cannot call import_chapter');
}

console.log(failures ? 'SUITE FAILED' : 'SUITE PASSED');
process.exit(failures ? 1 : 0);
