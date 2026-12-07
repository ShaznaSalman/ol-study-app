"use client";

import { useEffect, useRef, useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, Choices, GameShell, Readouts, Slider, useGame } from "./GameShell";

type P = { back: string };
const G = 10;
const r2 = (x: number) => Math.round(x * 100) / 100;

/** True while the user asks for less motion (games then jump straight to the end state). */
function useReduced() {
  const [r, setR] = useState(false);
  useEffect(() => { setR(!!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches); }, []);
  return r;
}

/* ---------- Pressure Tank (G10 C15): p = hρg and the hydraulic press ---------- */

const LIQUIDS = { water: 1000, oil: 800, saltWater: 1030, mercury: 13600 } as const;
type LiquidName = keyof typeof LIQUIDS;

export function PressureTank({ back }: P) {
  const { cue, say, done, complete, t } = useGame("pressure-tank");
  const [mode, setMode] = useState<"tank" | "press">("tank");
  const [liquid, setLiquid] = useState<LiquidName>("water");
  const [depth, setDepth] = useState(1);
  const [f1, setF1] = useState(100);
  const [a1, setA1] = useState(0.01);
  const [a2, setA2] = useState(0.5);
  const p = depth * LIQUIDS[liquid] * G;
  const f2 = (f1 / a1) * a2;
  const lifts = f2 >= 10000;

  const measure = () => {
    play("bloop");
    if (liquid === "water" && depth === 2 && complete("deep")) return;
    if (liquid === "mercury" && complete("mercury")) return;
    say({ anim: "talk", say: t("games.pressure-tank.reading", { p: Math.round(p) }) });
  };
  const pressDown = () => {
    play("poke");
    if (lifts) { if (!complete("press")) say({ anim: "correct", sound: "correct", say: t("games.pressure-tank.lifted", { f: Math.round(f2) }) }); }
    else say({ anim: "wrong", sound: "wrong", say: t("games.pressure-tank.tooSmall", { f: Math.round(f2) }) });
  };

  const colour = { water: "#60a5fa", oil: "#facc15", saltWater: "#38bdf8", mercury: "#94a3b8" }[liquid];
  return (
    <GameShell slug="pressure-tank" cue={cue} done={done} back={back} stage={mode === "tank" ? (
      <svg viewBox="0 0 320 220" className="w-full max-lg:max-h-[32dvh]" role="img" aria-label={t("games.pressure-tank.tankLabel", { p: Math.round(p) })}>
        <rect x="40" y="20" width="130" height="190" fill={colour} fillOpacity="0.6" stroke="currentColor" strokeWidth="3" />
        {[0.5, 1.5, 2.5].map((h) => {
          const y = 20 + h * 63, reach = Math.sqrt(h * LIQUIDS[liquid] / 1000) * 70;
          return <path key={h} d={`M170 ${y} q ${reach * 0.6} 0 ${reach} ${210 - y}`} fill="none" stroke={colour} strokeWidth="4" strokeLinecap="round" />;
        })}
        {[0, 1, 2, 3].map((m) => <text key={m} x="30" y={20 + m * 63 + 4} fontSize="10" textAnchor="end" fill="currentColor">{m} m</text>)}
        <g transform={`translate(105 ${20 + depth * 63})`}><circle r="8" fill="#ef4444" stroke="#fff" strokeWidth="2" /><line x1="0" y1="-8" x2="0" y2={-depth * 63} stroke="#ef4444" strokeWidth="2" /></g>
      </svg>
    ) : (
      <svg viewBox="0 0 320 200" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.pressure-tank.pressLabel", { f: Math.round(f2) })}>
        <path d={`M40 ${lifts ? 110 : 90} h${20 + a1 * 2000} M${150} ${lifts ? 80 : 110} h${40 + a2 * 200}`} stroke="#334155" strokeWidth="10" />
        <rect x="30" y="120" width={260} height="60" fill="#fbbf24" fillOpacity="0.5" stroke="currentColor" strokeWidth="2" />
        <text x="50" y={lifts ? 100 : 80} fontSize="11" fill="currentColor">{f1} N ↓</text>
        <text x="200" y={lifts ? 66 : 96} fontSize="22">🚗</text>
        <text x="200" y="196" fontSize="11" fill="currentColor">{Math.round(f2)} N ↑</text>
      </svg>
    )}>
      <Choices label={t("games.pressure-tank.mode")}>
        <Chip selected={mode === "tank"} onClick={() => setMode("tank")}>{t("games.pressure-tank.modes.tank")}</Chip>
        <Chip selected={mode === "press"} onClick={() => setMode("press")}>{t("games.pressure-tank.modes.press")}</Chip>
      </Choices>
      {mode === "tank" ? (
        <>
          <Readouts rows={[[t("games.pressure-tank.pressure"), `${Math.round(p).toLocaleString()} Pa`], [t("games.pressure-tank.density"), `${LIQUIDS[liquid]} kg/m³`]]} />
          <Choices label={t("games.pressure-tank.liquid")}>
            {(Object.keys(LIQUIDS) as LiquidName[]).map((l) => <Chip key={l} selected={liquid === l} onClick={() => setLiquid(l)}>{t(`games.pressure-tank.liquids.${l}`)}</Chip>)}
          </Choices>
          <Slider label={t("games.pressure-tank.depth", { h: depth })} value={depth} min={0.5} max={3} step={0.5} onChange={setDepth} />
          <Button onClick={measure}>{t("games.pressure-tank.measure")}</Button>
          <p className="text-sm text-muted">{t("games.pressure-tank.formula")}</p>
        </>
      ) : (
        <>
          <Readouts rows={[[t("games.pressure-tank.pressure"), `${Math.round(f1 / a1).toLocaleString()} Pa`], [t("games.pressure-tank.bigForce"), `${Math.round(f2).toLocaleString()} N`]]} />
          <Slider label={t("games.pressure-tank.f1", { f: f1 })} value={f1} min={50} max={500} step={50} onChange={setF1} />
          <Slider label={t("games.pressure-tank.a1", { a: a1 })} value={a1} min={0.01} max={0.05} step={0.01} onChange={setA1} />
          <Slider label={t("games.pressure-tank.a2", { a: a2 })} value={a2} min={0.1} max={1} step={0.1} onChange={(v) => setA2(r2(v))} />
          <Button onClick={pressDown}>{t("games.pressure-tank.push")}</Button>
          <p className="text-sm text-muted">{t("games.pressure-tank.pressFormula")}</p>
        </>
      )}
    </GameShell>
  );
}

