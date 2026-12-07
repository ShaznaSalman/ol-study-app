import type { Metadata } from "next";
import { WorkedExample } from "@/components/chapter/WorkedExample";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { type PracticalSection, mediums, pickMedium } from "@/lib/content";
import { renderInline } from "@/lib/markup";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Practical" };

/** ICT practical: methods, worked examples (step by step), practice with reveal (works without JS). */
export default async function PracticalTab({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { profile } = await getSession();
  const locale = toLocale(profile?.medium);
  const t = createT(locale);
  const supabase = await getServerSupabase();
  const { data } = await supabase.from("practicals").select("medium, intro, sections").eq("chapter_id", chapterId).in("medium", mediums(locale));
  const practical = pickMedium(data, locale);
  const sections = (practical?.sections as PracticalSection[] | undefined) ?? [];
  const plain = { chem: false };

  if (!practical || !sections.length) return <EmptyState icon="💻" title={t("chapter.noPractical")} />;
  return (
    <article className="prose-notes flex max-w-4xl flex-col gap-6">
      {practical.intro ? <p className="text-muted">{renderInline(practical.intro, plain)}</p> : null}
      {sections.map((s, i) => (
        <section key={i} aria-labelledby={`p-${i}`} className="flex flex-col gap-3">
          <h2 id={`p-${i}`} className="text-xl font-semibold">{renderInline(s.heading, plain)}</h2>
          {s.method?.length ? (
            <div>
              <h3 className="text-sm font-semibold uppercase tracking-wide text-muted">{t("chapter.method")}</h3>
              <ol className="list-decimal pl-5">{s.method.map((m, j) => <li key={j} className="whitespace-pre-line">{renderInline(m, plain)}</li>)}</ol>
            </div>
          ) : null}
          {s.worked?.map((w, j) => <WorkedExample key={j} problem={w.problem} steps={w.steps} answer={w.answer} />)}
          {s.practice?.length ? (
            <div>
              <h3 className="text-sm font-semibold uppercase tracking-wide text-muted">{t("chapter.practice")}</h3>
              <ol className="flex list-decimal flex-col gap-3 pl-5">
                {s.practice.map((p, j) => (
                  <li key={j}>
                    <p className="whitespace-pre-line">{renderInline(p.problem, plain)}</p>
                    <details className="mt-1">
                      <summary className="inline-flex min-h-11 cursor-pointer items-center font-medium text-brand-text">{t("chapter.revealAnswer")}</summary>
                      <p className="whitespace-pre-line rounded-xl bg-surface-muted p-3">{renderInline(p.answer, plain)}</p>
                    </details>
                  </li>
                ))}
              </ol>
            </div>
          ) : null}
        </section>
      ))}
    </article>
  );
}
