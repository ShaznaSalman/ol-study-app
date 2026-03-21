import type { Metadata } from "next";
import Link from "next/link";
import { ChapterQuizForm } from "@/app/(app)/practise/ChapterQuizForm";
import { createT, toLocale } from "@/i18n";
import { getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Chapter" };

export default async function ChapterQuizTab({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  return (
    <section className="flex flex-col gap-3">
      <p className="text-base">{t("chapter.quizIntro")}</p>
      <ChapterQuizForm chapterId={chapterId} />
      <Link href={`/progress/${chapterId}`} className="text-base">{t("chapter.progressLink")}</Link>
    </section>
  );
}
