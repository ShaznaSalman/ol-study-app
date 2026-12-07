"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, Choices, GameShell, Readouts, Slider, useGame } from "./GameShell";

type P = { back: string };
const r2 = (x: number) => Math.round(x * 100) / 100;

/* ---------- Mole Machine (G10 C07): mass, moles and particles ---------- */

const SUBSTANCES = {
  water: { formula: "H₂O", parts: [["H", 2, 1], ["O", 1, 16]] },
  co2: { formula: "CO₂", parts: [["C", 1, 12], ["O", 2, 16]] },
  mg: { formula: "Mg", parts: [["Mg", 1, 24]] },
  nacl: { formula: "NaCl", parts: [["Na", 1, 23], ["Cl", 1, 35.5]] },
  o2: { formula: "O₂", parts: [["O", 2, 16]] },
} as const;
type Substance = keyof typeof SUBSTANCES;

export const molarMass = (s: Substance) => SUBSTANCES[s].parts.reduce((m, [, n, a]) => m + n * a, 0);

const TASKS: { id: string; s: Substance; mol: number }[] = [
  { id: "water1", s: "water", mol: 1 }, { id: "co2half", s: "co2", mol: 0.5 }, { id: "mg2", s: "mg", mol: 2 }, { id: "nacl1", s: "nacl", mol: 1 },
];

export function MoleMachine({ back }: P) {
  const { cue, say, done, complete, t } = useGame("mole-machine");
  const [task, setTask] = useState(0);
  const [mass, setMass] = useState(10);
  const goal = TASKS[task];
  const M = molarMass(goal.s);
  const mol = mass / M;

  const weigh = () => {
    play("bloop");
    if (Math.abs(mol - goal.mol) < 1e-9) {
      if (!complete(goal.id)) say({ anim: "correct", sound: "correct", say: t("games.mole-machine.exact") });
      if (task + 1 < TASKS.length) setTask(task + 1);
      return;
    }
    say({ anim: "wrong", sound: "wrong", say: t(mol < goal.mol ? "games.mole-machine.more" : "games.mole-machine.less", { n: r2(mol) }) });
  };
  const sum = SUBSTANCES[goal.s].parts.map(([el, n, a]) => (n > 1 ? `${n}×${a}` : `${a}`) + ` (${el})`).join(" + ");
  const dots = Math.min(40, Math.round(mol * 12));

  return (
    <GameShell slug="mole-machine" cue={cue} done={done} back={back} stage={
      <svg viewBox="0 0 320 190" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.mole-machine.scale", { m: mass, n: r2(mol) })}>
        <rect x="70" y="150" width="180" height="22" rx="6" fill="#475569" />
        <rect x="95" y="138" width="130" height="12" fill="#94a3b8" />
        <rect x="110" y="156" width="100" height="12" rx="2" fill="#0f172a" />
        <text x="160" y="166" fontSize="11" textAnchor="middle" fill="#4ade80" fontFamily="monospace">{mass.toFixed(1)} g</text>
        {Array.from({ length: dots }, (_, k) => <circle key={k} cx={110 + (k % 10) * 11} cy={130 - Math.floor(k / 10) * 11} r="5" fill={goal.s === "mg" ? "#cbd5e1" : goal.s === "nacl" ? "#f8fafc" : "#60a5fa"} stroke="#334155" />)}
        <text x="160" y="24" fontSize="14" textAnchor="middle" fontWeight="700" fill="currentColor">{SUBSTANCES[goal.s].formula}</text>
        <text x="160" y="42" fontSize="10" textAnchor="middle" fill="currentColor">{t("games.mole-machine.particles", { n: (mol * 6.02).toFixed(2) })}</text>
      </svg>
    }>
      <p className="rounded-xl bg-surface-muted px-3 py-2 text-base font-semibold">{t("games.mole-machine.task", { n: goal.mol, f: SUBSTANCES[goal.s].formula })}</p>
      <Readouts rows={[[t("games.mole-machine.molar"), `${sum} = ${M} g/mol`], [t("games.mole-machine.moles"), `${r2(mol)} mol`]]} />
      <Slider label={t("games.mole-machine.mass", { m: mass })} value={mass} min={0} max={120} step={0.5} onChange={setMass} />
      <div className="flex flex-wrap gap-2">
        {[-10, -1, -0.5, 0.5, 1, 10].map((d) => <Chip key={d} onClick={() => setMass(Math.min(120, Math.max(0, r2(mass + d))))}>{d > 0 ? "+" : "−"}{Math.abs(d)} g</Chip>)}
      </div>
      <Button onClick={weigh}>{t("games.mole-machine.weigh")}</Button>
      <Choices label={t("games.mole-machine.tasks")}>
        {TASKS.map((x, i) => <Chip key={x.id} selected={task === i} onClick={() => setTask(i)}>{done.has(x.id) ? "⭐ " : ""}{x.mol} mol {SUBSTANCES[x.s].formula}</Chip>)}
      </Choices>
      <p className="text-sm text-muted">{t("games.mole-machine.formula")}</p>
    </GameShell>
  );
}

/* ---------- Carbon Chains (G11 C14): alkanes, alkenes and the bromine test ---------- */

const STEMS = ["meth", "eth", "prop", "but"] as const;

/** Name and formula of a straight-chain alkane or alkene (the double bond starts at carbon 1). */
export function hydrocarbon(c: number, double: boolean) {
  if (double && c < 2) return null;
  const h = double ? 2 * c : 2 * c + 2;
  const sub = (n: number) => String(n).split("").map((d) => "₀₁₂₃₄₅₆₇₈₉"[+d]).join("");
  return { name: `${STEMS[c - 1]}${double ? "ene" : "ane"}`, formula: `C${c > 1 ? sub(c) : ""}H${sub(h)}`, h };
}

