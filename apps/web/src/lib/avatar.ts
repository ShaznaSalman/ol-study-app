/**
 * Pixel avatars: each student builds one from parts on Me. It is stored as a short code (profiles.avatar), one
 * base-36 character per part in SLOTS order, e.g. "2a31004120". Students who never made one get an avatar picked
 * from their handle, so everyone has a face on the leaderboard. Drawing is pure (drawAvatar), on a 20 x 20 grid.
 */
import type { AchievementId } from "./achievements";

export const SLOTS = ["skin", "hair", "hairColor", "eyes", "mouth", "outfit", "outfitColor", "accessory", "bg", "frame"] as const;
export type Slot = (typeof SLOTS)[number];
export type AvatarParts = Record<Slot, number>;

/** Option names per slot (i18n: avatar.<slot>.<name>). Only ever append, so saved codes keep their meaning. */
export const AVATAR_OPTIONS: Record<Slot, readonly string[]> = {
  skin: ["s1", "s2", "s3", "s4", "s5", "s6"],
  hair: ["short", "long", "bun", "curly", "spiky", "ponytail", "scarf", "buzz"],
  hairColor: ["black", "darkBrown", "brown", "auburn", "blonde", "blue", "pink", "purple"],
  eyes: ["dots", "happy", "wink", "sparkle", "glasses", "shades"],
  mouth: ["smile", "grin", "neutral", "open"],
  outfit: ["shirt", "tee", "hoodie", "labcoat", "jersey"],
  outfitColor: ["red", "orange", "yellow", "green", "teal", "blue", "purple", "pink"],
  accessory: ["none", "cap", "headphones", "bow", "star", "goggles", "crown"],
  bg: ["sky", "mint", "lemon", "peach", "lilac", "pink", "slate", "night"],
  frame: ["none", "gold", "rainbow"],
};

/** Parts earned with a fun badge (lib/achievements.ts). */
const AVATAR_LOCKS: Partial<Record<Slot, Record<string, AchievementId>>> = {
  accessory: { headphones: "dj", goggles: "explorer", crown: "game_master" },
  frame: { gold: "star_collector", rainbow: "rainbow" },
};

export function lockFor(slot: Slot, index: number): AchievementId | null {
  return AVATAR_LOCKS[slot]?.[AVATAR_OPTIONS[slot][index]] ?? null;
}

const CODE = /^[0-9a-z]{10,16}$/;

export function encodeAvatar(p: AvatarParts): string {
  return SLOTS.map((s) => p[s].toString(36)).join("");
}

/** Hash of a string (FNV-1a), for the handle-based default. */
function hash(s: string): number {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193); }
  return h >>> 0;
}

/** Free (never locked) options of a slot. */
function free(slot: Slot): number[] {
  return AVATAR_OPTIONS[slot].map((_, i) => i).filter((i) => !lockFor(slot, i));
}

/** The avatar picked from a handle, for students who have not made one: no locked parts, no frame. */
export function avatarFromHandle(handle: string): AvatarParts {
  let h = hash(handle || "?");
  const out = {} as AvatarParts;
  for (const s of SLOTS) {
    const opts = s === "frame" ? [0] : free(s);
    out[s] = opts[h % opts.length];
    h = Math.imul(h ^ (h >>> 13), 0x5bd1e995) >>> 0;
  }
  return out;
}

/** The parts of a saved code; a missing or bad code falls back to the handle's avatar. */
export function decodeAvatar(code: string | null | undefined, handle: string): AvatarParts {
  if (!code || !CODE.test(code)) return avatarFromHandle(handle);
  const out = {} as AvatarParts;
  SLOTS.forEach((s, i) => {
    const n = parseInt(code[i] ?? "0", 36);
    out[s] = n < AVATAR_OPTIONS[s].length ? n : 0;
  });
  return out;
}

/** A random avatar using only parts the student has (all free parts, plus those whose badge is in `earned`). */
export function randomAvatar(earned: Record<string, string>, rand: () => number = Math.random): AvatarParts {
  const out = {} as AvatarParts;
  for (const s of SLOTS) {
    const opts = AVATAR_OPTIONS[s].map((_, i) => i).filter((i) => { const l = lockFor(s, i); return !l || earned[l]; });
    out[s] = opts[Math.floor(rand() * opts.length)];
  }
  return out;
}

/* ------------------------------------------------------------------------------------------------------------ */
/* Colours                                                                                                       */
/* ------------------------------------------------------------------------------------------------------------ */

