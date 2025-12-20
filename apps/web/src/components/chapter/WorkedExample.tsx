"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { renderInline } from "@/lib/markup";

/** Worked example: one step per tap, then the answer. Steps are announced as they appear. */
export function WorkedExample({ problem, steps, answer }: { problem: string; steps: string[]; answer: string }) {
  const t = useT();
  const [shown, setShown] = useState(0);
  const all = shown >= steps.length;
  return (
    <div className="rounded-xl bg-surface-muted p-4">
      <p className="text-sm font-semibold text-muted">{t("chapter.worked")}</p>
      <p className="whitespace-pre-line">{renderInline(problem, { chem: false })}</p>
      <ol className="mt-2 list-decimal pl-5" aria-live="polite">
        {steps.slice(0, shown).map((s, i) => <li key={i} className="whitespace-pre-line">{renderInline(s, { chem: false })}</li>)}
      </ol>
      {all ? (
        <p className="mt-2"><strong>{t("chapter.answer")}:</strong> <span className="whitespace-pre-line">{renderInline(answer, { chem: false })}</span></p>
      ) : (
        <Button variant="secondary" className="mt-2" onClick={() => setShown((n) => n + 1)}>
          {t("chapter.nextStep")} ({t("chapter.stepOf", { n: shown + 1, total: steps.length })})
        </Button>
      )}
    </div>
  );
}