const TARGETS = ["methane", "ethene", "propane", "butene"];

export function CarbonChains({ back }: P) {
  const { cue, say, done, complete, t } = useGame("carbon-chains");
  const [c, setC] = useState(1);
  const [double, setDouble] = useState(false);
  const [bromine, setBromine] = useState<"none" | "orange" | "clear">("none");
  const hc = hydrocarbon(c, double);

  const build = () => {
    play("bubble"); setBromine("none");
    if (!hc) { say({ anim: "wrong", sound: "wrong", say: t("games.carbon-chains.needTwo") }); return; }
    if (TARGETS.includes(hc.name) && complete(hc.name)) return;
    say({ anim: "correct", say: t("games.carbon-chains.built", { name: t(`games.carbon-chains.names.${hc.name}`), f: hc.formula }) });
  };
  const addBromine = () => {
    if (!hc) return;
    play("bloop");
    setBromine(double ? "clear" : "orange");
    if (double) { if (!complete("bromine")) say({ anim: "correct", sound: "correct", say: t("games.carbon-chains.decolour") }); }
    else say({ anim: "nod", say: t("games.carbon-chains.stays") });
  };

  // structure: carbons along a row, hydrogens filling the rest of each carbon's four bonds
  const X = (k: number) => 160 - ((c - 1) * 56) / 2 + k * 56;
  const bondsTo = (k: number) => (k > 0 ? (double && k === 1 ? 2 : 1) : 0) + (k < c - 1 ? (double && k === 0 ? 2 : 1) : 0);
  const Hs = (k: number) => {
    const free = 4 - bondsTo(k), out: [number, number][] = [];
    const spots: [number, number][] = [[0, -38], [0, 38], ...(k === 0 ? [[-38, 0] as [number, number]] : []), ...(k === c - 1 ? [[38, 0] as [number, number]] : [])];
    for (const s of spots) if (out.length < free) out.push(s);
    return out;
  };
  return (
    <GameShell slug="carbon-chains" cue={cue} done={done} back={back} stage={
      <div className="flex items-center gap-3">
        <svg viewBox="0 0 320 160" className="min-w-0 flex-1 max-lg:max-h-[28dvh]" role="img" aria-label={hc ? `${t(`games.carbon-chains.names.${hc.name}`)} ${hc.formula}` : t("games.carbon-chains.needTwo")}>
          {Array.from({ length: c }, (_, k) => (
            <g key={k}>
              {k < c - 1 ? (double && k === 0
                ? <><line x1={X(k)} y1="76" x2={X(k + 1)} y2="76" stroke="currentColor" strokeWidth="3" /><line x1={X(k)} y1="84" x2={X(k + 1)} y2="84" stroke="currentColor" strokeWidth="3" /></>
                : <line x1={X(k)} y1="80" x2={X(k + 1)} y2="80" stroke="currentColor" strokeWidth="3" />) : null}
              {Hs(k).map(([dx, dy], j) => (
                <g key={j}><line x1={X(k)} y1="80" x2={X(k) + dx} y2={80 + dy} stroke="currentColor" strokeWidth="2" />
                  <circle cx={X(k) + dx} cy={80 + dy} r="9" fill="#f8fafc" stroke="#334155" /><text x={X(k) + dx} y={84 + dy} fontSize="10" textAnchor="middle" fill="#0f172a">H</text></g>
              ))}
              <circle cx={X(k)} cy="80" r="14" fill="#1f2937" /><text x={X(k)} y="85" fontSize="13" textAnchor="middle" fill="#fff" fontWeight="700">C</text>
            </g>
          ))}
        </svg>
        <svg viewBox="0 0 40 100" className="h-28 w-auto shrink-0" aria-hidden="true">
          <path d="M8 4 v80 a12 12 0 0 0 24 0 v-80" fill="none" stroke="currentColor" strokeWidth="2" />
          {bromine !== "none" ? <path d="M10 40 v44 a10 10 0 0 0 20 0 v-44 z" fill={bromine === "orange" ? "#ea580c" : "#e0f2fe"} className="transition-colors duration-700" /> : null}
        </svg>
      </div>
    }>
      <Readouts rows={[[t("games.carbon-chains.name"), hc ? t(`games.carbon-chains.names.${hc.name}`) : "–"], [t("games.carbon-chains.formulaLabel"), hc?.formula ?? "–"], [t("games.carbon-chains.family"), t(double ? "games.carbon-chains.alkene" : "games.carbon-chains.alkane")]]} />
      <Slider label={t("games.carbon-chains.carbons", { n: c })} value={c} min={1} max={4} onChange={(v) => { setC(v); setBromine("none"); }} />
      <Choices label={t("games.carbon-chains.bond")}>
        <Chip selected={!double} onClick={() => { setDouble(false); setBromine("none"); }}>C–C</Chip>
        <Chip selected={double} onClick={() => { setDouble(true); setBromine("none"); }}>C=C</Chip>
      </Choices>
      <div className="flex flex-wrap gap-2">
        <Button onClick={build}>{t("games.carbon-chains.build")}</Button>
        <Button variant="secondary" onClick={addBromine} disabled={!hc}>{t("games.carbon-chains.bromineTest")}</Button>
      </div>
      <p className="text-sm text-muted">{t("games.carbon-chains.rule")}</p>
    </GameShell>
  );
}
