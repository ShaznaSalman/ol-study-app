import type { Metadata } from "next";
import Link from "next/link";
import { startPastPaper } from "@/app/(app)/practise/actions";
import { DownloadButton } from "@/components/chapter/DownloadButton";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Past papers" };
export const dynamic = "force-dynamic";

type Sitting = { session_id: string; past_paper_id: string; started_at: string; submitted: boolean; score: number; total: number };

export default async function PastPapersPage() {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const [{ data: papers }, { data: sittingsData }] = await Promise.all([
    supabase.from("past_papers").select("id, year, medium, subject_id, paper2_pdf, marking_scheme_pdf, subjects(name)")
      .order("subject_id").order("year", { ascending: false }),
    supabase.rpc("my_past_sittings"),
  ]);
  const sittings = (sittingsData ?? []) as Sitting[];
  const mine = (papers ?? []).filter((p) => !profile?.subject_ids.length || profile.subject_ids.includes(p.subject_id));
  const subjects = [...new Set(mine.map((p) => (p.subjects as { name: string } | null)?.name ?? p.subject_id))];
  const titleOf = new Map(mine.map((p) => [p.id, t("pastPapers.title", { subject: (p.subjects as { name: string } | null)?.name ?? "", year: p.year })]));

  return (
    <div className="flex flex-col gap-5">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold">{t("pastPapers.pageTitle")}</h1>
        <p className="text-base text-muted">{t("pastPapers.intro")}</p>
      </header>
      {mine.length === 0 ? <EmptyState buddy="papers" say={t("buddy.lines.empty")} title={t("pastPapers.none")} /> : subjects.map((name) => (
        <section key={name} className="flex flex-col gap-3">
          <h2 className="text-lg font-semibold">{name}</h2>
          <ul className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
            {mine.filter((p) => ((p.subjects as { name: string } | null)?.name ?? p.subject_id) === name).map((p) => (
              <li key={p.id} className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-line bg-surface p-4" data-testid={`past-${p.id}`}>
                <p className="text-lg font-semibold">{p.year} <span className="text-sm font-normal text-muted">({p.medium.toUpperCase()})</span></p>
                <div className="flex flex-wrap items-center gap-2">
                  <form action={startPastPaper}>
                    <input type="hidden" name="paper" value={p.id} />
                    <Button type="submit">{t("pastPapers.sit")}</Button>
                  </form>
                  {p.paper2_pdf ? <DownloadButton path={`/papers/${p.paper2_pdf}/download`} fallbackName={`${p.id}-paper2.pdf`} label={t("pastPapers.paper2")} /> : null}
                  {p.marking_scheme_pdf ? <DownloadButton path={`/papers/${p.marking_scheme_pdf}/download`} fallbackName={`${p.id}-marking-scheme.pdf`} label={t("pastPapers.scheme")} /> : null}
                </div>
              </li>
            ))}
          </ul>
        </section>
      ))}
      {sittings.length ? (
        <Card title={t("pastPapers.sittings")}>
          <ul className="flex flex-col gap-2" data-testid="sittings">
            {sittings.map((s) => (
              <li key={s.session_id} className="flex flex-wrap justify-between gap-2">
                <span>{titleOf.get(s.past_paper_id) ?? s.past_paper_id} · {s.started_at.slice(0, 10)}</span>
                {s.submitted
                  ? <Link href={`/exam/${s.session_id}/result`}>{t("pastPapers.score", { score: s.score, total: s.total })} · {t("pastPapers.open")}</Link>
                  : <Link href={`/exam/${s.session_id}`}>{t("pastPapers.notFinished")} · {t("pastPapers.continue")}</Link>}
              </li>
            ))}
          </ul>
        </Card>
      ) : null}
      <p className="text-sm text-muted">{t("pastPapers.attribution")}</p>
    </div>
  );
}
