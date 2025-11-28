import { describe, expect, it } from "vitest";
import { safeNext } from "./redirect";

describe("safeNext", () => {
  it("keeps same-site paths", () => {
    expect(safeNext("/me")).toBe("/me");
    expect(safeNext("/practise?chapter=1")).toBe("/practise?chapter=1");
  });
  it.each(["https://evil.example", "//evil.example", "/\\evil.example", "javascript:alert(1)", "", undefined, null])(
    "sends %j home instead", (bad) => {
      expect(safeNext(bad)).toBe("/");
    });
  it("never loops back to login or the callback", () => {
    expect(safeNext("/login")).toBe("/");
    expect(safeNext("/auth/callback")).toBe("/");
  });
});
