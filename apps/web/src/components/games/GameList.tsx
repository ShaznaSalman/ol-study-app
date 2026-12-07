"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useT } from "@/i18n/provider";
import { GAMES, loadDone } from "@/lib/games";
import { frameStyle } from "@/lib/mascots";

/** Cards for a list of games, each with its guide, the guide's companion and stars earned. */
export function GameList({ slugs, base }: { slugs?: readonly string[]; base: string }) {
  const t = useT();
  const games = slugs ? GAMES.filter((g) => slugs.includes(g.slug)) : GAMES;
  const [stars, setStars] = useState<Record<string, number>>({});
  useEffect(() => { setStars(Object.fromEntries(GAMES.map((g) => [g.slug, loadDone(g.slug).size]))); }, []);
  return (
    <ul className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
      {games.map((g) => (
        <li key={g.slug}>
          <Link href={`${base}/${g.slug}`}
            className="group flex h-full items-center gap-3 rounded-2xl border border-line bg-surface p-3 text-ink no-underline hover:-translate-y-0.5 hover:bg-surface-muted">
            <span aria-hidden="true" className="flex shrink-0 items-end">
              <span className="mascot-sprite block" style={frameStyle(g.guide, 0, 0.42)} />
              <span className="mascot-sprite -ml-2 block" style={frameStyle(g.guide.companion, 0, 0.32)} />
            </span>
            <span className="min-w-0 flex-1">
              <span className="block text-lg font-semibold">{g.icon} {t(`games.${g.slug}.title`)}</span>
              <span className="block text-sm text-muted">{t("games.hostedBy", { guide: g.guide.name, buddy: g.guide.companion.name })}</span>
              <span className="block text-base">{t(`games.${g.slug}.intro`)}</span>
              <span className="mt-1 flex items-center justify-between gap-2 text-sm font-medium">
                <span>
                  <span aria-hidden="true" className="text-[#d9902f]">
                    {"★".repeat(Math.min(stars[g.slug] ?? 0, g.challenges.length))}{"☆".repeat(Math.max(0, g.challenges.length - (stars[g.slug] ?? 0)))}{" "}
                  </span>
                  {t("games.progress", { n: stars[g.slug] ?? 0, total: g.challenges.length })}
                </span>
                <span aria-hidden="true" className="font-pixel bg-brand px-2 py-0.5 text-white group-hover:bg-brand-strong">▶ PLAY</span>
              </span>
            </span>
          </Link>
        </li>
      ))}
    </ul>
  );
}
