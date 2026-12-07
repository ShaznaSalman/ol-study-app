import type { Metadata } from "next";
import { GameList } from "@/components/games/GameList";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { gamesForChapter } from "@/lib/games";
import { getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Games" };

/** The Science games that practise this chapter. */
export default async function ChapterGamesTab({ params }: { params: Promise<{ chapterId: string }> }) {
  const { chapterId } = await params;
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const games = gamesForChapter(chapterId);
  if (!games.length) return <EmptyState buddy="chapter-games" say={t("buddy.lines.empty")} title={t("games.noneForChapter")} />;
  return <GameList slugs={games.map((g) => g.slug)} base="/games" />;
}
