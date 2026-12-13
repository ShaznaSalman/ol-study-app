/**
 * A stand-in for local Supabase, for documentation screenshots only (no Docker needed).
 * Listens on :54321 like `supabase start`, accepts a fake session cookie and answers the app's
 * REST, RPC, auth and storage calls with sample data built from the real content files.
 *
 *   node tools/doc-screenshots/mock-supabase.cjs        (then run the app with `pnpm dev`)
 *
 * Signing in: the app's login sends an email link, which the mock cannot send. Open
 * http://localhost:54321/dev-login instead and pick a test user: it sets the session cookie and opens the app.
 * Paper downloads: the mock also stands in for the content service on :8000, returning a sample PDF.
 *
 * Never point a deployed app at this: it trusts any token and has no security at all.
 */
const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");

const PORT = 54321;
const CONTENT = path.join(__dirname, "../../content/SL_OL");
const DAY = 86400000;
const NOW = Date.now();
const iso = (ms) => new Date(ms).toISOString();
const dateOnly = (ms) => iso(ms).slice(0, 10);

/* ---------- deterministic "random" so every run gives the same screenshots ---------- */
function rng(seed) {
  let h = 2166136261;
  for (const c of String(seed)) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; };
}

/* ---------- users ---------- */
const { USERS, S, sessionCookie } = require("./ids.cjs");
const userById = (id) => Object.values(USERS).find((u) => u.id === id);

/* ---------- content tables from the real chapter files ---------- */
const T = {
  curricula: [{ id: "SL_OL", name: "Sri Lanka G.C.E. Ordinary Level" }],
  subjects: [], grades: [], chapters: [], topics: [], questions: [], question_texts: [], answer_keys: [],
  notes: [], activities: [], practicals: [], textbooks: [], papers: [], past_papers: [], chapter_weights: [],
};
const SUBJECT_NAMES = { SCI: "Science", ICT: "ICT" };
for (const subj of ["SCI", "ICT"]) {
  const sid = `SL_OL.${subj}`;
  T.subjects.push({ id: sid, curriculum_id: "SL_OL", code: subj, name: SUBJECT_NAMES[subj], basket: subj === "ICT" ? 2 : null });
  for (const g of ["G10", "G11"]) {
    const dir = path.join(CONTENT, subj, g);
    if (!fs.existsSync(dir)) continue;
    const gid = `${sid}.${g}`;
    T.grades.push({ id: gid, subject_id: sid, label: `Grade ${g.slice(1)}`, syllabus_version: "2015" });
    for (const f of fs.readdirSync(dir).filter((x) => /^ch\d+\.json$/.test(x)).sort()) {
      const { chapter: c, answer_keys: keys } = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
      T.chapters.push({ id: c.id, grade_id: gid, number: c.number, title: c.title, part: c.part ?? null, strands: c.strands ?? null,
        summary: c.summary ?? null, published: true, content_hash: null });
      T.chapter_weights.push({ chapter_id: c.id, paper1_share: 1 });
      const topicIds = {};
      for (const q of c.questions ?? []) {
        if (q.topic && !topicIds[q.topic]) {
          topicIds[q.topic] = `${c.id}.T${String(Object.keys(topicIds).length + 1).padStart(2, "0")}`;
          T.topics.push({ id: topicIds[q.topic], chapter_id: c.id, title: q.topic, position: Object.keys(topicIds).length });
        }
        T.questions.push({ id: q.id, chapter_id: c.id, topic_id: topicIds[q.topic] ?? null, kind: q.kind ?? "mcq", difficulty: q.difficulty ?? 1,
          active: true, source: "textbook", year: null, image_path: null, image_caption: null });
        const k = keys?.[q.id] ?? {};
        T.question_texts.push({ question_id: q.id, medium: "en", stem: q.stem, options: q.options ?? null, explanation: k.explanation ?? null });
        T.answer_keys.push({ question_id: q.id, correct_index: k.correct_index ?? 0, correct_text: k.correct_text ?? null });
      }
      if (c.notes) T.notes.push({ chapter_id: c.id, medium: "en", intro: c.notes.intro ?? "", sections: c.notes.sections ?? [] });
      (c.activities ?? []).forEach((a, i) => T.activities.push({ id: `${c.id}.A${i + 1}`, chapter_id: c.id, medium: "en", position: i + 1,
        title: a.title, aim: a.aim ?? "", materials: a.materials ?? [], steps: a.steps ?? [], observation: a.observation ?? "",
        conclusion: a.conclusion ?? "", setup_image: null }));
      if (c.practical) T.practicals.push({ chapter_id: c.id, medium: "en", intro: c.practical.intro ?? "", sections: c.practical.sections ?? [] });
      T.textbooks.push({ chapter_id: c.id, created_at: iso(NOW - 90 * DAY), first_page: c.number * 12 - 11, last_page: c.number * 12,
        size_bytes: 2_400_000, source: "EPD", storage_path: `${c.id}.pdf` });
      for (const kind of ["questions", "answers", "notes", "activities"]) {
        T.papers.push({ id: `${c.id}.${kind}`, chapter_id: c.id, kind, medium: "en", pages: kind === "notes" ? 6 : 8, size_bytes: 300_000,
          storage_path: `${c.id}/${kind}.pdf`, generated_at: iso(NOW - 20 * DAY), year: null, attribution: null, content_hash: null });
      }
    }
  }
}
const qText = Object.fromEntries(T.question_texts.map((q) => [q.question_id, q]));
const qKey = Object.fromEntries(T.answer_keys.map((k) => [k.question_id, k]));
const qById = Object.fromEntries(T.questions.map((q) => [q.id, q]));
const chById = Object.fromEntries(T.chapters.map((c) => [c.id, c]));
const gradeById = Object.fromEntries(T.grades.map((g) => [g.id, g]));
const subjById = Object.fromEntries(T.subjects.map((s) => [s.id, s]));
const qsOf = (ch) => T.questions.filter((q) => q.chapter_id === ch).map((q) => q.id);
const mcqsOf = (ch) => T.questions.filter((q) => q.chapter_id === ch && Array.isArray(qText[q.id].options)).map((q) => q.id);

