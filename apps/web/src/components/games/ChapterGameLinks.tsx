import Link from "next/link";
import { gamesForChapter } from "@/lib/games";
import { frameStyle } from "@/lib/mascots";

/** "Try it as a game": the chapter's games, shown above its activities. Opening one keeps a way back here. */
export function ChapterGameLinks({ chapterId, t }: { chapterId: string; t: (key: string, vars?: Record<string, string | number>) => string }) {
  const games = gamesForChapter(chapterId);
  if (!games.length) return null;
  const from = encodeURIComponent(`/chapter/${chapterId}/activities`);
  return (
    <section aria-labelledby="try-game" className="flex flex-col gap-2 rounded-2xl border-2 border-brand/40 bg-[color-mix(in_srgb,var(--c-brand)_5%,var(--c-surface))] p-4">
      <h2 id="try-game" className="text-lg font-semibold"><span aria-hidden="true">🎮 </span>{t("chapter.tryAsGame")}</h2>
      <p className="text-sm text-muted">{t("chapter.tryAsGameHint")}</p>
      <ul className="flex flex-wrap gap-2">
        {games.map((g) => (
          <li key={g.slug}>
            <Link href={`/games/${g.slug}?from=${from}`}
              className="flex min-h-11 items-center gap-2 rounded-xl border border-line bg-surface px-3 py-1 font-medium no-underline hover:bg-surface-muted">
              <span aria-hidden="true" className="mascot-sprite block shrink-0" style={frameStyle(g.guide, 0, 0.25)} />
              <span><span aria-hidden="true">{g.icon} </span>{t(`games.${g.slug}.title`)}</span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}
