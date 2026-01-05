"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { renderInline } from "@/lib/markup";
import { getBrowserSupabase } from "@/lib/supabase/client";

export type Card = {
  question_id: string; stem: string; options: string[] | null; last_wrong_index: number | null; last_wrong_text: string | null;
  correct_index: number | null; correct_text: string | null; explanation: string | null; times_wrong: number; due_at: string;
};

/** One mistake: what you chose, the answer, why; "mark as understood" with 10 seconds to undo. */
export function NotebookCard({ card, chem, nextDue }: { card: Card; chem: boolean; nextDue: string }) {
  const t = useT();
  const router = useRouter();
  const [removed, setRemoved] = useState(false);
  const [busy, setBusy] = useState(false);
  const timer = useRef<number | undefined>(undefined);
  useEffect(() => () => window.clearTimeout(timer.current), []);

  const choice = (i: number | null, text: string | null) => (i !== null ? card.options?.[i] ?? "" : text ?? "");

  async function understood(undo: boolean) {
    setBusy(true);
    const { data } = await getBrowserSupabase().rpc("mark_understood", { p_question_id: card.question_id, p_undo: undo });
    setBusy(false);
    if (data !== true) return;
    setRemoved(!undo);
    window.clearTimeout(timer.current);
    // after the undo window, refresh the counts
    if (!undo) timer.current = window.setTimeout(() => router.refresh(), 10_000);
  }

  if (removed) {
    return (
      <li className="flex items-center justify-between gap-3 rounded-2xl border border-dashed border-line p-4" role="status">
        <span className="text-base">{t("notebook.removed")}</span>
        <Button variant="secondary" busy={busy} onClick={() => void understood(true)}>{t("notebook.undo")}</Button>
      </li>
    );
  }
  return (
    <li className="rounded-2xl border border-line bg-surface p-4">
      <p className="text-sm text-muted">{t("notebook.timesWrong", { n: card.times_wrong })} · {t("notebook.nextDue", { date: nextDue })}</p>
      <p className="mt-1 text-base font-medium">{renderInline(card.stem, { chem })}</p>
      <p className="mt-2 text-base text-danger">✗ {t("notebook.yourAnswer", { answer: choice(card.last_wrong_index, card.last_wrong_text) })}</p>
      <p className="text-base font-semibold">✓ {t("notebook.correct", { answer: choice(card.correct_index, card.correct_text) })}</p>
      {card.explanation ? <p className="mt-1 text-base text-muted">{renderInline(card.explanation, { chem })}</p> : null}
      <Button variant="ghost" className="mt-2" busy={busy} onClick={() => void understood(false)}>{t("notebook.understood")}</Button>
    </li>
  );
}
