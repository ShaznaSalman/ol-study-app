/** Paper I result (get_session_result / submit_session, stage 10), parsed defensively. */

type Obj = Record<string, unknown>;
const isObj = (v: unknown): v is Obj => typeof v === "object" && v !== null && !Array.isArray(v);
const num = (v: unknown): number | null => (typeof v === "number" && Number.isFinite(v) ? v : null);
const str = (v: unknown): string | null => (typeof v === "string" ? v : null);

type ChapterLine = { chapter_id: string; title: string; number: number; total: number; attempted: number; correct: number };
type QuestionLine = {
  question_id: string; chapter_id: string; is_correct: boolean; answered: boolean;
  correct_index: number | null; correct_text: string | null; explanation: string | null; time_ms: number | null;
};
type ExamResult = {
  score: number; total: number; percent: number; grade_letter: string; median_time_ms: number | null;
  flagged: boolean; auto_submitted: boolean; time_used_ms: number | null;
  per_chapter: ChapterLine[]; per_question: QuestionLine[];
};

export function parseExamResult(v: unknown): ExamResult {
  if (!isObj(v) || typeof v.score !== "number" || !Array.isArray(v.per_question)) throw new Error("bad exam result");
  return {
    score: v.score, total: num(v.total) ?? 0, percent: num(v.percent) ?? 0, grade_letter: str(v.grade_letter) ?? "",
    median_time_ms: num(v.median_time_ms), flagged: v.flagged === true, auto_submitted: v.auto_submitted === true,
    time_used_ms: num(v.time_used_ms),
    per_chapter: (Array.isArray(v.per_chapter) ? v.per_chapter : []).filter(isObj).map((c) => ({
      chapter_id: String(c.chapter_id), title: String(c.title ?? ""), number: num(c.number) ?? 0,
      total: num(c.total) ?? 0, attempted: num(c.attempted) ?? 0, correct: num(c.correct) ?? 0,
    })),
    per_question: v.per_question.filter(isObj).map((p) => ({
      question_id: String(p.question_id), chapter_id: String(p.chapter_id ?? ""), is_correct: p.is_correct === true,
      answered: p.answered === true, correct_index: num(p.correct_index), correct_text: str(p.correct_text),
      explanation: str(p.explanation), time_ms: num(p.time_ms),
    })),
  };
}

/** Answered in under 5 s and wrong: the "fast but wrong" list. */
export function fastButWrong(lines: QuestionLine[], limitMs = 5_000): QuestionLine[] {
  return lines.filter((l) => l.answered && !l.is_correct && l.time_ms !== null && l.time_ms < limitMs);
}
