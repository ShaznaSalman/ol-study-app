import { describe, expect, it } from "vitest";
import { formatSeconds, isRevealed, parseAnswer, parseSessionState, parseSubmit } from "./types";

describe("parseSessionState", () => {
  it("keeps unanswered questions free of any answer", () => {
    const s = parseSessionState({
      session_id: "s1", mode: "quick", chapter_id: "C", ends_at: null, submitted: false,
      questions: [
        { id: "Q1", kind: "mcq", stem: "One?", options: ["a", "b", "c", "d"], image_url: null, image_caption: null, position: 1, fallback: false,
          answer: { is_correct: true, correct_index: 2, correct_text: null, explanation: "Because", time_ms: 4200, chosen_index: 2 } },
        { id: "Q2", kind: "mcq", stem: "Two?", options: ["a", "b", "c", "d"], image_url: null, image_caption: null, position: 2, fallback: false, answer: null },
      ],
    });
    expect(isRevealed(s.questions[0].answer)).toBe(true);
    expect(s.questions[1].answer).toBeNull();
  });
  it("rejects malformed data", () => {
    expect(() => parseSessionState({ nope: true })).toThrow();
  });
});

describe("parseAnswer", () => {
  it("understands a timed-mode receipt", () => {
    expect(parseAnswer({ recorded: true })).toEqual({ recorded: true, chosen_index: null });
    expect(parseAnswer({ recorded: true, chosen_index: 2 })).toEqual({ recorded: true, chosen_index: 2 });
  });
});

describe("parseSubmit", () => {
  it("reads the result card fields", () => {
    const r = parseSubmit({ score: 7, total: 10, percent: 70, grade_letter: "B", median_time_ms: 5100, flagged: false, per_question: [] });
    expect([r.score, r.total, r.grade_letter]).toEqual([7, 10, "B"]);
  });
});

describe("formatSeconds", () => {
  it("shows one decimal", () => {
    expect(formatSeconds(4200)).toBe("4.2 s");
    expect(formatSeconds(null)).toBe("");
  });
});
