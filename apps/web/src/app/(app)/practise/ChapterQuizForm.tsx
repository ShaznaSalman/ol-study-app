"use client";

import { useId } from "react";
import { useFormStatus } from "react-dom";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { startQuiz } from "./actions";

function StartButton() {
  const t = useT();
  const { pending } = useFormStatus();
  return <Button type="submit" busy={pending}>{pending ? t("common.loading") : t("practise.quickQuiz")}</Button>;
}

/** 10/20 toggle and Quick quiz button; works without JavaScript too (plain form post). */
export function ChapterQuizForm({ chapterId }: { chapterId: string }) {
  const t = useT();
  const name = useId();
  const chip = "flex min-h-11 cursor-pointer items-center rounded-xl border border-line px-3 text-base has-[:checked]:border-brand has-[:checked]:bg-surface-muted has-[:checked]:font-semibold has-[:focus-visible]:outline has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-brand";
  return (
    <form action={startQuiz} className="mt-3 flex flex-wrap items-center gap-2">
      <input type="hidden" name="chapter" value={chapterId} />
      <input type="hidden" name="mode" value="quick" />
      <fieldset className="flex gap-2">
        <legend className="sr-only">{t("practise.length")}</legend>
        {[10, 20].map((n) => (
          <label key={n} className={chip}>
            <input type="radio" name="count" value={n} defaultChecked={n === 10} className="sr-only" id={`${name}-${n}`} />
            {t("practise.questionsN", { n })}
          </label>
        ))}
      </fieldset>
      <label className="flex min-h-11 items-center gap-2 text-base">
        <input type="checkbox" name="include_past" value="1" className="size-5" />
        {t("pastPapers.include")}
      </label>
      <StartButton />
    </form>
  );
}
