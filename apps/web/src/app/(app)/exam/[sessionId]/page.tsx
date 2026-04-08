import type { Metadata } from "next";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { ExamRunner } from "@/components/exam/ExamRunner";
import { createT, toLocale } from "@/i18n";
import { errorCode } from "@/lib/errors";
import { parseSessionState } from "@/lib/quiz/types";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Paper I" };
export const dynamic = "force-dynamic";

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** A running paper: questions and the student's own choices only; nothing about correctness. */
export default async function ExamPage({ params }: { params: Promise<{ sessionId: string }> }) {
  const { sessionId } = await params;
  if (!UUID_RE.test(sessionId)) notFound();
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const { data, error } = await supabase.rpc("get_session_state", { p_session_id: sessionId });
  if (error || !data) {
    const code = errorCode(error);
    return (
      <div className="flex flex-col items-start gap-4 py-10">
        <p role="alert" className="text-base">{code === "not_owner" ? t("quiz.notYours") : t("errors.generic")}</p>
        <Link href="/exam" className="min-h-11 content-center font-medium">{t("exam.anotherPaper")}</Link>
      </div>
    );
  }
  const state = parseSessionState(data);
  if (state.mode !== "timed" && state.mode !== "past_paper") redirect(`/quiz/${sessionId}`);
  const closed = state.submitted || (state.ends_at && state.server_now
    && Date.parse(state.server_now) > Date.parse(state.ends_at) + 10_000);
  if (closed) redirect(`/exam/${sessionId}/result`);
  let title: string | undefined;
  if (state.past_paper_id) {
    const { data: pp } = await supabase.from("past_papers").select("year, subjects(name)").eq("id", state.past_paper_id).maybeSingle();
    if (pp) title = t("pastPapers.title", { subject: (pp.subjects as { name: string } | null)?.name ?? "", year: pp.year });
  }
  return <ExamRunner initial={state} renderedAt={state.server_now} title={title} />;
}
