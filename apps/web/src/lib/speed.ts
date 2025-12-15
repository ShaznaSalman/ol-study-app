/** Speed/accuracy labels from the last 50 answers (stage 10). Rules are shown to students as written. */

export type SpeedLabel = "guessing" | "careful" | "examReady";

const MIN_ANSWERS_FOR_LABEL = 20;

const LABEL_RULES: Record<SpeedLabel, { test: (medianMs: number, accuracy: number) => boolean }> = {
  // median under 4 s and accuracy under 50%
  guessing: { test: (m, a) => m < 4_000 && a < 0.5 },
  // median over 25 s and accuracy over 75%
  careful: { test: (m, a) => m > 25_000 && a > 0.75 },
  // median 8-20 s and accuracy at least 75%
  examReady: { test: (m, a) => m >= 8_000 && m <= 20_000 && a >= 0.75 },
};

/** The label for a student's recent answers, or null (too few answers, or none of the rules fits). */
export function speedLabel(medianMs: number | null | undefined, accuracy: number | null | undefined, n: number): SpeedLabel | null {
  if (n < MIN_ANSWERS_FOR_LABEL || medianMs == null || accuracy == null) return null;
  for (const key of ["guessing", "careful", "examReady"] as const) {
    if (LABEL_RULES[key].test(medianMs, accuracy)) return key;
  }
  return null;
}

/** Median of numbers (for client-side summaries of already-fetched result rows). */
export function median(values: number[]): number | null {
  if (!values.length) return null;
  const s = [...values].sort((a, b) => a - b);
  const mid = Math.floor(s.length / 2);
  return s.length % 2 ? s[mid] : (s[mid - 1] + s[mid]) / 2;
}

/** The last `n` Monday week starts in Sri Lanka, oldest first, as YYYY-MM-DD. */
export function lastWeekStarts(n: number, now: Date = new Date()): string[] {
  const colombo = new Date(now.getTime() + 330 * 60_000);          // UTC+5:30, no daylight saving
  const day = (colombo.getUTCDay() + 6) % 7;                          // Monday = 0
  const monday = Date.UTC(colombo.getUTCFullYear(), colombo.getUTCMonth(), colombo.getUTCDate() - day);
  return Array.from({ length: n }, (_, i) => new Date(monday - (n - 1 - i) * 7 * 86_400_000).toISOString().slice(0, 10));
}
