import { describe, expect, it } from "vitest";
import en from "@/i18n/en.json";
import {
  ACCESSORY_ART, AVATAR_OPTIONS, EYES_ART, HAIR_ART, MOUTH_ART, OUTFIT_ART, SLOTS, avatarFromHandle, decodeAvatar, drawAvatar,
  encodeAvatar, lockFor, randomAvatar,
} from "./avatar";

/** Same rule as the profiles_avatar_format check in supabase/migrations/0019_avatars.sql. */
const DB_FORMAT = /^[0-9a-z]{10,16}$/;

describe("avatar codes", () => {
  it("round-trips parts through a code the database accepts", () => {
    const parts = avatarFromHandle("STUD1");
    const code = encodeAvatar(parts);
    expect(code).toMatch(DB_FORMAT);
    expect(code).toHaveLength(SLOTS.length);
    expect(decodeAvatar(code, "ANYONE")).toEqual(parts);
  });

  it("falls back to the handle's avatar for a missing or bad code", () => {
    expect(decodeAvatar(null, "X4MRT")).toEqual(avatarFromHandle("X4MRT"));
    expect(decodeAvatar("<b>", "X4MRT")).toEqual(avatarFromHandle("X4MRT"));
  });

  it("treats an unknown part number as the first option", () => {
    expect(decodeAvatar("zzzzzzzzzz", "A").hair).toBe(0);
  });

  it("gives different handles different avatars, and never a locked part", () => {
    const codes = new Set(["STUD1", "X4MRT", "Q2WEP", "V7KAS", "Y3NHU", "G8DFC"].map((h) => encodeAvatar(avatarFromHandle(h))));
    expect(codes.size).toBe(6);
    for (const h of ["STUD1", "X4MRT", "Q2WEP", "ABCDE", "22222"]) {
      const p = avatarFromHandle(h);
      for (const s of SLOTS) expect(lockFor(s, p[s])).toBeNull();
      expect(p.frame).toBe(0);
    }
  });

  it("only rolls parts the student has earned", () => {
    for (let i = 0; i < 200; i++) {
      const p = randomAvatar({});
      for (const s of SLOTS) expect(lockFor(s, p[s])).toBeNull();
    }
    const crown = AVATAR_OPTIONS.accessory.indexOf("crown");
    let seen = false;
    for (let i = 0; i < 400 && !seen; i++) seen = randomAvatar({ game_master: "2026-01-01" }).accessory === crown;
    expect(seen).toBe(true);
  });
});

describe("avatar art", () => {
  it("has rows of exactly 20 pixels, inside the 20 x 20 grid", () => {
    for (const table of [OUTFIT_ART, HAIR_ART, ACCESSORY_ART]) {
      for (const [name, art] of Object.entries(table)) {
        for (const [row, line] of Object.entries(art)) {
          expect(line, `${name} row ${row}`).toHaveLength(20);
          expect(Number(row)).toBeLessThan(20);
        }
      }
    }
    for (const dots of [...Object.values(EYES_ART), ...Object.values(MOUTH_ART)]) {
      for (const [x, y] of dots) { expect(x).toBeLessThan(20); expect(y).toBeLessThan(20); }
    }
  });

  it("has art for every option", () => {
    for (const o of AVATAR_OPTIONS.hair) expect(HAIR_ART[o]).toBeDefined();
    for (const o of AVATAR_OPTIONS.outfit) expect(OUTFIT_ART[o]).toBeDefined();
    for (const o of AVATAR_OPTIONS.accessory) expect(ACCESSORY_ART[o]).toBeDefined();
    for (const o of AVATAR_OPTIONS.eyes) expect(EYES_ART[o]).toBeDefined();
    for (const o of AVATAR_OPTIONS.mouth) expect(MOUTH_ART[o]).toBeDefined();
  });

  it("fills every pixel exactly once, for every option of every part", () => {
    for (const s of SLOTS) {
      AVATAR_OPTIONS[s].forEach((_, i) => {
        const runs = drawAvatar({ ...avatarFromHandle("STUD1"), [s]: i });
        for (let y = 0; y < 20; y++) {
          expect(runs.filter((r) => r[1] === y).reduce((n, r) => n + r[2], 0)).toBe(20);
        }
        expect(runs.every((r) => /^#[0-9a-f]{6}$/.test(r[3]))).toBe(true);
      });
    }
  });

  it("has a name in English for every part", () => {
    const a = (en as unknown as { avatar: Record<string, Record<string, string>> }).avatar;
    for (const s of SLOTS) {
      expect(a.slots[s]).toBeTruthy();
      for (const o of AVATAR_OPTIONS[s]) expect(a[s]?.[o], `${s}.${o}`).toBeTruthy();
    }
  });
});