/* ---------- Energy Swing (G10 C18): PE ↔ KE, work and power ---------- */

export function EnergySwing({ back }: P) {
  const { cue, say, done, complete, t } = useGame("energy-swing");
  const reduced = useReduced();
  const [mode, setMode] = useState<"swing" | "lift">("swing");
  const [h, setH] = useState(3);
  const [friction, setFriction] = useState(false);
  const [phase, setPhase] = useState(0);
  const [running, setRunning] = useState(false);
  const [mass, setMass] = useState(20);
  const [height, setHeight] = useState(2);
  const [time, setTime] = useState(4);
  const raf = useRef(0);
  const m = 1;
  useEffect(() => () => cancelAnimationFrame(raf.current), []);

  // phase 0..1: released at the left top (0), bottom (0.5), right side (1)
  const lost = friction ? 0.3 * phase : 0;
  const total = m * G * h * (1 - lost);
  const angle = Math.PI * phase;
  const hereH = h * (1 - Math.sin(angle)) * (1 - lost) + (friction ? 0 : 0);
  const pe = Math.min(total, m * G * hereH), ke = Math.max(0, total - pe);
  const vBottom = Math.sqrt(2 * G * h);

  const release = () => {
    setRunning(true); play("poke");
    const start = performance.now();
    const tick = (now: number) => {
      const ph = reduced ? 1 : Math.min(1, (now - start) / 2200);
      setPhase(ph);
      if (ph < 1) raf.current = requestAnimationFrame(tick);
      else {
        setRunning(false);
        if (!friction && complete("conserve")) return;
        if (Math.abs(vBottom - 10) < 0.01 && complete("speed")) return;
        say({ anim: "correct", sound: "correct", say: t(friction ? "games.energy-swing.lost" : "games.energy-swing.kept", { v: r2(vBottom) }) });
      }
    };
    raf.current = requestAnimationFrame(tick);
  };
  const work = mass * G * height, power = work / time;
  const lift = () => {
    play("poke");
    if (Math.abs(power - 100) < 1e-9) { if (!complete("power")) say({ anim: "correct", sound: "correct", say: t("games.energy-swing.powerIs", { p: r2(power) }) }); }
    else say({ anim: "talk", say: t("games.energy-swing.powerIs", { p: r2(power) }) });
  };

  const bx = 160 - Math.cos(angle) * 120, by = 40 + (1 - Math.sin(angle)) * 0 + Math.sin(angle) * 130;
  return (
    <GameShell slug="energy-swing" cue={cue} done={done} back={back} stage={mode === "swing" ? (
      <div className="flex items-end gap-3">
        <svg viewBox="0 0 320 190" className="min-w-0 flex-1 max-lg:max-h-[30dvh]" role="img" aria-label={t("games.energy-swing.swingLabel", { pe: Math.round(pe), ke: Math.round(ke) })}>
          <path d="M40 40 A120 130 0 0 0 280 40" fill="none" stroke="currentColor" strokeWidth="4" />
          <circle cx={bx} cy={by - 10} r="10" fill="#f59e0b" stroke="#92400e" strokeWidth="2" />
          <text x="40" y="30" fontSize="10" fill="currentColor">h = {h} m</text>
        </svg>
        <EnergyBars pe={pe} ke={ke} max={m * G * h} t={t} />
      </div>
    ) : (
      <svg viewBox="0 0 320 190" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.energy-swing.liftLabel")}>
        <rect x="200" y={170 - height * 35} width="50" height="20" fill="#b45309" stroke="#78350f" />
        <text x="225" y={184 - height * 35} fontSize="10" textAnchor="middle" fill="#fff">{mass} kg</text>
        <line x1="225" y1="10" x2="225" y2={170 - height * 35} stroke="currentColor" strokeWidth="2" />
        <line x1="0" y1="190" x2="320" y2="190" stroke="currentColor" strokeWidth="3" />
        <text x="40" y="60" fontSize="13" fill="currentColor">W = {work} J</text>
        <text x="40" y="84" fontSize="13" fill="currentColor">P = {r2(power)} W</text>
      </svg>
    )}>
      <Choices label={t("games.energy-swing.mode")}>
        <Chip selected={mode === "swing"} onClick={() => setMode("swing")}>{t("games.energy-swing.modes.swing")}</Chip>
        <Chip selected={mode === "lift"} onClick={() => setMode("lift")}>{t("games.energy-swing.modes.lift")}</Chip>
      </Choices>
      {mode === "swing" ? (
        <>
          <Readouts rows={[[t("games.energy-swing.pe"), `${Math.round(pe)} J`], [t("games.energy-swing.ke"), `${Math.round(ke)} J`], [t("games.energy-swing.vBottom"), `${r2(vBottom)} m/s`]]} />
          <Slider label={t("games.energy-swing.height", { h })} value={h} min={1} max={8} step={0.5} onChange={(v) => { setH(v); setPhase(0); }} disabled={running} />
          <Choices label={t("games.energy-swing.track")}>
            <Chip selected={!friction} onClick={() => setFriction(false)}>{t("games.energy-swing.smooth")}</Chip>
            <Chip selected={friction} onClick={() => setFriction(true)}>{t("games.energy-swing.rough")}</Chip>
          </Choices>
          <Button onClick={() => { setPhase(0); release(); }} busy={running}>{t("games.energy-swing.release")}</Button>
          <p className="text-sm text-muted">{t("games.energy-swing.formula")}</p>
        </>
      ) : (
        <>
          <Slider label={t("games.energy-swing.mass", { m: mass })} value={mass} min={5} max={50} step={5} onChange={setMass} />
          <Slider label={t("games.energy-swing.liftHeight", { h: height })} value={height} min={1} max={4} onChange={setHeight} />
          <Slider label={t("games.energy-swing.time", { s: time })} value={time} min={1} max={10} onChange={setTime} />
          <Button onClick={lift}>{t("games.energy-swing.lift")}</Button>
          <p className="text-sm text-muted">{t("games.energy-swing.liftFormula")}</p>
        </>
      )}
    </GameShell>
  );
}

