"use client";

import Image from "next/image";
import Link from "next/link";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { MascotGuide, type MascotCue } from "@/components/mascot/MascotGuide";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { errorCode } from "@/lib/errors";
import { LINE_COUNTS, mascotForChapter, pickVariant } from "@/lib/mascots";
import { contentImageUrl } from "@/lib/quiz/images";
import { optionOrder, toDisplay, toOriginal } from "@/lib/quiz/shuffle";
import {
  formatSeconds, isRevealed, parseAnswer, parseSessionState, parseSubmit,
  type QuizQuestion, type SessionState, type SubmitResult,
} from "@/lib/quiz/types";
import { getBrowserSupabase } from "@/lib/supabase/client";
import { ReportQuestion } from "./ReportQuestion";
import { ResultCard } from "./ResultCard";

type SendState = "idle" | "saving" | "offline" | "error" | "closed";

function firstUnanswered(qs: QuizQuestion[]): number {
  const i = qs.findIndex((q) => q.answer === null);
  return i === -1 ? Math.max(qs.length - 1, 0) : i;
}

export function QuizRunner({ initial }: { initial: SessionState }) {
  const t = useT();
  const [state, setState] = useState(initial);
  const [index, setIndex] = useState(() => firstUnanswered(initial.questions));
  const [pending, setPending] = useState<{ questionId: string; original: number } | null>(null);
  const [send, setSend] = useState<SendState>("idle");
  const [result, setResult] = useState<SubmitResult | null>(null);
  const [finishing, setFinishing] = useState(false);
  const headingRef = useRef<HTMLHeadingElement>(null);

  // Science chapter quizzes are hosted by that strand's guide: Kemi, Fiz or Bino.
  const mascot = useMemo(() => mascotForChapter(initial.chapter_id), [initial.chapter_id]);
  const cueKey = useRef(0);
  const [cue, setCue] = useState<MascotCue | null>(() => (mascot ? {
    key: 0, anim: "wave",
    say: t("mascot.hello", { name: mascot.name, subject: t(`mascot.subject.${mascot.strand}`) }),
  } : null));
  const cueMascot = useCallback((c: Omit<MascotCue, "key">) => setCue({ ...c, key: ++cueKey.current }), []);
  const reactTo = useRef<string | null>(null);
  const streak = useRef(0);
  const lastLine = useRef<{ correct: number | null; wrong: number | null }>({ correct: null, wrong: null });

  const q = state.questions[index];
  const order = useMemo(() => optionOrder(`${state.session_id}:${q?.id}`, q?.options?.length ?? 4), [state.session_id, q?.id, q?.options?.length]);
  const total = state.questions.length;
  const answeredCount = state.questions.filter((x) => x.answer !== null).length;
  const done = answeredCount === total;
  const answer = q?.answer ?? null;
  const revealed = isRevealed(answer) ? answer : null;
  const chosenOriginal = pending?.questionId === q?.id ? pending.original : revealed?.chosen_index ?? null;

  /** Sends the pending answer; network failures keep it queued for a retry. */
  const submitAnswer = useCallback(async (p: { questionId: string; original: number }) => {
    setSend("saving");
    const supabase = getBrowserSupabase();
    const { data, error } = await supabase.rpc("mark_answer", {
      p_session_id: state.session_id, p_question_id: p.questionId, p_chosen_index: p.original,
    });
    if (error) {
      const code = errorCode(error);
      if (code === "offline") { setSend("offline"); return; }
      if (code === "already_answered") {
        const fresh = await supabase.rpc("get_session_state", { p_session_id: state.session_id });
        if (!fresh.error && fresh.data) setState(parseSessionState(fresh.data));
        setPending(null); setSend("idle"); return;
      }
      if (code === "session_closed" || code === "session_expired") { setSend("closed"); return; }
      setSend("error");
      return;
    }
    const parsed = parseAnswer(data);
    setState((s) => ({
      ...s,
      questions: s.questions.map((x) => (x.id === p.questionId
        ? { ...x, answer: parsed && isRevealed(parsed) ? { ...parsed, chosen_index: p.original } : parsed } : x)),
    }));
    setPending(null);
    setSend("idle");
  }, [state.session_id]);

  // Retry a queued answer when the connection returns, and every 5 s while waiting.
  useEffect(() => {
    if (send !== "offline" || !pending) return;
    const retry = () => { void submitAnswer(pending); };
    window.addEventListener("online", retry);
    const timer = window.setInterval(() => { if (navigator.onLine) retry(); }, 5000);
    return () => { window.removeEventListener("online", retry); window.clearInterval(timer); };
  }, [send, pending, submitAnswer]);

  const choose = useCallback((displayPos: number) => {
    if (!q || q.answer !== null || pending) return;
    const p = { questionId: q.id, original: toOriginal(order, displayPos) };
    reactTo.current = p.questionId;
    setPending(p);
    void submitAnswer(p);
  }, [q, pending, order, submitAnswer]);

  // The guide reacts once the answer just given comes back from the server.
  useEffect(() => {
    if (!mascot || !reactTo.current) return;
    const a = state.questions.find((x) => x.id === reactTo.current)?.answer;
    if (!a) return;
    reactTo.current = null;
    if (!isRevealed(a)) { cueMascot({ anim: "nod", say: t("mascot.saved"), sound: "bubble" }); return; }
    if (a.is_correct) {
      streak.current += 1;
      if (streak.current >= 3) { cueMascot({ anim: "celebrate", say: t("mascot.streak", { n: streak.current }), sound: "celebrate" }); return; }
      const n = pickVariant(LINE_COUNTS.correct, lastLine.current.correct);
      lastLine.current.correct = n;
      cueMascot({ anim: "correct", say: t(`mascot.correct${n}`), sound: "correct" });
    } else {
      streak.current = 0;
      const n = pickVariant(LINE_COUNTS.wrong, lastLine.current.wrong);
      lastLine.current.wrong = n;
      cueMascot({ anim: "wrong", say: t(`mascot.wrong${n}`), sound: "wrong" });
    }
  }, [state.questions, mascot, cueMascot, t]);

  const finish = useCallback(async () => {
    setFinishing(true);
    const { data, error } = await getBrowserSupabase().rpc("submit_session", { p_session_id: state.session_id });
    setFinishing(false);
    if (error) { setSend(errorCode(error) === "offline" ? "offline" : "error"); return; }
    setResult(parseSubmit(data));
  }, [state.session_id]);

  const next = useCallback(() => {
    if (!q || q.answer === null) return;
    if (index + 1 < total) {
      setIndex(index + 1);
      if (mascot && index + 2 === total) cueMascot({ anim: "talk", say: t("mascot.last") });
      requestAnimationFrame(() => headingRef.current?.focus());
    } else {
      void finish();
    }
  }, [q, index, total, finish, mascot, cueMascot, t]);

  // A submitted session opened again shows its result straight away.
  useEffect(() => { if (initial.submitted) void finish(); }, [initial.submitted, finish]);

  // Keyboard: 1-4 choose, Enter continues.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.altKey || e.ctrlKey || e.metaKey || result) return;
      const target = e.target as HTMLElement | null;
      if (target && /INPUT|TEXTAREA|SELECT/.test(target.tagName)) return;
      if (/^[1-4]$/.test(e.key)) { choose(Number(e.key) - 1); e.preventDefault(); }
      else if (e.key === "Enter" && q?.answer !== null && document.activeElement?.tagName !== "BUTTON") { next(); e.preventDefault(); }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [choose, next, q, result]);

  // Back button: ask before leaving an unfinished quiz (it stays resumable from Practise).
  // The guard entry is pushed once while the quiz is active, not on every answer.
  const active = !result && !done;
  useEffect(() => {
    if (!active) return;
    history.pushState({ quizGuard: true }, "");
    const onPop = () => {
      if (window.confirm(t("quiz.leaveConfirm"))) history.back();
      else history.pushState({ quizGuard: true }, "");
    };
    window.addEventListener("popstate", onPop);
    return () => window.removeEventListener("popstate", onPop);
  }, [active, t]);

  // Closing the tab while an answer is still being saved asks first.
  const pendingRef = useRef(pending);
  pendingRef.current = pending;
  useEffect(() => {
    const onUnload = (e: BeforeUnloadEvent) => { if (pendingRef.current) { e.preventDefault(); e.returnValue = ""; } };
    window.addEventListener("beforeunload", onUnload);
    return () => window.removeEventListener("beforeunload", onUnload);
  }, []);

  if (result) {
    return <ResultCard result={result} state={state} chapterId={state.chapter_id} mascot={mascot} />;
  }
  if (!q) return null;

  const options = q.options ?? [];
  const feedback = revealed
    ? `${revealed.is_correct ? `✓ ${t("quiz.correct")}` : `✗ ${t("quiz.wrong")}`}`
    : null;
  const correctDisplay = revealed?.correct_index !== null && revealed?.correct_index !== undefined ? toDisplay(order, revealed.correct_index) : -1;

  return (
    <div className="flex flex-col gap-5">
      {mascot ? <MascotGuide mascot={mascot} cue={cue} rest={pending ? "think" : "idle"} /> : null}
      <div className="flex flex-col gap-2">
        <p className="text-sm font-medium text-muted">{t("quiz.progress", { n: index + 1, total })}</p>
        <div role="progressbar" aria-label={t("quiz.progress", { n: index + 1, total })} aria-valuemin={0} aria-valuemax={total}
          aria-valuenow={answeredCount} className="h-2 overflow-hidden rounded-full bg-surface-muted">
          <div className="h-full rounded-full bg-brand transition-[width]" style={{ width: `${(answeredCount / total) * 100}%` }} />
        </div>
      </div>

      <h1 ref={headingRef} tabIndex={-1} className="font-sans text-xl leading-snug font-semibold outline-none [text-shadow:none]">
        {q.stem}
        {q.pastYear ? (
          <span className="ml-2 rounded bg-surface-muted px-1.5 align-middle text-xs font-medium" data-testid="past-label">
            {t("pastPapers.label", { year: q.pastYear })}
          </span>
        ) : null}
        {q.fallback ? (
          <abbr title={t("quiz.englishBadgeLabel")} className="ml-2 rounded bg-surface-muted px-1.5 align-middle text-xs no-underline">
            {t("quiz.englishBadge")}
          </abbr>
        ) : null}
      </h1>

      {q.image_url ? (
        <Image src={contentImageUrl(q.image_url)} alt={q.image_caption ?? t("quiz.imageAlt")} width={640} height={400}
          sizes="(max-width: 480px) 100vw, 448px" loading="lazy" className="h-auto w-full rounded-xl border border-line bg-white" />
      ) : null}

      <div role="group" aria-label={t("quiz.optionsLabel")} className="flex flex-col gap-3">
        {order.map((original, pos) => {
          const isChosen = chosenOriginal === original;
          const isCorrect = revealed ? pos === correctDisplay : false;
          const wrongChoice = revealed && isChosen && !revealed.is_correct;
          const look = isCorrect ? "border-success bg-[color-mix(in_srgb,var(--c-success)_10%,var(--c-surface))]" : wrongChoice ? "border-danger bg-[color-mix(in_srgb,var(--c-danger)_10%,var(--c-surface))]"
            : isChosen ? "border-brand bg-surface-muted" : "border-line bg-surface";
          return (
            <button key={original} type="button" aria-pressed={isChosen} disabled={q.answer !== null || pending !== null}
              onClick={() => choose(pos)}
              className={`flex min-h-14 w-full items-start gap-3 rounded-2xl border-2 px-4 py-3 text-left text-base
                transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-brand
                disabled:cursor-default ${look} ${revealed && !isCorrect && !isChosen ? "opacity-70" : ""}`}>
              <span aria-hidden="true" className="mt-0.5 flex size-7 shrink-0 items-center justify-center rounded-full border border-line text-sm font-semibold">
                {isCorrect ? "✓" : wrongChoice ? "✗" : pos + 1}
              </span>
              <span className="min-w-0 flex-1 break-words">{options[original]}</span>
              {isCorrect ? <span className="sr-only">{t("quiz.correct")}</span> : null}
              {wrongChoice ? <span className="sr-only">{t("quiz.yourAnswer")}, {t("quiz.wrong")}</span> : null}
            </button>
          );
        })}
      </div>

      <div aria-live="polite" className="flex flex-col gap-2">
        {send === "saving" && pending ? <p className="text-base text-muted">{t("quiz.saving")}</p> : null}
        {send === "offline" ? <p className="text-base font-medium">{t("quiz.savingOffline")}</p> : null}
        {send === "closed" ? <p role="alert" className="text-base">{t("quiz.closed")} <Link href="/practise">{t("quiz.back")}</Link></p> : null}
        {send === "error" ? (
          <div role="alert" className="flex items-center gap-3">
            <p className="text-base text-danger">{t("errors.generic")}</p>
            <Button variant="secondary" onClick={() => (pending ? submitAnswer(pending) : finish())}>{t("common.retry")}</Button>
          </div>
        ) : null}
        {revealed ? (
          <div className={`rounded-2xl border-2 p-4 ${revealed.is_correct ? "border-success" : "border-danger"}`}>
            <p className="text-lg font-semibold">{feedback}</p>
            {!revealed.is_correct && correctDisplay >= 0 ? (
              <p className="text-base">{t("quiz.correctAnswer", { answer: options[revealed.correct_index ?? 0] ?? "" })}</p>
            ) : null}
            {revealed.time_ms !== null ? <p className="text-sm text-muted">{t("quiz.time", { time: formatSeconds(revealed.time_ms) })}</p> : null}
            {revealed.explanation ? (
              <p className="mt-2 text-base"><span className="font-semibold">{t("quiz.explanation")}: </span>{revealed.explanation}</p>
            ) : null}
          </div>
        ) : null}
        {q.answer && !revealed ? <p className="text-base">{t("quiz.recorded")}</p> : null}
        {revealed ? <ReportQuestion key={q.id} questionId={q.id} /> : null}
      </div>

      {q.answer !== null ? (
        <Button block onClick={next} busy={finishing}>{index + 1 < total ? t("quiz.next") : t("quiz.finish")}</Button>
      ) : (
        <p className="hidden text-sm text-muted sm:block">{t("quiz.keyboardHint")}</p>
      )}
    </div>
  );
}
