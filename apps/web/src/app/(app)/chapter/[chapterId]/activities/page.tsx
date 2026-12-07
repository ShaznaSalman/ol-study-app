import type { Metadata } from "next";
import Image from "next/image";
import { ActivityTick } from "@/components/chapter/ActivityTick";
import { ChapterGameLinks } from "@/components/games/ChapterGameLinks";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { mediums } from "@/lib/content";
import { renderInline } from "@/lib/markup";
import { contentImageUrl } from "@/lib/quiz/images";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Activities" };

export default async function ActivitiesTab({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { user, profile } = await getSession();
  const locale = toLocale(profile?.medium);
  const t = createT(locale);
  const supabase = await getServerSupabase();
  const [{ data: rows }, { data: ticks }] = await Promise.all([
    supabase.from("activities").select("id, medium, position, title, aim, materials, steps, observation, conclusion, setup_image")
      .eq("chapter_id", chapterId).in("medium", mediums(locale)).order("position"),
    supabase.from("activity_done").select("activity_id"),
  ]);
  // Use the student's medium if any activity exists in it, otherwise English.
  const inMedium = (rows ?? []).filter((r) => r.medium === locale);
  const list = inMedium.length ? inMedium : (rows ?? []).filter((r) => r.medium === "en");
  const done = new Set((ticks ?? []).map((d) => d.activity_id));

  const games = <ChapterGameLinks chapterId={chapterId} t={t} />;
  if (!list.length) return <div className="flex flex-col gap-4">{games}<EmptyState icon="🧪" title={t("chapter.noActivities")} /></div>;
  const label = "mt-3 text-sm font-semibold uppercase tracking-wide text-muted";
  return (
    <div className="flex flex-col gap-4">
    {games}
    <ol className="prose-notes flex max-w-4xl flex-col gap-4">
      {list.map((a, i) => (
        <li key={a.id} className="rounded-2xl border border-line bg-surface p-4">
          <article aria-labelledby={`a-${a.id}`}>
            <h2 id={`a-${a.id}`} className="text-lg font-semibold">{i + 1}. {renderInline(a.title)}</h2>
            <h3 className={label}>{t("chapter.aim")}</h3>
            <p>{renderInline(a.aim)}</p>
            {(a.materials as string[]).length ? (<>
              <h3 className={label}>{t("chapter.youNeed")}</h3>
              <ul className="list-disc pl-5">{(a.materials as string[]).map((m, j) => <li key={j}>{renderInline(m)}</li>)}</ul>
            </>) : null}
            {a.setup_image ? (
              <Image src={contentImageUrl(a.setup_image)} alt={t("chapter.setupAlt", { title: a.title })} width={720} height={480}
                className="mx-auto my-3 h-auto w-full max-w-2xl rounded-xl border border-line bg-white" sizes="(max-width: 768px) 100vw, 720px" />
            ) : null}
            <h3 className={label}>{t("chapter.method")}</h3>
            <ol className="list-decimal pl-5">{(a.steps as string[]).map((s, j) => <li key={j}>{renderInline(s)}</li>)}</ol>
            {a.observation ? (<><h3 className={label}>{t("chapter.observation")}</h3><p>{renderInline(a.observation)}</p></>) : null}
            {a.conclusion ? (<><h3 className={label}>{t("chapter.conclusion")}</h3><p>{renderInline(a.conclusion)}</p></>) : null}
            {user ? <ActivityTick activityId={a.id} userId={user.id} initial={done.has(a.id)} /> : null}
          </article>
        </li>
      ))}
    </ol>
    </div>
  );
}
