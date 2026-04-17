"use client";

import { useRouter } from "next/navigation";
import { useCallback, useState } from "react";
import { HandleInput } from "@/components/profile/HandleInput";
import { Button } from "@/components/ui/Button";
import { useToast } from "@/components/ui/Toast";
import { useT } from "@/i18n/provider";
import { errorCode } from "@/lib/errors";
import { formatDate } from "@/lib/format";
import { parseRetryAfter } from "@/lib/handle";
import { getBrowserSupabase } from "@/lib/supabase/client";

export function HandleChanger({ current, lockedUntil }: { current: string; lockedUntil: string | null }) {
  const t = useT();
  const toast = useToast();
  const router = useRouter();
  const [value, setValue] = useState(current);
  const [ok, setOk] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const onAvailability = useCallback((v: boolean) => setOk(v), []);

  async function save() {
    setBusy(true);
    setError(null);
    const { error: err } = await getBrowserSupabase().rpc("change_handle", { p_handle: value });
    setBusy(false);
    if (err) {
      const code = errorCode(err);
      const date = code === "too_soon" ? parseRetryAfter(err.details) : null;
      setError(date ? `${t("errors.too_soon")} ${t("handle.nextChange", { date: formatDate(date) })}` : t(`errors.${code}`));
      return;
    }
    toast(t("handle.changed", { handle: value }), "success");
    router.refresh();
  }

  return (
    <div className="flex flex-col gap-3">
      <p className="text-sm text-muted">{t("handle.rule")}</p>
      {lockedUntil ? <p className="text-base">{t("handle.nextChange", { date: lockedUntil })}</p> : null}
      <HandleInput value={value} onChange={setValue} current={current} onAvailability={onAvailability} />
      {error ? <p role="alert" className="text-base text-danger">{error}</p> : null}
      <Button onClick={save} disabled={!ok} busy={busy}>{t("handle.change")}</Button>
    </div>
  );
}
