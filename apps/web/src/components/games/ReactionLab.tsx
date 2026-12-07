"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, GameShell, useGame } from "./GameShell";

/** What goes in the tube first, and its colour. */
const LIQUIDS = {
  hcl: "#dff1ff", cuso4: "#3d8bfd", znso4: "#e8f4ff", h2o2: "#eef9ff", water: "#d7ecff", agno3: "#f1f5f9", naoh: "#7c3aed",
} as const;
type Liquid = keyof typeof LIQUIDS;
/** What is added, and how it is drawn in the tube. */
const ADDS = {
  mg: "ribbon", zn: "granules", fe: "filings", cu: "turnings", caco3: "chips", na2co3: "powder", mno2: "powder",
  nh4no3: "crystals", nacl: "liquid", hcl: "liquid", naoh: "liquid",
} as const;
type Add = keyof typeof ADDS;
const SOLID_COLOUR: Record<string, string> = { mg: "#c0c6cf", zn: "#9aa3ad", fe: "#4b4f55", cu: "#c0753a", caco3: "#f2efe8",
  na2co3: "#ffffff", mno2: "#2b2b2b", nh4no3: "#f8fafc" };

type Gas = "h2" | "co2" | "o2";
type Result = {
  eq: string; gas?: Gas; fizz?: 1 | 2 | 3; dT?: number; colour?: string; ppt?: string; deposit?: boolean;
  dissolves?: boolean; kind: "gas" | "neutralise" | "displace" | "precipitate" | "endothermic" | "none";
};

/** Reactions met in the O/L syllabus. Any other pair: no visible change. */
const REACTIONS: Partial<Record<`${Liquid}|${Add}`, Result>> = {
  "hcl|mg": { eq: "Mg + 2HCl → MgCl₂ + H₂", gas: "h2", fizz: 3, dT: 8, dissolves: true, kind: "gas" },
  "hcl|zn": { eq: "Zn + 2HCl → ZnCl₂ + H₂", gas: "h2", fizz: 2, dT: 3, kind: "gas" },
  "hcl|fe": { eq: "Fe + 2HCl → FeCl₂ + H₂", gas: "h2", fizz: 1, dT: 2, colour: "#cfe8c0", kind: "gas" },
  "hcl|caco3": { eq: "CaCO₃ + 2HCl → CaCl₂ + H₂O + CO₂", gas: "co2", fizz: 2, dT: 1, kind: "gas" },
  "hcl|na2co3": { eq: "Na₂CO₃ + 2HCl → 2NaCl + H₂O + CO₂", gas: "co2", fizz: 3, dT: 1, dissolves: true, kind: "gas" },
  "h2o2|mno2": { eq: "2H₂O₂ → 2H₂O + O₂  (MnO₂ is a catalyst)", gas: "o2", fizz: 3, dT: 4, kind: "gas" },
  "naoh|hcl": { eq: "NaOH + HCl → NaCl + H₂O", dT: 6, colour: "#22c55e", kind: "neutralise" },
  "cuso4|zn": { eq: "Zn + CuSO₄ → ZnSO₄ + Cu", dT: 4, colour: "#e8f4ff", deposit: true, kind: "displace" },
  "cuso4|mg": { eq: "Mg + CuSO₄ → MgSO₄ + Cu", dT: 7, colour: "#eef6ff", deposit: true, kind: "displace" },
  "cuso4|fe": { eq: "Fe + CuSO₄ → FeSO₄ + Cu", dT: 3, colour: "#cfe8c0", deposit: true, kind: "displace" },
  "cuso4|naoh": { eq: "CuSO₄ + 2NaOH → Cu(OH)₂ + Na₂SO₄", ppt: "#2563eb", colour: "#bcd7ff", kind: "precipitate" },
  "agno3|nacl": { eq: "AgNO₃ + NaCl → AgCl + NaNO₃", ppt: "#ffffff", kind: "precipitate" },
  "water|nh4no3": { eq: "NH₄NO₃(s) → NH₄⁺(aq) + NO₃⁻(aq)  (takes in heat)", dT: -8, dissolves: true, kind: "endothermic" },
};

type Test = "lighted" | "glowing" | "limewater";
/** What each gas test shows, and which test identifies which gas. */
const TEST_RESULT: Record<Gas, Record<Test, string>> = {
  h2: { lighted: "pop", glowing: "nothing", limewater: "clear" },
  co2: { lighted: "out", glowing: "out", limewater: "milky" },
  o2: { lighted: "brighter", glowing: "relights", limewater: "clear" },
};
const IDENTIFIES: Record<Gas, [Test, string]> = { h2: ["lighted", "pop"], co2: ["limewater", "milky"], o2: ["glowing", "relight"] };

