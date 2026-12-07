"use client";

import { useEffect, useState } from "react";
import { useT } from "@/i18n/provider";
import { ACH_EVENT, ACHIEVEMENTS, badgeProgress, unlockedBadges } from "@/lib/achievements";
import { formatDate } from "@/lib/format";
import { celebrateServerBadge, SERVER_BADGES } from "./BadgePopup";
import { Medal } from "./Medal";

const SEEN_KEY = "ol-server-badges";

/**
 * Celebrates practice badges the server has awarded since this device last looked. The first look only
 * remembers them, so old badges don't all pop up at once.
 */
export function ServerBadgeWatcher({ earned }: { earned: string[] }) {
  useEffect(() => {
    try {
      const raw = localStorage.getItem(SEEN_KEY);
      localStorage.setItem(SEEN_KEY, JSON.stringify(earned));
      if (raw === null) return;
      const seen = new Set(JSON.parse(raw) as string[]);
      for (const b of earned) if (!seen.has(b)) celebrateServerBadge(b);
    } catch { /* nothing to celebrate */ }
  }, [earned]);
  return null;
}

/** Every badge, earned or not: practice badges from the server, then the fun ones from this device. */
export function BadgeCase({ earned }: { earned: { badge: string; awarded_at: string }[] }) {
  const t = useT();
  // Read from this device after hydration, so the server's HTML (nothing earned yet) matches the first render.
  const [fun, setFun] = useState<Record<string, string>>({});
  const [counts, setCounts] = useState<Record<string, number>>({});
  useEffect(() => {
    const load = () => {
      setFun(unlockedBadges());
      setCounts(Object.fromEntries(ACHIEVEMENTS.map((a) => [a.id, badgeProgress(a.id)])));
    };
    load();
    window.addEventListener(ACH_EVENT, load);
    return () => window.removeEventListener(ACH_EVENT, load);
  }, []);
  const server = new Map(earned.map((b) => [b.badge, b.awarded_at]));
  const total = SERVER_BADGES.length + ACHIEVEMENTS.length;
  const have = earned.length + Object.keys(fun).length;

  const tile = (key: string, name: string, hint: string, emoji: string, color: string, when: string | undefined, progress?: string) => (
    <li key={key} className={`flex flex-col items-center gap-1 border-2 p-3 text-center ${when ? "border-frame bg-surface" : "border-dashed border-line"}`}
      data-testid={`badge-${key}`}>
      <Medal emoji={emoji} color={color} earned={!!when} />
      <span className="font-pixel text-sm font-bold">{name}</span>
      <span className="text-xs text-muted">{hint}</span>
      <span className="text-xs font-medium">
        {when ? t("achievements.earned", { date: formatDate(when) }) : progress ?? `🔒 ${t("achievements.locked")}`}
      </span>
    </li>
  );

  return (
    <div className="flex flex-col gap-4" data-testid="badges">
      <p className="font-pixel text-base">🏅 {t("achievements.count", { n: have, total })}</p>
      <div className="h-3" role="progressbar" aria-valuemin={0} aria-valuemax={total} aria-valuenow={have}
        aria-label={t("achievements.count", { n: have, total })}>
        <div className="h-full bg-[#f5c542]" style={{ width: `${(have / total) * 100}%` }} />
      </div>
      <h3 className="text-base">{t("achievements.serverTitle")}</h3>
      <ul className="grid grid-cols-2 gap-3 sm:grid-cols-3 xl:grid-cols-5">
        {SERVER_BADGES.map((b) => tile(b.id, t(`badges.${b.id}`), t(`badges.${b.id}_hint`), b.emoji, b.color, server.get(b.id)))}
      </ul>
      <h3 className="text-base">{t("achievements.funTitle")}</h3>
      <ul className="grid grid-cols-2 gap-3 sm:grid-cols-3 xl:grid-cols-5">
        {ACHIEVEMENTS.map((a) => tile(a.id, t(`achievements.${a.id}`), t(`achievements.${a.id}_hint`), a.emoji, a.color, fun[a.id],
          a.goal ? t("achievements.progress", { n: counts[a.id] ?? 0, goal: a.goal }) : undefined))}
      </ul>
    </div>
  );
}
