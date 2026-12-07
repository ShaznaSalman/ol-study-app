"use client";

import Image from "next/image";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Button } from "@/components/ui/Button";
import { Sheet } from "@/components/ui/Sheet";
import { useT } from "@/i18n/provider";
import { errorCode } from "@/lib/errors";
import { clockOffset, formatCountdown, remainingMs } from "@/lib/exam/clock";
import { contentImageUrl } from "@/lib/quiz/images";
import { optionOrder } from "@/lib/quiz/shuffle";
import type { SessionState } from "@/lib/quiz/types";
import { getBrowserSupabase } from "@/lib/supabase/client";

type Choices = Record<string, number>;

function flagKey(id: string) { return `ol-exam-flags-${id}`; }
function readFlags(id: string): string[] {
  try { return JSON.parse(localStorage.getItem(flagKey(id)) ?? "[]") as string[]; } catch { return []; }
}
function writeFlags(id: string, flags: Set<string>) {
  try { localStorage.setItem(flagKey(id), JSON.stringify([...flags])); } catch { /* private mode: flags last for this visit */ }
}

/**
 * Exam conditions: no feedback, a countdown from SERVER time (the phone clock only measures how
 * much time passed), answers can be changed until the end, auto-submit at ends_at.
 */
export function ExamRunner({ initial, renderedAt, title }: { initial: SessionState; renderedAt: string | null; title?: string }) {
  const t = useT();
  const router = useRouter();
  const sessionId = initial.session_id;
  const questions = initial.questions;
  const total = questions.length;
  const endsAt = initial.ends_at ?? new Date(0).toISOString();

  const [choices, setChoices] = useState<Choices>(() => Object.fromEntries(
    questions.flatMap((q) => (q.answer && q.answer.chosen_index != null ? [[q.id, q.answer.chosen_index]] : []))));
  const [unsent, setUnsent] = useState<Choices>({});
  const [flags, setFlags] = useState<Set<string>>(new Set());
  const [index, setIndex] = useState(() => Math.max(0, questions.findIndex((q) => !q.answer)));
  const [offset, setOffset] = useState<number | null>(null);
  const [now, setNow] = useState(() => Date.now());
  const [confirming, setConfirming] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const submittedRef = useRef(false);
  const headingRef = useRef<HTMLHeadingElement>(null);

  useEffect(() => { setFlags(new Set(readFlags(sessionId))); }, [sessionId]);

  // Clock offset: first from the server time in the page, then refined by one /api/time request.
  useEffect(() => {
    if (renderedAt) setOffset(Date.parse(renderedAt) - Date.now());
    let cancelled = false;
    const sent = Date.now();
    fetch("/api/time", { cache: "no-store" })
      .then((r) => {
        const server = Number(r.headers.get("X-Server-Time"));
        if (!cancelled && Number.isFinite(server) && server > 0) setOffset(clockOffset(server, sent, Date.now()));
      })
      .catch(() => { /* offline: keep the page's server time */ });
    return () => { cancelled = true; };
  }, [renderedAt]);

  useEffect(() => {
    const timer = window.setInterval(() => setNow(Date.now()), 250);
    return () => window.clearInterval(timer);
  }, []);

  // Preload every figure at the start (images reveal nothing).
  useEffect(() => {
    for (const q of questions) if (q.image_url) { const img = new window.Image(); img.src = contentImageUrl(q.image_url); }
  }, [questions]);

  const left = offset === null ? null : remainingMs(endsAt, offset, now);

  const send = useCallback(async (questionId: string, original: number) => {
    const { error } = await getBrowserSupabase().rpc("mark_answer", {
      p_session_id: sessionId, p_question_id: questionId, p_chosen_index: original,
    });
    if (!error) {
      setUnsent((u) => {
        if (u[questionId] !== original) return u;
        const rest = { ...u };
        delete rest[questionId];
        return rest;
      });
      return "ok" as const;
    }
    return errorCode(error) === "session_closed" ? "closed" as const : "retry" as const;
  }, [sessionId]);

  const unsentRef = useRef(unsent);
  unsentRef.current = unsent;

  const finish = useCallback(async (auto: boolean) => {
    if (submittedRef.current) return;
    submittedRef.current = true;
    setSubmitting(true);
    // Last chance for answers still waiting (they count until ends_at + 10 s).
    await Promise.all(Object.entries(unsentRef.current).map(([q, o]) => send(q, o)));
    const { error } = await getBrowserSupabase().rpc("submit_session", { p_session_id: sessionId });
    if (error && errorCode(error) === "offline") {
      submittedRef.current = false;
      setSubmitting(false);
      return;
    }
    try { localStorage.removeItem(flagKey(sessionId)); } catch { /* ignore */ }
    router.replace(`/exam/${sessionId}/result${auto ? "?auto=1" : ""}`);
  }, [router, send, sessionId]);

  // Retry unsent answers every 5 s and when the connection returns.
  useEffect(() => {
    const retry = () => {
      for (const [q, o] of Object.entries(unsentRef.current)) {
        void send(q, o).then((r) => { if (r === "closed") void finish(true); });
      }
    };
    window.addEventListener("online", retry);
    const timer = window.setInterval(retry, 5000);
    return () => { window.removeEventListener("online", retry); window.clearInterval(timer); };
  }, [send, finish]);

  // Time up: submit automatically (the server would close it anyway).
  useEffect(() => { if (left === 0) void finish(true); }, [left, finish]);

  // Leaving warns; the timer keeps running on the server either way.
  useEffect(() => {
    const onUnload = (e: BeforeUnloadEvent) => { if (!submittedRef.current) { e.preventDefault(); e.returnValue = ""; } };
    window.addEventListener("beforeunload", onUnload);
    return () => window.removeEventListener("beforeunload", onUnload);
  }, []);

  const q = questions[index];
  const order = useMemo(() => optionOrder(`${sessionId}:${q?.id}`, q?.options?.length ?? 4), [sessionId, q?.id, q?.options?.length]);
  const answered = Object.keys(choices).length;
  const unanswered = total - answered;
  const flaggedCount = flags.size;

  function choose(original: number) {
    if (!q || submitting) return;
    setChoices((c) => ({ ...c, [q.id]: original }));
    setUnsent((u) => ({ ...u, [q.id]: original }));
    void send(q.id, original).then((r) => { if (r === "closed") void finish(true); });
  }

  function toggleFlag() {
    if (!q) return;
    setFlags((f) => {
      const next = new Set(f);
      if (next.has(q.id)) next.delete(q.id); else next.add(q.id);
      writeFlags(sessionId, next);
      return next;
    });
  }

  function go(i: number) {
    setIndex(Math.min(total - 1, Math.max(0, i)));
    requestAnimationFrame(() => headingRef.current?.focus());
  }

  if (!q) return null;
  const options = q.options ?? [];
  const lowTime = left !== null && left < 5 * 60_000;
  const waiting = Object.keys(unsent).length;

  return (
    <div className="flex flex-col gap-5">
      <div className="sticky top-0 z-20 -mx-4 flex items-center justify-between gap-3 border-b border-line bg-page px-4 py-2">
        <p className="text-sm text-muted">
          {title ? <span className="block font-semibold text-ink" data-testid="paper-title">{title}</span> : null}
          {t("exam.question", { n: index + 1, total })}
        </p>
        <p className={`font-mono text-2xl font-semibold tabular-nums ${lowTime ? "text-danger" : ""}`}
          role="timer" aria-label={t("exam.timeLeft")} data-testid="countdown">
          {left === null ? "--:--" : formatCountdown(left)}
        </p>
      </div>

      <h1 ref={headingRef} tabIndex={-1} className="font-sans text-xl leading-snug font-semibold outline-none [text-shadow:none]">
        <span className="text-muted">{index + 1}. </span>{q.stem}
      </h1>
      {q.image_url ? (
        <Image src={contentImageUrl(q.image_url)} alt={q.image_caption ?? t("quiz.imageAlt")} width={640} height={400}
          unoptimized className="h-auto w-full rounded-xl border border-line bg-white" />
      ) : null}

      <div role="group" aria-label={t("quiz.optionsLabel")} className="flex flex-col gap-3">
        {order.map((original, pos) => {
          const chosen = choices[q.id] === original;
          return (
            <button key={original} type="button" aria-pressed={chosen} disabled={submitting} onClick={() => choose(original)}
              className={`flex min-h-14 w-full items-start gap-3 rounded-2xl border-2 px-4 py-3 text-left text-base
                focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-brand
                ${chosen ? "border-brand bg-surface-muted font-medium" : "border-line bg-surface"}`}>
              <span aria-hidden="true" className={`mt-0.5 flex size-7 shrink-0 items-center justify-center rounded-full border text-sm font-semibold
                ${chosen ? "border-brand bg-brand text-white" : "border-line"}`}>{pos + 1}</span>
              <span className="min-w-0 flex-1 break-words">{options[original]}</span>
            </button>
          );
        })}
      </div>

      <div className="flex flex-wrap items-center gap-2">
        <Button variant="secondary" onClick={() => go(index - 1)} disabled={index === 0}>{t("exam.prev")}</Button>
        <Button variant="secondary" onClick={toggleFlag} aria-pressed={flags.has(q.id)}>
          <span aria-hidden="true">🚩</span>{flags.has(q.id) ? t("exam.unflag") : t("exam.flag")}
        </Button>
        <Button variant="secondary" onClick={() => go(index + 1)} disabled={index === total - 1}>{t("exam.next")}</Button>
      </div>
      {waiting ? <p aria-live="polite" className="text-sm text-muted">{t("exam.unsent", { n: waiting })}</p> : null}

      <nav aria-label={t("exam.navigator")}>
        <h2 className="mb-2 text-base font-semibold">{t("exam.navigator")}</h2>
        <ol className="grid grid-cols-8 gap-1.5 sm:grid-cols-10">
          {questions.map((x, i) => {
            const isAnswered = choices[x.id] !== undefined;
            const isFlagged = flags.has(x.id);
            const state = [isAnswered ? t("exam.navAnswered") : "", isFlagged ? t("exam.navFlagged") : ""].filter(Boolean).join(", ");
            return (
              <li key={x.id}>
                <button type="button" onClick={() => go(i)} aria-current={i === index ? "step" : undefined}
                  aria-label={`${i + 1}${state ? `, ${state}` : ""}`} data-testid={`nav-${i + 1}`}
                  className={`relative flex size-11 w-full items-center justify-center rounded-lg border text-sm font-semibold
                    ${isAnswered ? "border-brand bg-brand text-white" : "border-line bg-surface"}
                    ${i === index ? "outline outline-2 outline-offset-1 outline-ink" : ""}`}>
                  {i + 1}
                  {isFlagged ? <span aria-hidden="true" className="absolute -right-1 -top-1 text-xs">🚩</span> : null}
                </button>
              </li>
            );
          })}
        </ol>
      </nav>

      <Button block onClick={() => setConfirming(true)} busy={submitting}>{t("exam.submit")}</Button>

      <Sheet open={confirming} onClose={() => setConfirming(false)} title={t("exam.confirmTitle")}>
        <div className="flex flex-col gap-3">
          <p className="text-base" data-testid="confirm-unanswered">
            {unanswered ? t("exam.confirmUnanswered", { n: unanswered }) : t("exam.confirmAll")}
          </p>
          {flaggedCount ? <p className="text-base">{t("exam.confirmFlagged", { n: flaggedCount })}</p> : null}
          <Button block busy={submitting} onClick={() => { setConfirming(false); void finish(false); }}>{t("exam.confirmSubmit")}</Button>
          <Button block variant="secondary" onClick={() => setConfirming(false)}>{t("exam.confirmBack")}</Button>
        </div>
      </Sheet>
    </div>
  );
}
