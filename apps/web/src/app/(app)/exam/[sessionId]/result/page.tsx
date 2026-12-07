import type { Metadata } from "next";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { ReportQuestion } from "@/components/quiz/ReportQuestion";
import { Card } from "@/components/ui/Card";
import { createT, toLocale } from "@/i18n";
import { errorCode } from "@/lib/errors";
import { formatDuration } from "@/lib/exam/clock";
import { fastButWrong, parseExamResult } from "@/lib/exam/result";
import { formatPercent } from "@/lib/format";
import { renderInline } from "@/lib/markup";
import { parseSessionState } from "@/lib/quiz/types";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Paper I result" };
export const dynamic = "force-dynamic";

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export default async function ExamResultPage({ params, searchParams }: {
  params: Promise<{ sessionId: string }>;
  searchParams: Promise<{ auto?: string }>;
}) {
  const { sessionId } = await params;
  if (!UUID_RE.test(sessionId)) notFound();
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const res = await supabase.rpc("get_session_result", { p_session_id: sessionId });
  if (res.error) {
    if (errorCode(res.error) === "not_submitted") redirect(`/exam/${sessionId}`);
    notFound();
  }
  const result = parseExamResult(res.data);
  const stateRes = await supabase.rpc("get_session_state", { p_session_id: sessionId });
  const questions = stateRes.data ? parseSessionState(stateRes.data).questions : [];
  const byId = new Map(questions.map((q) => [q.id, q]));
  const auto = result.auto_submitted || (await searchParams).auto === "1";
  const fast = fastButWrong(result.per_question);
  const answerText = (qid: string, index: number | null, text: string | null) =>
    index !== null ? byId.get(qid)?.options?.[index] ?? "" : text ?? "";

  return (
    <div className="flex flex-col gap-6">
      <h1 className="text-2xl font-semibold">{t("exam.resultTitle")}</h1>
      {auto ? <p role="status" className="rounded-xl bg-surface-muted p-3 text-base">{t("exam.autoSubmitted")}</p> : null}

      <Card>
        <div className="flex flex-wrap items-center gap-6" data-testid="exam-score">
          <p className="text-4xl font-bold" aria-label={t("exam.score", { score: result.score, total: result.total })}>
            {result.score}<span className="text-2xl text-muted">/{result.total}</span>
          </p>
          <div className="text-base">
            <p className="text-lg font-semibold">{formatPercent(result.percent / 100)} · {t("exam.grade", { grade: result.grade_letter })}</p>
            {result.time_used_ms !== null ? <p>{t("exam.timeUsed", { time: formatDuration(result.time_used_ms) })}</p> : null}
            {result.median_time_ms !== null ? <p>{t("exam.medianTime", { s: (result.median_time_ms / 1000).toFixed(1) })}</p> : null}
          </div>
        </div>
        {result.flagged ? <p className="mt-3 text-sm text-muted">{t("exam.flagged")}</p> : null}
      </Card>

      <Card title={t("exam.byChapter")}>
        <ul className="flex flex-col gap-3" data-testid="per-chapter">
          {result.per_chapter.map((c) => (
            <li key={c.chapter_id} data-total={c.total}>
              <Link href={`/progress/${c.chapter_id}`} className="font-medium">{c.number}. {c.title}</Link>
              <p className="text-sm text-muted">{t("exam.chapterLine", { correct: c.correct, attempted: c.attempted, total: c.total })}</p>
            </li>
          ))}
        </ul>
      </Card>

      <Card title={t("exam.fastWrong")}>
        <p className="mb-2 text-sm text-muted">{t("exam.fastWrongHint")}</p>
        {fast.length === 0 ? <p className="text-base">{t("exam.fastWrongNone")}</p> : (
          <ul className="flex list-disc flex-col gap-1 pl-5">
            {fast.map((l) => {
              const n = result.per_question.indexOf(l) + 1;
              return <li key={l.question_id}><a href={`#q-${n}`}>{n}. {byId.get(l.question_id)?.stem.slice(0, 90)}</a> ({t("exam.timeTaken", { s: ((l.time_ms ?? 0) / 1000).toFixed(1) })})</li>;
            })}
          </ul>
        )}
      </Card>

      <section aria-labelledby="review" className="flex flex-col gap-3">
        <h2 id="review" className="text-lg font-semibold">{t("exam.review")}</h2>
        <ol className="flex flex-col gap-3">
          {result.per_question.map((l, i) => {
            const q = byId.get(l.question_id);
            const chosen = q?.answer && "chosen_index" in q.answer ? q.answer.chosen_index ?? null : null;
            const chem = !l.chapter_id.includes(".ICT.");
            return (
              <li key={l.question_id} id={`q-${i + 1}`}
                className={`rounded-2xl border-2 bg-surface p-4 ${l.is_correct ? "border-success" : "border-danger"}`}>
                <p className="text-sm text-muted">
                  {i + 1}. {l.is_correct ? `✓ ${t("quiz.correct")}` : `✗ ${t("quiz.wrong")}`}
                  {l.time_ms !== null ? ` · ${t("exam.timeTaken", { s: (l.time_ms / 1000).toFixed(1) })}` : ""}
                </p>
                <p className="text-base font-medium">{q ? renderInline(q.stem, { chem }) : null}</p>
                <p className="mt-1 text-base">
                  {l.answered ? t("exam.yourAnswer", { answer: answerText(l.question_id, chosen, null) }) : t("exam.notAnswered")}
                </p>
                {!l.is_correct ? <p className="text-base font-semibold">{t("exam.correctAnswer", { answer: answerText(l.question_id, l.correct_index, l.correct_text) })}</p> : null}
                {l.explanation ? <p className="mt-1 text-base text-muted">{renderInline(l.explanation, { chem })}</p> : null}
                <ReportQuestion questionId={l.question_id} />
              </li>
            );
          })}
        </ol>
      </section>
      <Link href="/exam" className="inline-flex min-h-11 items-center self-start pixel-btn rounded-xl bg-brand px-4 font-medium text-white no-underline hover:bg-brand-strong">
        {t("exam.anotherPaper")}
      </Link>
    </div>
  );
}
