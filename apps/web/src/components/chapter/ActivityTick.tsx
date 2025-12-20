"use client";

import { useState } from "react";
import { useT } from "@/i18n/provider";
import { getBrowserSupabase } from "@/lib/supabase/client";

/** "Tick when done": writes activity_done (owner-only RLS). Optimistic, rolled back on failure. */
export function ActivityTick({ activityId, userId, initial }: { activityId: string; userId: string; initial: boolean }) {
  const t = useT();
  const [done, setDone] = useState(initial);
  const [busy, setBusy] = useState(false);
  const [failed, setFailed] = useState(false);

  async function toggle(next: boolean) {
    setDone(next); setBusy(true); setFailed(false);
    const table = getBrowserSupabase().from("activity_done");
    const { error } = next
      ? await table.upsert({ user_id: userId, activity_id: activityId }, { onConflict: "user_id,activity_id", ignoreDuplicates: true })
      : await table.delete().eq("user_id", userId).eq("activity_id", activityId);
    setBusy(false);
    if (error) { setDone(!next); setFailed(true); }
  }

  return (
    <div className="mt-3">
      <label className="inline-flex min-h-11 cursor-pointer items-center gap-3 text-base">
        <input type="checkbox" checked={done} disabled={busy} onChange={(e) => void toggle(e.target.checked)}
          className="size-5 accent-[var(--color-brand)]" />
        {done ? t("chapter.done") : t("chapter.tickDone")}
      </label>
      {failed ? <p role="alert" className="text-sm text-danger">{t("chapter.tickFailed")}</p> : null}
    </div>
  );
}
