"use client";

import { useEffect, useRef, useState } from "react";
import { useT } from "@/i18n/provider";
import { unlock } from "@/lib/achievements";
import { play } from "@/lib/sfx";
import { Confetti } from "./Confetti";

/** Fired by anything that opens the secret (TapToy after quick taps). */
export const SECRET_EVENT = "ol-secret";

/** The old arcade cheat code: up up down down left right left right B A. */
const CODE = ["ArrowUp", "ArrowUp", "ArrowDown", "ArrowDown", "ArrowLeft", "ArrowRight", "ArrowLeft", "ArrowRight", "b", "a"];

/**
 * A hidden treat: type the cheat code anywhere (or tap your avatar on Home 7 times fast) for a jingle, confetti,
 * a "secret found" banner and, the first time, the hidden 🕹️ badge.
 */
export function Secret() {
  const t = useT();
  const [run, setRun] = useState(0);
  const pos = useRef(0);

  useEffect(() => {
    let hide = 0;
    let badge = 0;
    const open = () => {
      play("secret");
      setRun(Date.now());
      window.clearTimeout(hide);
      hide = window.setTimeout(() => setRun(0), 3500);
      // After the jingle, so the badge fanfare doesn't play over it.
      window.clearTimeout(badge);
      badge = window.setTimeout(() => unlock("secret_code"), 1200);
    };
    const onKey = (e: KeyboardEvent) => {
      const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
      // A wrong key starts again, except one more "up" at the start (up up up down... still counts).
      pos.current = k === CODE[pos.current] ? pos.current + 1 : k === "ArrowUp" ? Math.min(pos.current, 2) || 1 : 0;
      if (pos.current === CODE.length) { pos.current = 0; open(); }
    };
    window.addEventListener("keydown", onKey);
    window.addEventListener(SECRET_EVENT, open);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener(SECRET_EVENT, open);
      window.clearTimeout(hide); window.clearTimeout(badge);
    };
  }, []);

  if (!run) return null;
  return (
    <>
      <Confetti run={run} count={60} />
      <div role="status" className="secret-banner popup-card px-5 py-3 text-center" data-testid="secret">
        <p className="font-pixel text-xl font-bold"><span aria-hidden="true">🕹️ </span>{t("secret.title")}</p>
        <p className="text-sm text-muted">{t("secret.body")}</p>
      </div>
    </>
  );
}