for (const [i, year] of [2024, 2023, 2022].entries()) {
  for (const sid of ["SL_OL.SCI", "SL_OL.ICT"]) {
    const pool = T.chapters.filter((c) => c.grade_id.startsWith(sid)).flatMap((c) => mcqsOf(c.id).slice(i * 2, i * 2 + 2)).slice(0, 40);
    T.past_papers.push({ id: `${sid}.PP${year}`, subject_id: sid, year, medium: "en", duration_min: 60, published: true, question_ids: pool,
      paper2_pdf: `${sid}/${year}/paper2.pdf`, marking_scheme_pdf: `${sid}/${year}/scheme.pdf`, reviewed_by: "ADMN1",
      attribution: "Department of Examinations, Sri Lanka" });
  }
}

/* ---------- the student's history (generated) ---------- */
const STUDENT = USERS.student.id;
const MY_SUBJECTS = ["SL_OL.SCI", "SL_OL.ICT"];
const myChapters = T.chapters.filter((c) => c.grade_id.endsWith("G11") && MY_SUBJECTS.some((s) => c.grade_id.startsWith(s)));
const stats = {};
for (const c of T.chapters) {
  const r = rng(c.id);
  const total = mcqsOf(c.id).length || qsOf(c.id).length;
  const touched = myChapters.includes(c) ? r() < 0.8 : r() < 0.6;
  const answered = touched ? Math.max(6, Math.round(total * (0.15 + r() * 0.7))) : 0;
  const acc = 0.38 + r() * 0.55;
  const correct = Math.round(answered * acc);
  stats[c.id] = { total, answered, attempts: Math.round(answered * 1.2), correct, accuracy: answered ? correct / answered : null,
    last: answered ? NOW - Math.round(r() * 20) * DAY - 3600000 : null };
}

T.profiles = Object.values(USERS).map((u) => ({
  user_id: u.id, handle: u.handle, role: u.role, medium: "en", grade_id: "SL_OL.SCI.G11", exam_year: 2027, subject_ids: MY_SUBJECTS,
  leaderboard_opt_in: true, plan_email: true, onboarded_at: iso(NOW - 120 * DAY), created_at: iso(NOW - 120 * DAY),
  updated_at: iso(NOW - 5 * DAY), deleted_at: null, handle_changed_at: null, avatar: null,
}));
/** A few classmates with saved avatars; everyone else gets the one picked from their handle. */
const AVATARS = { X4MRT: "1543120610", Q2WEP: "4205335521", V7KAS: "0170247432" };
const syncPublic = () => { T.public_profiles = T.profiles.map((p) => ({ user_id: p.user_id, handle: p.handle, role: p.role, grade_id: p.grade_id, avatar: p.avatar })); };
syncPublic();

T.my_chapters = T.chapters.filter((c) => MY_SUBJECTS.some((s) => c.grade_id.startsWith(s))).map((c) => {
  const s = stats[c.id], g = gradeById[c.grade_id];
  return { chapter_id: c.id, title: c.title, number: c.number, part: c.part, strands: c.strands, grade_id: c.grade_id, grade_label: g.label,
    subject_id: g.subject_id, subject_name: subjById[g.subject_id].name, mcq_count: s.total, answered: s.answered, attempts: s.attempts,
    correct: s.correct, correct_attempts: s.correct, last_answered_at: s.last ? iso(s.last) : null };
});
T.chapter_progress = T.my_chapters.map((c) => ({ user_id: STUDENT, chapter_id: c.chapter_id, answered: c.answered, attempts: c.attempts,
  correct: c.correct, correct_attempts: c.correct, last_answered_at: c.last_answered_at }));
T.chapter_recent = T.my_chapters.filter((c) => c.answered).map((c) => ({ user_id: STUDENT, chapter_id: c.chapter_id,
  n: Math.min(40, c.answered), correct: Math.round(Math.min(40, c.answered) * (c.correct / c.answered)) }));
T.chapter_daily = T.my_chapters.filter((c) => c.answered).flatMap((c) => {
  const r = rng(c.chapter_id + "d"); const out = [];
  for (let d = 29; d >= 0; d--) if (r() < 0.45) { const a = 4 + Math.floor(r() * 12); out.push({ user_id: STUDENT, chapter_id: c.chapter_id, day: dateOnly(NOW - d * DAY), attempts: a, correct: Math.round(a * (0.45 + r() * 0.5)) }); }
  return out;
});
T.topic_progress = T.topics.filter((t) => stats[t.chapter_id].answered).map((t) => {
  const r = rng(t.id); const a = 3 + Math.floor(r() * 18);
  return { user_id: STUDENT, chapter_id: t.chapter_id, topic_id: t.id, topic_title: t.title, position: t.position, attempts: a, correct: Math.round(a * (0.3 + r() * 0.65)) };
});
T.user_speed_stats = [7, 30].flatMap((w) => [{ user_id: STUDENT, chapter_id: null, window_days: w, n: w === 7 ? 96 : 412, accuracy: w === 7 ? 0.78 : 0.72, median_time_ms: w === 7 ? 14200 : 15800 }]);
T.user_recent_speed = [{ user_id: STUDENT, chapter_id: null, n: 50, accuracy: 0.8, median_time_ms: 13600 }];
T.user_weekly_speed = Array.from({ length: 12 }, (_, i) => ({ user_id: STUDENT, chapter_id: null, week_start: dateOnly(NOW - (11 - i) * 7 * DAY),
  n: 40 + ((i * 37) % 60), accuracy: 0.55 + i * 0.022, median_time_ms: 21000 - i * 650 }));
