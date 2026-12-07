import type { Metadata } from "next";
import Link from "next/link";
import { startQuiz } from "@/app/(app)/practise/actions";
import { NotebookCard, type Card } from "@/components/notebook/NotebookCard";
import { Button } from "@/components/ui/Button";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { formatDate } from "@/lib/format";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Notebook" };
export const dynamic = "force-dynamic";

type Notebook = {
  due_today: number; due_week: number; total: number;
  chapters: { chapter_id: string; title: string; number: number; subject: string; grade: string; due: number; total: number }[];
  cards: Card[];
};

const CHAPTER_RE = /^[A-Z_]+\.[A-Z]+\.G\d+\.C\d{2}$/;

function ReviewButton({ chapter, label, variant = "primary" }: { chapter: string; label: string; variant?: "primary" | "secondary" }) {
  return (
    <form action={startQuiz}>
      <input type="hidden" name="chapter" value={chapter} />
      <input type="hidden" name="mode" value="review" />
      <input type="hidden" name="count" value="10" />
      <Button type="submit" variant={variant}>{label}</Button>
    </form>
  );
}

export default async function NotebookPage({ searchParams }: { searchParams: Promise<{ chapter?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const sp = await searchParams;
  const chapter = sp.chapter && CHAPTER_RE.test(sp.chapter) ? sp.chapter : null;
  const supabase = await getServerSupabase();
  const { data } = await supabase.rpc("my_notebook", chapter ? { p_chapter_id: chapter } : {});
  const nb = (data as Notebook | null) ?? { due_today: 0, due_week: 0, total: 0, chapters: [], cards: [] };
  const current = chapter ? nb.chapters.find((c) => c.chapter_id === chapter) : null;

  return (
    <div className="flex flex-col gap-5">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold">{t("notebook.title")}</h1>
        <p className="text-base text-muted">{t("notebook.intro")}</p>
      </header>

      <dl className="grid grid-cols-3 gap-2 text-center lg:max-w-2xl" data-testid="notebook-counts">
        {[["dueToday", nb.due_today], ["dueWeek", nb.due_week], ["total", nb.total]].map(([k, v]) => (
          <div key={k as string} className="rounded-2xl border border-line bg-surface p-3">
            <dt className="text-sm text-muted">{t(`notebook.${k}`)}</dt>
            <dd className="text-2xl font-bold" data-testid={`nb-${k}`}>{v}</dd>
          </div>
        ))}
      </dl>
      {nb.total > 0 ? <ReviewButton chapter="" label={nb.due_today ? t("notebook.reviewAll") : t("notebook.practiseMost")} /> : null}

      {chapter ? (
        <section className="flex flex-col gap-3">
          <Link href="/notebook" className="min-h-11 content-center">← {t("notebook.back")}</Link>
          {current ? <h2 className="text-lg font-semibold">{current.number}. {current.title}</h2> : null}
          {current && current.due > 0 ? <ReviewButton chapter={chapter} label={t("notebook.reviewN", { n: current.due })} /> : null}
          {nb.cards.length === 0 ? <EmptyState title={t("notebook.empty")} /> : (
            <ul className="grid gap-3 md:grid-cols-2">
              {nb.cards.map((c) => <NotebookCard key={c.question_id} card={c} chem={!chapter.includes(".ICT.")} nextDue={formatDate(c.due_at)} />)}
            </ul>
          )}
        </section>
      ) : nb.chapters.length === 0 ? <EmptyState buddy="notebook" say={t("buddy.lines.notebookEmpty")} title={t("notebook.empty")} /> : (
        <section aria-labelledby="nb-ch" className="flex flex-col gap-3">
          <h2 id="nb-ch" className="text-lg font-semibold">{t("notebook.chapters")}</h2>
          <ul className="grid gap-3 md:grid-cols-2">
            {nb.chapters.map((c) => (
              <li key={c.chapter_id} className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-line bg-surface p-4">
                <div>
                  <p className="text-sm text-muted">{c.subject} · {c.grade}</p>
                  <Link href={`/notebook?chapter=${c.chapter_id}`} className="font-semibold">{c.number}. {c.title}</Link>
                  <p className="text-sm text-muted">{t("notebook.dueLine", { due: c.due, total: c.total })}</p>
                </div>
                {c.due > 0 ? <ReviewButton chapter={c.chapter_id} label={t("notebook.reviewN", { n: c.due })} variant="secondary" /> : null}
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
