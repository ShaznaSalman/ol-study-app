/**
 * Fun badges earned on this device, beside the three the server awards for practice (first_100, week_streak_4,
 * chapter_mastered). They reward playing with the games, the buddies and the app itself, so they live in
 * localStorage ("ol-ach") and need no database. Unlocking one fires an event; <BadgePopup> celebrates it.
 */
export type AchievementId =
  | "first_star" | "game_master" | "explorer" | "star_collector" | "combo_5" | "comeback"
  | "buddy_friend" | "meet_all" | "rainbow" | "fact_fan" | "stylist" | "dj" | "night_owl" | "early_bird" | "fresh_look" | "secret_code";

/** Each badge: its emoji and medal colour, and (for counted ones) the counter and target. */
export const ACHIEVEMENTS: { id: AchievementId; emoji: string; color: string; counter?: string; goal?: number }[] = [
  { id: "first_star", emoji: "⭐", color: "#f5c542" },
  { id: "game_master", emoji: "🎮", color: "#7c5cc4" },
  { id: "explorer", emoji: "🧭", color: "#3b82c4", counter: "games", goal: 5 },
  { id: "star_collector", emoji: "🌟", color: "#d9902f", counter: "stars", goal: 25 },
  { id: "combo_5", emoji: "🔥", color: "#e04a3a" },
  { id: "comeback", emoji: "❤️‍🩹", color: "#f59ab5" },
  { id: "buddy_friend", emoji: "🤝", color: "#3fa34d", counter: "pokes", goal: 20 },
  { id: "meet_all", emoji: "👋", color: "#2f6b4a", counter: "met", goal: 6 },
  { id: "rainbow", emoji: "🌈", color: "#a3367a", counter: "hues", goal: 6 },
  { id: "fact_fan", emoji: "💡", color: "#f2b84b", counter: "facts", goal: 10 },
  { id: "stylist", emoji: "🎨", color: "#b4461c" },
  { id: "fresh_look", emoji: "🪞", color: "#2a9d8f" },
  { id: "dj", emoji: "🎵", color: "#5b3cc4" },
  { id: "night_owl", emoji: "🦉", color: "#1b2433" },
  { id: "early_bird", emoji: "🐦", color: "#39a85a" },
  { id: "secret_code", emoji: "🕹️", color: "#e04a3a" },
];

const KEY = "ol-ach";
export const ACH_EVENT = "ol-achievement";

type Store = { unlocked: Record<string, string>; counts: Record<string, number>; sets: Record<string, string[]> };

function load(): Store {
  try {
    const s = JSON.parse(localStorage.getItem(KEY) ?? "{}") as Partial<Store>;
    return { unlocked: s.unlocked ?? {}, counts: s.counts ?? {}, sets: s.sets ?? {} };
  } catch { return { unlocked: {}, counts: {}, sets: {} }; }
}

function save(s: Store) {
  try { localStorage.setItem(KEY, JSON.stringify(s)); } catch { /* private mode: this visit only */ }
}

/** Unlocked badges with the date (ISO) each was earned. */
export function unlockedBadges(): Record<string, string> {
  return typeof window === "undefined" ? {} : load().unlocked;
}

/** Progress towards a counted badge (0 when it has no counter). */
export function badgeProgress(id: AchievementId): number {
  const a = ACHIEVEMENTS.find((x) => x.id === id);
  if (!a?.counter || typeof window === "undefined") return 0;
  const s = load();
  return Math.min(a.goal ?? 0, s.sets[a.counter]?.length ?? s.counts[a.counter] ?? 0);
}

/** Unlocks a badge once; returns true the first time. */
export function unlock(id: AchievementId, now: Date = new Date()): boolean {
  if (typeof window === "undefined") return false;
  const s = load();
  if (s.unlocked[id]) return false;
  s.unlocked[id] = now.toISOString();
  save(s);
  window.dispatchEvent(new CustomEvent(ACH_EVENT, { detail: id }));
  return true;
}

function checkCounter(s: Store, counter: string) {
  const n = s.sets[counter]?.length ?? s.counts[counter] ?? 0;
  for (const a of ACHIEVEMENTS) if (a.counter === counter && a.goal && n >= a.goal) unlock(a.id);
}

/** Adds to a counter (pokes, facts...) and unlocks any badge it completes. */
export function bump(counter: string, by = 1) {
  if (typeof window === "undefined") return;
  const s = load();
  s.counts[counter] = (s.counts[counter] ?? 0) + by;
  save(s);
  checkCounter(s, counter);
}

/** Adds a distinct item to a set counter (games played, buddies met, Jelly colours) and checks its badge. */
export function collect(counter: string, item: string) {
  if (typeof window === "undefined") return;
  const s = load();
  const set = new Set(s.sets[counter] ?? []);
  if (set.has(item)) return;
  set.add(item);
  s.sets[counter] = [...set];
  save(s);
  checkCounter(s, counter);
}

/** Sets a counter to a value (for totals worked out elsewhere, like stars across all games). */
export function setCount(counter: string, n: number) {
  if (typeof window === "undefined") return;
  const s = load();
  s.counts[counter] = n;
  save(s);
  checkCounter(s, counter);
}

/** Time-of-day badges, checked when the student does something. */
export function checkClock(now: Date = new Date()) {
  const h = now.getHours();
  if (h >= 21 || h < 4) unlock("night_owl", now);
  else if (h >= 4 && h < 7) unlock("early_bird", now);
}