function EnergyBars({ pe, ke, max, t }: { pe: number; ke: number; max: number; t: (k: string) => string }) {
  const H = 150;
  return (
    <div className="flex items-end gap-2" aria-hidden="true">
      {[[pe, "#2563eb", t("games.energy-swing.peShort")], [ke, "#dc2626", t("games.energy-swing.keShort")]].map(([v, c, l]) => (
        <div key={l as string} className="flex flex-col items-center gap-1">
          <div className="flex w-7 items-end rounded bg-surface-muted" style={{ height: H }}>
            <div className="w-full rounded" style={{ height: `${((v as number) / max) * H}px`, background: c as string }} />
          </div>
          <span className="text-xs font-bold">{l as string}</span>
        </div>
      ))}
    </div>
  );
}

/* ---------- Circuit Builder (G10 C19): series and parallel, V = IR ---------- */

const BULB_R = 3; // Ω

/** Current from the cell and the current and power in each bulb. */
export function circuit(volts: number, bulbs: number, parallel: boolean, on: boolean) {
  if (!on) return { total: 0, each: 0, power: 0, r: parallel ? BULB_R / bulbs : BULB_R * bulbs };
  const r = parallel ? BULB_R / bulbs : BULB_R * bulbs;
  const total = volts / r;
  const each = parallel ? total / bulbs : total;
  return { total, each, power: each * each * BULB_R, r };
}

