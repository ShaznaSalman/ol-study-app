import type { Metadata } from "next";
import { GameList } from "@/components/games/GameList";
import { Buddy } from "@/components/mascot/Buddy";
import { createT, toLocale } from "@/i18n";
import { getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Science games" };

export default async function GamesPage() {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  return (
    <div className="flex flex-col gap-4">
      <header className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-semibold"><span aria-hidden="true">🎮 </span>{t("games.title")}</h1>
          <p className="text-base text-muted">{t("games.subtitle")}</p>
        </div>
        <Buddy place="games" say={t("buddy.lines.games")} scale={0.55} />
      </header>
      <GameList base="/games" />
    </div>
  );
}
