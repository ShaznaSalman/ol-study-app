import type { Metadata } from "next";
import Link from "next/link";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { formatPercent } from "@/lib/format";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { ChapterQuizForm } from "./ChapterQuizForm";

export const metadata: Metadata = { title: "Practise" };

export default async function PractisePage({ searchParams }: { searchParams: Promise<{ error?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const { error } = await searchParams;
  const supabase = await getServerSupabase();
  const since = new Date(Date.now() - 24 * 3600 * 1000).toISOString();

  const [{ data: chapters }, { data: open }] = await Promise.all([
    supabase.from("my_chapters").select("*").order("subject_id").order("grade_id").order("number"),
    supabase.from("sessions").select("id, chapter_id, question_ids, started_at")
      .is("submitted_at", null).in("mode", ["quick", "review"]).gt("started_at", since)
      .order("started_at", { ascending: false }).limit(1),
  ]);

  const mine = (chapters ?? []).filter((c) => !profile?.subject_ids.length || profile.subject_ids.includes(c.subject_id ?? ""));
  const groups = new Map<string, typeof mine>();
  for (const c of mine) {
    const key = `${c.subject_name} · ${c.grade_label}`;
    groups.set(key, [...(groups.get(key) ?? []), c]);
  }

  let resume: { id: string; title: string; done: number; total: number } | null = null;
  const last = open?.[0];
  if (last) {
    const { count } = await supabase.from("attempts").select("id", { count: "exact", head: true }).eq("session_id", last.id);
    const total = last.question_ids.length;
    if ((count ?? 0) < total) {
      const title = mine.find((c) => c.chapter_id === last.chapter_id)?.title ?? "";
      resume = { id: last.id, title, done: count ?? 0, total };
    }
  }

  const errorText = error ? (error === "rate_limited" ? t("practise.rateLimited")
    : error === "no_questions" ? t("practise.noQuestions") : t("practise.startFailed")) : null;

  return (
    <div className="flex flex-col gap-6">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold">{t("practise.title")}</h1>
        <p className="text-base text-muted">{t("practise.intro")}</p>
      </header>
      {errorText ? <p role="alert" className="rounded-xl bg-surface-muted p-3 text-base">{errorText}</p> : null}

      {resume ? (
        <Card title={t("practise.continueTitle")}>
          <p className="mb-3 text-base">{t("practise.continueBody", { chapter: resume.title, done: resume.done, total: resume.total })}</p>
          <Link href={`/quiz/${resume.id}`} className="inline-flex min-h-11 items-center rounded-xl bg-brand px-4 font-medium text-white no-underline">
            {t("practise.continue")}
          </Link>
        </Card>
      ) : null}

      <Card title={t("exam.startCard")}>
        <p className="mb-3 text-base text-muted">{t("exam.startCardBody")}</p>
        <Link href="/exam" className="inline-flex min-h-11 items-center rounded-xl border border-line px-4 font-medium no-underline">
          {t("exam.openLink")}
        </Link>
      </Card>

      {groups.size === 0 ? <EmptyState title={t("practise.noSubjects")} /> : null}
      {[...groups].map(([group, list]) => (
        <section key={group} aria-labelledby={`g-${group}`} className="flex flex-col gap-3">
          <h2 id={`g-${group}`} className="text-lg font-semibold">{group}</h2>
          <ul className="flex flex-col gap-3">
            {list.map((c) => {
              const accuracy = c.attempts ? (c.correct_attempts ?? 0) / c.attempts : null;
              return (
                <li key={c.chapter_id} className="rounded-2xl border border-line bg-surface p-4">
                  <p className="text-sm text-muted">{c.part ? `${c.part} · ` : ""}{c.number}</p>
                  <h3 className="text-lg font-semibold leading-snug"><Link href={`/chapter/${c.chapter_id}`}>{c.title}</Link></h3>
                  <p className="mt-1 text-sm text-muted">
                    {c.answered ? t("practise.answeredOf", { answered: c.answered, total: c.mcq_count ?? 0 }) : t("practise.notStarted")}
                    {accuracy !== null ? ` · ${t("practise.accuracy", { percent: formatPercent(accuracy) })}` : ""}
                  </p>
                  <ChapterQuizForm chapterId={c.chapter_id ?? ""} />
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
