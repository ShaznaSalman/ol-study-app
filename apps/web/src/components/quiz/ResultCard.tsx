"use client";

import { useEffect, useState } from "react";
import { useFormStatus } from "react-dom";
import { startQuiz } from "@/app/(app)/practise/actions";
import { Confetti } from "@/components/delight/Confetti";
import { MascotGuide, type MascotCue } from "@/components/mascot/MascotGuide";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { useT } from "@/i18n/provider";
import { motionReduced } from "@/lib/look";
import type { Mascot } from "@/lib/mascots";
import { formatSeconds, type SessionState, type SubmitResult } from "@/lib/quiz/types";
import { play } from "@/lib/sfx";

/** Stars for a score: 3 from 90%, 2 from 60%, 1 from 30%. */
export const starsFor = (percent: number) => (percent >= 90 ? 3 : percent >= 60 ? 2 : percent >= 30 ? 1 : 0);

/**
 * The score counting up with little ticks, then up to three stars landing one by one (each a note higher), and
 * confetti for full marks. With less motion it just shows the result.
 */
function ScoreReveal({ score, total, percent }: { score: number; total: number; percent: number }) {
  const t = useT();
  const stars = starsFor(percent);
  const [shown, setShown] = useState(score);
  const [landed, setLanded] = useState(stars);
  const [party, setParty] = useState(0);

  useEffect(() => {
    if (motionReduced()) return;
    const timers: number[] = [];
    const later = (ms: number, f: () => void) => timers.push(window.setTimeout(f, ms));
    setShown(0);
    setLanded(0);
    const step = Math.max(40, Math.min(90, 900 / Math.max(score, 1)));
    for (let i = 1; i <= score; i++) later(300 + i * step, () => { setShown(i); play("tick", false, 1 + i / Math.max(score, 1) / 2); });
    const end = 300 + score * step + 250;
    for (let s = 1; s <= stars; s++) later(end + (s - 1) * 320, () => { setLanded(s); play("star", false, 1 + (s - 1) * 0.25); });
    if (score === total && total > 0) later(end + stars * 320, () => setParty(Date.now()));
    return () => timers.forEach((x) => window.clearTimeout(x));
  }, [score, total, stars]);

  return (
    <>
      <p className="mt-3 text-4xl font-bold" aria-label={t("quiz.result.score", { score, total })}>
        <span aria-hidden="true">{shown}<span className="text-2xl font-semibold text-muted">/{total}</span></span>
      </p>
      <p className="mt-2 flex gap-2" role="img" aria-label={t("quiz.result.stars", { n: stars })} data-testid="result-stars">
        {[1, 2, 3].map((s) => (
          <span key={`${s}-${s <= landed}`} aria-hidden="true" className={`result-star ${s <= landed ? "" : "result-star-off"}`}>⭐</span>
        ))}
      </p>
      <Confetti run={party} count={50} />
    </>
  );
}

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
        <ScoreReveal score={result.score} total={result.total} percent={result.percent} />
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
