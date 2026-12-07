import { describe, expect, it } from "vitest";
import { levelFor, rankFor, xpFor } from "./xp";

describe("xp", () => {
  it("gives 10 per right answer and 2 per other try", () => {
    expect(xpFor(0, 0)).toBe(0);
    expect(xpFor(10, 7)).toBe(76);
  });
  it("levels up at 100, 300, 600 XP", () => {
    expect(levelFor(0)).toEqual({ level: 1, into: 0, span: 100, toNext: 100 });
    expect(levelFor(99).level).toBe(1);
    expect(levelFor(100)).toEqual({ level: 2, into: 0, span: 200, toNext: 200 });
    expect(levelFor(650)).toEqual({ level: 4, into: 50, span: 400, toNext: 350 });
  });
  it("names ranks two levels at a time, Legend from level 13", () => {
    expect(rankFor(1)).toBe("1");
    expect(rankFor(4)).toBe("2");
    expect(rankFor(13)).toBe("7");
    expect(rankFor(40)).toBe("7");
  });
});
