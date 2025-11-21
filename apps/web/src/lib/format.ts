/** Numbers and dates for Sri Lanka: en-LK conventions, Asia/Colombo time. */

const TIME_ZONE = "Asia/Colombo";
const LOCALE = "en-LK";

export function formatNumber(n: number, maximumFractionDigits = 1): string {
  return new Intl.NumberFormat(LOCALE, { maximumFractionDigits }).format(n);
}

export function formatPercent(fraction: number): string {
  return new Intl.NumberFormat(LOCALE, { style: "percent", maximumFractionDigits: 0 }).format(fraction);
}

export function formatDate(date: Date | string): string {
  return new Intl.DateTimeFormat(LOCALE, { timeZone: TIME_ZONE, day: "numeric", month: "long", year: "numeric" })
    .format(typeof date === "string" ? new Date(date) : date);
}

/** The current calendar year in Sri Lanka (used for exam-year choices). */
export function colomboYear(now: Date = new Date()): number {
  return Number(new Intl.DateTimeFormat(LOCALE, { timeZone: TIME_ZONE, year: "numeric" }).format(now));
}

/** "3 days ago", "yesterday", "in 2 hours": the largest whole unit, en-LK wording. */
export function formatRelative(date: Date | string, now: Date = new Date()): string {
  const seconds = Math.round(((typeof date === "string" ? new Date(date) : date).getTime() - now.getTime()) / 1000);
  const rtf = new Intl.RelativeTimeFormat(LOCALE, { numeric: "auto" });
  const units: [Intl.RelativeTimeFormatUnit, number][] = [["year", 31536000], ["month", 2592000], ["week", 604800], ["day", 86400], ["hour", 3600], ["minute", 60]];
  for (const [unit, size] of units) if (Math.abs(seconds) >= size) return rtf.format(Math.trunc(seconds / size), unit);
  return rtf.format(0, "minute");
}

/** O/L grade letter from a fraction, the same scale as app.grade_letter: A 75, B 65, C 50, S 35, else W. */
export function gradeLetter(fraction: number): "A" | "B" | "C" | "S" | "W" {
  const p = fraction * 100;
  return p >= 75 ? "A" : p >= 65 ? "B" : p >= 50 ? "C" : p >= 35 ? "S" : "W";
}
