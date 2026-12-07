"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { Buddy } from "@/components/mascot/Buddy";
import { useT } from "@/i18n/provider";
import { bump } from "@/lib/achievements";
import type { BuddyId } from "@/lib/buddies";
import { FACT_EVENT, pickFact, type Strand } from "@/lib/facts";
import { play } from "@/lib/sfx";

const GUIDE: Record<Strand, BuddyId> = { chemistry: "kemi", physics: "fiz", biology: "bino" };

/**
 * "Did you know?" card that slides in at the bottom right, told by the guide of the fact's strand. Opened by
 * showFact() (the 💡 button in the menu, the daily fact on Home, a finished game challenge). Mounted once.
 */
export function FactPopup() {
  const t = useT();
  const [fact, setFact] = useState<{ id: string; strand: Strand; key: number } | null>(null);
  const last = useRef<string | null>(null);

  const open = useCallback((strand?: Strand) => {
    const f = pickFact(strand, last.current);
    last.current = f.id;
    setFact({ ...f, key: Date.now() });
    play("sparkle");
    bump("facts");
  }, []);

  useEffect(() => {
    const on = (e: Event) => open((e as CustomEvent<Strand | null>).detail ?? undefined);
    window.addEventListener(FACT_EVENT, on);
    return () => window.removeEventListener(FACT_EVENT, on);
  }, [open]);

  useEffect(() => {
    if (!fact) return;
    const esc = (e: KeyboardEvent) => { if (e.key === "Escape") setFact(null); };
    window.addEventListener("keydown", esc);
    return () => window.removeEventListener("keydown", esc);
  }, [fact]);

  if (!fact) return null;
  return (
    <aside key={fact.key} aria-labelledby="fact-title" data-testid="fact-popup"
      className="popup-card slide-in fixed right-3 bottom-20 z-50 flex w-[min(94vw,26rem)] items-end gap-2 p-3 lg:right-6 lg:bottom-6">
      <Buddy place="fact" who={GUIDE[fact.strand]} scale={0.5} emotes={false} />
      <div className="min-w-0 flex-1">
        <h2 id="fact-title" className="font-pixel text-base text-brand-text">💡 {t("facts.title")}</h2>
        <p className="mb-2 text-base" aria-live="polite">{t(`facts.${fact.id}`)}</p>
        <div className="flex flex-wrap gap-2">
          <button type="button" onClick={() => { play("pop"); setFact(null); }}
            className="pixel-btn pixel-btn-plain min-h-11 bg-brand px-3 text-white hover:bg-brand-strong">{t("facts.cool")}</button>
          <button type="button" onClick={() => open(fact.strand)}
            className="pixel-btn pixel-btn-plain min-h-11 bg-surface px-3 text-ink hover:bg-surface-muted">{t("facts.another")}</button>
        </div>
      </div>
    </aside>
  );
}