T.user_badges = [
  { user_id: STUDENT, badge: "first_100", awarded_at: iso(NOW - 60 * DAY), detail: {} },
  { user_id: STUDENT, badge: "week_streak_4", awarded_at: iso(NOW - 9 * DAY), detail: {} },
  { user_id: STUDENT, badge: "chapter_mastered", awarded_at: iso(NOW - 3 * DAY), detail: { chapter_id: myChapters[1]?.id } },
];
T.activity_done = T.activities.filter((a, i) => i % 3 === 0).map((a) => ({ user_id: STUDENT, activity_id: a.id, done_at: iso(NOW - 4 * DAY) }));
T.notifications = [];
T.uploads = [
  ["Physics formula sheet", "application/pdf", "SL_OL.SCI", 1_200_000], ["Chemistry notes - acids", "image/jpeg", "SL_OL.SCI", 2_300_000],
  ["Biology diagrams", "application/pdf", "SL_OL.SCI", 4_100_000], ["ICT past paper answers", "application/pdf", "SL_OL.ICT", 900_000],
  ["Class notes 12 Nov", "image/png", null, 1_600_000],
].map(([title, mime, subject, size], i) => ({ id: `aaaaaaa${i}-0000-4000-8000-00000000000${i}`, user_id: STUDENT, title, mime_type: mime,
  subject_id: subject, size_bytes: size, status: "ready", reject_reason: null, storage_path: `${STUDENT}/u${i}`, thumb_path: `${STUDENT}/u${i}.thumb.png`,
  created_at: iso(NOW - (i + 1) * 5 * DAY), updated_at: iso(NOW - (i + 1) * 5 * DAY), checked_at: iso(NOW - (i + 1) * 5 * DAY) }));

/* sessions: one quiz in progress, one Paper I running, one Paper I finished */
const quizCh = myChapters.find((c) => c.strands === "Chemistry") ?? myChapters[0];
const quizQs = mcqsOf(quizCh.id).slice(0, 10);
const examQs = myChapters.filter((c) => c.grade_id.startsWith("SL_OL.SCI")).flatMap((c) => mcqsOf(c.id).slice(0, 3)).slice(0, 40);
T.sessions = [
  { id: S.quiz, user_id: STUDENT, mode: "quick", chapter_id: quizCh.id, question_ids: quizQs, started_at: iso(NOW - 600000), submitted_at: null, ends_at: null,
    flagged: false, fast_answer_count: 0, auto_submitted: false, paper_id: null, past_paper_id: null, flag_reason: null, flag_reviewed_at: null, retake_requested_at: null },
  { id: S.exam, user_id: STUDENT, mode: "timed", chapter_id: null, question_ids: examQs, started_at: iso(NOW - 18 * 60000), submitted_at: null, ends_at: iso(NOW + 42 * 60000),
    flagged: false, fast_answer_count: 0, auto_submitted: false, paper_id: null, past_paper_id: null, flag_reason: null, flag_reviewed_at: null, retake_requested_at: null },
  { id: S.done, user_id: STUDENT, mode: "timed", chapter_id: null, question_ids: examQs, started_at: iso(NOW - 2 * DAY), submitted_at: iso(NOW - 2 * DAY + 52 * 60000), ends_at: iso(NOW - 2 * DAY + 3600000),
    flagged: false, fast_answer_count: 0, auto_submitted: false, paper_id: null, past_paper_id: null, flag_reason: null, flag_reviewed_at: null, retake_requested_at: null },
];
// answers: quiz has 3 answered (1 wrong); running paper has 14 recorded; finished paper all answered
const answerOf = (qid, seed, wrongRate) => { const r = rng(qid + seed); const k = qKey[qid].correct_index ?? 0; const n = (qText[qid].options ?? [1, 2, 3, 4]).length;
  const right = r() > wrongRate; return { chosen: right ? k : (k + 1 + Math.floor(r() * (n - 1))) % n, right, time: 4000 + Math.floor(r() * 26000) }; };
const quizAnswers = Object.fromEntries(quizQs.slice(0, 3).map((q, i) => [q, i === 1 ? { ...answerOf(q, "w", 1) } : answerOf(q, "q", 0)]));
const examAnswers = Object.fromEntries(examQs.slice(0, 14).map((q) => [q, answerOf(q, "e", 0.3)]));
const doneAnswers = Object.fromEntries(examQs.map((q, i) => [q, i === 37 ? null : answerOf(q, "d", 0.32)]));
const examFlags = new Set(examQs.slice(5, 7));