export function CircuitBuilder({ back }: P) {
  const { cue, say, done, complete, t } = useGame("circuit-builder");
  const [cells, setCells] = useState(2);
  const [bulbs, setBulbs] = useState(1);
  const [parallel, setParallel] = useState(false);
  const [on, setOn] = useState(false);
  const volts = cells * 1.5;
  const c = circuit(volts, bulbs, parallel, on);

  const toggle = () => {
    const now = !on; setOn(now); play("toggle");
    if (!now) return;
    const x = circuit(volts, bulbs, parallel, true);
    if (Math.abs(x.total - 2) < 1e-9 && complete("ohm")) return;
    if (!parallel && bulbs === 3 && complete("seriesDim")) return;
    if (parallel && bulbs >= 2 && complete("parallel")) return;
    if (complete("light")) return;
    say({ anim: "talk", say: t("games.circuit-builder.reading", { i: r2(x.total), r: r2(x.r) }) });
  };
  const glow = Math.min(1, c.power / 3);
  const xs = Array.from({ length: bulbs }, (_, i) => i);
  return (
    <GameShell slug="circuit-builder" cue={cue} done={done} back={back} stage={
      <svg viewBox="0 0 320 200" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.circuit-builder.drawing", { i: r2(c.total) })}>
        <rect x="30" y="30" width="260" height="140" fill="none" stroke="currentColor" strokeWidth="3" />
        {Array.from({ length: cells }, (_, i) => (
          <g key={i} transform={`translate(${40 + i * 18} 170)`}><rect x="0" y="-12" width="14" height="24" fill="var(--c-surface)" /><line x1="4" y1="-10" x2="4" y2="10" stroke="currentColor" strokeWidth="3" /><line x1="10" y1="-5" x2="10" y2="5" stroke="currentColor" strokeWidth="3" /></g>
        ))}
        <g transform="translate(250 170)"><rect x="-14" y="-12" width="28" height="24" fill="var(--c-surface)" /><line x1="-12" y1="0" x2={on ? 12 : 8} y2={on ? 0 : -10} stroke="currentColor" strokeWidth="3" /></g>
        <g transform="translate(160 170)"><circle r="13" fill="var(--c-surface)" stroke="currentColor" strokeWidth="2" /><text y="4" fontSize="12" textAnchor="middle" fill="currentColor" fontWeight="700">A</text></g>
        <text x="160" y="196" fontSize="10" textAnchor="middle" fill="currentColor">{r2(c.total)} A</text>
        {parallel ? xs.map((i) => {
          const y = 30 + (i + 1) * (100 / (bulbs + 1)) - 10;
          return <g key={i}><line x1="80" y1={y} x2="240" y2={y} stroke="currentColor" strokeWidth="2" /><Bulb x={160} y={y} glow={glow} /></g>;
        }).concat(<g key="rails"><line x1="80" y1="30" x2="80" y2="140" stroke="currentColor" strokeWidth="2" /><line x1="240" y1="30" x2="240" y2="140" stroke="currentColor" strokeWidth="2" /></g>)
          : xs.map((i) => <Bulb key={i} x={30 + (i + 1) * (260 / (bulbs + 1))} y={30} glow={glow} />)}
      </svg>
    }>
      <Readouts rows={[[t("games.circuit-builder.voltage"), `${volts} V`], [t("games.circuit-builder.resistance"), `${r2(c.r)} Ω`], [t("games.circuit-builder.current"), `${r2(c.total)} A`], [t("games.circuit-builder.bulbCurrent"), `${r2(c.each)} A`]]} />
      <Slider label={t("games.circuit-builder.cells", { n: cells, v: volts })} value={cells} min={1} max={4} onChange={setCells} />
      <Slider label={t("games.circuit-builder.bulbs", { n: bulbs })} value={bulbs} min={1} max={3} onChange={setBulbs} />
      <Choices label={t("games.circuit-builder.how")}>
        <Chip selected={!parallel} onClick={() => setParallel(false)}>{t("games.circuit-builder.series")}</Chip>
        <Chip selected={parallel} onClick={() => setParallel(true)}>{t("games.circuit-builder.parallel")}</Chip>
      </Choices>
      <Button onClick={toggle}>{on ? t("games.circuit-builder.off") : t("games.circuit-builder.on")}</Button>
      <p className="text-sm text-muted">{t("games.circuit-builder.formula")}</p>
    </GameShell>
  );
}