export function ReactionLab({ back }: { back: string }) {
  const { cue, say, done, complete, t } = useGame("reaction-lab");
  const [liquid, setLiquid] = useState<Liquid | null>(null);
  const [add, setAdd] = useState<Add | null>(null);
  const [result, setResult] = useState<Result | null>(null);
  const [added, setAdded] = useState<Add | null>(null);
  const [test, setTest] = useState<{ name: Test; shows: string } | null>(null);

  const fill = (l: Liquid) => { setLiquid(l); setResult(null); setAdded(null); setTest(null); play("bubble"); };
  const reset = () => { setLiquid(null); setAdd(null); setResult(null); setAdded(null); setTest(null); };

  const mix = () => {
    if (!liquid || !add || added) return;
    const r = REACTIONS[`${liquid}|${add}`] ?? { eq: "", kind: "none" as const };
    setAdded(add);
    setResult(r);
    if (r.kind === "none") { say({ anim: "nod", sound: "bubble", say: t("games.reaction-lab.see.none") }); return; }
    say({ anim: "idea", sound: "bloop", say: t(`games.reaction-lab.see.${r.kind}`) });
    if (r.kind === "precipitate") complete("precipitate");
    if (r.kind === "displace") complete("displace");
    if (r.kind === "endothermic") complete("cold");
    if (r.kind === "neutralise") complete("neutralise");
  };

  const doTest = (name: Test) => {
    if (!result?.gas) return;
    const shows = TEST_RESULT[result.gas][name];
    setTest({ name, shows });
    const [right, challenge] = IDENTIFIES[result.gas];
    if (name === right) { if (!complete(challenge)) say({ anim: "correct", sound: "correct", say: t(`games.reaction-lab.test.${shows}`) }); }
    else say({ anim: "think", sound: "poke", say: t(`games.reaction-lab.test.${shows}`) });
  };

  const temp = 25 + (result?.dT ?? 0);
  const colour = result?.colour ?? (liquid ? LIQUIDS[liquid] : "transparent");
  const solid = added && ADDS[added] !== "liquid" && !result?.dissolves ? added : null;

  return (
    <GameShell slug="reaction-lab" cue={cue} done={done} back={back} stage={
      <div className="flex flex-col items-center gap-2">
        <div className="flex items-end justify-center gap-6">
          <TestTube colour={colour} filled={!!liquid} fizz={result?.fizz ?? 0} ppt={result?.ppt} solid={solid} deposit={!!result?.deposit}
            milky={test?.shows === "milky"} label={t("games.reaction-lab.tubeLabel")} />
          <Thermometer temp={temp} label={t("games.reaction-lab.temp", { t: temp })} />
        </div>
        <div aria-live="polite" className="min-h-6 text-center text-sm lg:text-base">
          {result && result.kind !== "none" ? <p className="font-mono font-semibold">{result.eq}</p> : null}
          {result ? <p>{t(`games.reaction-lab.observe.${result.kind}`)}{result.dT ? ` ${t(result.dT > 0 ? "games.reaction-lab.warmer" : "games.reaction-lab.colder", { n: Math.abs(result.dT) })}` : ""}</p> : null}
          {test ? <p className="font-semibold">{t(`games.reaction-lab.test.${test.shows}`)}</p> : null}
        </div>
      </div>
    }>

      <fieldset className="flex flex-col gap-2">
        <legend className="mb-1 text-base font-semibold">1. {t("games.reaction-lab.pickLiquid")}</legend>
        <div className="flex flex-wrap gap-2">
          {(Object.keys(LIQUIDS) as Liquid[]).map((l) => (
            <Chip key={l} selected={liquid === l} onClick={() => fill(l)}>{t(`games.reaction-lab.liquid.${l}`)}</Chip>
          ))}
        </div>
      </fieldset>
      <fieldset className="flex flex-col gap-2" disabled={!liquid}>
        <legend className="mb-1 text-base font-semibold">2. {t("games.reaction-lab.pickAdd")}</legend>
        <div className="flex flex-wrap gap-2">
          {(Object.keys(ADDS) as Add[]).map((a) => (
            <Chip key={a} selected={add === a} disabled={!liquid || !!added} onClick={() => setAdd(a)}>{t(`games.reaction-lab.add.${a}`)}</Chip>
          ))}
        </div>
      </fieldset>
      <div className="flex gap-2">
        <Button onClick={mix} disabled={!liquid || !add || !!added} className="flex-1">{t("games.reaction-lab.mix")}</Button>
        <Button variant="secondary" onClick={reset}>{t("games.reaction-lab.clean")}</Button>
      </div>

      {result?.gas ? (
        <fieldset className="flex flex-col gap-2 rounded-2xl border-2 border-dashed border-line p-3">
          <legend className="px-1 text-base font-semibold">3. {t("games.reaction-lab.testGas")}</legend>
          <div className="flex flex-wrap gap-2">
            {(["lighted", "glowing", "limewater"] as Test[]).map((x) => (
              <Chip key={x} selected={test?.name === x} onClick={() => doTest(x)}>{t(`games.reaction-lab.tests.${x}`)}</Chip>
            ))}
          </div>
        </fieldset>
      ) : null}
    </GameShell>
  );
}

