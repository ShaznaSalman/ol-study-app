import type { Metadata } from "next";
import Link from "next/link";
import { startQuiz } from "@/app/(app)/practise/actions";
import { Assignments, type MyAssignment } from "@/components/home/Assignments";
import { Buddy } from "@/components/mascot/Buddy";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { createT, toLocale, type TFunction } from "@/i18n";
import { defaultExamDate, whyText, type NeedReason } from "@/lib/plan/why";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { createPlan, setPlanChapter } from "./actions";

export const metadata: Metadata = { title: "Plan" };
export const dynamic = "force-dynamic";

type Item = {
  id: string; week_start: string; kind: "chapter" | "paper1"; chapter_id: string | null; grade_id: string | null;
  chapter_title: string | null; chapter_number: number | null; subject_name: string; grade_label: string;
  target: number; done: number; carried_in: number; reason: NeedReason;
};
type Plan = {
  plan_id: string; exam_date: string; subject_ids: string[]; minutes_per_day: number; capacity_per_week: number;
  overflow_questions: number; excluded_chapters: string[]; this_week: string; behind_by: number; items: Item[];
};

const dateFmt = new Intl.DateTimeFormat("en-LK", { day: "numeric", month: "long", timeZone: "UTC" });
const fmtDate = (d: string) => dateFmt.format(new Date(`${d}T00:00:00Z`));
const shortFmt = new Intl.DateTimeFormat("en-LK", { day: "numeric", month: "short", timeZone: "UTC" });

/**
 * The weeks up to the exam as a game's level map: cleared weeks are ticked, this week pulses with a buddy on it,
 * later weeks wait, and the exam is the castle at the end. Decoration over the real list below.
 */
function QuestMap({ plan, weeks, t }: { plan: Plan; weeks: string[]; t: TFunction }) {
  const cleared = (w: string) => plan.items.filter((i) => i.week_start === w).every((i) => i.done >= i.target);
  return (
    <section aria-labelledby="quest-map" className="rounded-2xl border border-line bg-surface p-4">
      <h2 id="quest-map" className="mb-2 text-lg font-semibold"><span aria-hidden="true">🗺️ </span>{t("plan.questMap")}</h2>
      <ol className="flex items-end gap-0 overflow-x-auto pt-2 pb-2" data-testid="quest-map">
        {weeks.map((w, i) => {
          const now = w === plan.this_week;
          const past = w < plan.this_week;
          const done = past || cleared(w);
          const icon = done ? "✅" : now ? "⚔️" : "🔒";
          const label = `${shortFmt.format(new Date(`${w}T00:00:00Z`))}: ${now ? t("plan.questNow") : done ? t("plan.questDone") : ""}`;
          return (
            <li key={w} className={`flex items-end ${i > 0 ? "min-w-16 flex-1" : "shrink-0"}`} aria-label={label} aria-current={now ? "step" : undefined}>
              {i > 0 ? <span aria-hidden="true" className={`mb-6 block h-1 min-w-4 flex-1 ${done || now ? "bg-brand" : "border-t-4 border-dotted border-line"}`} /> : null}
              <span className="flex flex-col items-center gap-1">
                {now ? <Buddy place="plan-map" scale={0.42} emotes={false} /> : null}
                <span aria-hidden="true"
                  className={`flex size-12 items-center justify-center border-2 border-frame text-xl
                    ${now ? "quest-pulse bg-[#f5c542]" : done ? "bg-surface-muted" : "bg-surface opacity-80"}`}>{icon}</span>
                <span aria-hidden="true" className={`font-pixel text-xs ${now ? "font-bold text-brand-text" : "text-muted"}`}>
                  {shortFmt.format(new Date(`${w}T00:00:00Z`))}
                </span>
              </span>
            </li>
          );
        })}
        <li className="flex min-w-20 flex-1 items-end" aria-label={`${t("plan.questBoss")}: ${fmtDate(plan.exam_date)}`}>
          <span aria-hidden="true" className="mb-6 block h-1 min-w-4 flex-1 border-t-4 border-dotted border-line" />
          <span className="flex flex-col items-center gap-1">
            <span aria-hidden="true" className="flex size-14 items-center justify-center border-2 border-frame bg-[#e04a3a] text-2xl">🏰</span>
            <span aria-hidden="true" className="font-pixel text-xs font-bold">{t("plan.questBoss")}</span>
          </span>
        </li>
      </ol>
    </section>
  );
}

