import { Card } from "@/components/ui/Card";
import { createT, type Locale } from "@/i18n";
import { formatPercent } from "@/lib/format";
import { lastWeekStarts, speedLabel, type SpeedLabel } from "@/lib/speed";
import { getServerSupabase } from "@/lib/supabase/server";
import { WeekLine } from "./WeekLine";

const LABEL_STYLE: Record<SpeedLabel, string> = {
  guessing: "border-danger",
  careful: "border-brand",
  examReady: "border-success",
};
const LABEL_ICON: Record<SpeedLabel, string> = { guessing: "⚡", careful: "🐢", examReady: "✅" };

function seconds(ms: number | null | undefined): string {
  return ms == null ? "—" : (ms / 1000).toFixed(ms < 10_000 ? 1 : 0);
}

/**
 * Speed and accuracy from the stage 10 views: 7/30-day medians and accuracy, a label from the last
 * 50 answers (with its rule), and 12-week trends. chapterId null = all chapters.
 */
export async function SpeedCard({ userId, chapterId, locale }: { userId: string; chapterId: string | null; locale: Locale }) {
  const t = createT(locale);
  const supabase = await getServerSupabase();
  const byChapter = <Q extends { is: (c: string, v: null) => Q; eq: (c: string, v: string) => Q }>(q: Q) =>
    chapterId ? q.eq("chapter_id", chapterId) : q.is("chapter_id", null);
  const [{ data: windows }, { data: recent }, { data: weekly }] = await Promise.all([
    byChapter(supabase.from("user_speed_stats").select("window_days, median_time_ms, accuracy, n").eq("user_id", userId)),
    byChapter(supabase.from("user_recent_speed").select("median_time_ms, accuracy, n").eq("user_id", userId)).maybeSingle(),
    byChapter(supabase.from("user_weekly_speed").select("week_start, median_time_ms, accuracy, n").eq("user_id", userId)),
  ]);

  const win = (d: number) => windows?.find((w) => w.window_days === d);
  const label = recent ? speedLabel(recent.median_time_ms, Number(recent.accuracy), recent.n ?? 0) : null;
  const weeks = lastWeekStarts(12);
  const byWeek = new Map((weekly ?? []).map((w) => [w.week_start, w]));
  const dateFmt = new Intl.DateTimeFormat("en-LK", { day: "numeric", month: "short", timeZone: "UTC" });
  const weekLabel = (w: string) => t("speed.week", { date: dateFmt.format(new Date(`${w}T00:00:00Z`)) });
  const acc = weeks.map((w) => ({ week: w, label: weekLabel(w), value: byWeek.has(w) ? Number(byWeek.get(w)!.accuracy) : null, n: byWeek.get(w)?.n ?? 0 }));
  const med = weeks.map((w) => ({ week: w, label: weekLabel(w), value: byWeek.has(w) ? (byWeek.get(w)!.median_time_ms ?? 0) / 1000 : null, n: byWeek.get(w)?.n ?? 0 }));
  const maxSeconds = Math.max(30, ...med.map((m) => Math.ceil((m.value ?? 0) / 10) * 10));

  return (
    <Card title={t("speed.title")}>
      <div className="flex flex-col gap-4" data-testid="speed-card">
        <dl className="grid grid-cols-2 gap-3">
          {[7, 30].map((d) => {
            const w = win(d);
            return (
              <div key={d} className="rounded-xl bg-surface-muted p-3">
                <dt className="text-sm font-semibold">{t(d === 7 ? "speed.window7" : "speed.window30")}</dt>
                {w ? (
                  <dd className="text-base">
                    <span className="block">{t("speed.median")}: <strong>{t("speed.seconds", { n: seconds(w.median_time_ms) })}</strong></span>
                    <span className="block">{t("speed.accuracy")}: <strong>{formatPercent(Number(w.accuracy))}</strong></span>
                    <span className="block text-sm text-muted">{t("speed.answers", { n: w.n ?? 0 })}</span>
                  </dd>
                ) : <dd className="text-sm text-muted">{t("speed.none")}</dd>}
              </div>
            );
          })}
        </dl>

        <div>
          <p className="text-sm text-muted">{t("speed.labelTitle")}</p>
          {label ? (
            <p className={`mt-1 inline-flex items-center gap-2 rounded-xl border-2 px-3 py-1 text-base font-semibold ${LABEL_STYLE[label]}`}
              data-testid="speed-label">
              <span aria-hidden="true">{LABEL_ICON[label]}</span>{t(`speed.${label}`)}
            </p>
          ) : (
            <p className="mt-1 text-base">{(recent?.n ?? 0) < 20 ? t("speed.labelNone") : t("speed.labelNeutral")}</p>
          )}
          {label ? <p className="mt-1 text-sm text-muted">{t(`speed.rule_${label}`)}</p> : null}
          <details className="mt-1 text-sm">
            <summary className="inline-flex min-h-11 cursor-pointer items-center text-brand-text">{t("speed.ruleShow")}</summary>
            <ul className="flex list-disc flex-col gap-1 pl-5">
              {(["guessing", "careful", "examReady"] as const).map((k) => <li key={k}>{t(`speed.rule_${k}`)}</li>)}
            </ul>
          </details>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <WeekLine title={t("speed.trendAccuracy")} points={acc} max={1} kind="percent"
            noWeek={t("speed.noWeek")} tableLabel={t("speed.table")}
            columns={[t("speed.colWeek"), t("speed.colAccuracy"), t("speed.colAnswers")]} />
          <WeekLine title={t("speed.trendMedian")} points={med} max={maxSeconds} kind="seconds"
            secondsTemplate={t("speed.seconds")} noWeek={t("speed.noWeek")} tableLabel={t("speed.table")}
            columns={[t("speed.colWeek"), t("speed.colMedian"), t("speed.colAnswers")]} />
        </div>
      </div>
    </Card>
  );
}
