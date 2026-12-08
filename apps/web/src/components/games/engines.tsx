"use client";

import { useMemo, useState } from "react";
import type { GameSlug } from "@/lib/games";
import { play } from "@/lib/sfx";
import { Chip, Choices, GameShell, useGame } from "./GameShell";

/** A stable shuffle (same order on the server and in the browser, so pages hydrate cleanly). */
function shuffled<T>(list: readonly T[], seed: string): T[] {
  let h = 2166136261;
  for (const c of seed) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  const out = [...list];
  for (let i = out.length - 1; i > 0; i--) {
    h = Math.imul(h ^ (h >>> 13), 1274126177);
    const j = Math.abs(h) % (i + 1);
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

type SortRound = { id: string; bins: string[]; items: [item: string, bin: string][] };

/**
 * "Put each item in its group": pick an item, then tap its group. Each round is a challenge.
 * Text: games.<slug>.rounds.<round>, .bins.<bin>, .items.<item>, and optionally .why.<item> (said on a mistake).
 */
export function SortGame({ slug, rounds, back }: { slug: GameSlug; rounds: SortRound[]; back: string }) {
  const { cue, say, done, complete, t } = useGame(slug);
  const [r, setR] = useState(0);
  const [placed, setPlaced] = useState<Record<string, string>>({});
  const [pick, setPick] = useState<string | null>(null);
  const round = rounds[r];
  const order = useMemo(() => shuffled(round.items.map(([i]) => i), round.id), [round]);
  const binOf = useMemo(() => Object.fromEntries(round.items), [round]);
  const why = (item: string) => { const k = `games.${slug}.why.${item}`; const s = t(k); return s === k ? t("games.sort.notThere") : s; };

  const go = (i: number) => { setR(i); setPlaced({}); setPick(null); say({ anim: "talk", say: t(`games.${slug}.rounds.${rounds[i].id}`) }); };
  const drop = (bin: string) => {
    if (!pick) { say({ anim: "talk", say: t("games.sort.pickFirst") }); return; }
    if (binOf[pick] !== bin) { say({ anim: "wrong", sound: "wrong", say: why(pick) }); return; }
    const next = { ...placed, [pick]: bin };
    setPlaced(next); setPick(null);
    if (Object.keys(next).length === round.items.length) { if (!complete(round.id)) say({ anim: "celebrate", sound: "celebrate", say: t("games.sort.allSorted") }); }
    else { play("correct"); say({ anim: "correct", say: t("games.sort.right") }); }
  };

  return (
    <GameShell slug={slug} cue={cue} done={done} back={back} stage={
      <div className={`grid gap-2 ${round.bins.length > 4 ? "grid-cols-2 sm:grid-cols-3" : round.bins.length > 2 ? "grid-cols-2" : "grid-cols-2"}`}>
        {round.bins.map((b) => (
          <button key={b} type="button" onClick={() => drop(b)}
            className={`flex min-h-20 flex-col items-stretch gap-1 rounded-xl border-2 border-dashed p-2 text-left
              ${pick ? "border-brand bg-[color-mix(in_srgb,var(--c-brand)_5%,var(--c-surface))]" : "border-line"} focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand`}>
            <span className="text-sm font-bold">{t(`games.${slug}.bins.${b}`)}</span>
            {Object.entries(placed).filter(([, bin]) => bin === b).map(([i]) => (
              <span key={i} className="rounded-lg bg-[color-mix(in_srgb,var(--c-success)_15%,var(--c-surface))] px-2 py-0.5 text-sm">✓ {t(`games.${slug}.items.${i}`)}</span>
            ))}
          </button>
        ))}
      </div>
    }>
      {rounds.length > 1 ? (
        <Choices label={t("games.sort.round")}>
          {rounds.map((x, i) => <Chip key={x.id} selected={r === i} onClick={() => go(i)}>{done.has(x.id) ? "⭐ " : ""}{t(`games.${slug}.roundNames.${x.id}`)}</Chip>)}
        </Choices>
      ) : null}
      <p className="text-base">{t(`games.${slug}.rounds.${round.id}`)}</p>
      <Choices label={t("games.sort.items")}>
        {order.filter((i) => !placed[i]).map((i) => (
          <Chip key={i} selected={pick === i} onClick={() => setPick(pick === i ? null : i)}>{t(`games.${slug}.items.${i}`)}</Chip>
        ))}
      </Choices>
      <button type="button" onClick={() => go(r)} className="min-h-11 self-start text-base font-medium text-brand-text">↺ {t("games.restart")}</button>
    </GameShell>
  );
}

type SequenceRound = { id: string; steps: string[] };

/**
 * "Put the steps in order": tap the next step each time. Each round is a challenge.
 * Text: games.<slug>.rounds.<round> (instruction), .roundNames.<round>, .steps.<step>, and .facts.<step> (said when placed).
 */
export function SequenceGame({ slug, rounds, back }: { slug: GameSlug; rounds: SequenceRound[]; back: string }) {
  const { cue, say, done, complete, t } = useGame(slug);
  const [r, setR] = useState(0);
  const [count, setCount] = useState(0);
  const round = rounds[r];
  const order = useMemo(() => shuffled(round.steps, round.id), [round]);
  const fact = (s: string) => { const k = `games.${slug}.facts.${s}`; const v = t(k); return v === k ? t("games.sort.right") : v; };

  const go = (i: number) => { setR(i); setCount(0); say({ anim: "talk", say: t(`games.${slug}.rounds.${rounds[i].id}`) }); };
  const choose = (s: string) => {
    if (round.steps[count] !== s) { say({ anim: "wrong", sound: "wrong", say: t("games.sequence.notNext") }); return; }
    const n = count + 1;
    setCount(n);
    if (n === round.steps.length) { if (!complete(round.id)) say({ anim: "celebrate", sound: "celebrate", say: t("games.sequence.allDone") }); }
    else { play("correct"); say({ anim: "correct", say: fact(s) }); }
  };

  return (
    <GameShell slug={slug} cue={cue} done={done} back={back} stage={
      <ol className="flex flex-wrap items-center justify-center gap-1.5" aria-label={t(`games.${slug}.roundNames.${round.id}`)}>
        {round.steps.map((s, i) => (
          <li key={s} className="flex items-center gap-1.5">
            <span className={`rounded-xl border-2 px-2.5 py-1.5 text-sm font-semibold ${i < count ? "border-success bg-[color-mix(in_srgb,var(--c-success)_15%,var(--c-surface))]" : "border-dashed border-line text-muted"}`}>
              {i < count ? t(`games.${slug}.steps.${s}`) : i + 1}
            </span>
            {i + 1 < round.steps.length ? <span aria-hidden="true" className="text-muted">→</span> : null}
          </li>
        ))}
      </ol>
    }>
      {rounds.length > 1 ? (
        <Choices label={t("games.sort.round")}>
          {rounds.map((x, i) => <Chip key={x.id} selected={r === i} onClick={() => go(i)}>{done.has(x.id) ? "⭐ " : ""}{t(`games.${slug}.roundNames.${x.id}`)}</Chip>)}
        </Choices>
      ) : null}
      <p className="text-base">{t(`games.${slug}.rounds.${round.id}`)}</p>
      <Choices label={t("games.sequence.next")}>
        {order.filter((s) => round.steps.indexOf(s) >= count).map((s) => (
          <Chip key={s} onClick={() => choose(s)}>{t(`games.${slug}.steps.${s}`)}</Chip>
        ))}
      </Choices>
      <button type="button" onClick={() => go(r)} className="min-h-11 self-start text-base font-medium text-brand-text">↺ {t("games.restart")}</button>
    </GameShell>
  );
}
