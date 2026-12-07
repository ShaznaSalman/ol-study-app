import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { GameList } from "@/components/games/GameList";

export const metadata: Metadata = { title: "Science games (dev preview)" };

/** Local preview of the Science games without signing in. Development only: 404 in production. */
export default function DevGamesPage() {
  if (process.env.NODE_ENV === "production") notFound();
  return (
    <main className="mx-auto flex min-h-dvh max-w-screen-2xl flex-col gap-4 px-4 py-6 lg:px-6">
      <p className="rounded-xl bg-surface-muted px-3 py-2 text-sm text-muted">Dev preview: no sign-in. This page does not exist in production.</p>
      <h1 className="text-2xl font-semibold">Science games</h1>
      <GameList base="/dev/games" />
    </main>
  );
}
