"use client";

import { useEffect } from "react";
import { useT } from "@/i18n/provider";
import { firstTimeToday, showFact } from "@/lib/facts";

/** "💡 Fun fact" button: a buddy tells a random Science fact. */
export function FactButton({ className = "" }: { className?: string }) {
  const t = useT();
  return (
    <button type="button" onClick={() => showFact()}
      className={`pixel-btn flex min-h-11 items-center gap-2 bg-surface px-3 text-sm text-ink hover:bg-surface-muted ${className}`}>
      <span aria-hidden="true">💡</span>{t("facts.button")}
    </button>
  );
}

/** Shows one fun fact a few seconds after the first visit to Home each day. */
export function DailyFact() {
  useEffect(() => {
    if (!firstTimeToday()) return;
    const id = window.setTimeout(() => showFact(), 4000);
    return () => window.clearTimeout(id);
  }, []);
  return null;
}
