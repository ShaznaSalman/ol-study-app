// Stage 8/10 performance check: 1,000,000 synthetic attempts from 2,000 users, then time every query
// /progress runs for one student (as that student, through RLS). Usage: pnpm db:perf
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { fresh, makeReader } from './lib.mjs';

const root = process.argv[2] || path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const read = makeReader(root);
const USERS = Number(process.env.PERF_USERS ?? 2000);
const PER_USER = Number(process.env.PERF_PER_USER ?? 500);
const BUDGET_MS = 300;

const { db } = await fresh(root);
const t0 = Date.now();
const manifest = JSON.parse(read('content/manifest.json'));
for (const c of manifest.chapters) await db.query('select public.import_chapter($1::jsonb, true, false)', [read('content/' + c.file)]);
console.log(`imported ${manifest.chapters.length} chapters in ${((Date.now() - t0) / 1000).toFixed(1)} s`);

const t1 = Date.now();
await db.exec(`
  create temp table qpick as select row_number() over (order by id) - 1 as i, id from public.questions where kind = 'mcq' and active;
  insert into auth.users (id, email)
    select ('00000000-0000-4000-8000-' || lpad(to_hex(u), 12, '0'))::uuid, 'perf' || u || '@perf.test' from generate_series(1, ${USERS}) u;
  insert into public.sessions (id, user_id, mode, question_ids, started_at, submitted_at)
    select ('00000000-0000-4000-9' || lpad(to_hex(s), 3, '0') || '-' || lpad(to_hex(u), 12, '0'))::uuid,
           ('00000000-0000-4000-8000-' || lpad(to_hex(u), 12, '0'))::uuid, 'quick', array['x'],
           now() - interval '60 days', now() - interval '60 days'
    from generate_series(1, ${USERS}) u, generate_series(0, 2) s;
  alter table public.attempts disable trigger attempts_first_attempt;
  alter table public.attempts disable trigger attempts_review_queue;
`);
const nq = (await db.query('select count(*)::int n from qpick')).rows[0].n;
for (let start = 1; start <= USERS; start += 200) {
  const end = Math.min(USERS, start + 199);
  await db.exec(`
    insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at, first_attempt)
    select ('00000000-0000-4000-9' || lpad(to_hex(n % 3), 3, '0') || '-' || lpad(to_hex(u), 12, '0'))::uuid,
           ('00000000-0000-4000-8000-' || lpad(to_hex(u), 12, '0'))::uuid,
           q.id, ((u * 7 + n * 13) % 10) < 7,
           now() - (n % 45) * interval '1 day' - interval '10 seconds',
           now() - (n % 45) * interval '1 day', true
    from generate_series(${start}, ${end}) u cross join generate_series(1, ${PER_USER}) n
    join qpick q on q.i = (u * 131 + n) % ${nq};`);
}
await db.exec(`alter table public.attempts enable trigger attempts_first_attempt;
  alter table public.attempts enable trigger attempts_review_queue;
  insert into public.review_queue (user_id, question_id, due_at, interval_days, streak, last_result, times_wrong)
    select user_id, question_id, max(answered_at) + interval '1 day', 1, 0, false, count(*)::int
    from public.attempts where not is_correct group by 1, 2;
  update public.profiles set grade_id = 'SL_OL.SCI.G10' where user_id::text like '00000000-0000-4000-8000-%';
  analyze; refresh materialized view public.weekly_user_stats;`);
const total = (await db.query('select count(*)::int n from public.attempts')).rows[0].n;
console.log(`generated ${total.toLocaleString()} attempts for ${USERS} users in ${((Date.now() - t1) / 1000).toFixed(1)} s`);

const user = '00000000-0000-4000-8000-' + Math.min(1234, Math.ceil(USERS / 2)).toString(16).padStart(12, '0');
const chapter = (await db.query(
  `select q.chapter_id from public.attempts a join public.questions q on q.id = a.question_id where a.user_id = $1 group by 1 order by count(*) desc limit 1`, [user])).rows[0].chapter_id;

const QUERIES = {
  my_chapters: `select chapter_id, mcq_count, answered, correct, attempts, correct_attempts, last_answered_at from public.my_chapters`,
  chapter_recent: `select * from public.chapter_recent where user_id = '${user}'`,
  my_week_summary: `select public.my_week_summary()`,
  topic_progress: `select * from public.topic_progress where user_id = '${user}' and chapter_id = '${chapter}'`,
  chapter_daily: `select * from public.chapter_daily where user_id = '${user}' and chapter_id = '${chapter}' and day > current_date - 30`,
  my_repeated_mistakes: `select public.my_repeated_mistakes('${chapter}')`,
  // stage 10
  user_speed_stats: `select * from public.user_speed_stats where user_id = '${user}' and (chapter_id is null or chapter_id = '${chapter}')`,
  user_recent_speed: `select * from public.user_recent_speed where user_id = '${user}' and (chapter_id is null or chapter_id = '${chapter}')`,
  user_weekly_speed: `select * from public.user_weekly_speed where user_id = '${user}' and chapter_id is null`,
};

