import { describe, expect, it } from "vitest";
import { fastButWrong, parseExamResult } from "./result";

const line = (id: string, is_correct: boolean, answered: boolean, time_ms: number | null) => ({
  question_id: id, chapter_id: "C1", is_correct, answered, correct_index: 0, correct_text: null, explanation: null, time_ms,
});

describe("exam result", () => {
  it("lists only answered, wrong, under-5-second questions as fast but wrong", () => {
    const lines = [line("a", false, true, 3_000), line("b", true, true, 2_000), line("c", false, true, 5_000),
                   line("d", false, false, null), line("e", false, true, 4_999)];
    expect(fastButWrong(lines).map((l) => l.question_id)).toEqual(["a", "e"]);
  });
  it("parses per-chapter counts that add up to the total", () => {
    const r = parseExamResult({
      score: 30, total: 40, percent: 75, grade_letter: "A", median_time_ms: 12_000, flagged: false, auto_submitted: true,
      time_used_ms: 3_600_000,
      per_chapter: [{ chapter_id: "C1", title: "One", number: 1, total: 23, attempted: 20, correct: 18 },
                    { chapter_id: "C2", title: "Two", number: 2, total: 17, attempted: 15, correct: 12 }],
      per_question: [],
    });
    expect(r.per_chapter.reduce((s, c) => s + c.total, 0)).toBe(40);
    expect(r.auto_submitted).toBe(true);
    expect(() => parseExamResult({ nope: 1 })).toThrow();
  });
});