function TestTube({ colour, filled, fizz, ppt, solid, deposit, milky, label }: {
  colour: string; filled: boolean; fizz: number; ppt?: string; solid: Add | null; deposit: boolean; milky: boolean; label: string;
}) {
  const bubbles = Array.from({ length: fizz * 6 }, (_, i) => i);
  return (
    <svg viewBox="0 0 100 240" className="h-[min(30dvh,250px)] w-auto overflow-visible" role="img" aria-label={label}>
      <defs><clipPath id="tube"><path d="M30 10 V200 a20 20 0 0 0 40 0 V10 Z" /></clipPath></defs>
      <g clipPath="url(#tube)">
        {filled ? <rect x="0" y="80" width="100" height="160" fill={milky ? "#f8fafc" : colour} className="transition-[fill] duration-1000" /> : null}
        {ppt ? Array.from({ length: 40 }, (_, i) => (
          <rect key={i} x={32 + ((i * 37) % 36)} y={196 + ((i * 13) % 20)} width="3" height="3" fill={ppt} stroke="#94a3b8" strokeWidth="0.3" className="lab-ppt" style={{ animationDelay: `${(i % 8) * 0.12}s` }} />
        )) : null}
        {solid ? <Solid kind={solid} deposit={deposit} /> : null}
        {bubbles.map((i) => (
          <circle key={i} cx={36 + ((i * 23) % 28)} cy={205} r={1.5 + (i % 3)} fill="none" stroke="#fff" strokeWidth="1.2" opacity="0.9"
            className="lab-bubble" style={{ animationDelay: `${(i * 0.17) % 1.4}s`, animationDuration: `${1.6 - fizz * 0.3}s` }} />
        ))}
      </g>
      <path d="M30 10 V200 a20 20 0 0 0 40 0 V10" fill="none" stroke="currentColor" strokeWidth="3" />
      <path d="M24 10 H76" stroke="currentColor" strokeWidth="4" strokeLinecap="round" />
    </svg>
  );
}

function Solid({ kind, deposit }: { kind: Add; deposit: boolean }) {
  const fill = SOLID_COLOUR[kind] ?? "#ccc";
  const edge = deposit ? "#8b4513" : "#475569";
  const style = ADDS[kind];
  if (style === "ribbon") return <rect x="38" y="176" width="24" height="30" rx="2" fill={fill} stroke={edge} strokeWidth={deposit ? 4 : 1} transform="rotate(-12 50 190)" />;
  if (style === "powder" || style === "crystals") return <path d="M32 214 q18 -14 36 0 V230 H32 Z" fill={fill} stroke={edge} strokeWidth="1" />;
  return (
    <g>{[0, 1, 2, 3, 4].map((i) => (
      <rect key={i} x={34 + i * 6} y={206 + (i % 2) * 6} width={style === "filings" ? 4 : 8} height={style === "filings" ? 3 : 7} rx="1"
        fill={deposit ? "#a0522d" : fill} stroke={edge} strokeWidth="1" />
    ))}</g>
  );
}

function Thermometer({ temp, label }: { temp: number; label: string }) {
  const h = Math.max(8, Math.min(150, (temp - 5) * 4));
  const hot = temp > 27, cold = temp < 23;
  return (
    <figure className="flex flex-col items-center gap-1">
      <svg viewBox="0 0 30 200" className="h-[min(24dvh,200px)] w-auto" aria-hidden="true">
        <rect x="10" y="10" width="10" height="165" rx="5" fill="none" stroke="currentColor" strokeWidth="2" />
        <rect x="12.5" y={175 - h} width="5" height={h} fill={hot ? "#dc2626" : cold ? "#2563eb" : "#ef4444"} className="transition-all duration-1000" />
        <circle cx="15" cy="182" r="10" fill={hot ? "#dc2626" : cold ? "#2563eb" : "#ef4444"} stroke="currentColor" strokeWidth="2" />
      </svg>
      <figcaption className="text-sm font-semibold">{label}</figcaption>
    </figure>
  );
}
