import type { Metadata } from "next";
import Link from "next/link";
import { LevelUp } from "@/components/delight/LevelUp";
import { Buddy } from "@/components/mascot/Buddy";
import { Card } from "@/components/ui/Card";
import { SpeedCard } from "@/components/progress/SpeedCard";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { formatPercent, formatRelative, gradeLetter } from "@/lib/format";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { GRADE_FX, levelFor, rankFor, xpFor } from "@/lib/xp";

export const metadata: Metadata = { title: "Progress" };

type Week = {
  this_week_answered: number; this_week_accuracy: number | null;
  last_week_answered: number; last_week_accuracy: number | null; streak_days: number;
};

/** Every number here comes from a view or function (my_chapters, chapter_recent, my_week_summary). */
export default async function ProgressPage({ searchParams }: { searchParams: Promise<{ sort?: string }> }) {
  const { user, profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const sort = (await searchParams).sort === "syllabus" ? "syllabus" : "weakest";
  const supabase = await getServerSupabase();
  const started = performance.now();
  const [{ data: chapters }, { data: recent }, { data: weekData }] = await Promise.all([
    supabase.from("my_chapters").select("*").order("subject_id").order("grade_id").order("number"),
    supabase.from("chapter_recent").select("chapter_id, n, correct").eq("user_id", user?.id ?? ""),
    supabase.rpc("my_week_summary"),
  ]);
  const ms = performance.now() - started;
  if (process.env.LOG_TIMINGS) console.info(`[timing] /progress queries ${ms.toFixed(1)} ms`);

  const week = weekData as Week | null;
  const recentBy = new Map((recent ?? []).map((r) => [r.chapter_id, r]));
  const mine = (chapters ?? []).filter((c) => !profile?.subject_ids.length || profile.subject_ids.includes(c.subject_id ?? ""));
  const rows = mine.map((c) => {
    const r = recentBy.get(c.chapter_id ?? "");
    return {
      ...c,
      accuracy: c.attempts ? (c.correct_attempts ?? 0) / c.attempts : null,
      recentFraction: r && r.n ? (r.correct ?? 0) / r.n : null,
    };
  });

  const groups = new Map<string, typeof rows>();
  for (const c of rows) {
    const key = `${c.subject_name} · ${c.grade_label}`;
    groups.set(key, [...(groups.get(key) ?? []), c]);
  }
  if (sort === "weakest") {
    for (const list of groups.values()) {
      list.sort((a, b) => (a.recentFraction ?? 2) - (b.recentFraction ?? 2) || (a.number ?? 0) - (b.number ?? 0));
    }
  }

  const chip = (active: boolean) =>
    `pixel-btn inline-flex min-h-11 items-center px-3 text-base no-underline ${active ? "bg-brand text-white" : "bg-surface text-ink hover:bg-surface-muted"}`;
  const xp = mine.reduce((s, c) => s + xpFor(c.attempts ?? 0, c.correct_attempts ?? 0), 0);
  const lv = levelFor(xp);
  const tile = "flex flex-col gap-1 border-2 border-line bg-surface-muted p-3";

  return (
    <div className="flex flex-col gap-6">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold">{t("progress.title")}</h1>
        <p className="text-base text-muted">{t("progress.intro")}</p>
        <Link href="/leaderboard" className="min-h-11 content-center font-medium">🏆 {t("leaderboard.link")}</Link>
      </header>

      <div className="grid gap-6 xl:grid-cols-[minmax(0,2fr)_minmax(0,3fr)]">
      <section aria-labelledby="level-title" className="flex items-center gap-4 rounded-2xl border border-line bg-surface p-4" data-testid="level-card">
        <Buddy place="progress" scale={0.6} emotes />
        <div className="min-w-0 flex-1">
          <h2 id="level-title" className="text-sm text-muted">{t("progress.levelTitle")}</h2>
          <p className="font-pixel text-3xl font-bold">
            <span aria-hidden="true">⭐ </span>{t("progress.level", { n: lv.level })}
          </p>
          <p className="font-pixel text-lg text-brand-text">{t(`progress.ranks.${rankFor(lv.level)}`)}</p>
          <div className="mt-2" role="progressbar" aria-valuemin={0} aria-valuemax={lv.span} aria-valuenow={lv.into}
            aria-label={t("progress.toNext", { n: lv.toNext, level: lv.level + 1 })}>
            <div className="h-full bg-[#39a85a]" style={{ width: `${(lv.into / lv.span) * 100}%` }} />
          </div>
          <p className="mt-1 text-sm text-muted">
            {t("progress.xp", { xp })} · {t("progress.toNext", { n: lv.toNext, level: lv.level + 1 })}
          </p>
          <p className="text-xs text-muted">{t("progress.xpHint")}</p>
          <LevelUp level={lv.level} rank={t(`progress.ranks.${rankFor(lv.level)}`)} />
        </div>
      </section>

      <Card title={<><span aria-hidden="true">📅 </span>{t("progress.weekTitle")}</>}>
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-3" data-testid="week-summary">
          <div className={tile}>
            <span aria-hidden="true" className="text-3xl">✏️</span>
            <p className="text-lg font-semibold">{t("progress.weekAnswered", { n: week?.this_week_answered ?? 0 })}</p>
          </div>
          <div className={tile}>
            <span aria-hidden="true" className="text-3xl">🎯</span>
            <p className="text-base">
              {week?.this_week_accuracy != null ? t("progress.weekAccuracy", { percent: formatPercent(week.this_week_accuracy) }) : "—"}
              <span className="block text-sm text-muted">
                {week?.last_week_accuracy != null ? t("progress.weekVsLast", { percent: formatPercent(week.last_week_accuracy) }) : t("progress.weekNoLast")}
              </span>
            </p>
          </div>
          <div className={tile}>
            <span aria-hidden="true" className={`text-3xl ${(week?.streak_days ?? 0) > 0 ? "pixel-hop" : "grayscale"}`}>🔥</span>
            <p className="text-base">
              {t("progress.streak", { n: week?.streak_days ?? 0 })}
              <span className="block text-sm text-muted">{t("progress.streakHint")}</span>
            </p>
          </div>
        </div>
      </Card>
      </div>

      {user ? <SpeedCard userId={user.id} chapterId={null} locale={toLocale(profile?.medium)} /> : null}

      <nav aria-label={t("progress.sortLabel")} className="flex gap-2">
        <Link href="/progress" className={chip(sort === "weakest")} aria-current={sort === "weakest" ? "true" : undefined}>{t("progress.sortWeakest")}</Link>
        <Link href="/progress?sort=syllabus" className={chip(sort === "syllabus")} aria-current={sort === "syllabus" ? "true" : undefined}>{t("progress.sortSyllabus")}</Link>
      </nav>

      {groups.size === 0 ? <EmptyState buddy="progress-empty" say={t("buddy.lines.empty")} title={t("progress.emptyTitle")} body={t("progress.emptyBody")} /> : null}
      {[...groups].map(([group, list]) => (
        <section key={group} aria-label={group} className="flex flex-col gap-3">
          <h2 className="text-lg font-semibold">{group}</h2>
          <ul className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
            {list.map((c) => {
              const total = c.mcq_count ?? 0;
              const answered = c.answered ?? 0;
              const grade = c.recentFraction !== null ? gradeLetter(c.recentFraction) : null;
              const fx = grade ? GRADE_FX[grade] : null;
              return (
                <li key={c.chapter_id}>
                  <Link href={`/progress/${c.chapter_id}`} data-testid={`progress-${c.chapter_id}`}
                    className="flex items-center gap-3 rounded-2xl border border-line bg-surface p-4 text-ink no-underline hover:bg-surface-muted">
                    <div className="min-w-0 flex-1">
                      <p className="flex items-center justify-between text-sm text-muted">
                        <span>{c.part ? `${c.part} · ` : ""}{c.number}</span>
                        {fx ? (
                          <span aria-label={t("progress.mastery", { n: fx.stars })} className="tracking-tight">
                            <span aria-hidden="true" className="text-[#d9902f]">{"★".repeat(fx.stars)}{"☆".repeat(3 - fx.stars)}</span>
                          </span>
                        ) : null}
                      </p>
                      <h3 className="font-semibold leading-snug">{c.title}</h3>
                      <div className="mt-2" role="progressbar"
                        aria-valuemin={0} aria-valuemax={total} aria-valuenow={answered}
                        aria-label={t("progress.answeredOf", { answered, total })}>
                        <div className="h-full rounded-full bg-brand" style={{ width: `${total ? Math.min(100, (answered / total) * 100) : 0}%` }} />
                      </div>
                      <p className="mt-1 text-sm text-muted">
                        {t("progress.answeredOf", { answered, total })}
                        {c.accuracy !== null ? ` · ${t("progress.accuracy", { percent: formatPercent(c.accuracy) })}` : ""}
                        {" · "}
                        {c.last_answered_at ? t("progress.lastPractised", { when: formatRelative(c.last_answered_at) }) : t("progress.notStarted")}
                      </p>
                    </div>
                    {grade ? (
                      <span className="flex size-14 shrink-0 flex-col items-center justify-center border-2 border-frame bg-surface-muted"
                        aria-label={t("progress.grade", { grade })}>
                        <span aria-hidden="true" className="text-lg leading-none">{fx?.emoji}</span>
                        <span aria-hidden="true" className="text-xl leading-none font-bold">{grade}</span>
                      </span>
                    ) : null}
                  </Link>
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