/* classes */
T.classes = [
  { id: "c1a55000-0000-4000-8000-000000000001", name: "11-A Science", code: "SCI11A", grade_id: "SL_OL.SCI.G11", teacher_id: USERS.teacher.id, archived: false, created_at: iso(NOW - 80 * DAY), updated_at: iso(NOW - 3 * DAY) },
  { id: "c1a55000-0000-4000-8000-000000000002", name: "11-B Science", code: "SCI11B", grade_id: "SL_OL.SCI.G11", teacher_id: USERS.teacher.id, archived: false, created_at: iso(NOW - 70 * DAY), updated_at: iso(NOW - 6 * DAY) },
  { id: "c1a55000-0000-4000-8000-000000000003", name: "2025 revision group", code: "REV25X", grade_id: "SL_OL.SCI.G10", teacher_id: USERS.teacher.id, archived: true, created_at: iso(NOW - 400 * DAY), updated_at: iso(NOW - 200 * DAY) },
];
const CLASSMATES = ["STUD1", "K7QPM", "R2DXA", "M9TLB", "H4WZE", "J8NCU", "P3SVY", "Z6GRF", "T5BKH", "W2MQD", "D8LXN", "F3HTA", "B6PYE", "N4CRW"];
T.class_members = [
  ...CLASSMATES.map((h, i) => ({ class_id: T.classes[0].id, user_id: h === "STUD1" ? STUDENT : `cm-${h}`, joined_at: iso(NOW - (60 - i) * DAY) })),
  ...CLASSMATES.slice(3, 12).map((h) => ({ class_id: T.classes[1].id, user_id: `cm-${h}`, joined_at: iso(NOW - 50 * DAY) })),
];
T.teacher_requests = [];
T.plans = []; T.plan_items = []; T.review_queue = []; T.session_questions = [];
T.attempts = Object.entries(quizAnswers).map(([qid, x], i) => ({ id: i + 1, user_id: STUDENT, session_id: S.quiz, question_id: qid, chosen_index: x.chosen, chosen_text: null,
  is_correct: x.right, first_attempt: true, time_ms: x.time, served_at: iso(NOW - 500000), answered_at: iso(NOW - 400000 + i * 30000) }));

/* ---------- RPCs ---------- */
const mondayOf = (ms) => { const d = new Date(ms); const day = (d.getUTCDay() + 6) % 7; return Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate() - day); };
const qPublic = (qid, i, answer) => ({ id: qid, kind: qById[qid].kind, stem: qText[qid].stem, options: qText[qid].options, image_url: null, image_caption: null,
  position: i + 1, fallback: false, source: "textbook", year: null, answer });
const notebookCards = (chapterId) => mcqsOf(chapterId).slice(3, 8).map((qid, i) => {
  const k = qKey[qid].correct_index ?? 0; const n = qText[qid].options.length;
  return { question_id: qid, stem: qText[qid].stem, options: qText[qid].options, last_wrong_index: (k + 1 + (i % (n - 1))) % n, last_wrong_text: null,
    correct_index: k, correct_text: null, explanation: qText[qid].explanation, times_wrong: 1 + (i % 3), due_at: iso(NOW + (i - 1) * DAY) };
});
const nbChapters = myChapters.filter((c) => stats[c.id].answered).slice(0, 7).map((c, i) => ({ chapter_id: c.id, title: c.title, number: c.number,
  subject: subjById[gradeById[c.grade_id].subject_id].name, grade: gradeById[c.grade_id].label, due: [5, 3, 2, 0, 4, 1, 0][i], total: [14, 9, 7, 4, 11, 5, 3][i] }));

