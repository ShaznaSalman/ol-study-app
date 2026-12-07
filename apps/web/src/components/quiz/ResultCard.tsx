"use client";

import { useState } from "react";
import { useFormStatus } from "react-dom";
import { startQuiz } from "@/app/(app)/practise/actions";
import { MascotGuide, type MascotCue } from "@/components/mascot/MascotGuide";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { useT } from "@/i18n/provider";
import type { Mascot } from "@/lib/mascots";
import { formatSeconds, type SessionState, type SubmitResult } from "@/lib/quiz/types";

function Submit({ children, variant }: { children: React.ReactNode; variant?: "primary" | "secondary" }) {
  const { pending } = useFormStatus();
  return <Button type="submit" block variant={variant} busy={pending}>{children}</Button>;
}

/** How the guide takes the score: a big cheer, a nod, or encouragement to try again. */
function resultCue(percent: number, subject: string, t: ReturnType<typeof useT>): MascotCue {
  if (percent >= 75) return { key: 1, anim: "celebrate", sound: "celebrate", say: t("mascot.resultHigh", { subject }), stay: true };
  if (percent >= 40) return { key: 1, anim: "hop", sound: "correct", say: t("mascot.resultMid"), stay: true };
  return { key: 1, anim: "low", sound: "low", say: t("mascot.resultLow"), stay: true };
}

export function ResultCard({ result, state, chapterId, mascot = null }: {
  result: SubmitResult; state: SessionState; chapterId: string | null; mascot?: Mascot | null;
}) {
  const t = useT();
  const [cue] = useState(() => (mascot ? resultCue(result.percent, t(`mascot.subject.${mascot.strand}`), t) : null));
  const byId = new Map(state.questions.map((q) => [q.id, q]));
  const wrong = result.per_question.filter((p) => !p.is_correct);
  const size = state.questions.length >= 20 ? 20 : 10;

  return (
    <div className="flex flex-col gap-5">
      {mascot ? <MascotGuide mascot={mascot} cue={cue} /> : null}
      <Card>
        <h1 className="text-xl font-semibold">{t("quiz.result.title")}</h1>
        <p className="mt-3 text-4xl font-bold" aria-label={t("quiz.result.score", { score: result.score, total: result.total })}>
          {result.score}<span className="text-2xl font-semibold text-muted">/{result.total}</span>
        </p>
        <p className="mt-1 text-lg">{Math.round(result.percent)}% · {t("quiz.result.grade", { grade: result.grade_letter })}</p>
        {result.median_time_ms !== null ? (
          <p className="text-base text-muted">{t("quiz.result.median", { time: formatSeconds(result.median_time_ms) })}</p>
        ) : null}
        {result.flagged ? <p className="mt-2 text-sm">{t("quiz.result.flagged")}</p> : null}
      </Card>

      <section aria-labelledby="review-heading" className="flex flex-col gap-3">
        <h2 id="review-heading" className="text-lg font-semibold">{t("quiz.result.review")}</h2>
        {wrong.length === 0 ? <p className="text-base">{t("quiz.result.allRight")}</p> : (
          <ol className="flex flex-col gap-3">
            {wrong.map((p) => {
              const q = byId.get(p.question_id);
              const correct = p.correct_index !== null ? q?.options?.[p.correct_index] : p.correct_text;
              return (
                <li key={p.question_id} className="rounded-2xl border border-line bg-surface p-4">
                  <p className="text-base font-medium">{q?.stem}</p>
                  <p className="mt-1 text-base"><span aria-hidden="true">✓ </span>{t("quiz.correctAnswer", { answer: correct ?? "" })}</p>
                  {!p.answered ? <p className="text-sm text-muted">{t("quiz.result.skipped")}</p> : null}
                  {p.explanation ? <p className="mt-1 text-sm text-muted">{p.explanation}</p> : null}
                </li>
              );
            })}
          </ol>
        )}
      </section>

      {chapterId ? (
        <div className="flex flex-col gap-3">
          {wrong.length > 0 ? (
            <form action={startQuiz}>
              <input type="hidden" name="chapter" value={chapterId} />
              <input type="hidden" name="mode" value="review" />
              <input type="hidden" name="count" value={size} />
              <Submit>{t("quiz.result.retryWrong")}</Submit>
            </form>
          ) : null}
          <form action={startQuiz}>
            <input type="hidden" name="chapter" value={chapterId} />
            <input type="hidden" name="mode" value="quick" />
            <input type="hidden" name="count" value={size} />
            <Submit variant={wrong.length > 0 ? "secondary" : "primary"}>{t("quiz.result.another", { n: size })}</Submit>
          </form>
        </div>
      ) : null}
    </div>
  );
}
