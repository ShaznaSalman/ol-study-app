import { startQuiz } from "@/app/(app)/practise/actions";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import type { TFunction } from "@/i18n";

export type MyAssignment = { id: string; chapter_id: string; chapter_title: string; chapter_number: number; class_name: string;
  teacher_handle: string; target: number; due_date: string; done: number };

/** "Set by your teacher" (Home and /plan). */
export function Assignments({ items, t }: { items: MyAssignment[]; t: TFunction }) {
  if (!items.length) return null;
  return (
    <Card title={t("assign.title")}>
      <ul className="flex flex-col gap-3" data-testid="my-assignments">
        {items.map((a) => (
          <li key={a.id} className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <p className="font-semibold">{a.chapter_number}. {a.chapter_title}</p>
              <p className="text-sm text-muted">{t("assign.line", { class: a.class_name, due: a.due_date })}</p>
              <p className="text-sm" data-testid="assignment-done">{t("assign.doneOf", { done: a.done, target: a.target })}</p>
            </div>
            {a.done < a.target ? (
              <form action={startQuiz}>
                <input type="hidden" name="chapter" value={a.chapter_id} />
                <input type="hidden" name="mode" value="quick" />
                <input type="hidden" name="count" value={a.target - a.done >= 20 ? 20 : 10} />
                <Button type="submit" variant="secondary">{t("assign.start")}</Button>
              </form>
            ) : <span aria-hidden="true">✅</span>}
          </li>
        ))}
      </ul>
    </Card>
  );
}
