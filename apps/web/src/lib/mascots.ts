import type { Sfx } from "./sfx";

/**
 * Kemi, Fiz and Bino: the Science guides who appear in chapter quizzes. Each one has a sprite atlas in
 * public/sprites/<id>.png: 8 columns x 4 rows of equal, bottom-aligned cells, cut from the character
 * sheets in /sprite. Rows: 0 idle poses, 1 interactions, 2 misc, 3 movement.
 *
 * Each guide has a companion who floats beside them and reacts too: Jelly (Kemi), Robo (Fiz) and
 * Moss (Bino). A companion's atlas is 6 columns x 2 rows, in the order of CP below
 * (authoring/sprites/cut_companions.py).
 */
type MascotId = "kemi" | "fiz" | "bino";
type Strand = "chemistry" | "physics" | "biology";

/** A sprite atlas: equal cells, in source pixels, laid out in `cols` x `rows`. */
type Atlas = { src: string; cell: { w: number; h: number }; cols: number; rows: number };

type CompanionId = "jelly" | "robo" | "moss";
type Companion = Atlas & { id: CompanionId; name: string; sound: Sfx };

export type Mascot = Atlas & {
  id: MascotId;
  name: string;
  emoji: string;
  strand: Strand;
  companion: Companion;
};

const companion = (id: CompanionId, name: string, sound: Sfx, w: number, h: number): Companion =>
  ({ id, name, sound, src: `/sprites/${id}.png`, cell: { w, h }, cols: 6, rows: 2 });

export const COMPANIONS: Record<CompanionId, Companion> = {
  jelly: companion("jelly", "Jelly", "bloop", 84, 96),
  robo: companion("robo", "Robo", "beep", 89, 116),
  moss: companion("moss", "Moss", "ribbit", 86, 92),
};

const guide = (id: MascotId, name: string, emoji: string, strand: Strand, w: number, h: number, buddy: Companion): Mascot =>
  ({ id, name, emoji, strand, src: `/sprites/${id}.png`, cell: { w, h }, cols: 8, rows: 4, companion: buddy });

export const MASCOTS: Record<MascotId, Mascot> = {
  kemi: guide("kemi", "Kemi", "🧪", "chemistry", 97, 154, COMPANIONS.jelly),
  fiz: guide("fiz", "Fiz", "⚛️", "physics", 86, 157, COMPANIONS.robo),
  bino: guide("bino", "Bino", "🧬", "biology", 85, 151, COMPANIONS.moss),
};

/** Frame numbers in the atlas (row * 8 + column). */
const F = {
  idle: 0, blink: 1, lookLeft: 2, lookRight: 3, thinking: 4, happy: 5, tired: 6, sad: 7,
  talk: 8, point: 9, wave: 10, nod: 11, shakeHead: 12, cheer: 13, clap: 14, idea: 15,
  dizzy: 17, wink: 21, bow: 22, cheerJump: 23, jump: 27,
} as const;

export type MascotAnim =
  | "idle" | "think" | "talk" | "correct" | "wrong" | "celebrate" | "low" | "wave" | "idea" | "nod" | "wink" | "hop" | "bow";

type AnimSpec = { frames: readonly number[]; fps: number; loop: boolean };

export const ANIMS: Record<MascotAnim, AnimSpec> = {
  idle: { frames: [F.idle, F.idle, F.idle, F.blink, F.idle, F.idle, F.lookLeft, F.idle, F.idle, F.lookRight], fps: 3, loop: true },
  think: { frames: [F.thinking, F.thinking, F.thinking, F.blink], fps: 3, loop: true },
  talk: { frames: [F.talk, F.idle, F.talk, F.point], fps: 4, loop: false },
  correct: { frames: [F.cheer, F.clap, F.cheer, F.clap, F.happy, F.happy], fps: 5, loop: false },
  wrong: { frames: [F.shakeHead, F.sad, F.shakeHead, F.sad, F.sad, F.point], fps: 4, loop: false },
  celebrate: { frames: [F.cheerJump, F.jump, F.cheerJump, F.clap, F.cheer, F.cheerJump, F.happy], fps: 5, loop: false },
  low: { frames: [F.dizzy, F.dizzy, F.tired, F.tired, F.nod, F.idle, F.nod], fps: 3, loop: false },
  wave: { frames: [F.wave, F.idle, F.wave, F.idle, F.wave], fps: 4, loop: false },
  idea: { frames: [F.thinking, F.thinking, F.idea, F.idea, F.idea, F.point], fps: 4, loop: false },
  nod: { frames: [F.nod, F.idle, F.nod, F.idle], fps: 4, loop: false },
  wink: { frames: [F.idle, F.wink, F.wink, F.wink, F.happy], fps: 4, loop: false },
  hop: { frames: [F.jump, F.jump, F.cheer, F.happy], fps: 5, loop: false },
  bow: { frames: [F.bow, F.bow, F.bow, F.happy], fps: 3, loop: false },
};

