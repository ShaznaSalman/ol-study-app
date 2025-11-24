import { describe, expect, it } from "vitest";
import { evictionOrder } from "./cache";

describe("library cache eviction", () => {
  const MB = 1024 * 1024;
  it("removes the least recently opened files until the new one fits in 50 MB", () => {
    const index = { a: { size: 20 * MB, at: 3 }, b: { size: 20 * MB, at: 1 }, c: { size: 5 * MB, at: 2 } };
    expect(evictionOrder(index, 10 * MB)).toEqual(["b"]);
    expect(evictionOrder(index, 30 * MB)).toEqual(["b", "c"]);
    expect(evictionOrder(index, 1 * MB)).toEqual([]);
  });
});