function Bulb({ x, y, glow }: { x: number; y: number; glow: number }) {
  return (
    <g transform={`translate(${x} ${y})`}>
      {glow > 0 ? <circle r={14 + glow * 14} fill="#fde047" opacity={0.25 + glow * 0.45} /> : null}
      <circle r="11" fill={glow > 0 ? "#fef08a" : "var(--c-surface)"} stroke="currentColor" strokeWidth="2" />
      <path d="M-7 -7 L7 7 M7 -7 L-7 7" stroke="currentColor" strokeWidth="2" />
    </g>
  );
}

/* ---------- Wave Maker (G11 C04): v = fλ ---------- */

const WAVE_SPEED = 4; // m/s

export function WaveMaker({ back }: P) {
  const { cue, say, done, complete, t } = useGame("wave-maker");
  const reduced = useReduced();
  const [f, setF] = useState(2);
  const [amp, setAmp] = useState(2);
  const [kind, setKind] = useState<"transverse" | "longitudinal">("transverse");
  const [time, setTime] = useState(0);
  const lambda = WAVE_SPEED / f;
  useEffect(() => {
    if (reduced) return;
    let id = 0; const start = performance.now();
    const tick = (now: number) => { setTime((now - start) / 1000); id = requestAnimationFrame(tick); };
    id = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(id);
  }, [reduced]);

  const check = () => {
    play("bubble");
    if (Math.abs(lambda - 1) < 1e-9 && complete("lambda1")) return;
    if (kind === "longitudinal" && complete("longitudinal")) return;
    if (f === 5 && amp === 1 && complete("small")) return;
    say({ anim: "talk", say: t("games.wave-maker.reading", { l: r2(lambda), T: r2(1 / f) }) });
  };

  const W = 300, metres = 4; // 4 m of rope shown
  const k = (2 * Math.PI) / lambda, w = 2 * Math.PI * f;
  return (
    <GameShell slug="wave-maker" cue={cue} done={done} back={back} stage={
      <svg viewBox="0 0 320 140" className="w-full max-lg:max-h-[24dvh]" role="img" aria-label={t("games.wave-maker.drawing", { l: r2(lambda) })}>
        <line x1="10" y1="70" x2="310" y2="70" stroke="currentColor" strokeOpacity="0.2" />
        {kind === "transverse" ? (
          <polyline fill="none" stroke="#2563eb" strokeWidth="3"
            points={Array.from({ length: 151 }, (_, i) => { const x = (i / 150) * metres; return `${10 + (i / 150) * W},${70 - amp * 12 * Math.sin(k * x - w * time)}`; }).join(" ")} />
        ) : Array.from({ length: 60 }, (_, i) => {
          const x0 = (i / 60) * metres, dx = (amp * 0.04) * Math.sin(k * x0 - w * time);
          return <line key={i} x1={10 + ((x0 + dx) / metres) * W} y1="40" x2={10 + ((x0 + dx) / metres) * W} y2="100" stroke="#2563eb" strokeWidth="2" />;
        })}
        {[0, 1, 2, 3, 4].map((m) => <text key={m} x={10 + (m / metres) * W} y="134" fontSize="9" textAnchor="middle" fill="currentColor">{m} m</text>)}
      </svg>
    }>
      <Readouts rows={[[t("games.wave-maker.speed"), `${WAVE_SPEED} m/s`], [t("games.wave-maker.frequency"), `${f} Hz`], [t("games.wave-maker.wavelength"), `${r2(lambda)} m`], [t("games.wave-maker.period"), `${r2(1 / f)} s`]]} />
      <Slider label={t("games.wave-maker.f", { f })} value={f} min={1} max={5} step={0.5} onChange={setF} />
      <Slider label={t("games.wave-maker.amp", { a: amp })} value={amp} min={1} max={4} onChange={setAmp} />
      <Choices label={t("games.wave-maker.type")}>
        {(["transverse", "longitudinal"] as const).map((x) => <Chip key={x} selected={kind === x} onClick={() => setKind(x)}>{t(`games.wave-maker.kinds.${x}`)}</Chip>)}
      </Choices>
      <Button onClick={check}>{t("games.wave-maker.measure")}</Button>
      <p className="text-sm text-muted">{t("games.wave-maker.formula")}</p>
    </GameShell>
  );
}

