"use client";

import { useRouter } from "next/navigation";
import { useCallback, useState } from "react";
import { HandleInput } from "@/components/profile/HandleInput";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { errorCode } from "@/lib/errors";
import { isValidHandle } from "@/lib/handle";
import { getBrowserSupabase } from "@/lib/supabase/client";

export type GradeOption = { label: string; rows: { id: string; subjectId: string }[] };
export type SubjectOption = { id: string; name: string };
type Medium = "en" | "si" | "ta";

export function OnboardingForm({ levels, subjects, initialHandle, thisYear }: {
  levels: GradeOption[];
  subjects: SubjectOption[];
  initialHandle: string;
  thisYear: number;
}) {
  const t = useT();
  const router = useRouter();
  const [level, setLevel] = useState<string>(levels.at(-1)?.label ?? "");
  const [chosen, setChosen] = useState<string[]>([]);
  const [medium, setMedium] = useState<Medium>("en");
  const [year, setYear] = useState<number>(thisYear + 1);
  const [handle, setHandle] = useState(initialHandle);
  const [handleOk, setHandleOk] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const onAvailability = useCallback((ok: boolean) => setHandleOk(ok), []);

  const levelRows = levels.find((l) => l.label === level)?.rows ?? [];
  const available = subjects.filter((s) => levelRows.some((r) => r.subjectId === s.id));
  const gradeId = levelRows.find((r) => r.subjectId === chosen[0])?.id;
  const handleUsable = handleOk || (handle === initialHandle && isValidHandle(handle));
  const canSubmit = Boolean(gradeId) && chosen.length > 0 && handleUsable && !busy;

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!gradeId) return;
    setBusy(true);
    setError(null);
    const { error: err } = await getBrowserSupabase().rpc("complete_onboarding", {
      p_grade_id: gradeId, p_subject_ids: chosen, p_medium: medium, p_exam_year: year, p_handle: handle,
    });
    if (err) { setBusy(false); setError(t(`errors.${errorCode(err)}`)); return; }
    router.replace("/");
    router.refresh();
  }

  const toggle = (id: string) => setChosen((xs) => (xs.includes(id) ? xs.filter((x) => x !== id) : [...xs, id]));
  const legend = "mb-2 text-base font-medium";
  const option = "flex min-h-11 cursor-pointer items-center gap-3 rounded-xl border border-line bg-surface px-3 has-[:checked]:border-brand has-[:checked]:bg-surface-muted";

  return (
    <form onSubmit={submit} className="flex flex-col gap-6">
      <fieldset>
        <legend className={legend}>{t("onboarding.grade")}</legend>
        <div className="grid grid-cols-2 gap-2">
          {levels.map((l) => (
            <label key={l.label} className={option}>
              <input type="radio" name="level" value={l.label} checked={level === l.label}
                onChange={() => { setLevel(l.label); setChosen([]); }} className="size-5" />
              {l.label}
            </label>
          ))}
        </div>
      </fieldset>

      <fieldset>
        <legend className={legend}>{t("onboarding.subjects")}</legend>
        <p className="mb-2 text-sm text-muted">{t("onboarding.subjectsHint")}</p>
        <div className="flex flex-col gap-2">
          {available.map((s) => (
            <label key={s.id} className={option}>
              <input type="checkbox" checked={chosen.includes(s.id)} onChange={() => toggle(s.id)} className="size-5" />
              {s.name}
            </label>
          ))}
        </div>
      </fieldset>

      <fieldset>
        <legend className={legend}>{t("onboarding.medium")}</legend>
        <div className="flex flex-col gap-2">
          {(["en", "si", "ta"] as const).map((m) => (
            <label key={m} className={option}>
              <input type="radio" name="medium" value={m} checked={medium === m} onChange={() => setMedium(m)} className="size-5" />
              <span lang={m}>{t(`medium.${m}`)}</span>
            </label>
          ))}
        </div>
      </fieldset>

      <div className="flex flex-col gap-1.5">
        <label htmlFor="exam-year" className="text-base font-medium">{t("onboarding.examYear")}</label>
        <select id="exam-year" value={year} onChange={(e) => setYear(Number(e.target.value))}
          className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base">
          {[0, 1, 2, 3, 4].map((d) => <option key={d} value={thisYear + d}>{thisYear + d}</option>)}
        </select>
      </div>

      <HandleInput value={handle} onChange={setHandle} label={t("onboarding.handle")} onAvailability={onAvailability} />

      {error ? <p role="alert" className="text-base text-danger">{error}</p> : null}
      <Button type="submit" block disabled={!canSubmit} busy={busy}>
        {busy ? t("onboarding.saving") : t("onboarding.finish")}
      </Button>
    </form>
  );
}