const RPC = {
  signups_open: () => true,
  suggest_handle: () => "STUD1",
  handle_available: () => "ok",
  my_notebook: (a) => ({ due_today: 15, due_week: 23, total: 53, chapters: nbChapters, cards: a.p_chapter_id ? notebookCards(a.p_chapter_id) : [] }),
  my_assignments: () => [
    { id: "a5519000-0000-4000-8000-000000000001", chapter_id: myChapters[2].id, chapter_title: myChapters[2].title, chapter_number: myChapters[2].number,
      class_name: "11-A Science", teacher_handle: "TEAC1", target: 20, due_date: dateOnly(NOW + 3 * DAY), done: 12 },
    { id: "a5519000-0000-4000-8000-000000000002", chapter_id: myChapters[4].id, chapter_title: myChapters[4].title, chapter_number: myChapters[4].number,
      class_name: "11-A Science", teacher_handle: "TEAC1", target: 15, due_date: dateOnly(NOW + 8 * DAY), done: 0 },
  ],
  my_week_summary: () => ({ this_week_answered: 96, this_week_accuracy: 0.78, last_week_answered: 131, last_week_accuracy: 0.71, streak_days: 6 }),
  my_repeated_mistakes: (a) => mcqsOf(a.p_chapter_id).slice(8, 11).map((qid, i) => ({ question_id: qid, stem: qText[qid].stem, options: qText[qid].options,
    times_wrong: 3 - i, correct_index: qKey[qid].correct_index, correct_text: null, explanation: qText[qid].explanation })),
  my_upload_usage: () => ({ used: 10_100_000, quota: 100_000_000, remaining: 89_900_000 }),
  my_classes: (a, u) => u.id === STUDENT ? [{ class_id: T.classes[0].id, name: "11-A Science", teacher: "TEAC1" }] : [],
  my_past_sittings: () => [
    { session_id: S.done, past_paper_id: "SL_OL.SCI.PP2023", started_at: iso(NOW - 9 * DAY), submitted: true, score: 29, total: 40 },
    { session_id: S.exam, past_paper_id: "SL_OL.SCI.PP2024", started_at: iso(NOW - DAY), submitted: false, score: 0, total: 40 },
  ],
  my_leaderboard: (a) => {
    const last = a.p_week && a.p_week !== dateOnly(mondayOf(NOW));
    const names = a.p_scope_kind === "class" ? CLASSMATES : ["X4MRT", "STUD1", ...CLASSMATES.slice(1), "Q2WEP", "V7KAS", "Y3NHU", "G8DFC", "C5JLR", "E9TBM", "L2XWK"];
    const r = rng("lb" + a.p_scope_kind + last);
    const rows = names.map((h) => { const answered = 25 + Math.floor(r() * 180); const acc = 0.5 + r() * 0.45; const correct = Math.round(answered * acc);
      return { handle: h, answered, accuracy: acc, points: Math.round(correct * acc * 10) / 10 }; }).sort((x, y) => y.points - x.points)
      .map((x, i) => ({ ...x, rank: i + 1, me: x.handle === "STUD1", avatar: x.handle === "STUD1" ? T.profiles.find((p) => p.handle === "STUD1")?.avatar ?? null : AVATARS[x.handle] ?? null }));
    const me = rows.find((x) => x.me);
    return { enough_players: true, ranked_players: rows.length, top: rows.slice(0, 20), private_rank: null, opted_in: true, me };
  },
  my_plan: () => {
    const week = mondayOf(NOW); const items = [];
    const weeks = 6; const pool = myChapters.slice();
    for (let w = 0; w < weeks; w++) {
      const ws = dateOnly(week + w * 7 * DAY);
      if (w === weeks - 1) {
        items.push({ id: `pi-${w}-p`, week_start: ws, kind: "paper1", chapter_id: null, grade_id: "SL_OL.SCI.G11", chapter_title: null, chapter_number: null,
          subject_name: "Science", grade_label: "Grade 11", target: 40, done: 0, carried_in: 0, reason: { paper1: true } });
      }
      for (let k = 0; k < 3; k++) {
        const c = pool[(w * 3 + k) % pool.length]; const s = stats[c.id]; const g = gradeById[c.grade_id];
        const reason = w === weeks - 1 ? { final: true } : !s.answered ? { never_attempted: true }
          : s.accuracy > 0.85 ? { maintenance: true, accuracy: s.accuracy, answers: s.answered }
          : { accuracy: s.accuracy, answers: s.answered, days_since_last: Math.round((NOW - s.last) / DAY), ...(w === 0 && k === 0 ? { carried: 6 } : {}) };
        items.push({ id: `pi-${w}-${k}`, week_start: ws, kind: "chapter", chapter_id: c.id, grade_id: c.grade_id, chapter_title: c.title, chapter_number: c.number,
          subject_name: subjById[g.subject_id].name, grade_label: g.label, target: 20 + k * 5, done: w === 0 ? [20, 9, 0][k] : 0, carried_in: w === 0 && k === 0 ? 6 : 0, reason });
      }
    }
    return { plan_id: "p1a00000-0000-4000-8000-000000000001", exam_date: dateOnly(week + weeks * 7 * DAY + 2 * DAY), subject_ids: MY_SUBJECTS, minutes_per_day: 45,
      capacity_per_week: 120, overflow_questions: 0, excluded_chapters: [], this_week: dateOnly(week), behind_by: 16, items };
  },
  // The quick quiz can be played to the end (for shots of the result card).
  mark_answer: (a) => {
    const qid = a.p_question_id, k = qKey[qid]; if (!k) return { error: "not_found" };
    const right = k.correct_index === a.p_chosen_index;
    quizAnswers[qid] = { right, chosen: a.p_chosen_index, time: 4200 };
    return { is_correct: right, correct_index: k.correct_index, correct_text: null, explanation: qText[qid].explanation, time_ms: 4200, chosen_index: a.p_chosen_index };
  },
  submit_session: (a) => {
    const s = T.sessions.find((x) => x.id === a.p_session_id); if (!s) return { error: "not_found" };
    s.submitted_at = iso(Date.now());
    const per_question = s.question_ids.map((qid) => { const x = quizAnswers[qid];
      return { question_id: qid, is_correct: !!x?.right, answered: !!x, correct_index: qKey[qid].correct_index, correct_text: null, explanation: qText[qid].explanation, time_ms: x?.time ?? null }; });
    const score = per_question.filter((p) => p.is_correct).length, total = per_question.length, percent = Math.round((score / total) * 1000) / 10;
    return { score, total, percent, grade_letter: percent >= 75 ? "A" : percent >= 65 ? "B" : percent >= 50 ? "C" : percent >= 35 ? "S" : "W", median_time_ms: 4200, flagged: false, per_question };
  },
  get_session_state: (a) => {
    const s = T.sessions.find((x) => x.id === a.p_session_id); if (!s) return { error: "not_found" };
    const qs = s.question_ids.map((qid, i) => {
      let answer = null;
      if (s.id === S.quiz && quizAnswers[qid]) { const x = quizAnswers[qid]; answer = { is_correct: x.right, correct_index: qKey[qid].correct_index, correct_text: null, explanation: qText[qid].explanation, time_ms: x.time, chosen_index: x.chosen }; }
      if (s.id === S.exam && examAnswers[qid]) answer = { recorded: true, chosen_index: examAnswers[qid].chosen };
      if (s.id === S.done && doneAnswers[qid]) { const x = doneAnswers[qid]; answer = { is_correct: x.right, correct_index: qKey[qid].correct_index, correct_text: null, explanation: qText[qid].explanation, time_ms: x.time, chosen_index: x.chosen }; }
      return qPublic(qid, i, answer);
    });
    return { session_id: s.id, mode: s.mode, chapter_id: s.chapter_id, ends_at: s.ends_at, server_now: iso(Date.now()), past_paper_id: s.past_paper_id,
      submitted: !!s.submitted_at, flagged_positions: s.id === S.exam ? [...examFlags].map((q) => s.question_ids.indexOf(q) + 1) : [], questions: qs };
  },
  get_session_result: (a) => {
    if (a.p_session_id !== S.done) return { error: "not_submitted" };
    const per_question = examQs.map((qid) => { const x = doneAnswers[qid];
      return { question_id: qid, chapter_id: qById[qid].chapter_id, is_correct: !!x?.right, answered: !!x, correct_index: qKey[qid].correct_index, correct_text: null,
        explanation: qText[qid].explanation, time_ms: x ? (x.right ? x.time : (qid.endsWith("1") || qid.endsWith("4") ? 3100 : x.time)) : null }; });
    const by = {};
    for (const p of per_question) { const c = chById[p.chapter_id]; by[c.id] ??= { chapter_id: c.id, title: c.title, number: c.number, total: 0, attempted: 0, correct: 0 };
      by[c.id].total++; if (p.answered) by[c.id].attempted++; if (p.is_correct) by[c.id].correct++; }
    const score = per_question.filter((p) => p.is_correct).length;
    return { score, total: 40, percent: Math.round((score / 40) * 100), grade_letter: score >= 30 ? "A" : score >= 26 ? "B" : score >= 22 ? "C" : "S", median_time_ms: 15400, flagged: false,
      auto_submitted: false, time_used_ms: 52 * 60000, per_chapter: Object.values(by), per_question };
  },
  class_roster: (a) => {
    const members = T.class_members.filter((m) => m.class_id === a.p_class_id);
    const handles = members.map((m) => (m.user_id === STUDENT ? "STUD1" : m.user_id.slice(3)));
    const chs = myChapters.filter((c) => c.grade_id.startsWith("SL_OL.SCI")).slice(0, 8);
    const students = handles.map((h) => { const r = rng("ro" + h); const ans = Math.floor(r() * 140);
      return { handle: h, answered_week: ans, accuracy_week: ans ? 0.45 + r() * 0.5 : null, last_active: ans ? iso(NOW - Math.floor(r() * 5) * DAY) : iso(NOW - 16 * DAY),
        grades: { Science: "ABCS"[Math.floor(r() * 4)] }, flagged: h === "J8NCU" ? 1 : 0 }; });
    const heat = handles.flatMap((h) => chs.map((c) => { const r = rng("h" + h + c.id); const n = Math.floor(r() * 45);
      return { handle: h, chapter_id: c.id, answered: n, accuracy: n ? 0.3 + r() * 0.65 : 0 }; })).filter((x) => x.answered);
    return { students, chapters: chs.map((c) => ({ chapter_id: c.id, number: c.number, title: c.title })), heat };
  },
  assignment_progress: (a) => {
    const handles = T.class_members.filter((m) => m.class_id === a.p_class_id).map((m) => (m.user_id === STUDENT ? "STUD1" : m.user_id.slice(3)));
    return [[2, 20, 3], [4, 15, 8], [0, 10, -4]].map(([ci, target, due], i) => ({ id: `a5519000-0000-4000-8000-00000000000${i + 1}`, chapter_id: myChapters[ci].id,
      chapter_title: myChapters[ci].title, target, due_date: dateOnly(NOW + due * DAY),
      students: handles.map((h) => { const d = Math.min(target, Math.floor(rng(h + i)() * target * 1.3)); return { handle: h, done: d, percent: Math.round((d / target) * 100) }; }) }));
  },
  class_flagged_sessions: () => [
    { session_id: "f1a90000-0000-4000-8000-000000000001", handle: "J8NCU", date: iso(NOW - 2 * DAY), median_ms: 1900, score: 9, total: 10, reviewed: false, retake_requested: false },
    { session_id: "f1a90000-0000-4000-8000-000000000002", handle: "P3SVY", date: iso(NOW - 9 * DAY), median_ms: 2400, score: 18, total: 20, reviewed: true, retake_requested: true },
  ],
  class_preview: () => ({ name: "11-A Science", teacher: "TEAC1", grade: "Grade 11" }),
  admin_teacher_requests: () => [
    { id: "7ea00000-0000-4000-8000-000000000001", handle: "N4CRW", email: "n.perera@school.example", school: "Royal College, Colombo 7", note: "I teach Grade 11 Science (3 classes).", created_at: iso(NOW - DAY) },
    { id: "7ea00000-0000-4000-8000-000000000002", handle: "B6PYE", email: "b.silva@school.example", school: "Mahamaya Girls' College, Kandy", note: "", created_at: iso(NOW - 3 * DAY) },
  ],
  admin_content_reports: () => mcqsOf(myChapters[3].id).slice(0, 3).map((qid, i) => ({ id: 101 + i, question_id: qid, reason: ["wrong_answer", "typo", "unclear"][i],
    note: ["I think option 2 is also correct.", "Spelling of 'sulphate'.", ""][i], stem: qText[qid].stem, created_at: iso(NOW - (i + 1) * DAY) })),
  my_past_papers: () => [],
};