function SetupForm({ t, subjects, chosen, examDate, minutes }: {
  t: TFunction; subjects: { id: string; name: string }[]; chosen: string[]; examDate: string; minutes: number;
}) {
  const chip = "flex min-h-11 cursor-pointer items-center gap-3 rounded-xl border border-line px-3 text-base has-[:checked]:border-brand has-[:checked]:bg-surface-muted";
  return (
    <form action={createPlan} className="flex flex-col gap-4">
      <label className="flex flex-col gap-1 text-base font-medium">
        {t("plan.examDate")}
        <input type="date" name="exam_date" required defaultValue={examDate}
          className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base" />
      </label>
      <fieldset className="flex flex-col gap-2">
        <legend className="mb-1 text-base font-medium">{t("plan.subjects")}</legend>
        {subjects.map((s) => (
          <label key={s.id} className={chip}>
            <input type="checkbox" name="subjects" value={s.id} defaultChecked={chosen.includes(s.id)} className="size-5" />{s.name}
          </label>
        ))}
      </fieldset>
      <fieldset className="flex flex-col gap-2">
        <legend className="mb-1 text-base font-medium">{t("plan.minutes")}</legend>
        <div className="flex flex-wrap gap-2">
          {[20, 40, 60].map((m) => (
            <label key={m} className={chip}>
              <input type="radio" name="minutes" value={m} defaultChecked={m === minutes || (![20, 40, 60].includes(minutes) && m === 20)} className="size-5" />
              {t("plan.minutesN", { n: m })}
            </label>
          ))}
        </div>
        <label className="flex items-center gap-3 text-base">
          {t("plan.minutesOther")}
          <input type="number" name="minutes_custom" min={10} max={240} inputMode="numeric"
            defaultValue={[20, 40, 60].includes(minutes) ? "" : minutes}
            className="min-h-11 w-24 rounded-xl border border-line bg-surface px-3 text-base" />
        </label>
      </fieldset>
      <Button type="submit" className="self-start">{t("plan.create")}</Button>
    </form>
  );
}

function ItemRow({ item, t, current }: { item: Item; t: TFunction; current: boolean }) {
  const complete = item.done >= item.target;
  const title = item.kind === "paper1" ? t("plan.paper1", { subject: item.subject_name, grade: item.grade_label })
    : `${item.chapter_number}. ${item.chapter_title}`;
  return (
    <li className={`rounded-2xl border border-line bg-surface p-4 ${complete ? "!border-success" : ""}`} data-testid={`plan-item-${item.chapter_id ?? item.grade_id}`}>
      <p className="flex items-center justify-between gap-2 text-sm text-muted">
        <span>{item.subject_name} · {item.grade_label}</span>
        {complete ? <span className="font-pixel pixel-hop text-success">{t("plan.cleared")}</span> : null}
      </p>
      <h3 className="font-semibold leading-snug"><span aria-hidden="true">{item.kind === "paper1" ? "📜 " : "⚔️ "}</span>{title}</h3>
      <div className="mt-2" role="progressbar" aria-valuemin={0}
        aria-valuemax={item.target} aria-valuenow={item.done} aria-label={t("plan.doneOf", { done: item.done, target: item.target })}>
        <div className="h-full rounded-full bg-brand" style={{ width: `${Math.min(100, (item.done / item.target) * 100)}%` }} />
      </div>
      <p className="mt-1 text-sm" data-testid="plan-done">{complete ? t("plan.complete") : t("plan.doneOf", { done: item.done, target: item.target })}</p>
      <details className="mt-1 text-sm">
        <summary className="inline-flex min-h-11 cursor-pointer items-center text-brand-text">{t("plan.why")}</summary>
        <p>{whyText(item.reason, t)}</p>
      </details>
      {current && !complete ? (
        <div className="mt-2 flex flex-wrap items-center gap-2">
          {item.kind === "paper1" ? (
            <Link href={`/exam?grade=${item.grade_id}`} className="inline-flex min-h-11 items-center pixel-btn rounded-xl bg-brand px-4 font-medium text-white no-underline hover:bg-brand-strong">
              {t("plan.startPaper")}
            </Link>
          ) : (
            <form action={startQuiz}>
              <input type="hidden" name="chapter" value={item.chapter_id ?? ""} />
              <input type="hidden" name="mode" value="quick" />
              <input type="hidden" name="count" value={item.target - item.done >= 20 ? 20 : 10} />
              <Button type="submit">{t("plan.start")}</Button>
            </form>
          )}
          {item.kind === "chapter" && !item.reason.final ? (
            <form action={setPlanChapter}>
              <input type="hidden" name="chapter" value={item.chapter_id ?? ""} />
              <input type="hidden" name="include" value="0" />
              <Button type="submit" variant="ghost">{t("plan.drop")}</Button>
            </form>
          ) : null}
        </div>
      ) : null}
    </li>
  );
}

