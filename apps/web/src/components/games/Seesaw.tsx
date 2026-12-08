"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, GameShell, useGame } from "./GameShell";

type Load = { w: number; at: number }; // newtons, metres from the pivot (left negative)

/** Each level: loads already on the beam, and the weights the player may place. All have a solution. */
export const LEVELS: { fixed: Load[]; tray: number[] }[] = [
  { fixed: [{ w: 4, at: -2 }], tray: [2, 4, 8] },
  { fixed: [{ w: 6, at: -3 }], tray: [3, 9, 6] },
  { fixed: [{ w: 5, at: -4 }, { w: 2, at: 3 }], tray: [7, 1, 3] },
  { fixed: [{ w: 3, at: -4 }, { w: 3, at: -2 }], tray: [2, 2, 5] },
  { fixed: [{ w: 10, at: -1 }, { w: 1, at: -4 }], tray: [1, 4, 3] },
];
const SLOTS = [-4, -3, -2, -1, 1, 2, 3, 4];

/** Anticlockwise (left) and clockwise (right) moments about the pivot, in N m. */
export function moments(loads: Load[]) {
  let acw = 0, cw = 0;
  for (const l of loads) { if (l.at < 0) acw += l.w * -l.at; else cw += l.w * l.at; }
  return { acw, cw };
}

export function Seesaw({ back }: { back: string }) {
  const { cue, say, done, complete, t } = useGame("seesaw");
  const [level, setLevel] = useState(0);
  const [placed, setPlaced] = useState<(Load & { tray: number })[]>([]);
  const [pick, setPick] = useState<number | null>(null);
  const { fixed, tray } = LEVELS[level];
  const all = [...fixed, ...placed];
  const { acw, cw } = moments(all);
  const balanced = acw === cw && placed.length > 0;
  const tilt = Math.max(-14, Math.min(14, (cw - acw) * 0.8));

  const put = (at: number) => {
    if (pick === null) { say({ anim: "talk", say: t("games.seesaw.pickFirst") }); return; }
    const next = [...placed, { w: tray[pick], at, tray: pick }];
    setPlaced(next);
    setPick(null);
    play("toggle");
    const m = moments([...fixed, ...next]);
    if (m.acw === m.cw) {
      if (!complete(`level${level + 1}`)) say({ anim: "correct", sound: "correct", say: t("games.seesaw.balanced") });
    } else if (next.length === tray.length) {
      say({ anim: "wrong", sound: "wrong", say: t(m.cw > m.acw ? "games.seesaw.tooRight" : "games.seesaw.tooLeft") });
    }
  };
  const lift = (i: number) => { setPlaced(placed.filter((_, j) => j !== i)); play("bubble"); };
  const go = (l: number) => { setLevel(l); setPlaced([]); setPick(null); say({ anim: "wave", say: t("games.seesaw.levelStart", { n: l + 1 }) }); };

  return (
    <GameShell slug="seesaw" cue={cue} done={done} back={back} stage={
      <div>
        <Beam loads={all} tilt={tilt} label={t("games.seesaw.beamLabel", { acw, cw })} />
        <div className="mt-1 grid grid-cols-8 gap-1">
          {SLOTS.map((at) => (
            <button key={at} type="button" onClick={() => put(at)} disabled={balanced}
              aria-label={t("games.seesaw.slot", { d: Math.abs(at), side: t(at < 0 ? "games.seesaw.left" : "games.seesaw.right") })}
              className={`min-h-11 rounded-lg border text-sm font-semibold ${pick !== null && !balanced ? "border-brand bg-[color-mix(in_srgb,var(--c-brand)_10%,var(--c-surface))]" : "border-line"}`}>
              {Math.abs(at)}
            </button>
          ))}
        </div>
        <p className="mt-1 text-center text-base" aria-live="polite">
          {t("games.seesaw.readout", { acw, cw })} {balanced ? <strong>{t("games.seesaw.balancedShort")}</strong> : null}
        </p>
      </div>
    }>
      <div className="flex flex-wrap gap-2" role="group" aria-label={t("games.seesaw.levels")}>
        {LEVELS.map((_, i) => (
          <Chip key={i} selected={level === i} onClick={() => go(i)} label={t("games.seesaw.level", { n: i + 1 })}>
            {done.has(`level${i + 1}`) ? "⭐" : ""} {i + 1}
          </Chip>
        ))}
      </div>


      <fieldset className="flex flex-col gap-2">
        <legend className="mb-1 text-base font-semibold">{t("games.seesaw.tray")}</legend>
        <div className="flex flex-wrap gap-2">
          {tray.map((w, i) => {
            const used = placed.findIndex((p) => p.tray === i);
            return used >= 0 ? (
              <Chip key={i} onClick={() => lift(used)} label={t("games.seesaw.liftOff", { w })}>↩ {w} N</Chip>
            ) : (
              <Chip key={i} selected={pick === i} onClick={() => setPick(pick === i ? null : i)} disabled={balanced}>{w} N</Chip>
            );
          })}
        </div>
      </fieldset>
      <div className="flex gap-2">
        <Button variant="secondary" onClick={() => go(level)} className="flex-1">{t("games.seesaw.restart")}</Button>
        {level + 1 < LEVELS.length ? <Button onClick={() => go(level + 1)} className="flex-1" disabled={!balanced}>{t("games.seesaw.next")}</Button> : null}
      </div>
      <p className="text-sm text-muted">{t("games.seesaw.formula")}</p>
    </GameShell>
  );
}

function Beam({ loads, tilt, label }: { loads: Load[]; tilt: number; label: string }) {
  const X = (at: number) => 170 + at * 36;
  // Stack weights at the same spot.
  const stacks = new Map<number, number[]>();
  for (const l of loads) stacks.set(l.at, [...(stacks.get(l.at) ?? []), l.w]);
  return (
    <svg viewBox="0 0 340 170" className="w-full max-lg:max-h-[26dvh]" role="img" aria-label={label}>
      <path d="M170 128 L150 162 H190 Z" fill="#64748b" />
      <g transform={`rotate(${tilt} 170 124)`} className="transition-transform duration-500">
        <rect x="18" y="118" width="304" height="10" rx="3" fill="#b7814a" stroke="#7c4a1e" />
        {[-4, -3, -2, -1, 0, 1, 2, 3, 4].map((at) => (
          <line key={at} x1={X(at)} y1="118" x2={X(at)} y2="128" stroke="#7c4a1e" />
        ))}
        {[...stacks].map(([at, ws]) => ws.map((w, i) => {
          const h = 14 + w * 1.6;
          const below = ws.slice(0, i).reduce((s, x) => s + 14 + x * 1.6, 0);
          return (
            <g key={`${at}-${i}`}>
              <rect x={X(at) - 14} y={118 - below - h} width="28" height={h} rx="3" fill={at < 0 ? "#2563eb" : "#dc2626"} stroke="#0f172a" />
              <text x={X(at)} y={118 - below - h / 2 + 4} textAnchor="middle" fontSize="10" fontWeight="700" fill="#fff">{w}N</text>
            </g>
          );
        }))}
      </g>
    </svg>
  );
}