export const SKIN: [string, string][] = [
  ["#fde0c8", "#f1c3a3"], ["#f1c29b", "#dca37a"], ["#d39a6c", "#b97d52"],
  ["#a8693f", "#8d5532"], ["#7d4a2a", "#663a20"], ["#57321c", "#442614"],
];
export const HAIR: [string, string][] = [
  ["#2a2422", "#151111"], ["#4b2e1e", "#372013"], ["#7a4a28", "#5e381c"], ["#a5422a", "#80311e"],
  ["#e8c15a", "#c79c3b"], ["#3d6fd6", "#2b52a6"], ["#e86aa8", "#c24b86"], ["#7b52c8", "#5c3a9e"],
];
export const OUTFIT = ["#d94b3d", "#ee8a2f", "#e8c23a", "#3fa34d", "#2a9d8f", "#2f6fd0", "#7a4fc2", "#e0679f"];
export const BG = ["#bfe3ff", "#c8f1d6", "#fff1b3", "#ffd6c2", "#e2d4ff", "#ffd3e6", "#2b3445", "#1d1838"];
const RAINBOW = ["#e04a3a", "#ee8a2f", "#e8c23a", "#3fa34d", "#2f6fd0", "#7a4fc2"];

function darken(hex: string, f = 0.78): string {
  const n = parseInt(hex.slice(1), 16);
  const c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map((v) => Math.round(v * f));
  return `#${c.map((v) => v.toString(16).padStart(2, "0")).join("")}`;
}

/* ------------------------------------------------------------------------------------------------------------ */
/* Pixel art: 20 x 20 maps, "." is see-through. Letters are colours, set per avatar in palette().               */
/* K outline, S/s skin, H/h hair, O/o outfit, W/w white, R mouth, P blush, Y/y gold, G glasses, L lens, B bow  */
/* ------------------------------------------------------------------------------------------------------------ */

type Art = Record<number, string>;

const HEAD: Art = {
  3: ".......KKKKKK.......",
  4: ".....KKSSSSSSKK.....",
  5: "....KSSSSSSSSSSK....",
  6: "....KSSSSSSSSSSK....",
  7: "...KSSSSSSSSSSSSK...",
  8: "...KSSSSSSSSSSSSK...",
  9: "...KSSSSSSSSSSSSK...",
  10: "....KSSSSSSSSSSK....",
  11: "....KsSSSSSSSSsK....",
  12: ".....KKSSSSSSKK.....",
  13: ".......KsSSsK.......",
};

export const OUTFIT_ART: Record<string, Art> = {
  shirt: {
    14: ".....KKWSSSSWKK.....",
    15: "...KKwWWWOOWWWwKK...",
    16: "..KwWWWWWOOWWWWWwK..",
    17: "..KwWWWWWOOWWWWWwK..",
    18: ".KwWWWWWWOOWWWWWWwK.",
    19: ".KwWWWWWWoOWWWWWWwK.",
  },
  tee: {
    14: ".....KKKSSSSKKK.....",
    15: "...KKOOOOOOOOOOKK...",
    16: "..KOOOOOOOOOOOOOOK..",
    17: "..KOOOOOOOOOOOOOOK..",
    18: ".KoOOOOOOOOOOOOOOoK.",
    19: ".KoOOOOOOOOOOOOOOoK.",
  },
  hoodie: {
    14: "....KooOSSSSOooK....",
    15: "..KooOOOOOOOOOOooK..",
    16: "..KoOOOOWOOWOOOOoK..",
    17: "..KOOOOOWOOWOOOOOK..",
    18: ".KOOOOOOOOOOOOOOOOK.",
    19: ".KOOOOooooooooOOOOK.",
  },
  labcoat: {
    14: ".....KKWSSSSWKK.....",
    15: "...KKWWWOOOOWWWKK...",
    16: "..KwWWWWOOOOWWWWwK..",
    17: "..KwWWWWWOOWWWWWwK..",
    18: ".KwWWWWWWKKWWWWWWwK.",
    19: ".KwWWWwWWWWWWwWWWwK.",
  },
  jersey: {
    14: ".....KKOSSSSOKK.....",
    15: "...KKWWOOOOOOWWKK...",
    16: "..KOOWOOOOOOOOWOOK..",
    17: "..KOOOOOWWWWOOOOOK..",
    18: ".KOOOOOOOWWOOOOOOOK.",
    19: ".KOOOOOOWWWWOOOOOOK.",
  },
};