export default async function PlanPage({ searchParams }: { searchParams: Promise<{ error?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const { error } = await searchParams;
  const supabase = await getServerSupabase();
  const [{ data: planData }, { data: subjects }, { data: assignmentData }] = await Promise.all([
    supabase.rpc("my_plan"),
    supabase.from("subjects").select("id, name").order("id"),
    supabase.rpc("my_assignments"),
  ]);
  const assigned = <Assignments items={(assignmentData ?? []) as MyAssignment[]} t={t} />;
  const plan = planData as Plan | null;
  const mySubjects = (subjects ?? []).filter((s) => !profile?.subject_ids.length || profile.subject_ids.includes(s.id));
  const errorText = error ? t(`plan.errors_${["exam_too_soon", "invalid_subjects", "invalid_minutes"].includes(error) ? error : "generic"}`) : null;

  const setup = (
    <SetupForm t={t} subjects={mySubjects} chosen={plan?.subject_ids ?? profile?.subject_ids ?? []}
      examDate={plan?.exam_date ?? defaultExamDate(profile?.exam_year)} minutes={plan?.minutes_per_day ?? 20} />
  );

  if (!plan) {
    return (
      <div className="flex flex-col gap-6">
        <header className="flex flex-col gap-1">
          <h1 className="text-2xl font-semibold">{t("plan.title")}</h1>
          <p className="text-base text-muted">{t("plan.intro")}</p>
        </header>
        {errorText ? <p role="alert" className="rounded-xl bg-surface-muted p-3 text-base">{errorText}</p> : null}
        {assigned}
        <div className="lg:max-w-2xl"><Card title={t("plan.setupTitle")}>{setup}</Card></div>
      </div>
    );
  }

  const weeks = [...new Set(plan.items.map((i) => i.week_start))].sort();
  const finalWeek = weeks.at(-1);
  const current = plan.items.filter((i) => i.week_start === plan.this_week);
  const future = weeks.filter((w) => w > plan.this_week);
  const weeksLeft = Math.max(0, Math.round((Date.parse(plan.exam_date) - Date.parse(plan.this_week)) / (7 * 86_400_000)));
  const titles = new Map((plan.items.filter((i) => i.chapter_id)).map((i) => [i.chapter_id!, i.chapter_title]));

  return (
    <div className="flex flex-col gap-6">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold"><span aria-hidden="true">🗓️ </span>{t("plan.title")}</h1>
        <p className="text-base text-muted"><span aria-hidden="true">⏳ </span>{t("plan.examIn", { n: weeksLeft })} · {fmtDate(plan.exam_date)}</p>
      </header>
      {errorText ? <p role="alert" className="rounded-xl bg-surface-muted p-3 text-base">{errorText}</p> : null}

      <p role="status" data-testid="plan-status"
        className={`rounded-xl border-2 bg-surface p-3 text-base font-semibold ${plan.behind_by > 0 ? "border-danger" : "border-success"}`}>
        <span aria-hidden="true">{plan.behind_by > 0 ? "⚠️ " : "🟢 "}</span>
        {plan.behind_by > 0 ? t("plan.behind", { n: plan.behind_by }) : t("plan.onTrack")}
        {plan.behind_by > 0 ? <span className="block text-sm font-normal text-muted">{t("plan.behindHint")}</span> : null}
      </p>
      <QuestMap plan={plan} weeks={weeks} t={t} />
      {plan.overflow_questions > 0 ? <p className="rounded-xl bg-surface-muted p-3 text-base">{t("plan.overflow", { n: plan.overflow_questions })}</p> : null}
      {assigned}

      <section aria-labelledby="this-week" className="flex flex-col gap-3">
        <h2 id="this-week" className="text-lg font-semibold"><span aria-hidden="true">⚔️ </span>{t("plan.thisWeek", { date: fmtDate(plan.this_week) })}</h2>
        {current.length === 0 ? <p className="text-base text-muted">{t("plan.noItemsThisWeek")}</p> : (
          <ul className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">{current.map((i) => <ItemRow key={i.id} item={i} t={t} current />)}</ul>
        )}
      </section>

      <section className="flex flex-col gap-2">
        {future.map((w) => {
          const items = plan.items.filter((i) => i.week_start === w);
          const total = items.reduce((s, i) => s + i.target, 0);
          return (
            <details key={w} className="rounded-2xl border border-line bg-surface p-3">
              <summary className="min-h-11 cursor-pointer content-center font-medium">
                {w === finalWeek ? t("plan.finalWeek", { date: fmtDate(w) }) : t("plan.weekOf", { date: fmtDate(w) })}
                <span className="text-sm font-normal text-muted"> · {total}</span>
              </summary>
              <ul className="mt-2 grid gap-2 md:grid-cols-2 xl:grid-cols-3">{items.map((i) => <ItemRow key={i.id} item={i} t={t} current={false} />)}</ul>
            </details>
          );
        })}
      </section>

      {plan.excluded_chapters.length ? (
        <Card title={t("plan.excluded")}>
          <ul className="flex flex-col gap-2">
            {plan.excluded_chapters.map((c) => (
              <li key={c} className="flex items-center justify-between gap-3">
                <span>{titles.get(c) ?? c}</span>
                <form action={setPlanChapter}>
                  <input type="hidden" name="chapter" value={c} />
                  <input type="hidden" name="include" value="1" />
                  <Button type="submit" variant="secondary">{t("plan.addBack")}</Button>
                </form>
              </li>
            ))}
          </ul>
        </Card>
      ) : null}

      <details className="rounded-2xl border border-line bg-surface p-4 lg:max-w-2xl">
        <summary className="min-h-11 cursor-pointer content-center font-semibold">{t("plan.rebuild")}</summary>
        <p className="mb-3 text-sm text-muted">{t("plan.rebuildHint")}</p>
        {setup}
      </details>
    </div>
  );
}