/* ---------- Heat Lab (G11 C09): Q = mcθ ---------- */

const MATERIALS = { water: 4200, oil: 2000, aluminium: 900, copper: 400 } as const;
type Material = keyof typeof MATERIALS;

export function heatUp(material: Material, massKg: number, watts: number, seconds: number) {
  const q = watts * seconds;
  const rise = q / (massKg * MATERIALS[material]);
  const boils = material === "water" && 25 + rise >= 100;
  return { q, rise, final: boils ? 100 : 25 + rise, boils };
}

export function HeatLab({ back }: P) {
  const { cue, say, done, complete, t } = useGame("heat-lab");
  const [material, setMaterial] = useState<Material>("water");
  const [mass, setMass] = useState(0.5);
  const [watts, setWatts] = useState(100);
  const [secs, setSecs] = useState(60);
  const [tried, setTried] = useState<Set<Material>>(new Set());
  const h = heatUp(material, mass, watts, secs);

  const heat = () => {
    play("bloop");
    const now = new Set(tried).add(material); setTried(now);
    if (material === "water" && Math.abs(h.rise - 10) < 1e-9 && complete("rise10")) return;
    if (now.size === 4 && complete("compare")) return;
    if (h.boils && complete("boil")) return;
    say({ anim: "talk", say: t("games.heat-lab.reading", { q: h.q, r: r2(h.rise) }) });
  };
  const level = Math.min(1, (h.final - 20) / 90);
  return (
    <GameShell slug="heat-lab" cue={cue} done={done} back={back} stage={
      <svg viewBox="0 0 320 200" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.heat-lab.drawing", { t: r2(h.final) })}>
        <rect x="80" y="60" width="110" height="110" rx="6" fill={material === "water" ? "#93c5fd" : material === "oil" ? "#fde047" : material === "copper" ? "#d97706" : "#cbd5e1"} stroke="currentColor" strokeWidth="2" />
        <rect x="120" y="20" width="8" height="120" fill="#475569" /><text x="124" y="16" fontSize="9" textAnchor="middle" fill="currentColor">{watts} W</text>
        <rect x="240" y="30" width="14" height="140" rx="7" fill="none" stroke="currentColor" strokeWidth="2" />
        <rect x="243" y={168 - level * 130} width="8" height={level * 130} fill="#ef4444" className="transition-all duration-700" />
        <text x="247" y="190" fontSize="12" fontWeight="700" textAnchor="middle" fill="currentColor">{r2(h.final)} °C</text>
        {h.boils ? Array.from({ length: 8 }, (_, i) => <circle key={i} cx={95 + i * 12} cy={150} r="3" fill="#fff" className="lab-bubble" style={{ animationDelay: `${i * 0.15}s` }} />) : null}
      </svg>
    }>
      <Readouts rows={[[t("games.heat-lab.energy"), `${h.q.toLocaleString()} J`], [t("games.heat-lab.shc"), `${MATERIALS[material]} J/kg °C`], [t("games.heat-lab.rise"), `${r2(h.rise)} °C`]]} />
      <Choices label={t("games.heat-lab.material")}>
        {(Object.keys(MATERIALS) as Material[]).map((m) => <Chip key={m} selected={material === m} onClick={() => setMaterial(m)}>{tried.has(m) ? "✓ " : ""}{t(`games.heat-lab.materials.${m}`)}</Chip>)}
      </Choices>
      <Choices label={t("games.heat-lab.massLabel")}>
        {[0.5, 1].map((m) => <Chip key={m} selected={mass === m} onClick={() => setMass(m)}>{m} kg</Chip>)}
      </Choices>
      <Choices label={t("games.heat-lab.power")}>
        {[100, 500, 1000].map((w) => <Chip key={w} selected={watts === w} onClick={() => setWatts(w)}>{w} W</Chip>)}
      </Choices>
      <Slider label={t("games.heat-lab.time", { s: secs })} value={secs} min={30} max={600} step={30} onChange={setSecs} />
      <Button onClick={heat}>{t("games.heat-lab.heat")}</Button>
      <p className="text-sm text-muted">{t("games.heat-lab.formula")}</p>
    </GameShell>
  );
}