/* ---------- a tiny PostgREST: filters, order, limit, single, count, simple embeds ---------- */
const singular = (t) => (/ies$/.test(t) ? t.replace(/ies$/, "y") : /(ss|sh|ch)es$/.test(t) ? t.replace(/es$/, "") : t.replace(/s$/, ""));
function splitTop(s) { const out = []; let depth = 0, cur = ""; for (const ch of s) { if (ch === "(") depth++; if (ch === ")") depth--; if (ch === "," && !depth) { out.push(cur.trim()); cur = ""; } else cur += ch; } if (cur.trim()) out.push(cur.trim()); return out; }
function project(table, row, select) {
  if (!select || select === "*") return { ...row };
  const out = {};
  for (const part of splitTop(select)) {
    const m = part.match(/^(?:(\w+):)?(\w+)(?:!\w+)?\((.*)\)$/s);
    if (!m) { const [col, alias] = part.split(":").reverse(); if (col === "*") Object.assign(out, row); else out[alias ?? col] = row[col]; continue; }
    const [, alias, rel, inner] = m; const relRows = T[rel] ?? [];
    const fk = `${singular(rel)}_id`;
    if (row[fk] !== undefined) { const target = relRows.find((r) => r.id === row[fk]); out[alias ?? rel] = target ? project(rel, target, inner) : null; }
    else { const back = `${singular(table)}_id`; const kids = relRows.filter((r) => r[back] === row.id);
      out[alias ?? rel] = inner.trim() === "count" ? [{ count: kids.length }] : kids.map((k) => project(rel, k, inner)); }
  }
  return out;
}
function parseVal(v) { if (v === "null") return null; if (v === "true") return true; if (v === "false") return false; return v; }
function test(rowVal, op, raw) {
  const v = parseVal(raw);
  const cmp = (x) => (typeof rowVal === "number" ? Number(x) : x);
  switch (op) {
    case "eq": return String(rowVal) === String(v) || rowVal === v;
    case "neq": return String(rowVal) !== String(v);
    case "gt": return rowVal > cmp(v); case "gte": return rowVal >= cmp(v);
    case "lt": return rowVal < cmp(v); case "lte": return rowVal <= cmp(v);
    case "is": return v === null ? rowVal === null || rowVal === undefined : rowVal === v;
    case "in": { const list = raw.replace(/^\(|\)$/g, "").split(",").map((x) => x.replace(/^"|"$/g, "")); return list.includes(String(rowVal)); }
    case "cs": { const list = raw.replace(/^\{|\}$/g, "").split(",").map((x) => x.replace(/^"|"$/g, "")); return Array.isArray(rowVal) && list.every((x) => rowVal.includes(x)); }
    case "like": case "ilike": return new RegExp("^" + raw.replace(/[%*]/g, ".*") + "$", op === "ilike" ? "i" : "").test(String(rowVal ?? ""));
    default: return true;
  }
}
function query(table, params, user) {
  let rows = (T[table] ?? []).slice();
  // row-level security, roughly: user-owned tables only show the caller's rows
  if (rows.length && "user_id" in rows[0] && !["profiles", "public_profiles", "class_members"].includes(table)) rows = rows.filter((r) => r.user_id === user.id);
  if (table === "classes") rows = rows.filter((r) => r.teacher_id === user.id || T.class_members.some((m) => m.class_id === r.id && m.user_id === user.id));
  for (const [k, v] of params) {
    if (["select", "order", "limit", "offset", "on_conflict", "columns"].includes(k)) continue;
    if (k === "or") continue;
    const neg = v.startsWith("not."); const body = neg ? v.slice(4) : v; const dot = body.indexOf(".");
    const op = body.slice(0, dot), val = body.slice(dot + 1);
    rows = rows.filter((r) => test(r[k], op, val) !== neg);
  }
  const order = params.get("order");
  if (order) for (const o of order.split(",").reverse()) { const [col, dir] = o.split("."); rows.sort((a, b) => (a[col] > b[col] ? 1 : a[col] < b[col] ? -1 : 0) * (dir === "desc" ? -1 : 1)); }
  const total = rows.length;
  const off = Number(params.get("offset") ?? 0); if (params.get("limit")) rows = rows.slice(off, off + Number(params.get("limit")));
  return { rows: rows.map((r) => project(table, r, params.get("select"))), total };
}

