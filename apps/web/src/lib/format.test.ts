import { describe, expect, it } from "vitest";
import { colomboYear, formatDate, formatNumber, formatPercent, formatRelative, gradeLetter } from "./format";

describe("format", () => {
  it("formats numbers with grouping", () => {
    expect(formatNumber(1234567)).toBe("1,234,567");
    expect(formatNumber(38.44)).toBe("38.4");
  });
  it("formats a fraction as a whole percentage", () => {
    expect(formatPercent(0.756)).toBe("76%");
  });
  it("uses Colombo time for dates: 20:00 UTC on 31 Dec is already 1 Jan in Sri Lanka", () => {
    const d = formatDate("2026-12-31T20:00:00Z");
    expect(d).toContain("January");
    expect(d).toContain("2027");
    expect(d.split(/[^0-9]+/).filter(Boolean)).toEqual(["1", "2027"]);
    expect(colomboYear(new Date("2026-12-31T20:00:00Z"))).toBe(2027);
  });
});

describe("formatRelative and gradeLetter", () => {
  const now = new Date("2026-11-28T10:00:00Z");
  it("uses the largest unit", () => {
    expect(formatRelative(new Date("2026-11-25T10:00:00Z"), now)).toBe("3 days ago");
    expect(formatRelative(new Date("2026-11-27T10:00:00Z"), now)).toBe("yesterday");
    expect(formatRelative(new Date("2026-11-28T09:59:30Z"), now)).toBe("this minute");
  });
  it("matches the database scale at the boundaries", () => {
    expect([0.8, 0.75, 0.7499, 0.65, 0.5, 0.35, 0.3].map(gradeLetter)).toEqual(["A", "A", "B", "B", "C", "S", "W"]);
  });
});
