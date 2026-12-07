"use client";

import { useMemo, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { play } from "@/lib/sfx";
import { Chip, GameShell, useGame } from "./GameShell";

type Part = "wall" | "membrane" | "cytoplasm" | "nucleus" | "vacuole" | "chloroplast" | "mitochondrion";
type CellKind = "plant" | "animal";

/** Where each part's marker sits on the drawing (viewBox 0 0 320 240). */
const MARKERS: Record<CellKind, Partial<Record<Part, [number, number]>>> = {
  plant: { wall: [22, 60], membrane: [36, 200], cytoplasm: [130, 50], nucleus: [250, 70], vacuole: [150, 125], chloroplast: [70, 46], mitochondrion: [250, 170] },
  animal: { membrane: [40, 120], cytoplasm: [240, 150], nucleus: [160, 112], vacuole: [100, 143], mitochondrion: [220, 50] },
};

export function CellExplorer({ back }: { back: string }) {
  const { cue, say, done, complete, t } = useGame("cell-explorer");
  const [kind, setKind] = useState<CellKind>("plant");
  const [labelled, setLabelled] = useState<Set<Part>>(new Set());
  const [pick, setPick] = useState<Part | null>(null);
  const [mode, setMode] = useState<"label" | "jobs">("label");
  const parts = Object.keys(MARKERS[kind]) as Part[];

  const switchKind = (k: CellKind) => { setKind(k); setLabelled(new Set()); setPick(null); setMode("label"); play("bubble"); };

  const place = (target: Part) => {
    if (labelled.has(target)) return;
    if (!pick) { say({ anim: "talk", say: t("games.cell-explorer.pickFirst") }); return; }
    if (pick !== target) {
      say({ anim: "wrong", sound: "wrong", say: t("games.cell-explorer.notThere", { part: t(`games.cell-explorer.parts.${pick}`) }) });
      return;
    }
    const next = new Set(labelled).add(target);
    setLabelled(next);
    setPick(null);
    if (next.size === parts.length) { if (!complete(kind)) say({ anim: "celebrate", sound: "celebrate", say: t("games.cell-explorer.allLabelled") }); }
    else say({ anim: "correct", sound: "correct", say: t(`games.cell-explorer.jobs.${target}`) });
  };

  return (
    <GameShell slug="cell-explorer" cue={cue} done={done} back={back} stage={
            <svg viewBox="0 0 320 240" className="w-full max-lg:max-h-[32dvh]" role="img" aria-label={t(`games.cell-explorer.${kind}Drawing`)}>
              {kind === "plant" ? <PlantCell /> : <AnimalCell />}
              {parts.map((p, i) => {
                const [x, y] = MARKERS[kind][p]!;
                const ok = labelled.has(p);
                return (
                  <g key={p}>
                    <circle cx={x} cy={y} r="11" fill={ok ? "#16a34a" : "#0f172a"} stroke="#fff" strokeWidth="2" />
                    <text x={x} y={y + 4} textAnchor="middle" fontSize="11" fontWeight="700" fill="#fff">{ok ? "✓" : i + 1}</text>
                    {ok ? <text x={x} y={y - 15} textAnchor="middle" fontSize="10" fontWeight="700" fill="currentColor" stroke="var(--c-surface)" strokeWidth="3" paintOrder="stroke">{t(`games.cell-explorer.parts.${p}`)}</text> : null}
                  </g>
                );
              })}
            </svg>
    }>
      <div className="flex gap-2" role="group" aria-label={t("games.cell-explorer.whichCell")}>
        {(["plant", "animal"] as CellKind[]).map((k) => (
          <Chip key={k} selected={kind === k} onClick={() => switchKind(k)}>{t(`games.cell-explorer.${k}`)}</Chip>
        ))}
        <Chip selected={mode === "jobs"} onClick={() => setMode(mode === "jobs" ? "label" : "jobs")}>{t("games.cell-explorer.jobsMode")}</Chip>
      </div>

      {mode === "label" ? (
        <>
          <div className="grid grid-cols-4 gap-1" role="group" aria-label={t("games.cell-explorer.markers")}>
            {parts.map((p, i) => (
              <button key={p} type="button" onClick={() => place(p)} disabled={labelled.has(p)}
                aria-label={t("games.cell-explorer.marker", { n: i + 1 })}
                className={`min-h-11 rounded-lg border-2 font-semibold ${labelled.has(p) ? "border-success text-success" : pick ? "border-brand" : "border-line"}`}>
                {labelled.has(p) ? "✓" : i + 1}
              </button>
            ))}
          </div>
          <fieldset className="flex flex-col gap-2">
            <legend className="mb-1 text-base font-semibold">{t("games.cell-explorer.labels")}</legend>
            <div className="flex flex-wrap gap-2">
              {parts.filter((p) => !labelled.has(p)).map((p) => (
                <Chip key={p} selected={pick === p} onClick={() => setPick(pick === p ? null : p)}>{t(`games.cell-explorer.parts.${p}`)}</Chip>
              ))}
            </div>
          </fieldset>
        </>
      ) : (
        <JobsQuiz kind={kind} parts={parts} onRight={(streak) => {
          if (streak >= 5) { if (!complete("jobs")) say({ anim: "celebrate", sound: "celebrate", say: t("games.cell-explorer.streak", { n: streak }) }); }
          else say({ anim: "correct", sound: "correct", say: t("games.cell-explorer.right") });
        }} onWrong={(part) => say({ anim: "wrong", sound: "wrong", say: t(`games.cell-explorer.jobs.${part}`) })} />
      )}
    </GameShell>
  );
}

/** "Which part does this job?" questions until the player gets 5 right in a row. */
function JobsQuiz({ kind, parts, onRight, onWrong }: {
  kind: CellKind; parts: Part[]; onRight: (streak: number) => void; onWrong: (part: Part) => void;
}) {
  const t = useT();
  const [round, setRound] = useState(0);
  const [streak, setStreak] = useState(0);
  const [answered, setAnswered] = useState<Part | null>(null);
  const target = useMemo(() => parts[(round * 3 + (kind === "plant" ? 1 : 2)) % parts.length], [round, parts, kind]);

  const answer = (p: Part) => {
    if (answered) return;
    setAnswered(p);
    if (p === target) { const s = streak + 1; setStreak(s); onRight(s); }
    else { setStreak(0); onWrong(target); }
  };

  return (
    <div className="flex flex-col gap-3 rounded-2xl border border-line bg-surface p-4">
      <p className="text-sm text-muted">{t("games.cell-explorer.streakNow", { n: streak })}</p>
      <h2 className="text-lg font-semibold">{t(`games.cell-explorer.jobs.${target}`)}</h2>
      <div className="grid grid-cols-2 gap-2">
        {parts.map((p) => (
          <Chip key={p} onClick={() => answer(p)} selected={answered === p}
            disabled={!!answered && p !== answered && p !== target}>
            {answered && p === target ? "✓ " : answered === p ? "✗ " : ""}{t(`games.cell-explorer.parts.${p}`)}
          </Chip>
        ))}
      </div>
      {answered ? <Button onClick={() => { setAnswered(null); setRound(round + 1); }}>{t("games.next")}</Button> : null}
    </div>
  );
}

function PlantCell() {
  return (
    <g>
      <rect x="20" y="20" width="280" height="200" rx="10" fill="#86efac" stroke="#166534" strokeWidth="8" />
      <rect x="32" y="32" width="256" height="176" rx="6" fill="#ecfccb" stroke="#65a30d" strokeWidth="2" />
      <rect x="85" y="70" width="140" height="110" rx="30" fill="#bae6fd" stroke="#0284c7" strokeWidth="2" />
      <circle cx="250" cy="70" r="22" fill="#c4b5fd" stroke="#6d28d9" strokeWidth="2" />
      <circle cx="250" cy="70" r="7" fill="#7c3aed" />
      {[[70, 46], [60, 120], [70, 180], [140, 196], [200, 44], [260, 120]].map(([x, y], i) => (
        <g key={i}><ellipse cx={x} cy={y} rx="14" ry="8" fill="#16a34a" stroke="#14532d" /><line x1={x - 8} y1={y} x2={x + 8} y2={y} stroke="#bbf7d0" /></g>
      ))}
      {[[270, 150], [230, 190]].map(([x, y], i) => (
        <g key={i}><ellipse cx={x} cy={y} rx="13" ry="7" fill="#fb923c" stroke="#9a3412" /><path d={`M${x - 8} ${y} q4 -5 8 0 q4 5 8 0`} fill="none" stroke="#7c2d12" /></g>
      ))}
    </g>
  );
}

function AnimalCell() {
  return (
    <g>
      <path d="M50 120 C40 50 120 20 180 30 C260 40 300 90 285 150 C270 210 180 225 120 210 C60 200 55 170 50 120 Z" fill="#fde2e4" stroke="#be123c" strokeWidth="3" />
      <circle cx="160" cy="112" r="30" fill="#c4b5fd" stroke="#6d28d9" strokeWidth="2" />
      <circle cx="165" cy="108" r="10" fill="#7c3aed" />
      {[[220, 70], [110, 80], [200, 175]].map(([x, y], i) => (
        <g key={i}><ellipse cx={x} cy={y} rx="14" ry="7" fill="#fb923c" stroke="#9a3412" /><path d={`M${x - 8} ${y} q4 -5 8 0 q4 5 8 0`} fill="none" stroke="#7c2d12" /></g>
      ))}
      {[[100, 165, 9], [250, 120, 6]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#bae6fd" stroke="#0284c7" />)}
    </g>
  );
}