/* ---------- auth ---------- */
function userFromToken(auth) {
  try { const payload = JSON.parse(Buffer.from((auth ?? "").split(" ")[1].split(".")[1], "base64url").toString()); return userById(payload.sub); } catch { return null; }
}
const authUser = (u) => ({ id: u.id, aud: "authenticated", role: "authenticated", email: u.email, email_confirmed_at: iso(NOW - 120 * DAY),
  app_metadata: { provider: "email", providers: ["email"] }, user_metadata: {}, created_at: iso(NOW - 120 * DAY), updated_at: iso(NOW - DAY),
  factors: u.role === "admin" ? [{ id: "f0000000-0000-4000-8000-000000000001", factor_type: "totp", status: "verified", friendly_name: "Phone", created_at: iso(NOW - 100 * DAY), updated_at: iso(NOW - 100 * DAY) }] : [] });

/* ---------- placeholder files for signed storage links ---------- */
const PNG = fs.readFileSync(path.join(__dirname, "thumb.png"));
function pdf(title) {
  const text = `BT /F1 20 Tf 60 760 Td (${title.replace(/[()\\]/g, "")}) Tj 0 -30 Td /F1 12 Tf (Sample page for screenshots) Tj ET`;
  const objs = ["<< /Type /Catalog /Pages 2 0 R >>", "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
    "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
    `<< /Length ${text.length} >>\nstream\n${text}\nendstream`, "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"];
  let out = "%PDF-1.4\n"; const offs = [];
  objs.forEach((o, i) => { offs.push(out.length); out += `${i + 1} 0 obj\n${o}\nendobj\n`; });
  const x = out.length; out += `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n` + offs.map((o) => `${String(o).padStart(10, "0")} 00000 n \n`).join("");
  return Buffer.from(out + `trailer\n<< /Size ${objs.length + 1} /Root 1 0 R >>\nstartxref\n${x}\n%%EOF`);
}

/* ---------- server ---------- */
const send = (res, status, body, headers = {}) => {
  res.writeHead(status, { "Content-Type": "application/json", "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "*",
    "Access-Control-Allow-Methods": "*", "Access-Control-Expose-Headers": "Content-Range", ...headers });
  res.end(typeof body === "string" || Buffer.isBuffer(body) ? body : JSON.stringify(body));
};
const log = process.env.MOCK_LOG ? (...a) => console.log(...a) : () => {};