export const HAIR_ART: Record<string, Art> = {
  short: {
    2: "......HHHHHHHH......",
    3: "....HHHHHHHHHHHH....",
    4: "...HHHHHHHHHHHHHH...",
    5: "...HHHHhHHHHHhHHH...",
    6: "...HH..........HH...",
    7: "...H............H...",
  },
  long: {
    2: "......HHHHHHHH......",
    3: "....HHHHHHHHHHHH....",
    4: "...HHHHHHHHHHHHHH...",
    5: "..HHHHHhHHHHHhHHHH..",
    6: "..HHH..........HHH..",
    7: "..HHH..........HHH..",
    8: "..HHh..........hHH..",
    9: "..HHh..........hHH..",
    10: "..HHH..........HHH..",
    11: "..HHH..........HHH..",
    12: "..HHH..........HHH..",
    13: "..HHH..........HHH..",
    14: "..HHH..........HHH..",
    15: "..HH............HH..",
  },
  bun: {
    0: "........HHHH........",
    1: ".......HHhhHH.......",
    2: "......HHHHHHHH......",
    3: "....HHHHHHHHHHHH....",
    4: "...HHHHHHHHHHHHHH...",
    5: "...HHHHhHHHHHhHHH...",
    6: "...HH..........HH...",
  },
  curly: {
    1: ".....H.HH.HH.HH.....",
    2: "....HHHHHHHHHHHH....",
    3: "...HHHHHHHHHHHHHH...",
    4: "..HHHhHHHHHHHHhHHH..",
    5: "..HHHHHhHHHHhHHHHH..",
    6: "..HHH..........HHH..",
    7: "..HH............HH..",
    8: "..H..............H..",
  },
  spiky: {
    0: ".....H...H...H......",
    1: ".....HH..HH..HH.....",
    2: "....HHHHHHHHHHHH....",
    3: "....HHHHHHHHHHHH....",
    4: "...HHHHHHHHHHHHHH...",
    5: "...HHHHhHHHHHhHHH...",
    6: "...HH..........HH...",
  },
  ponytail: {
    2: "......HHHHHHHH......",
    3: "....HHHHHHHHHHHHH...",
    4: "...HHHHHHHHHHHHHHHH.",
    5: "...HHHHhHHHHHhHHHHH.",
    6: "...HH..........HHHH.",
    7: "................HHH.",
    8: "................HhH.",
    9: "................HHH.",
    10: "................HhH.",
    11: "................HHH.",
    12: ".................HH.",
  },
  scarf: {
    2: "......HHHHHHHH......",
    3: "....HHHHHHHHHHHH....",
    4: "...HHHHHHHHHHHHHH...",
    5: "..HHHHHHHHHHHHHHHH..",
    6: "..HHHH........HHHH..",
    7: "..HHH..........HHH..",
    8: "..HHh..........hHH..",
    9: "..HHh..........hHH..",
    10: "..HHH..........HHH..",
    11: "..HHH..........HHH..",
    12: "..HHHH........HHHH..",
    13: "..HHHHH......HHHHH..",
    14: "..HHHHHHhhhhHHHHHH..",
    15: "..HHHHHHHHHHHHHHHH..",
  },
  buzz: {
    3: ".......HHHHHH.......",
    4: ".....HHhHHHHhHH.....",
    5: "....HH........HH....",
  },
};

/** Eyes and mouths as pixels [x, y, colour letter]. */
type Dots = [number, number, string][];
const box = (x0: number, x1: number, y0: number, y1: number, c: string): Dots => {
  const out: Dots = [];
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) out.push([x, y, c]);
  return out;
};
const DOT_EYES: Dots = [[7, 8, "K"], [7, 9, "K"], [12, 8, "K"], [12, 9, "K"]];

export const EYES_ART: Record<string, Dots> = {
  dots: DOT_EYES,
  happy: [[6, 9, "K"], [7, 8, "K"], [8, 9, "K"], [11, 9, "K"], [12, 8, "K"], [13, 9, "K"]],
  wink: [[7, 8, "K"], [7, 9, "K"], [11, 9, "K"], [12, 9, "K"], [13, 9, "K"]],
  sparkle: [...box(6, 7, 8, 9, "K"), ...box(12, 13, 8, 9, "K"), [7, 8, "W"], [13, 8, "W"]],
  glasses: [
    ...box(6, 8, 7, 7, "G"), ...box(6, 8, 10, 10, "G"), ...box(11, 13, 7, 7, "G"), ...box(11, 13, 10, 10, "G"),
    [6, 8, "G"], [6, 9, "G"], [8, 8, "G"], [8, 9, "G"], [11, 8, "G"], [11, 9, "G"], [13, 8, "G"], [13, 9, "G"],
    [9, 8, "G"], [10, 8, "G"], ...DOT_EYES,
  ],
  shades: [...box(6, 8, 8, 9, "K"), ...box(11, 13, 8, 9, "K"), [9, 8, "K"], [10, 8, "K"], [6, 8, "W"], [11, 8, "W"]],
};

