"use client";

import { useEffect, useState } from "react";
import { DEFAULT_LOOK, loadLook, motionReduced, onLook, saveLook, type Look } from "./look";

/** The current look (defaults until mounted, so server and first client render agree) and a setter that saves it. */
export function useLook(): [Look, (patch: Partial<Look>) => void] {
  const [look, setLook] = useState<Look>(DEFAULT_LOOK);
  useEffect(() => {
    setLook(loadLook());
    return onLook(setLook);
  }, []);
  const set = (patch: Partial<Look>) => {
    const next = { ...loadLook(), ...patch };
    setLook(next);
    saveLook(next);
  };
  return [look, set];
}

/** Whether to keep sprites still: the system's reduced-motion setting, or the app's "calm" motion setting. */
export function useReducedMotion(): boolean {
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    const update = () => setReduced(motionReduced());
    update();
    const mq = window.matchMedia?.("(prefers-reduced-motion: reduce)");
    mq?.addEventListener?.("change", update);
    const off = onLook(() => update());
    return () => { mq?.removeEventListener?.("change", update); off(); };
  }, []);
  return reduced;
}
