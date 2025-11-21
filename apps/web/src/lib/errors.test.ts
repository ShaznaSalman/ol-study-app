import { describe, expect, it } from "vitest";
import { errorCode } from "./errors";

describe("errorCode", () => {
  it("returns a known database code", () => {
    expect(errorCode({ message: "handle_taken" })).toBe("handle_taken");
    expect(errorCode({ message: "too_soon", details: "retry_after=2026-01-01T00:00:00Z" })).toBe("too_soon");
  });
  it("recognises a network failure", () => {
    expect(errorCode({ message: "TypeError: Failed to fetch" })).toBe("offline");
  });
  it("falls back to generic for anything else", () => {
    expect(errorCode({ message: "duplicate key value violates unique constraint" })).toBe("generic");
    expect(errorCode(null)).toBe("generic");
  });
});
