import type { Metadata } from "next";
import Image from "next/image";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { type Equation, type NoteSection, mediums, pickMedium } from "@/lib/content";
import { formatScience, renderInline } from "@/lib/markup";
import { contentImageUrl } from "@/lib/quiz/images";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Notes" };

function EquationView({ eq, chem }: { eq: Equation; chem: boolean }) {
  const right = eq.num && eq.den ? (
    <span className="mx-1 inline-flex flex-col items-center align-middle leading-tight">
      <span className="border-b border-current px-1">{formatScience(eq.num, chem)}</span>
      <span className="px-1">{formatScience(eq.den, chem)}</span>
    </span>
  ) : eq.rhs ? formatScience(eq.rhs, chem) : null;
  return (
    <p className="my-2 rounded-xl bg-surface-muted px-4 py-3 text-center text-lg">
      {formatScience(eq.lhs, chem)}
      {right ? <> = {right}</> : null}
      {eq.trail ? <span className="ml-2 text-base text-muted">{formatScience(eq.trail, chem)}</span> : null}
    </p>
  );
}

/** Readable notes: 16 px base, 1.5 line height (globals.css .prose-notes), semantic markup only. */
export default async function NotesTab({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { profile } = await getSession();
  const locale = toLocale(profile?.medium);
  const t = createT(locale);
  const supabase = await getServerSupabase();
  const { data } = await supabase.from("notes").select("medium, intro, sections").eq("chapter_id", chapterId).in("medium", mediums(locale));
  const notes = pickMedium(data, locale);
  const sections = (notes?.sections as NoteSection[] | undefined) ?? [];
  const chem = !chapterId.includes(".ICT.");

  if (!notes || sections.length === 0) return <EmptyState icon="📝" title={t("chapter.noNotes")} />;
  return (
    <article className="prose-notes flex max-w-4xl flex-col gap-6" data-testid="notes">
      {notes.intro ? <p className="text-muted">{renderInline(notes.intro, { chem })}</p> : null}
      {sections.map((s, i) => (
        <section key={i} aria-labelledby={`n-${i}`}>
          <h2 id={`n-${i}`} className="mb-2 text-xl font-semibold">{renderInline(s.heading, { chem })}</h2>
          {s.points?.length ? (
            <ul className="flex list-disc flex-col gap-2 pl-5">
              {s.points.map((p, j) => <li key={j}>{renderInline(p, { chem })}</li>)}
            </ul>
          ) : null}
          {s.equations?.map((eq, j) => <EquationView key={j} eq={eq} chem={chem} />)}
          {s.images?.map((img) => (
            <figure key={img.path} className="mx-auto my-3 w-full max-w-2xl">
              <Image src={contentImageUrl(img.path)} alt={img.caption ?? ""} width={720} height={480}
                className="h-auto w-full rounded-xl border border-line bg-white" sizes="(max-width: 768px) 100vw, 720px" />
              {img.caption ? <figcaption className="mt-1 text-center text-sm text-muted">{renderInline(img.caption, { chem })}</figcaption> : null}
            </figure>
          ))}
        </section>
      ))}
    </article>
  );
}
