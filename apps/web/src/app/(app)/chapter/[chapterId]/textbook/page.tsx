import type { Metadata } from "next";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Textbook" };

/** The chapter's pages from the government textbook (textbooks bucket, short-lived signed link). */
export default async function TextbookTab({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const { data: book } = await supabase.from("textbooks").select("storage_path, first_page, last_page").eq("chapter_id", chapterId).maybeSingle();
  const signed = book ? (await supabase.storage.from("textbooks").createSignedUrl(book.storage_path, 3600)).data : null;
  if (!book || !signed?.signedUrl) return <EmptyState icon="📘" title={t("chapter.noTextbook")} />;

  return (
    <section className="flex flex-col gap-3">
      <h2 className="text-lg font-semibold">{t("chapter.textbookTitle", { first: book.first_page, last: book.last_page })}</h2>
      <object data={signed.signedUrl} type="application/pdf" aria-label={t("chapter.textbook")}
        className="h-[70vh] w-full rounded-xl border border-line bg-surface">
        <p className="p-4 text-base">{t("chapter.textbookNoPreview")}</p>
      </object>
      <a href={signed.signedUrl} target="_blank" rel="noopener" download
        className="inline-flex min-h-11 items-center self-start pixel-btn rounded-xl bg-brand px-4 font-medium text-white no-underline hover:bg-brand-strong">
        {t("chapter.textbookOpen")}
      </a>
      <p className="text-sm text-muted">{t("chapter.textbookAttribution")}</p>
    </section>
  );
}
