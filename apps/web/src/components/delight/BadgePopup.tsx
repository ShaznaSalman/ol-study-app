"use client";

import { useEffect, useState } from "react";
import { useT } from "@/i18n/provider";
import { ACH_EVENT, ACHIEVEMENTS, type AchievementId } from "@/lib/achievements";
import { play } from "@/lib/sfx";
import { Confetti } from "./Confetti";
import { Medal } from "./Medal";

/** Practice badges from the server, drawn like the fun ones. */
export const SERVER_BADGES: { id: string; emoji: string; color: string }[] = [
  { id: "first_100", emoji: "💯", color: "#3b82c4" },
  { id: "week_streak_4", emoji: "🔥", color: "#e04a3a" },
  { id: "chapter_mastered", emoji: "🏆", color: "#f5c542" },
];

const CELEBRATE_EVENT = "ol-celebrate-badge";

/** Celebrates a badge the server awarded (the popup shows it like a fun badge). */
export function celebrateServerBadge(id: string) {
  window.dispatchEvent(new CustomEvent(CELEBRATE_EVENT, { detail: id }));
}

type Shown = { id: string; emoji: string; color: string; name: string; hint: string; key: number };

/**
 * "Badge unlocked!" popup: a medal pops in with confetti and a fanfare. Badges that arrive together queue up.
 * Mounted once for the whole app.
 */
export function BadgePopup() {
  const t = useT();
  const [queue, setQueue] = useState<Shown[]>([]);
  const current = queue[0] ?? null;

  useEffect(() => {
    const add = (id: string, server: boolean) => {
      const spec = server ? SERVER_BADGES.find((b) => b.id === id) : ACHIEVEMENTS.find((a) => a.id === (id as AchievementId));
      if (!spec) return;
      const name = server ? t(`badges.${id}`) : t(`achievements.${id}`);
      const hint = server ? t(`badges.${id}_hint`) : t(`achievements.${id}_hint`);
      setQueue((q) => [...q, { id, emoji: spec.emoji, color: spec.color, name, hint, key: Date.now() + Math.random() }]);
    };
    const onFun = (e: Event) => add((e as CustomEvent<string>).detail, false);
    const onServer = (e: Event) => add((e as CustomEvent<string>).detail, true);
    window.addEventListener(ACH_EVENT, onFun);
    window.addEventListener(CELEBRATE_EVENT, onServer);
    return () => { window.removeEventListener(ACH_EVENT, onFun); window.removeEventListener(CELEBRATE_EVENT, onServer); };
  }, [t]);

  useEffect(() => {
    if (!current) return;
    play("fanfare");
    const id = window.setTimeout(() => setQueue((q) => q.slice(1)), 4500);
    return () => window.clearTimeout(id);
  }, [current]);

  if (!current) return null;
  return (
    <>
      <Confetti run={current.key} />
      <div role="status" aria-live="polite" key={current.key} data-testid="badge-popup"
        className="popup-card popup-in fixed top-4 left-1/2 z-[61] flex w-[min(92vw,24rem)] -translate-x-1/2 items-center gap-4 p-4 lg:left-[calc(50%+8.5rem)]">
        <Medal emoji={current.emoji} color={current.color} earned fresh size={60} />
        <div className="min-w-0 flex-1">
          <p className="font-pixel text-sm text-brand-text">🏅 {t("achievements.unlocked")}</p>
          <p className="font-pixel text-xl font-bold">{current.name}</p>
          <p className="text-sm text-muted">{current.hint}</p>
        </div>
        <button type="button" onClick={() => setQueue((q) => q.slice(1))} aria-label={t("facts.close")}
          className="flex size-11 shrink-0 items-center justify-center self-start text-lg hover:bg-surface-muted">✕</button>
      </div>
    </>
  );
}
