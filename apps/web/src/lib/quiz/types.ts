/**
 * Shapes returned by the quiz functions (stage 4 and 7). Parsed defensively: the client renders
 * only what these guards accept.
 */

type AnswerResult = {
  is_correct: boolean;
  correct_index: number | null;
  correct_text: string | null;
  explanation: string | null;
  time_ms: number | null;
  chosen_index?: number | null;
};

/** Timed papers before submitting: only the student's own choice, never whether it is right. */
type RecordedAnswer = { recorded: true; chosen_index: number | null };

export type QuizQuestion = {
  id: string;
  kind: string;
  stem: string;
  options: string[] | null;
  image_url: string | null;
  image_caption: string | null;
  position: number;
  fallback: boolean;
  /** "past_paper" questions show "Past paper <year>" (stage 13). */
  pastYear: number | null;
  answer: AnswerResult | RecordedAnswer | null;
};

export type SessionState = {
  session_id: string;
  mode: "quick" | "timed" | "past_paper" | "review";
  chapter_id: string | null;
  ends_at: string | null;
  /** The past paper being sat, if any (stage 13). */
  past_paper_id: string | null;
  /** Database time when this state was read (stage 10: the countdown never trusts the client clock). */
  server_now: string | null;
  submitted: boolean;
  questions: QuizQuestion[];
};

export type SubmitResult = {
  score: number;
  total: number;
  percent: number;
  grade_letter: string;
  median_time_ms: number | null;
  flagged: boolean;
  per_question: { question_id: string; is_correct: boolean; answered: boolean; correct_index: number | null;
                  correct_text: string | null; explanation: string | null; time_ms: number | null }[];
};

type Obj = Record<string, unknown>;
const isObj = (v: unknown): v is Obj => typeof v === "object" && v !== null && !Array.isArray(v);
const str = (v: unknown): string | null => (typeof v === "string" ? v : null);
const num = (v: unknown): number | null => (typeof v === "number" && Number.isFinite(v) ? v : null);

export function isRevealed(a: QuizQuestion["answer"]): a is AnswerResult {
  return a !== null && "is_correct" in a;
}

export function parseAnswer(v: unknown): AnswerResult | RecordedAnswer | null {
  if (!isObj(v)) return null;
  if (v.recorded === true) return { recorded: true, chosen_index: num(v.chosen_index) };
  if (typeof v.is_correct !== "boolean") return null;
  return {
    is_correct: v.is_correct, correct_index: num(v.correct_index), correct_text: str(v.correct_text),
    explanation: str(v.explanation), time_ms: num(v.time_ms), chosen_index: num(v.chosen_index),
  };
}

export function parseSessionState(v: unknown): SessionState {
  if (!isObj(v) || typeof v.session_id !== "string" || !Array.isArray(v.questions)) throw new Error("bad session state");
  const mode = v.mode as SessionState["mode"];
  return {
    session_id: v.session_id, mode, chapter_id: str(v.chapter_id), ends_at: str(v.ends_at), server_now: str(v.server_now), past_paper_id: str(v.past_paper_id),
    submitted: v.submitted === true,
    questions: v.questions.filter(isObj).map((q) => ({
      id: String(q.id), kind: String(q.kind), stem: String(q.stem ?? ""),
      options: Array.isArray(q.options) ? q.options.map(String) : null,
      image_url: str(q.image_url), image_caption: str(q.image_caption),
      position: num(q.position) ?? 0, fallback: q.fallback === true, answer: parseAnswer(q.answer),
      pastYear: q.source === "past_paper" ? num(q.year) : null,
    })),
  };
}

export function parseSubmit(v: unknown): SubmitResult {
  if (!isObj(v) || typeof v.score !== "number" || !Array.isArray(v.per_question)) throw new Error("bad submit result");
  return {
    score: v.score, total: num(v.total) ?? 0, percent: num(v.percent) ?? 0, grade_letter: str(v.grade_letter) ?? "",
    median_time_ms: num(v.median_time_ms), flagged: v.flagged === true,
    per_question: v.per_question.filter(isObj).map((p) => ({
      question_id: String(p.question_id), is_correct: p.is_correct === true, answered: p.answered === true,
      correct_index: num(p.correct_index), correct_text: str(p.correct_text), explanation: str(p.explanation), time_ms: num(p.time_ms),
    })),
  };
}

/** "4.2 s" from milliseconds. */
export function formatSeconds(ms: number | null | undefined): string {
  if (ms === null || ms === undefined) return "";
  return `${(Math.max(0, ms) / 1000).toFixed(1)} s`;
}
