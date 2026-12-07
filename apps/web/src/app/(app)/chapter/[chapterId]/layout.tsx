import { notFound } from "next/navigation";
import { ChapterTabs } from "@/components/chapter/ChapterTabs";
import { gamesForChapter } from "@/lib/games";
import { getServerSupabase } from "@/lib/supabase/server";

/** Chapter header and tabs. RLS returns only published chapters, so drafts 404. */
export default async function ChapterLayout({ children, params }: {
  children: React.ReactNode;
  params: Promise<{ chapterId: string }>;
}) {
  const { chapterId } = await params;
  const supabase = await getServerSupabase();
  const { data: chapter } = await supabase.from("my_chapters")
    .select("chapter_id, title, number, part, subject_name, grade_label").eq("chapter_id", chapterId).maybeSingle();
  if (!chapter) notFound();
  return (
    <div className="flex flex-col gap-4">
      <header className="flex flex-col gap-1">
        <p className="text-sm text-muted">{chapter.subject_name} · {chapter.grade_label} · {chapter.part ? `${chapter.part} · ` : ""}{chapter.number}</p>
        <h1 className="text-2xl font-semibold leading-tight">{chapter.title}</h1>
      </header>
      <ChapterTabs chapterId={chapterId} ict={chapterId.includes(".ICT.")} games={gamesForChapter(chapterId).length > 0} />
      {children}
    </div>
  );
}
