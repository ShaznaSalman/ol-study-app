import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { GamePlayer } from "@/components/games/GamePlayer";
import { gameBySlug } from "@/lib/games";

export const metadata: Metadata = { title: "Science game" };

/** Only a chapter tab may be the way back (never an outside address). */
const BACK = /^\/chapter\/[\w.-]+\/(activities|games)$/;

export default async function GamePage({ params, searchParams }: {
  params: Promise<{ slug: string }>; searchParams: Promise<{ from?: string | string[] }>;
}) {
  const game = gameBySlug((await params).slug);
  if (!game) notFound();
  const { from } = await searchParams;
  return <GamePlayer slug={game.slug} back={typeof from === "string" && BACK.test(from) ? from : "/games"} />;
}
