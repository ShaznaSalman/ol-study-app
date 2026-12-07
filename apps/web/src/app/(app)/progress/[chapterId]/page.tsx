import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { startQuiz } from "@/app/(app)/practise/actions";
import { SpeedCard } from "@/components/progress/SpeedCard";
import { Sparkline, lastNDays } from "@/components/progress/Sparkline";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { createT, toLocale } from "@/i18n";
import { formatPercent } from "@/lib/format";
import { renderInline } from "@/lib/markup";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Chapter progress" };

type Mistake = {
  question_id: string; wrong_count: number; stem: string; options: string[];
  correct_index: number | null; correct_text: string | null; explanation: string | null;
};

export default async function ChapterProgressPage({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { user, profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const uid = user?.id ?? "";
  const from = lastNDays(30)[0];

  const [{ data: chapter }, { data: topics }, { data: daily }, { data: mistakesData }, { count: pastCount }] = await Promise.all([
    supabase.from("my_chapters").select("chapter_id, title, number, subject_name, grade_label").eq("chapter_id", chapterId).maybeSingle(),
    supabase.from("topic_progress").select("topic_id, topic_title, position, attempts, correct").eq("user_id", uid).eq("chapter_id", chapterId),
    supabase.from("chapter_daily").select("day, attempts, correct").eq("user_id", uid).eq("chapter_id", chapterId).gte("day", from),
    supabase.rpc("my_repeated_mistakes", { p_chapter_id: chapterId }),
    supabase.from("questions").select("id", { count: "exact", head: true }).eq("chapter_id", chapterId).eq("source", "past_paper"),
  ]);
  if (!chapter) notFound();

  const chem = !chapterId.includes(".ICT.");
  const mistakes = (mistakesData as Mistake[] | null) ?? [];
  const sortedTopics = [...(topics ?? [])].sort((a, b) => (a.position ?? 1e9) - (b.position ?? 1e9));
  const points = (daily ?? []).map((d) => ({ day: d.day ?? "", attempts: d.attempts ?? 0, correct: d.correct ?? 0 }));
  const totals = points.reduce((s, p) => ({ a: s.a + p.attempts, c: s.c + p.correct }), { a: 0, c: 0 });

  return (
    <div className="flex flex-col gap-6">
      <header className="flex flex-col gap-1">
        <Link href="/progress" className="text-base">← {t("progress.backToProgress")}</Link>
        <p className="text-sm text-muted">{chapter.subject_name} · {chapter.grade_label} · {chapter.number}</p>
        <h1 className="text-2xl font-semibold">{chapter.title}</h1>
        <p className="text-sm text-muted" data-testid="past-count">
          {pastCount ? t("pastPapers.asked", { n: pastCount }) : t("pastPapers.askedNone")}
        </p>
      </header>

      <Card title={t("progress.topicsTitle")}>
        {sortedTopics.length === 0 ? <p className="text-base text-muted">{t("progress.noTopics")}</p> : (
          <ul className="grid gap-3 md:grid-cols-2">
            {sortedTopics.map((tp) => {
              const acc = tp.attempts ? (tp.correct ?? 0) / tp.attempts : 0;
              return (
                <li key={tp.topic_id ?? "none"}>
                  <div className="flex justify-between gap-3 text-base">
                    <span>{tp.topic_title ?? t("progress.topicOther")}</span>
                    <span className="font-semibold">{formatPercent(acc)}</span>
                  </div>
                  <div className="mt-1 h-2 overflow-hidden rounded-full bg-surface-muted" aria-hidden="true">
                    <div className="h-full rounded-full bg-brand" style={{ width: `${acc * 100}%` }} />
                  </div>
                  <p className="text-sm text-muted">{t("progress.topicLine", { correct: tp.correct ?? 0, attempts: tp.attempts ?? 0 })}</p>
                </li>
              );
            })}
          </ul>
        )}
      </Card>

      <Card title={t("progress.trendTitle")}>
        {points.length === 0 ? <p className="text-base text-muted">{t("progress.trendNone")}</p> : (
          <Sparkline points={points} label={t("progress.trendAlt", {
            summary: `${t("progress.topicLine", { correct: totals.c, attempts: totals.a })}, ${formatPercent(totals.a ? totals.c / totals.a : 0)}`,
          })} />
        )}
      </Card>

      {user ? <SpeedCard userId={user.id} chapterId={chapterId} locale={toLocale(profile?.medium)} /> : null}

      <Card title={t("progress.mistakesTitle")}>
        {mistakes.length === 0 ? <p className="text-base text-muted">{t("progress.mistakesNone")}</p> : (
          <>
            <form action={startQuiz} className="mb-4">
              <input type="hidden" name="chapter" value={chapterId} />
              <input type="hidden" name="mode" value="review" />
              <Button type="submit">{t("progress.reviewThese")}</Button>
            </form>
            <ol className="flex flex-col gap-4">
              {mistakes.map((m) => {
                const answer = m.correct_index !== null ? m.options[m.correct_index] : m.correct_text;
                return (
                  <li key={m.question_id} className="border-t border-line pt-3">
                    <p className="text-sm text-muted">{t("progress.wrongTimes", { n: m.wrong_count })}</p>
                    <p className="text-base font-medium">{renderInline(m.stem, { chem })}</p>
                    {answer ? <p className="mt-1 text-base">{t("progress.correctAnswer", { answer: "" })}<strong>{renderInline(answer, { chem })}</strong></p> : null}
                    {m.explanation ? <p className="mt-1 text-base text-muted">{renderInline(m.explanation, { chem })}</p> : null}
                  </li>
                );
              })}
            </ol>
          </>
        )}
      </Card>
    </div>
  );
}
