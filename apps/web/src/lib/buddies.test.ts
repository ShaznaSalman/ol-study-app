import { describe, expect, it } from "vitest";
import { BUDDY_IDS, partOfDay, pickBuddy } from "./buddies";
import { DEFAULT_LOOK, LOOK_SCRIPT, parseLook } from "./look";

describe("pickBuddy", () => {
  const at = (h: number, day = 10) => new Date(2026, 11, day, h);
  it("respects the chosen buddy, or none", () => {
    expect(pickBuddy("home", "robo", at(9))).toBe("robo");
    expect(pickBuddy("home", "off", at(9))).toBeNull();
  });
  it("takes turns: the same place and time block gives the same buddy, others vary", () => {
    expect(pickBuddy("home", "random", at(9))).toBe(pickBuddy("home", "random", at(10)));
    const seen = new Set<string>();
    for (let day = 1; day < 30; day++) for (const place of ["home", "plan", "progress"]) seen.add(pickBuddy(place, "random", at(9, day))!);
    expect(seen.size).toBe(BUDDY_IDS.length);
  });
  it("knows the part of the day", () => {
    expect([3, 8, 14, 19, 23].map((h) => partOfDay(at(h)))).toEqual(["night", "morning", "afternoon", "evening", "night"]);
  });
});

describe("look settings", () => {
  it("keeps known values and drops unknown ones", () => {
    expect(parseLook('{"theme":"candy","size":"xl","bg":"lava","font":7}')).toEqual({ ...DEFAULT_LOOK, theme: "candy", size: "xl" });
    expect(parseLook("not json")).toEqual(DEFAULT_LOOK);
    expect(parseLook(null)).toEqual(DEFAULT_LOOK);
  });
  it("has an early script that parses as JavaScript", () => {
    expect(() => new Function(LOOK_SCRIPT)).not.toThrow();
  });
});
