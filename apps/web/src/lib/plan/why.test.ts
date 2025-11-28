import { describe, expect, it } from "vitest";
import { createT } from "@/i18n";
import { defaultExamDate, whyText } from "./why";

const t = createT("en");

describe("whyText", () => {
  it("explains a chapter never practised", () => {
    expect(whyText({ never_attempted: true }, t)).toBe("You have not practised this chapter yet.");
  });
  it("explains weak accuracy with when it was practised", () => {
    expect(whyText({ never_attempted: false, accuracy: 0.52, answers: 30, days_since_last: 21 }, t))
      .toBe("Your accuracy is 52%, last practised 3 weeks ago.");
    expect(whyText({ accuracy: 0.6, answers: 10, days_since_last: 1 }, t)).toBe("Your accuracy is 60%, last practised yesterday.");
  });
  it("explains maintenance, final-week items and carried work", () => {
    expect(whyText({ maintenance: true, accuracy: 0.9, answers: 80, days_since_last: 2 }, t))
      .toBe("You know this well (90% over 80 answers). A short top-up keeps it fresh.");
    expect(whyText({ final: true, paper1: true }, t)).toBe("Final revision: a full timed Paper I under exam conditions.");
    expect(whyText({ final: true, never_attempted: true, carried: 12 }, t))
      .toBe("Final revision: one of your five weakest chapters. You have not practised this chapter yet. Includes 12 questions carried over from last week.");
  });
});

describe("defaultExamDate", () => {
  it("uses December of the exam year, or the next one if too close", () => {
    expect(defaultExamDate(2027, new Date("2026-11-28T00:00:00Z"))).toBe("2027-12-01");
    expect(defaultExamDate(2026, new Date("2026-11-28T00:00:00Z"))).toBe("2027-12-01");
    expect(defaultExamDate(null, new Date("2026-03-01T00:00:00Z"))).toBe("2026-12-01");
  });
});
