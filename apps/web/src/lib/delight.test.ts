// @vitest-environment jsdom
import { beforeEach, describe, expect, it, vi } from "vitest";
import en from "@/i18n/en.json";
import { ACH_EVENT, ACHIEVEMENTS, badgeProgress, bump, checkClock, collect, setCount, unlock, unlockedBadges } from "./achievements";
import { FACTS, firstTimeToday, pickFact } from "./facts";
import { noteFreq, parseLine } from "./music";
import { trackFor } from "@/components/delight/MusicBox";

beforeEach(() => localStorage.clear());

describe("music", () => {
  it("tunes notes to A440", () => {
    expect(noteFreq("A4")).toBeCloseTo(440);
    expect(noteFreq("A5")).toBeCloseTo(880);
    expect(noteFreq("C4")).toBeCloseTo(261.63, 1);
    expect(noteFreq("C#4")).toBeCloseTo(noteFreq("Db4"));
    expect(() => noteFreq("H2")).toThrow();
  });
  it("holds notes and leaves rests empty", () => {
    const p = parseLine("C4 - - . E4 -");
    expect(p.map((e) => e?.steps ?? 0)).toEqual([3, 0, 0, 0, 2, 0]);
  });
  it("picks a track for the page", () => {
    expect(trackFor("off", "/games/x")).toBeNull();
    expect(trackFor("auto", "/games/reaction-lab")).toBe("arcade");
    expect(trackFor("auto", "/practise")).toBe("chill");
    expect(trackFor("auto", "/exam/123")).toBeNull();
    expect(trackFor("chill", "/exam/123")).toBe("chill");
  });
});

describe("achievements", () => {
  it("unlocks once and fires an event", () => {
    const seen = vi.fn();
    window.addEventListener(ACH_EVENT, seen);
    expect(unlock("stylist")).toBe(true);
    expect(unlock("stylist")).toBe(false);
    expect(seen).toHaveBeenCalledTimes(1);
    expect(Object.keys(unlockedBadges())).toEqual(["stylist"]);
    window.removeEventListener(ACH_EVENT, seen);
  });
  it("counts towards goals", () => {
    for (let i = 0; i < 19; i++) bump("pokes");
    expect(badgeProgress("buddy_friend")).toBe(19);
    expect(unlockedBadges().buddy_friend).toBeUndefined();
    bump("pokes");
    expect(unlockedBadges().buddy_friend).toBeDefined();
  });
  it("collects distinct items only", () => {
    for (let i = 0; i < 4; i++) collect("games", "same");
    expect(badgeProgress("explorer")).toBe(1);
    ["a", "b", "c", "d"].forEach((g) => collect("games", g));
    expect(unlockedBadges().explorer).toBeDefined();
  });
  it("sets totals and checks the clock", () => {
    setCount("stars", 25);
    expect(unlockedBadges().star_collector).toBeDefined();
    checkClock(new Date(2026, 0, 1, 12));
    expect(unlockedBadges().night_owl).toBeUndefined();
    checkClock(new Date(2026, 0, 1, 23));
    checkClock(new Date(2026, 0, 1, 5));
    expect(unlockedBadges().night_owl && unlockedBadges().early_bird).toBeTruthy();
  });
  it("has words for every badge", () => {
    const a = (en as unknown as { achievements: Record<string, string> }).achievements;
    for (const b of ACHIEVEMENTS) expect(a[b.id] && a[`${b.id}_hint`]).toBeTruthy();
  });
});

describe("facts", () => {
  it("has words for every fact", () => {
    const f = (en as unknown as { facts: Record<string, string> }).facts;
    for (const id of Object.values(FACTS).flat()) expect(f[id]).toBeTruthy();
  });
  it("never repeats the last fact", () => {
    for (let i = 0; i < 50; i++) expect(pickFact("physics", "p1").id).not.toBe("p1");
    expect(pickFact("biology").strand).toBe("biology");
  });
  it("shows the daily fact once a day", () => {
    const d = new Date(2026, 5, 1, 9);
    expect(firstTimeToday(d)).toBe(true);
    expect(firstTimeToday(d)).toBe(false);
    expect(firstTimeToday(new Date(2026, 5, 2))).toBe(true);
  });
});
