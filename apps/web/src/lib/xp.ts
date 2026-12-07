/**
 * Progress as a game: XP from answers, and levels that need a little more XP each time.
 * 10 XP for each right answer and 2 XP for each other try. Level n starts at 50·n·(n−1) XP:
 * level 2 at 100, level 3 at 300, level 4 at 600, level 5 at 1000...
 */
export function xpFor(attempts: number, correct: number): number {
  return correct * 10 + Math.max(0, attempts - correct) * 2;
}

const startOf = (level: number) => 50 * level * (level - 1);

export function levelFor(xp: number): { level: number; into: number; span: number; toNext: number } {
  let level = 1;
  while (startOf(level + 1) <= xp) level++;
  const span = startOf(level + 1) - startOf(level);
  const into = xp - startOf(level);
  return { level, into, span, toNext: span - into };
}

/** The rank title key (progress.ranks.N) for a level: 1 Rookie ... 7 and up Legend. */
export const rankFor = (level: number) => String(Math.min(7, Math.max(1, Math.ceil(level / 2))));

/** An emoji for a chapter grade letter, and how many mastery stars (0–3) it earns. */
export const GRADE_FX: Record<string, { emoji: string; stars: number }> = {
  A: { emoji: "🏆", stars: 3 }, B: { emoji: "🌟", stars: 2 }, C: { emoji: "👍", stars: 1 }, S: { emoji: "🌱", stars: 0 }, W: { emoji: "💪", stars: 0 },
};
