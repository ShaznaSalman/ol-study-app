"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { getBrowserSupabase } from "@/lib/supabase/client";

const REASONS = ["wrong_answer", "typo", "unclear", "offensive", "other"] as const;

/** "Report a problem with this question" (stage 18): files a row for admin review. */
export function ReportQuestion({ questionId }: { questionId: string }) {
  const t = useT();
  const [sent, setSent] = useState(false);
  const [busy, setBusy] = useState(false);

  async function send(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    setBusy(true);
    const { error } = await getBrowserSupabase().rpc("report_question", {
      p_question_id: questionId, p_reason: String(f.get("reason") ?? "other"), p_note: String(f.get("note") ?? "").slice(0, 500),
    });
    setBusy(false);
    if (!error) setSent(true);
  }

  if (sent) return <p role="status" className="text-sm text-muted">{t("report.thanks")}</p>;
  return (
    <details className="text-sm">
      <summary className="inline-flex min-h-11 cursor-pointer items-center text-muted">⚑ {t("report.button")}</summary>
      <form onSubmit={send} className="mt-2 flex flex-col gap-2 rounded-xl border border-line p-3">
        <fieldset className="flex flex-col gap-1">
          <legend className="font-medium">{t("report.title")}</legend>
          {REASONS.map((r, i) => (
            <label key={r} className="flex min-h-11 items-center gap-2">
              <input type="radio" name="reason" value={r} defaultChecked={i === 0} className="size-5" />{t(`report.${r}`)}
            </label>
          ))}
        </fieldset>
        <label className="flex flex-col gap-1">{t("report.note")}
          <textarea name="note" maxLength={500} rows={2} className="rounded-xl border border-line bg-surface px-3 py-2" /></label>
        <Button type="submit" variant="secondary" busy={busy} className="self-start">{t("report.send")}</Button>
      </form>
    </details>
  );
}
