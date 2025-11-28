import { describe, expect, it } from "vitest";
import { optionOrder, toDisplay, toOriginal } from "./shuffle";

describe("optionOrder", () => {
  it("is a permutation of 0..n-1", () => {
    for (let s = 0; s < 200; s++) {
      const order = optionOrder(`session-${s}:SL_OL.SCI.G10.C01.Q${s}`, 4);
      expect([...order].sort()).toEqual([0, 1, 2, 3]);
    }
  });

  it("is stable for the same seed and differs across seeds", () => {
    expect(optionOrder("abc:Q1", 4)).toEqual(optionOrder("abc:Q1", 4));
    const distinct = new Set(Array.from({ length: 50 }, (_, i) => optionOrder(`s:Q${i}`, 4).join("")));
    expect(distinct.size).toBeGreaterThan(10);
  });

  it("puts the correct answer in every position roughly equally often", () => {
    const counts = [0, 0, 0, 0];
    for (let i = 0; i < 4000; i++) counts[toDisplay(optionOrder(`seed-${i}`, 4), 0)]++;
    for (const c of counts) expect(c).toBeGreaterThan(800);
  });
});

describe("index mapping", () => {
  it("maps the chosen display position back to the original option id", () => {
    const options = ["A original", "B original", "C original", "D original"];
    const order = optionOrder("sess:Q7", 4);
    const shown = order.map((i) => options[i]);
    for (let pos = 0; pos < 4; pos++) {
      const original = toOriginal(order, pos);
      expect(options[original]).toBe(shown[pos]);
      expect(toDisplay(order, original)).toBe(pos);
    }
  });

  it("rejects a position that does not exist", () => {
    expect(() => toOriginal(optionOrder("x", 4), 4)).toThrow(RangeError);
  });
});