http.createServer((req, res) => {
  let raw = "";
  req.on("data", (c) => (raw += c));
  req.on("end", () => {
    const url = new URL(req.url, `http://localhost:${PORT}`);
    if (req.method === "OPTIONS") return send(res, 204, "");
    const user = userFromToken(req.headers.authorization);
    log(req.method, url.pathname + url.search, user?.handle ?? "-");

    if (url.pathname === "/dev-login") {
      const u = USERS[url.searchParams.get("as")];
      if (u) {
        const c = sessionCookie(u);
        return send(res, 302, "", { Location: "http://localhost:3000/", "Set-Cookie": `${c.name}=${c.value}; Path=/; SameSite=Lax; Max-Age=604800` });
      }
      const links = Object.entries(USERS).map(([k, x]) => `<li><a href="?as=${k}">${k}</a> (${x.handle}, ${x.email})</li>`).join("");
      return send(res, 200, `<!doctype html><meta charset=utf-8><title>Dev sign-in</title><body style="font:18px system-ui;margin:3rem">
<h1>Sign in to the local app as</h1><ul>${links}</ul><p>Mock only: no password, no email.</p>`, { "Content-Type": "text/html; charset=utf-8" });
    }
    if (url.pathname === "/auth/v1/user") return user ? send(res, 200, authUser(user)) : send(res, 401, { code: 401, msg: "invalid JWT" });
    if (url.pathname.startsWith("/auth/v1/")) return send(res, 200, {});

    if (url.pathname.startsWith("/storage/v1/object/sign/") && req.method === "POST") {
      const rest = url.pathname.slice("/storage/v1/object/sign/".length);
      const body = raw ? JSON.parse(raw) : {};
      if (body.paths) return send(res, 200, body.paths.map((p) => ({ path: p, signedURL: `/object/sign/${rest}/${p}?token=x`, error: null })));
      return send(res, 200, { signedURL: `/object/sign/${rest}?token=x` });
    }
    if (url.pathname.startsWith("/storage/v1/object/public/content-images/")) {
      // Figures in notes and activities: the real files from content/images.
      const rel = decodeURIComponent(url.pathname.slice("/storage/v1/object/public/content-images/".length));
      const file = path.join(__dirname, "../../content", rel);
      if (!rel.includes("..") && fs.existsSync(file)) {
        const type = { ".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml", ".jpg": "image/jpeg" }[path.extname(file)] ?? "application/octet-stream";
        return send(res, 200, fs.readFileSync(file), { "Content-Type": type });
      }
      return send(res, 404, { error: "not found" });
    }
    if (url.pathname.startsWith("/storage/v1/object/")) {
      if (/\.png$|thumb/.test(url.pathname)) return send(res, 200, PNG, { "Content-Type": "image/png" });
      return send(res, 200, pdf(decodeURIComponent(url.pathname.split("/").pop())), { "Content-Type": "application/pdf" });
    }

    if (url.pathname.startsWith("/rest/v1/rpc/")) {
      const fn = url.pathname.slice("/rest/v1/rpc/".length);
      const args = raw ? JSON.parse(raw) : Object.fromEntries(url.searchParams);
      const h = RPC[fn];
      if (!h) { log("  (no mock for rpc", fn, ")"); return send(res, 200, "null"); }
      const out = h(args, user ?? USERS.student);
      if (out && typeof out === "object" && !Array.isArray(out) && out.error) return send(res, 400, { code: "P0001", message: out.error, details: null, hint: null });
      return send(res, 200, out === undefined ? "null" : out);
    }

    if (url.pathname.startsWith("/rest/v1/")) {
      const table = url.pathname.slice("/rest/v1/".length);
      if (!T[table]) log("  (no table", table, ")");
      if (req.method === "PATCH" && table === "profiles") {
        const me = T.profiles.find((p) => p.user_id === (user ?? USERS.student).id);
        if (me) { Object.assign(me, JSON.parse(raw || "{}")); syncPublic(); }
        return send(res, 204, "");
      }
      if (req.method !== "GET" && req.method !== "HEAD") return send(res, 201, raw || "[]");
      const { rows, total } = query(table, url.searchParams, user ?? USERS.student);
      const headers = { "Content-Range": `0-${Math.max(0, rows.length - 1)}/${total}` };
      if (req.method === "HEAD") return send(res, 200, "", headers);
      if ((req.headers.accept ?? "").includes("vnd.pgrst.object")) {
        return rows.length === 1 ? send(res, 200, rows[0], headers) : send(res, 406, { code: "PGRST116", message: "JSON object requested, multiple (or no) rows returned", details: null, hint: null });
      }
      return send(res, 200, rows, headers);
    }
    send(res, 404, { message: "not mocked" });
  });
}).listen(PORT, () => console.log(`mock Supabase on http://localhost:${PORT}: ${T.chapters.length} chapters, ${T.questions.length} questions`));


/*
 * Stand-in for the content service (services/content) on :8000, which the app calls for paper and class-set
 * downloads. The real service checks that the token is truly signed, so it cannot run against this mock.
 * Here any mock session gets a sample PDF; no session gets 401, as in the real service.
 */
const CONTENT_PORT = 8000;
http.createServer((req, res) => {
  const cors = { "Access-Control-Allow-Origin": "http://localhost:3000", "Access-Control-Allow-Headers": "Authorization",
    "Access-Control-Expose-Headers": "Content-Disposition" };
  if (req.method === "OPTIONS") { res.writeHead(204, cors); return res.end(); }
  const url = new URL(req.url, `http://localhost:${CONTENT_PORT}`);
  const json = (status, body) => { res.writeHead(status, { ...cors, "Content-Type": "application/json" }); res.end(JSON.stringify(body)); };
  if (url.pathname === "/health") return json(200, { status: "ok", env: "mock" });
  const m = url.pathname.match(/^\/(papers|chapters)\/([^/]+)\/(download|class-set)$/);
  if (!m) return json(404, { detail: "not mocked" });
  const user = userFromToken(req.headers.authorization);
  if (!user) return json(401, { detail: "sign in to download" });
  const id = decodeURIComponent(m[2]), name = `${id.replace(/[^\w.-]+/g, "-")}${m[3] === "class-set" ? "-class-set" : ""}.pdf`;
  res.writeHead(200, { ...cors, "Content-Type": "application/pdf", "Content-Disposition": `attachment; filename="${name}"` });
  res.end(pdf(`${id} (sample PDF from the mock)`));
}).listen(CONTENT_PORT, () => console.log(`mock content service on http://localhost:${CONTENT_PORT}`));
