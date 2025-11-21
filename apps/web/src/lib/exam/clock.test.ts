import { describe, expect, it } from "vitest";
import { clockOffset, formatCountdown, formatDuration, remainingMs } from "./clock";

describe("exam clock", () => {
  it("measures the offset from the middle of the request", () => {
    expect(clockOffset(10_000, 1_000, 1_200)).toBe(8_900);
  });
  it("shows 60:00 at the start even when the phone clock is 2 hours wrong", () => {
    const server = Date.parse("2026-11-28T10:00:00Z");
    const ends = new Date(server + 3_600_000).toISOString();
    const wrongPhone = server + 2 * 3_600_000;
    const offset = clockOffset(server, wrongPhone, wrongPhone);
    expect(formatCountdown(remainingMs(ends, offset, wrongPhone))).toBe("60:00");
    expect(formatCountdown(remainingMs(ends, offset, wrongPhone + 1))).toBe("60:00");
    expect(formatCountdown(remainingMs(ends, offset, wrongPhone + 1_000))).toBe("59:59");
  });
  it("never goes below zero", () => {
    expect(formatCountdown(remainingMs("2026-01-01T00:00:00Z", 0, Date.parse("2026-01-01T00:00:05Z")))).toBe("00:00");
    expect(formatCountdown(65_000)).toBe("01:05");
  });
  it("formats time used", () => {
    expect(formatDuration(2_527_000)).toBe("42 min 7 s");
    expect(formatDuration(9_400)).toBe("9 s");
  });
});
