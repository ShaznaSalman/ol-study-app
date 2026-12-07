/**
 * "Did you know?" fun facts, told by the guide of their strand: Kemi (chemistry), Fiz (physics), Bino (biology).
 * The words are in i18n (facts.c1 ... facts.b12). showFact() asks the page's <FactPopup> to show one.
 */
export type Strand = "chemistry" | "physics" | "biology";

const N = 12;
export const FACTS: Record<Strand, string[]> = {
  chemistry: Array.from({ length: N }, (_, i) => `c${i + 1}`),
  physics: Array.from({ length: N }, (_, i) => `p${i + 1}`),
  biology: Array.from({ length: N }, (_, i) => `b${i + 1}`),
};

export const FACT_EVENT = "ol-fact";
const SEEN_KEY = "ol-fact-day";

/** A random fact id, of a strand or any, never the same as `last`. */
export function pickFact(strand?: Strand, last?: string | null, rand: () => number = Math.random): { id: string; strand: Strand } {
  const strands = strand ? [strand] : (Object.keys(FACTS) as Strand[]);
  const s = strands[Math.floor(rand() * strands.length)];
  const list = FACTS[s].filter((f) => f !== last);
  return { id: list[Math.floor(rand() * list.length)], strand: s };
}

/** Shows a fun fact now (of a strand, or any). */
export function showFact(strand?: Strand) {
  if (typeof window !== "undefined") window.dispatchEvent(new CustomEvent(FACT_EVENT, { detail: strand ?? null }));
}

/** True the first time it's asked on a given day (for the daily fact on Home). */
export function firstTimeToday(now: Date = new Date()): boolean {
  try {
    const day = now.toDateString();
    if (localStorage.getItem(SEEN_KEY) === day) return false;
    localStorage.setItem(SEEN_KEY, day);
    return true;
  } catch { return false; }
}
