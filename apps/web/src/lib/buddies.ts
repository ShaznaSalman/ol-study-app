import { ANIMS, COMPANION_ANIMS, COMPANION_POKE, COMPANIONS, MASCOTS } from "./mascots";
import type { Sfx } from "./sfx";

/**
 * The six characters on their own, as they turn up around the app (home, empty pages, the sidebar, the
 * leaderboard...). Each one has a special move, played when tapped and now and then by itself:
 * - Kemi: Fizzy Bubbles (bubbles rise from her flask)
 * - Fiz: Spark Zap (flashes and throws sparks)
 * - Bino: Leaf Swirl (sways in a swirl of leaves)
 * - Jelly: Rainbow Glow (glows and changes colour; the new colour stays)
 * - Robo: Scan Beam (a scan line sweeps down, lights blink)
 * - Moss: Sprout (grows taller and sprouts flowers)
 */
export const BUDDY_IDS = ["kemi", "fiz", "bino", "jelly", "robo", "moss"] as const;
export type BuddyId = (typeof BUDDY_IDS)[number];

type BuddySpec = {
  atlas: (typeof MASCOTS)[keyof typeof MASCOTS] | (typeof COMPANIONS)[keyof typeof COMPANIONS];
  name: string;
  sound: Sfx;
  /** Guides are tall; companions are small, so they are drawn a little bigger. */
  scale: number;
  idle: readonly number[];
  move: readonly number[];
  /** CSS class on the sprite while the move plays (globals.css, "Special moves"). */
  fx: string;
  /** Little pictures that fly out during the move. */
  particles: readonly string[];
};

const guide = (id: "kemi" | "fiz" | "bino", fx: string, particles: string[]): BuddySpec => ({
  atlas: MASCOTS[id], name: MASCOTS[id].name, sound: "poke", scale: 1, idle: ANIMS.idle.frames, move: ANIMS.celebrate.frames,
  fx, particles,
});
const pal = (id: "jelly" | "robo" | "moss", fx: string, particles: string[]): BuddySpec => ({
  atlas: COMPANIONS[id], name: COMPANIONS[id].name, sound: COMPANIONS[id].sound, scale: 1.25, idle: COMPANION_ANIMS.idle,
  move: COMPANION_POKE, fx, particles,
});

export const BUDDIES: Record<BuddyId, BuddySpec> = {
  kemi: guide("kemi", "fx-bubbles", ["🫧", "🫧", "⚗️", "🫧", "✨"]),
  fiz: guide("fiz", "fx-zap", ["⚡", "✨", "⚡", "💥", "⚡"]),
  bino: guide("bino", "fx-sway", ["🍃", "🌿", "🦋", "🍃", "🌱"]),
  jelly: pal("jelly", "fx-glow", ["✨", "💖", "🌈", "✨", "💜"]),
  robo: pal("robo", "fx-scan", ["💡", "📡", "🔧", "💡", "⚙️"]),
  moss: pal("moss", "fx-grow", ["🌱", "🌸", "🌼", "🍀", "🌷"]),
};

/** Emotes a buddy shows above its head now and then, like a game character. */
export const EMOTES = ["❗", "❓", "💡", "❤️", "⭐", "💤", "🎵", "😄", "✨", "👍", "🔥", "😮"] as const;

/** Jelly's colours: hue-rotate steps (degrees), one more each time she glows. */
export const JELLY_HUES = [0, 60, 120, 190, 260, 320] as const;

function hash(text: string): number {
  let h = 2166136261;
  for (let i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 16777619);
  return h >>> 0;
}

/**
 * Who appears in a place. The user's choice in Me > Look and feel wins; otherwise ("random") it depends on the
 * place, the day and the time of day (four-hour blocks), so each page has its own visitor and they take turns.
 * Returns null when buddies are switched off.
 */
export function pickBuddy(place: string, setting: string, now: Date = new Date()): BuddyId | null {
  if (setting === "off") return null;
  if ((BUDDY_IDS as readonly string[]).includes(setting)) return setting as BuddyId;
  const day = Math.floor(now.getTime() / 86_400_000);
  const block = Math.floor(now.getHours() / 4);
  return BUDDY_IDS[hash(`${place}|${day}|${block}`) % BUDDY_IDS.length];
}

/** The part of the day, for greetings: morning before 12, afternoon before 17, evening before 21, then night. */
export function partOfDay(now: Date = new Date()): "morning" | "afternoon" | "evening" | "night" {
  const h = now.getHours();
  return h < 5 ? "night" : h < 12 ? "morning" : h < 17 ? "afternoon" : h < 21 ? "evening" : "night";
}
