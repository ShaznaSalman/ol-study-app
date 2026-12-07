"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useT } from "@/i18n/provider";

/**
 * Tab bar shared by every /chapter/[id] page. Science chapters show Activities, ICT chapters Practical;
 * chapters with Science games show Games.
 */
export function ChapterTabs({ chapterId, ict, games = false }: { chapterId: string; ict: boolean; games?: boolean }) {
  const t = useT();
  const path = usePathname();
  const base = `/chapter/${chapterId}`;
  const tabs = [
    { href: base, key: "quiz" },
    { href: `${base}/notes`, key: "notes" },
    ict ? { href: `${base}/practical`, key: "practical" } : { href: `${base}/activities`, key: "activities" },
    ...(games ? [{ href: `${base}/games`, key: "games" }] : []),
    { href: `${base}/papers`, key: "papers" },
    { href: `${base}/textbook`, key: "textbook" },
  ];
  return (
    <nav aria-label={t("chapter.tabs")} className="-mx-4 overflow-x-auto border-b border-line px-4">
      <ul className="flex gap-1">
        {tabs.map((tab) => {
          const active = path === tab.href;
          return (
            <li key={tab.key}>
              <Link href={tab.href} aria-current={active ? "page" : undefined}
                className={`flex min-h-11 items-center whitespace-nowrap border-b-2 px-3 text-base no-underline
                  ${active ? "border-brand font-semibold text-ink" : "border-transparent text-muted hover:text-ink"}`}>
                {t(`chapter.${tab.key}`)}
              </Link>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
