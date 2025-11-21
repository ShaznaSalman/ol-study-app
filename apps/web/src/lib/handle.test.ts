import { describe, expect, it } from "vitest";
import { isValidHandle, normalizeHandleInput, parseRetryAfter } from "./handle";

describe("isValidHandle", () => {
  it.each(["test1", "TES 1", "TEST", "TEST12", "TEST!", ""])("rejects %j", (h) => {
    expect(isValidHandle(h)).toBe(false);
  });
  it.each(["TEST1", "ABCDE", "12345"])("accepts %j", (h) => {
    expect(isValidHandle(h)).toBe(true);
  });
});

describe("normalizeHandleInput", () => {
  it("forces capitals and cuts to 5 characters", () => {
    expect(normalizeHandleInput("test12")).toBe("TEST1");
  });
  it("keeps a space so validation can reject it", () => {
    expect(normalizeHandleInput("tes 1")).toBe("TES 1");
    expect(isValidHandle(normalizeHandleInput("tes 1"))).toBe(false);
  });
});

describe("parseRetryAfter", () => {
  it("reads the date from the database error detail", () => {
    expect(parseRetryAfter("retry_after=2026-12-24T10:00:00Z")?.toISOString()).toBe("2026-12-24T10:00:00.000Z");
  });
  it("returns null when there is no date", () => {
    expect(parseRetryAfter(null)).toBeNull();
    expect(parseRetryAfter("something else")).toBeNull();
  });
});
