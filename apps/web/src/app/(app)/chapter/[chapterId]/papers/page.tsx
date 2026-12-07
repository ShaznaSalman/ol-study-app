import type { Metadata } from "next";
import { DownloadButton } from "@/components/chapter/DownloadButton";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { formatNumber } from "@/lib/format";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Papers" };

const ORDER = ["questions", "answers", "notes", "activities", "practical"];
const ANSWERS_UNLOCK = 20;   // the content service enforces this; shown here so students know why

function formatSize(bytes: number | null): string {
  if (!bytes) return "";
  return bytes >= 1_000_000 ? `${formatNumber(bytes / 1_000_000)} MB` : `${Math.max(1, Math.round(bytes / 1000))} KB`;
}

/** Generated PDFs for this chapter; every download is watermarked by the content service. */
export default async function PapersTab({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const [{ data: papers }, { data: progress }] = await Promise.all([
    supabase.from("papers").select("id, kind, medium, size_bytes, pages").eq("chapter_id", chapterId).eq("medium", "en"),
    supabase.from("my_chapters").select("answered").eq("chapter_id", chapterId).maybeSingle(),
  ]);
  const list = (papers ?? []).filter((p) => ORDER.includes(p.kind)).sort((a, b) => ORDER.indexOf(a.kind) - ORDER.indexOf(b.kind));
  if (!list.length) return <EmptyState icon="📄" title={t("chapter.noPapers")} />;

  const staff = profile?.role === "teacher" || profile?.role === "admin";
  const needed = Math.max(0, ANSWERS_UNLOCK - (progress?.answered ?? 0));
  const hasBoth = list.some((p) => p.kind === "questions") && list.some((p) => p.kind === "answers");

  return (
    <section className="flex flex-col gap-4">
      <p className="text-base text-muted">{t("chapter.papersIntro")}</p>
      <ul className="grid gap-3 md:grid-cols-2">
        {list.map((p) => {
          const locked = p.kind === "answers" && !staff && needed > 0;
          return (
            <li key={p.id} className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-line bg-surface p-4"
              data-testid={`paper-${p.kind}`}>
              <div>
                <p className="text-base font-semibold">{t(`chapter.paperKind.${p.kind}`)}</p>
                <p className="text-sm text-muted">
                  {[p.pages ? t("chapter.pages", { n: p.pages }) : "", formatSize(p.size_bytes)].filter(Boolean).join(" · ")}
                </p>
                {locked ? <p className="text-sm">{t("chapter.answersLocked", { needed })}</p> : null}
              </div>
              {locked ? <span className="text-sm text-muted">🔒 {t("chapter.answersLockedShort")}</span>
                : <DownloadButton path={`/papers/${p.id}/download`} fallbackName={`${chapterId}-${p.kind}.pdf`} />}
            </li>
          );
        })}
      </ul>
      {staff && hasBoth ? (
        <Card title={t("chapter.classSet")}>
          <p className="mb-3 text-base text-muted">{t("chapter.classSetHint")}</p>
          <DownloadButton path={`/chapters/${chapterId}/class-set`} fallbackName={`${chapterId}-class-set.pdf`}
            label={t("chapter.classSet")} variant="primary" />
        </Card>
      ) : null}
    </section>
  );
}