export const MOUTH_ART: Record<string, Dots> = {
  smile: [[8, 10, "K"], [9, 11, "K"], [10, 11, "K"], [11, 10, "K"]],
  grin: [[8, 10, "K"], [11, 10, "K"], [8, 11, "K"], [9, 11, "W"], [10, 11, "W"], [11, 11, "K"]],
  neutral: [[9, 11, "K"], [10, 11, "K"]],
  open: [[9, 10, "K"], [10, 10, "K"], [9, 11, "R"], [10, 11, "R"]],
};
const BLUSH: Dots = [[5, 10, "P"], [14, 10, "P"]];

export const ACCESSORY_ART: Record<string, Art> = {
  none: {},
  cap: {
    1: "......OOOOOOOO......",
    2: "....OOOOOOOOOOOO....",
    3: "...OOOOOOWWOOOOOO...",
    4: "...ooooooooooooooooo",
  },
  headphones: {
    1: ".....KKKKKKKKKK.....",
    2: "....K..........K....",
    3: "...K............K...",
    4: "...K............K...",
    5: "...K............K...",
    6: "..KK............KK..",
    7: ".KOOK..........KOOK.",
    8: ".KOOK..........KOOK.",
    9: ".KOOK..........KOOK.",
    10: "..KK............KK..",
  },
  bow: {
    2: ".............BB.BB..",
    3: ".............BBKBB..",
    4: "..............B.B...",
  },
  star: {
    3: "..............Y.....",
    4: ".............YyY....",
    5: "..............Y.....",
  },
  goggles: {
    4: "...KKKKKKKKKKKKKK...",
    5: "...KLLLLKKKKLLLLK...",
    6: "...KKKKK....KKKKK...",
  },
  crown: {
    0: "......Y..YY..Y......",
    1: "......YY.YY.YY......",
    2: "......YYYYYYYY......",
    3: "......YRYYYYLY......",
  },
};

/** One drawn run of pixels: x, y, width, colour. */
type Run = [number, number, number, string];

/** The avatar as horizontal runs of one colour (few SVG rects). */
export function drawAvatar(p: AvatarParts): Run[] {
  const grid: string[][] = Array.from({ length: 20 }, () => Array<string>(20).fill(BG[p.bg] ?? BG[0]));
  const [skin, skinShade] = SKIN[p.skin] ?? SKIN[0];
  const [hair, hairShade] = HAIR[p.hairColor] ?? HAIR[0];
  const outfit = OUTFIT[p.outfitColor] ?? OUTFIT[0];
  const pal: Record<string, string> = {
    K: "#1b1b25", S: skin, s: skinShade, H: hair, h: hairShade, O: outfit, o: darken(outfit), W: "#ffffff", w: "#d9dde3",
    R: "#c2413a", P: "#f19ab0", Y: "#f5c542", y: "#c9932a", G: "#3b3f4a", L: "#7fd6d0", B: "#e04a7a",
  };
  const paint = (art: Art) => {
    for (const [row, line] of Object.entries(art)) {
      const y = Number(row);
      for (let x = 0; x < 20 && x < line.length; x++) if (line[x] !== "." && pal[line[x]]) grid[y][x] = pal[line[x]];
    }
  };
  const dots = (d: Dots) => { for (const [x, y, c] of d) grid[y][x] = pal[c]; };
  const pick = <T,>(table: Record<string, T>, slot: Slot) => table[AVATAR_OPTIONS[slot][p[slot]]] ?? Object.values(table)[0];

  paint(pick(OUTFIT_ART, "outfit"));
  paint(HEAD);
  dots(BLUSH);
  dots(pick(EYES_ART, "eyes"));
  dots(pick(MOUTH_ART, "mouth"));
  paint(pick(HAIR_ART, "hair"));
  paint(pick(ACCESSORY_ART, "accessory"));

  const frame = AVATAR_OPTIONS.frame[p.frame];
  if (frame === "gold" || frame === "rainbow") {
    const ring = (i: number) => (frame === "gold" ? (i % 2 ? "#c9932a" : "#f5c542") : RAINBOW[Math.floor(i / 2) % RAINBOW.length]);
    for (let i = 0; i < 20; i++) { grid[0][i] = ring(i); grid[19][19 - i] = ring(i); grid[i][0] = ring(19 - i); grid[19 - i][19] = ring(19 - i); }
  }

  const runs: Run[] = [];
  grid.forEach((row, y) => {
    let x0 = 0;
    for (let x = 1; x <= 20; x++) if (x === 20 || row[x] !== row[x0]) { runs.push([x0, y, x - x0, row[x0]]); x0 = x; }
  });
  return runs;
}