let failed = false;
await db.transaction(async (tx) => {
  await tx.exec(`set local role authenticated; set local request.jwt.claims = '{"sub":"${user}","role":"authenticated"}'`);
  for (const [name, sql] of Object.entries(QUERIES)) {
    await tx.query(sql);                                 // warm
    const times = [];
    for (let i = 0; i < 3; i++) { const s = performance.now(); await tx.query(sql); times.push(performance.now() - s); }
    const ms = Math.min(...times);
    const plan = (await tx.query('explain ' + sql)).rows.map((r) => r['QUERY PLAN']).join('\n');
    const isFunction = /^select public\./.test(sql);
    const usesIndex = isFunction || /Index|Bitmap/.test(plan);
    const ok = ms < BUDGET_MS;
    failed ||= !ok;
    console.log(`${ok ? 'ok    ' : 'SLOW  '} ${name.padEnd(22)} ${ms.toFixed(1).padStart(7)} ms   ${isFunction ? 'function' : usesIndex ? 'index' : 'NO INDEX'}`);
    if (!ok || !usesIndex || process.env.PERF_PLANS) console.log(plan.split('\n').map((l) => '        ' + l).join('\n'));
  }
});
const pageMs = await db.transaction(async (tx) => {
  await tx.exec(`set local role authenticated; set local request.jwt.claims = '{"sub":"${user}","role":"authenticated"}'`);
  const s = performance.now();
  await Promise.all([tx.query(QUERIES.my_chapters), tx.query(QUERIES.chapter_recent), tx.query(QUERIES.my_week_summary),
                     tx.query(QUERIES.user_speed_stats), tx.query(QUERIES.user_recent_speed), tx.query(QUERIES.user_weekly_speed)]);
  return performance.now() - s;
});
// Stage 12: the 5-minute leaderboard refresh (rollover + view + badges) and one student's board.
{
  let s0 = performance.now();
  await db.exec('select app.refresh_leaderboard()');
  console.log(`info   refresh_leaderboard first run (all students) ${(performance.now() - s0).toFixed(0)} ms`);
  // steady state: 200 answers arrive between runs, then the 5-minute job runs again
  await db.exec(`insert into public.attempts (session_id, user_id, question_id, is_correct, served_at, answered_at)
    select a.session_id, a.user_id, q.id, true, now() - interval '5 seconds', now()
    from (select distinct on (user_id) session_id, user_id from public.attempts order by user_id limit 200) a
    cross join lateral (select id from public.questions x where not exists
      (select 1 from public.attempts y where y.session_id = a.session_id and y.question_id = x.id) limit 1) q`);
  s0 = performance.now();
  await db.exec('select app.refresh_leaderboard()');
  const refreshMs = performance.now() - s0;
  console.log(`${refreshMs < 30_000 ? 'ok    ' : 'SLOW  '} refresh_leaderboard  ${refreshMs.toFixed(1).padStart(9)} ms   (every 5 min, steady state; budget 30 s)`);
  if (refreshMs >= 30_000) failed = true;
  const boardMs = await db.transaction(async (tx) => {
    await tx.exec(`set local role authenticated; set local request.jwt.claims = '{"sub":"${user}","role":"authenticated"}'`);
    await tx.query(`select public.my_leaderboard('grade')`);
    const s = performance.now();
    await tx.query(`select public.my_leaderboard('grade')`);
    return performance.now() - s;
  });
  console.log(`${boardMs < BUDGET_MS ? 'ok    ' : 'SLOW  '} my_leaderboard        ${boardMs.toFixed(1).padStart(7)} ms   (budget ${BUDGET_MS} ms)`);
  if (boardMs >= BUDGET_MS) failed = true;
}

// Stage 11: build_plan for one user over every subject (50 chapters) must take under 200 ms.
const planMs = await db.transaction(async (tx) => {
  await tx.exec(`set local role authenticated; set local request.jwt.claims = '{"sub":"${user}","role":"authenticated"}'`);
  const subjects = (await tx.query(`select array_agg(distinct g.subject_id) s from public.chapters c join public.grades g on g.id = c.grade_id where c.published`)).rows[0].s;
  const exam = new Date(Date.now() + 120 * 86400000).toISOString().slice(0, 10);
  await tx.query('select public.build_plan($1::date, $2::text[], 20)', [exam, subjects]);   // warm
  const s = performance.now();
  await tx.query('select public.build_plan($1::date, $2::text[], 20)', [exam, subjects]);
  return performance.now() - s;
});
console.log(`${planMs < 200 ? 'ok    ' : 'SLOW  '} build_plan (50 chapters) ${planMs.toFixed(1).padStart(7)} ms   (budget 200 ms)`);
if (planMs >= 200) failed = true;
console.log(`/progress database time (6 queries): ${pageMs.toFixed(1)} ms (budget ${BUDGET_MS} ms)`);
if (pageMs >= BUDGET_MS) failed = true;
console.log(failed ? 'PERF FAILED' : 'PERF PASSED');
process.exit(failed ? 1 : 0);