/** Companion poses, in atlas order. */
const CP = {
  idle: 0, idle2: 1, happy: 2, excited: 3, sad: 4, thinking: 5, confused: 6, cheer: 7, clap: 8, idea: 9, wave: 10, love: 11,
} as const;

/** What the companion does while its guide plays each animation (same timing, its own frames). */
export const COMPANION_ANIMS: Record<MascotAnim, readonly number[]> = {
  idle: [CP.idle, CP.idle, CP.idle, CP.idle2, CP.idle, CP.idle],
  think: [CP.thinking, CP.thinking, CP.confused, CP.thinking],
  talk: [CP.wave, CP.idle, CP.wave, CP.idle],
  correct: [CP.happy, CP.cheer, CP.clap, CP.cheer, CP.happy, CP.happy],
  wrong: [CP.confused, CP.sad, CP.sad, CP.sad, CP.idle, CP.idle],
  celebrate: [CP.excited, CP.cheer, CP.clap, CP.excited, CP.love, CP.cheer, CP.love],
  low: [CP.sad, CP.sad, CP.confused, CP.idea, CP.happy, CP.happy, CP.happy],
  wave: [CP.wave, CP.idle, CP.wave, CP.idle, CP.wave],
  idea: [CP.thinking, CP.thinking, CP.idea, CP.idea, CP.idea, CP.happy],
  nod: [CP.idle2, CP.idle, CP.idle2, CP.idle],
  wink: [CP.love, CP.love, CP.happy, CP.happy, CP.happy],
  hop: [CP.excited, CP.cheer, CP.happy, CP.happy],
  bow: [CP.love, CP.love, CP.love, CP.happy],
};

/** A companion's own reaction when it is tapped. */
export const COMPANION_POKE: readonly number[] = [CP.excited, CP.love, CP.love, CP.cheer, CP.happy, CP.happy];

/** Background position and size (CSS px) that show one frame of an atlas at a given scale. */
export function frameStyle(a: Atlas, frame: number, scale: number) {
  const col = frame % a.cols;
  const row = Math.floor(frame / a.cols);
  const w = a.cell.w * scale;
  const h = a.cell.h * scale;
  return {
    width: `${w}px`,
    height: `${h}px`,
    backgroundImage: `url(${a.src})`,
    backgroundSize: `${a.cols * w}px ${a.rows * h}px`,
    backgroundPosition: `${-col * w}px ${-row * h}px`,
  };
}

/**
 * The strand of each Science chapter (from content/SL_OL/SCI/<grade>/chNN.json), one letter per
 * chapter in order: C chemistry, P physics, B biology. mascots.test.ts checks this against the content.
 */
const STRANDS: Record<string, string> = {
  G10: "BPCPPBCBPCPPBBPCCPPB",
  G11: "BBCPPBCCPPPCPCB",
};
const BY_LETTER: Record<string, MascotId> = { C: "kemi", P: "fiz", B: "bino" };

/** The guide for a chapter quiz, or null for ICT, past papers and mixed sessions. */
export function mascotForChapter(chapterId: string | null | undefined): Mascot | null {
  const m = /^SL_OL\.SCI\.(G1[01])\.C(\d{2})$/.exec(chapterId ?? "");
  if (!m) return null;
  const letter = STRANDS[m[1]]?.[Number(m[2]) - 1];
  return letter ? MASCOTS[BY_LETTER[letter]] : null;
}

/** How many numbered variants each kind of line has in i18n (mascot.<kind>1 ... <kind>N). */
export const LINE_COUNTS = { correct: 4, wrong: 3, poke: 3, buddy: 3 } as const;

/** A random variant number, never the same as the last one when there is a choice. */
export function pickVariant(count: number, last: number | null, rand: () => number = Math.random): number {
  if (count <= 1) return 1;
  let n = 1 + Math.floor(rand() * count);
  if (n === last) n = (n % count) + 1;
  return n;
}
