import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { GamePlayer } from "@/components/games/GamePlayer";
import { gameBySlug } from "@/lib/games";

export const metadata: Metadata = { title: "Science game (dev preview)" };

/** Development only: 404 in production. */
export default async function DevGamePage({ params }: { params: Promise<{ slug: string }> }) {
  if (process.env.NODE_ENV === "production") notFound();
  const game = gameBySlug((await params).slug);
  if (!game) notFound();
  return (
    <main className="mx-auto flex min-h-dvh max-w-screen-2xl flex-col px-4 py-4 lg:px-6">
      <GamePlayer slug={game.slug} back="/dev/games" />
    </main>
  );
}
