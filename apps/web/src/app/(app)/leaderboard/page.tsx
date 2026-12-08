import type { Metadata } from "next";
import Link from "next/link";
import { Avatar } from "@/components/avatar/Avatar";
import { TapToy } from "@/components/delight/TapToy";
import { Buddy } from "@/components/mascot/Buddy";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { formatNumber, formatPercent } from "@/lib/format";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Leaderboard" };
export const dynamic = "force-dynamic";

type Row = { handle: string; avatar?: string | null; points: number; answered: number; accuracy: number; rank: number; me: boolean };
type Board = {
  enough_players: boolean; ranked_players: number; top: Row[]; private_rank: number | null; opted_in: boolean;
  me: { handle: string; points: number; answered: number; accuracy: number; rank: number | null } | null;
};

const MEDAL = ["🥇", "🥈", "🥉"];
/** Podium order (2nd, 1st, 3rd), step heights and colours. */
const PODIUM = [
  { place: 1, h: "h-20", bg: "bg-[#c9d3de]", ink: "text-[#14202e]" },
  { place: 0, h: "h-28", bg: "bg-[#f5c542]", ink: "text-[#14202e]" },
  { place: 2, h: "h-14", bg: "bg-[#d9902f]", ink: "text-[#14202e]" },
];

/** The top three standing on a pixel podium that rises in (third, second, then first), the crown dropping onto the winner. */
function Podium({ rows, you }: { rows: Row[]; you: string }) {
  return (
    <ol className="grid grid-cols-3 items-end gap-2 sm:gap-4" data-testid="podium">
      {PODIUM.map(({ place, h, bg, ink }) => {
        const r = rows[place];
        if (!r) return <li key={place} aria-hidden="true" />;
        return (
          <li key={r.handle} className="flex flex-col items-center gap-1">
            <span aria-hidden="true" className={`text-3xl ${place === 0 ? "crown-drop" : ""}`}>{place === 0 ? "👑" : MEDAL[place]}</span>
            <TapToy label={r.handle} focusable={false}>
              <Avatar code={r.avatar} handle={r.handle} size={place === 0 ? 64 : 52} className="shadow-[3px_3px_0_var(--c-shadow)]" />
            </TapToy>
            <span className={`font-mono text-base font-semibold tracking-wider ${r.me ? "text-brand-text" : ""}`}>
              {r.handle}{r.me ? <span className="block text-center font-sans text-xs">({you})</span> : null}
            </span>
            <span className="font-pixel text-sm text-muted">{formatNumber(Number(r.points))}</span>
            <span style={{ animationDelay: `${(2 - place) * 0.18}s` }}
              className={`podium-rise font-pixel flex w-full items-start justify-center border-2 border-frame pt-1 text-3xl font-bold shadow-[4px_4px_0_var(--c-shadow)] ${h} ${bg} ${ink}`}>
              {r.rank}
            </span>
          </li>
        );
      })}
    </ol>
  );
}

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Weekly board: handles only (my_leaderboard never returns user ids or opted-out players). */
export default async function LeaderboardPage({ searchParams }: { searchParams: Promise<{ scope?: string; week?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const sp = await searchParams;
  const week = sp.week === "last" ? "last" : "this";
  const supabase = await getServerSupabase();
  const { data: memberships } = await supabase.from("class_members").select("class_id, classes(name)").eq("user_id", profile?.user_id ?? "");
  const classes = (memberships ?? []).map((m) => ({ id: m.class_id, name: (m.classes as { name: string } | null)?.name ?? "" }));
  const classId = sp.scope?.startsWith("class:") ? sp.scope.slice(6) : null;
  const scope = classId && UUID_RE.test(classId) && classes.some((c) => c.id === classId) ? `class:${classId}` : "grade";

  const { data, error } = await supabase.rpc("my_leaderboard", scope === "grade"
    ? { p_scope_kind: "grade", p_week: week }
    : { p_scope_kind: "class", p_scope_id: classId!, p_week: week });
  const board = (error ? null : data) as Board | null;
  const href = (s: string, w: string) => `/leaderboard?scope=${encodeURIComponent(s)}&week=${w}`;
  const tab = (active: boolean) =>
    `pixel-btn inline-flex min-h-11 items-center px-3 text-base no-underline ${active ? "bg-brand text-white" : "bg-surface text-ink hover:bg-surface-muted"}`;
  const me = board?.me;

  return (
    <div className="flex flex-col gap-5 lg:max-w-3xl">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold"><span aria-hidden="true">🏆 </span>{t("leaderboard.title")}</h1>
        <p className="text-base text-muted">{t("leaderboard.intro")}</p>
        <Buddy place="leaderboard" say={t("buddy.lines.leaderboard")} scale={0.55} />
      </header>

      <nav aria-label={t("leaderboard.scope")} className="flex flex-wrap gap-2">
        <Link href={href("grade", week)} className={tab(scope === "grade")} aria-current={scope === "grade" ? "true" : undefined}>
          {t("leaderboard.myGrade")}
        </Link>
        {classes.map((c) => (
          <Link key={c.id} href={href(`class:${c.id}`, week)} className={tab(scope === `class:${c.id}`)}
            aria-current={scope === `class:${c.id}` ? "true" : undefined}>{t("leaderboard.classN", { name: c.name })}</Link>
        ))}
      </nav>
      <nav aria-label={t("leaderboard.title")} className="flex gap-2">
        <Link href={href(scope, "this")} className={tab(week === "this")} aria-current={week === "this" ? "true" : undefined}>{t("leaderboard.thisWeek")}</Link>
        <Link href={href(scope, "last")} className={tab(week === "last")} aria-current={week === "last" ? "true" : undefined}>{t("leaderboard.lastWeek")}</Link>
      </nav>

      <section className="flex items-start gap-3 rounded-2xl border border-line bg-surface p-4" data-testid="my-standing">
        <span aria-hidden="true" className="text-3xl">{me?.rank && me.rank <= 3 ? MEDAL[me.rank - 1] : me?.rank ? "🎯" : "🌱"}</span>
        <div className="min-w-0 flex-1">
        {me ? (
          <p className="text-base">{t("leaderboard.yourRow", { points: formatNumber(Number(me.points)), answered: me.answered, accuracy: formatPercent(Number(me.accuracy)) })}</p>
        ) : null}
        {!board?.opted_in ? (
          <>
            {board?.private_rank ? <p className="font-semibold">{t("leaderboard.privateRank", { rank: board.private_rank })}</p> : null}
            <p className="text-sm text-muted">{t("leaderboard.hiddenHint")}</p>
          </>
        ) : me?.rank ? <p className="text-lg font-semibold">{t("leaderboard.yourRank", { rank: me.rank })}</p>
          : <p className="text-base">{t("leaderboard.notRanked", { n: Math.max(0, 20 - (me?.answered ?? 0)) })}</p>}
        </div>
      </section>

      {!board ? <EmptyState title={t("errors.generic")} /> : !board.enough_players ? (
        <EmptyState buddy="leaderboard-empty" say={t("buddy.lines.empty")} title={t("leaderboard.notEnough")} />
      ) : board.top.length === 0 ? <EmptyState icon="🏁" title={t("leaderboard.empty")} /> : (
        <>
        {/* The same people as the table below, drawn as a podium (2nd, 1st, 3rd), so screen readers skip it. */}
        <div aria-hidden="true" className="rounded-2xl border border-line bg-surface px-4 pt-4 pb-5">
          <Podium rows={board.top} you={t("leaderboard.you")} />
        </div>
        <table className="w-full text-left text-base" data-testid="board">
          <caption className="sr-only">{t("leaderboard.title")}</caption>
          <thead className="text-sm text-muted">
            <tr>
              <th scope="col" className="py-2">{t("leaderboard.rank")}</th>
              <th scope="col">{t("leaderboard.handle")}</th>
              <th scope="col" className="text-right">{t("leaderboard.points")}</th>
              <th scope="col" className="hidden text-right sm:table-cell">{t("leaderboard.answered")}</th>
              <th scope="col" className="text-right">{t("leaderboard.accuracy")}</th>
            </tr>
          </thead>
          <tbody>
            {board.top.map((r) => (
              <tr key={r.handle} className={`border-t border-line ${r.me ? "bg-surface-muted font-semibold" : ""}`}
                aria-current={r.me ? "true" : undefined}>
                <td className="font-pixel py-2">{r.rank <= 3 ? <span aria-hidden="true">{MEDAL[r.rank - 1]} </span> : null}{r.rank}</td>
                <td className="font-mono tracking-wider">
                  <span className="flex items-center gap-2">
                    <Avatar code={r.avatar} handle={r.handle} size={28} className="border" />
                    {r.handle}{r.me ? <span className="font-sans text-sm">({t("leaderboard.you")})</span> : null}
                  </span>
                </td>
                <td className="text-right">{formatNumber(Number(r.points))}</td>
                <td className="hidden text-right sm:table-cell">{r.answered}</td>
                <td className="text-right">{formatPercent(Number(r.accuracy))}</td>
              </tr>
            ))}
          </tbody>
        </table>
        </>
      )}
      <p className="text-sm text-muted">{t("leaderboard.updated")}</p>

      <details className="rounded-2xl border border-line bg-surface p-4">
        <summary className="min-h-11 cursor-pointer content-center font-semibold">{t("leaderboard.how")}</summary>
        <ul className="mt-2 flex list-disc flex-col gap-1 pl-5 text-base">
          <li>{t("leaderboard.howFormula")}</li>
          <li>{t("leaderboard.howExample")}</li>
          <li>{t("leaderboard.howFirst")}</li>
          <li>{t("leaderboard.howReview")}</li>
          <li>{t("leaderboard.howFlagged")}</li>
          <li>{t("leaderboard.howMin")}</li>
          <li>{t("leaderboard.howNames")}</li>
        </ul>
      </details>
    </div>
  );
}
