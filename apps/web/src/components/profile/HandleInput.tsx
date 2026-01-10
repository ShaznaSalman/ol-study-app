"use client";

import { useEffect, useState } from "react";
import { Button } from "@/components/ui/Button";
import { Field } from "@/components/ui/Field";
import { useT } from "@/i18n/provider";
import { HANDLE_LENGTH, isValidHandle, normalizeHandleInput } from "@/lib/handle";
import { getBrowserSupabase } from "@/lib/supabase/client";

type Availability = "idle" | "checking" | "ok" | "current" | "invalid_handle" | "handle_taken" | "handle_not_allowed" | "error";

/**
 * Handle field: forces capitals, checks the 5-character rule as you type, then asks the server
 * (handle_available) whether it is free, after a short pause. "Suggest one" asks suggest_handle.
 */
export function HandleInput({ value, onChange, current, label, onAvailability }: {
  value: string;
  onChange: (v: string) => void;
  current?: string;
  label?: string;
  onAvailability?: (ok: boolean) => void;
}) {
  const t = useT();
  const [state, setState] = useState<Availability>("idle");

  useEffect(() => {
    if (value === current) { setState("current"); onAvailability?.(false); return; }
    if (!isValidHandle(value)) { setState(value.length ? "invalid_handle" : "idle"); onAvailability?.(false); return; }
    setState("checking");
    onAvailability?.(false);
    let cancelled = false;
    const timer = window.setTimeout(async () => {
      const { data, error } = await getBrowserSupabase().rpc("handle_available", { p_handle: value });
      if (cancelled) return;
      if (error) { setState("error"); return; }
      const result = (data ?? "error") as Availability;
      setState(result);
      onAvailability?.(result === "ok");
    }, 400);
    return () => { cancelled = true; window.clearTimeout(timer); };
  }, [value, current, onAvailability]);

  async function suggest() {
    const { data, error } = await getBrowserSupabase().rpc("suggest_handle");
    if (!error && data) onChange(data);
    else setState("error");
  }

  const error = state === "invalid_handle" || state === "handle_taken" || state === "handle_not_allowed"
    ? t(`errors.${state}`) : state === "error" ? t("errors.generic") : null;
  const status = state === "checking" ? t("handle.checking")
    : state === "ok" ? t("handle.available", { handle: value })
    : state === "current" ? t("handle.current") : null;

  return (
    <div className="flex flex-col gap-2">
      <Field
        label={label ?? t("handle.label")}
        hint={t("handle.hint")}
        value={value}
        onChange={(e) => onChange(normalizeHandleInput(e.target.value))}
        maxLength={HANDLE_LENGTH}
        autoCapitalize="characters"
        autoComplete="off"
        spellCheck={false}
        className="font-mono text-lg tracking-[0.3em]"
        status={status}
        error={error}
      />
      <div>
        <Button variant="ghost" onClick={suggest}>{t("handle.suggest")}</Button>
      </div>
    </div>
  );
}
