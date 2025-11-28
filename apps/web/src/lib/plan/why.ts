import type { TFunction } from "@/i18n";

/** The need components stored with each plan item (app.chapter_needs, stage 11). */
export type NeedReason = {
  never_attempted?: boolean;
  accuracy?: number | null;
  answers?: number;
  days_since_last?: number | null;
  maintenance?: boolean;
  final?: boolean;
  paper1?: boolean;
  carried?: number;
};

function when(days: number | null | undefined, t: TFunction): string {
  const d = Math.max(0, days ?? 0);
  if (d === 0) return t("plan.when_today");
  if (d === 1) return t("plan.when_yesterday");
  if (d < 14) return t("plan.when_days", { n: d });
  return t("plan.when_weeks", { n: Math.round(d / 7) });
}

const pct = (x: number) => `${Math.round(x * 100)}%`;

/** "Why this chapter?" in plain words, only from the student's own numbers. */
export function whyText(reason: NeedReason, t: TFunction): string {
  const parts: string[] = [];
  if (reason.paper1) parts.push(t("plan.why_paper1"));
  else if (reason.final) parts.push(t("plan.why_final"));
  if (!reason.paper1) {
    if (reason.never_attempted) parts.push(t("plan.why_never"));
    else if (reason.maintenance && reason.accuracy != null) {
      parts.push(t("plan.why_maintenance", { accuracy: pct(reason.accuracy), answers: reason.answers ?? 0 }));
    } else if (reason.accuracy != null) {
      parts.push(t("plan.why_accuracy", { accuracy: pct(reason.accuracy), when: when(reason.days_since_last, t) }));
    }
  }
  if (reason.carried) parts.push(t("plan.why_carried", { n: reason.carried }));
  return parts.join(" ");
}

/** Default exam date: 1 December of the student's exam year (next year if that has passed). */
export function defaultExamDate(examYear: number | null | undefined, today: Date = new Date()): string {
  const y = today.getUTCFullYear();
  let year = examYear ?? y;
  if (Date.UTC(year, 11, 1) < today.getTime() + 14 * 86_400_000) year = Math.max(year, y + 1);
  return `${year}-12-01`;
}
