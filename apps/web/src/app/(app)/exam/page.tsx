import type { Metadata } from "next";
import Link from "next/link";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { startExam } from "./actions";

export const metadata: Metadata = { title: "Paper I" };

/** Paper I set-up: pick a grade of your subjects, optionally some of its chapters. Works without JavaScript. */
export default async function ExamSetupPage({ searchParams }: { searchParams: Promise<{ error?: string; grade?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const { error, grade: wantedGrade } = await searchParams;
  const supabase = await getServerSupabase();
  const [{ data: chapters }, { data: open }] = await Promise.all([
    supabase.from("my_chapters").select("chapter_id, grade_id, grade_label, subject_id, subject_name, number, title, part")
      .order("subject_id").order("grade_id").order("number"),
    supabase.from("sessions").select("id, ends_at").eq("mode", "timed").is("submitted_at", null)
      .gt("ends_at", new Date(Date.now() - 10_000).toISOString()).order("started_at", { ascending: false }).limit(1),
  ]);

  const mine = (chapters ?? []).filter((c) => !profile?.subject_ids.length || profile.subject_ids.includes(c.subject_id ?? ""));
  const grades = new Map<string, { label: string; chapters: typeof mine }>();
  for (const c of mine) {
    const g = grades.get(c.grade_id ?? "") ?? { label: `${c.subject_name} · ${c.grade_label}`, chapters: [] };
    g.chapters.push(c);
    grades.set(c.grade_id ?? "", g);
  }
  const first = wantedGrade && grades.has(wantedGrade) ? wantedGrade : [...grades.keys()][0];
  const chip = "flex min-h-11 cursor-pointer items-center gap-3 rounded-xl border border-line px-3 text-base has-[:checked]:border-brand has-[:checked]:bg-surface-muted has-[:focus-visible]:outline has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-brand";

  return (
    <div className="flex flex-col gap-6">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold">{t("exam.title")}</h1>
        <p className="text-base text-muted">{t("exam.intro")}</p>
      </header>
      {error ? <p role="alert" className="rounded-xl bg-surface-muted p-3 text-base">
        {error === "rate_limited" ? t("practise.rateLimited") : t("exam.startFailed")}</p> : null}
      {open?.[0] ? (
        <Card>
          <Link href={`/exam/${open[0].id}`} className="inline-flex min-h-11 items-center pixel-btn rounded-xl bg-brand px-4 font-medium text-white no-underline hover:bg-brand-strong">
            {t("exam.continue")}
          </Link>
        </Card>
      ) : null}
      {grades.size === 0 ? <EmptyState title={t("exam.noGrades")} /> : (
        <form action={startExam} className="flex flex-col gap-5 lg:max-w-4xl">
          <fieldset className="grid gap-2 sm:grid-cols-2">
            <legend className="mb-2 text-lg font-semibold">{t("exam.subject")}</legend>
            {[...grades].map(([id, g]) => (
              <label key={id} className={chip}>
                <input type="radio" name="grade" value={id} defaultChecked={id === first} className="size-5" />
                {g.label}
              </label>
            ))}
          </fieldset>
          <fieldset className="flex flex-col gap-2">
            <legend className="mb-1 text-lg font-semibold">{t("exam.chapters")}</legend>
            <p className="text-sm text-muted">{t("exam.chaptersHint")}</p>
            {[...grades].map(([id, g]) => (
              <details key={id} className="rounded-xl border border-line p-3">
                <summary className="min-h-11 cursor-pointer content-center font-medium">{g.label}</summary>
                <div className="mt-2 grid gap-2 md:grid-cols-2">
                  {g.chapters.map((c) => (
                    <label key={c.chapter_id} className={chip}>
                      <input type="checkbox" name="chapters" value={c.chapter_id ?? ""} className="size-5" />
                      {c.number}. {c.title}
                    </label>
                  ))}
                </div>
              </details>
            ))}
          </fieldset>
          <Button type="submit" className="self-start">{t("exam.start")}</Button>
        </form>
      )}
    </div>
  );
}
