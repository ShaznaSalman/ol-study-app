"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { useToast } from "@/components/ui/Toast";
import { useT } from "@/i18n/provider";
import { errorCode } from "@/lib/errors";
import { getBrowserSupabase } from "@/lib/supabase/client";

type Medium = "en" | "si" | "ta";

/** Settings a student may change directly (RLS: own row; the trigger blocks handle/role). */
export function Preferences({ userId, medium, leaderboard, planEmail }: {
  userId: string; medium: string; leaderboard: boolean; planEmail: boolean;
}) {
  const t = useT();
  const toast = useToast();
  const router = useRouter();
  const [m, setM] = useState(medium);
  const [lb, setLb] = useState(leaderboard);
  const [pe, setPe] = useState(planEmail);

  async function save(patch: { medium?: Medium; leaderboard_opt_in?: boolean; plan_email?: boolean }) {
    const { error } = await getBrowserSupabase().from("profiles").update(patch).eq("user_id", userId);
    if (error) { toast(t(`errors.${errorCode(error)}`), "error"); return false; }
    toast(t("me.saved"), "success");
    router.refresh();
    return true;
  }

  return (
    <div className="flex flex-col gap-5">
      <div className="flex flex-col gap-1.5">
        <label htmlFor="medium" className="sr-only">{t("onboarding.medium")}</label>
        <select id="medium" value={m} className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base"
          onChange={async (e) => { const v = e.target.value as Medium; const prev = m; setM(v); if (!(await save({ medium: v }))) setM(prev); }}>
          {(["en", "si", "ta"] as const).map((x) => <option key={x} value={x} lang={x}>{t(`medium.${x}`)}</option>)}
        </select>
      </div>
      <label className="flex min-h-11 items-start gap-3">
        <input type="checkbox" role="switch" aria-checked={lb} checked={lb} className="mt-1 size-5"
          onChange={async (e) => { const v = e.target.checked; setLb(v); if (!(await save({ leaderboard_opt_in: v }))) setLb(!v); }} />
        <span>
          <span className="block font-medium">{t("me.leaderboard")}</span>
          <span className="block text-sm text-muted">{t("me.leaderboardHint")}</span>
        </span>
      </label>
      <label className="flex min-h-11 items-start gap-3">
        <input type="checkbox" role="switch" aria-checked={pe} checked={pe} className="mt-1 size-5"
          onChange={async (e) => { const v = e.target.checked; setPe(v); if (!(await save({ plan_email: v }))) setPe(!v); }} />
        <span>
          <span className="block font-medium">{t("me.planEmail")}</span>
          <span className="block text-sm text-muted">{t("me.planEmailHint")}</span>
        </span>
      </label>
    </div>
  );
}
