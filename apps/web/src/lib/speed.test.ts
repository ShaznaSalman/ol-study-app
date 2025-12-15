import { describe, expect, it } from "vitest";
import { lastWeekStarts, median, speedLabel } from "./speed";

describe("speedLabel", () => {
  it("matches the acceptance examples", () => {
    expect(speedLabel(3_000, 0.4, 50)).toBe("guessing");
    expect(speedLabel(12_000, 0.8, 50)).toBe("examReady");
    expect(speedLabel(12_000, 0.8, 19)).toBeNull();
  });
  it("labels careful work and leaves the in-between unlabelled", () => {
    expect(speedLabel(30_000, 0.9, 50)).toBe("careful");
    expect(speedLabel(25_000, 0.9, 50)).toBeNull();          // not over 25 s
    expect(speedLabel(3_000, 0.5, 50)).toBeNull();           // not under 50%
    expect(speedLabel(8_000, 0.75, 20)).toBe("examReady");   // both bounds inclusive
    expect(speedLabel(20_001, 0.9, 20)).toBeNull();
    expect(speedLabel(null, 0.9, 40)).toBeNull();
  });
});

describe("median and weeks", () => {
  it("computes medians", () => {
    expect(median([5, 1, 3])).toBe(3);
    expect(median([4, 1, 3, 2])).toBe(2.5);
    expect(median([])).toBeNull();
  });
  it("lists Monday week starts in Sri Lankan time", () => {
    // Sunday 30 Nov 2026 20:00 UTC is Monday 1 Dec 01:30 in Colombo
    expect(lastWeekStarts(2, new Date("2026-11-30T20:00:00Z"))).toEqual(["2026-11-23", "2026-11-30"]);
    expect(lastWeekStarts(12, new Date("2026-11-28T10:00:00Z"))).toHaveLength(12);
    expect(lastWeekStarts(1, new Date("2026-11-28T10:00:00Z"))).toEqual(["2026-11-23"]);
  });
});
