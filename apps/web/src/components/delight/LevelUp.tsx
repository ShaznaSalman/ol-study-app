"use client";

import { useEffect, useState } from "react";
import { useT } from "@/i18n/provider";
import { play } from "@/lib/sfx";
import { Confetti } from "./Confetti";

const KEY = "ol-level";

/** Celebrates when the student's level is higher than the last one seen on this device. */
export function LevelUp({ level, rank }: { level: number; rank: string }) {
  const t = useT();
  const [show, setShow] = useState(0);
  useEffect(() => {
    let seen = 0;
    try { seen = Number(localStorage.getItem(KEY) ?? 0); localStorage.setItem(KEY, String(level)); } catch { return; }
    if (seen && level > seen) { setShow(Date.now()); play("levelup"); }
  }, [level]);
  useEffect(() => {
    if (!show) return;
    const id = window.setTimeout(() => setShow(0), 4000);
    return () => window.clearTimeout(id);
  }, [show]);
  if (!show) return null;
  return (
    <>
      <Confetti run={show} count={48} />
      <div role="status" className="popup-card popup-in fixed top-1/3 left-1/2 z-[61] -translate-x-1/2 px-8 py-5 text-center lg:left-[calc(50%+8.5rem)]">
        <p className="font-pixel text-4xl font-bold text-brand-text [text-shadow:3px_3px_0_var(--c-title-shadow)]">⭐ {t("progress.levelUp")}</p>
        <p className="mt-1 text-lg">{t("progress.levelUpBody", { n: level, rank })}</p>
      </div>
    </>
  );
}
