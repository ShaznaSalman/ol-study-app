"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, Choices, GameShell, Readouts, Slider, useGame } from "./GameShell";

type P = { back: string };
const r2 = (x: number) => Math.round(x * 100) / 100;
const deg = Math.PI / 180;

/* ---------- Ray Lab (G11 C05): convex lens images and refraction in a glass block ---------- */

/** Image distance from a convex lens (1/f = 1/u + 1/v, real-is-positive); negative means a virtual image. */
export function lensImage(u: number, f: number) {
  if (Math.abs(u - f) < 1e-9) return { v: Infinity, m: Infinity, real: false };
  const v = (u * f) / (u - f);
  return { v, m: Math.abs(v / u), real: v > 0 };
}

/** Angle of refraction in degrees (Snell's law), or null for total internal reflection. */
export function refract(n1: number, n2: number, i: number) {
  const s = (n1 / n2) * Math.sin(i * deg);
  return s > 1 ? null : Math.asin(s) / deg;
}

export function RayLab({ back }: P) {
  const { cue, say, done, complete, t } = useGame("ray-lab");
  const [mode, setMode] = useState<"lens" | "block">("lens");
  const [u, setU] = useState(30);
  const [i, setI] = useState(30);
  const [inside, setInside] = useState(false);
  const f = 10;
  const img = lensImage(u, f);
  const n = 1.5;
  const r = inside ? refract(n, 1, i) : refract(1, n, i);

  const lensCheck = () => {
    play("bubble");
    if (!isFinite(img.v)) { say({ anim: "think", say: t("games.ray-lab.atInfinity") }); return; }
    if (img.real && Math.abs(img.m - 1) < 1e-9 && complete("sameSize")) return;
    if (!img.real && complete("magnifier")) return;
    if (img.real && img.m < 1 && complete("camera")) return;
    say({ anim: "talk", say: t(img.real ? "games.ray-lab.realImage" : "games.ray-lab.virtualImage", { v: r2(Math.abs(img.v)), m: r2(img.m) }) });
  };
  const shine = () => {
    play("bubble");
    if (r === null) { if (!complete("tir")) say({ anim: "correct", sound: "correct", say: t("games.ray-lab.tirSaid") }); return; }
    if (!inside && i >= 30 && complete("bend")) return;
    say({ anim: "talk", say: t("games.ray-lab.bent", { i, r: Math.round(r) }) });
  };

  // lens drawing: lens at x=160, 1 cm = 4 px
  const S = 4, ox = 160 - u * S, oh = 30, vx = isFinite(img.v) ? 160 + img.v * S : 400, ih = isFinite(img.m) ? oh * img.m : 0;
  const imageText = !isFinite(img.v) ? t("games.ray-lab.none")
    : t("games.ray-lab.describe", { kind: t(img.real ? "games.ray-lab.real" : "games.ray-lab.virtual"), way: t(img.real ? "games.ray-lab.inverted" : "games.ray-lab.upright"), size: t(img.m > 1.001 ? "games.ray-lab.bigger" : img.m < 0.999 ? "games.ray-lab.smaller" : "games.ray-lab.same") });

  const stage = mode === "lens" ? (
    <svg viewBox="0 0 320 180" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={imageText}>
      <line x1="0" y1="90" x2="320" y2="90" stroke="currentColor" strokeOpacity="0.3" />
      <ellipse cx="160" cy="90" rx="7" ry="70" fill="#bae6fd" fillOpacity="0.6" stroke="#0284c7" strokeWidth="2" />
      {[-2, -1, 1, 2].map((k) => <g key={k}><circle cx={160 + k * f * S} cy="90" r="2.5" fill="currentColor" /><text x={160 + k * f * S} y="104" fontSize="9" textAnchor="middle" fill="currentColor">{Math.abs(k) === 1 ? "F" : "2F"}</text></g>)}
      <line x1={ox} y1="90" x2={ox} y2={90 - oh} stroke="#16a34a" strokeWidth="4" markerEnd="url(#tip)" />
      <defs><marker id="tip" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="context-stroke" /></marker></defs>
      <polyline points={`${ox},${90 - oh} 160,${90 - oh} ${vx},${90 + (img.real ? ih : -ih)}`} fill="none" stroke="#f59e0b" strokeWidth="1.5" />
      <polyline points={`${ox},${90 - oh} ${vx},${90 + (img.real ? ih : -ih)}`} fill="none" stroke="#f59e0b" strokeWidth="1.5" strokeDasharray={img.real ? undefined : "4 3"} />
      {isFinite(img.v) && vx > -20 && vx < 340 ? <line x1={vx} y1="90" x2={vx} y2={90 + (img.real ? ih : -ih)} stroke="#dc2626" strokeWidth="4" strokeDasharray={img.real ? undefined : "4 3"} /> : null}
    </svg>
  ) : (
    <svg viewBox="0 0 320 180" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={r === null ? t("games.ray-lab.tirSaid") : t("games.ray-lab.bent", { i, r: Math.round(r) })}>
      <rect x="0" y={inside ? 0 : 90} width="320" height="90" fill="#bae6fd" fillOpacity="0.5" />
      <line x1="160" y1="10" x2="160" y2="170" stroke="currentColor" strokeDasharray="4 4" strokeOpacity="0.5" />
      <line x1={160 - Math.sin(i * deg) * 80} y1={90 - Math.cos(i * deg) * 80} x2="160" y2="90" stroke="#dc2626" strokeWidth="3" />
      {r === null
        ? <line x1="160" y1="90" x2={160 + Math.sin(i * deg) * 80} y2={90 - Math.cos(i * deg) * 80} stroke="#dc2626" strokeWidth="3" />
        : <><line x1="160" y1="90" x2={160 + Math.sin(r * deg) * 80} y2={90 + Math.cos(r * deg) * 80} stroke="#dc2626" strokeWidth="3" />
          <line x1="160" y1="90" x2={160 + Math.sin(i * deg) * 80} y2={90 - Math.cos(i * deg) * 80} stroke="#dc2626" strokeWidth="1" strokeOpacity="0.35" /></>}
      <text x="8" y={inside ? 170 : 16} fontSize="10" fill="currentColor">{t("games.ray-lab.air")}</text>
      <text x="8" y={inside ? 16 : 170} fontSize="10" fill="currentColor">{t("games.ray-lab.glass")}</text>
    </svg>
  );

  return (
    <GameShell slug="ray-lab" cue={cue} done={done} back={back} stage={stage}>
      <Choices label={t("games.ray-lab.mode")}>
        <Chip selected={mode === "lens"} onClick={() => setMode("lens")}>{t("games.ray-lab.modes.lens")}</Chip>
        <Chip selected={mode === "block"} onClick={() => setMode("block")}>{t("games.ray-lab.modes.block")}</Chip>
      </Choices>
      {mode === "lens" ? (
        <>
          <Readouts rows={[[t("games.ray-lab.focal"), `${f} cm`], [t("games.ray-lab.imageAt"), isFinite(img.v) ? `${r2(Math.abs(img.v))} cm` : "∞"], [t("games.ray-lab.image"), imageText]]} />
          <Slider label={t("games.ray-lab.objectAt", { u })} value={u} min={5} max={35} onChange={setU} />
          <Button onClick={lensCheck}>{t("games.ray-lab.look")}</Button>
          <p className="text-sm text-muted">{t("games.ray-lab.lensFormula")}</p>
        </>
      ) : (
        <>
          <Readouts rows={[[t("games.ray-lab.incidence"), `${i}°`], [t("games.ray-lab.refraction"), r === null ? t("games.ray-lab.tir") : `${Math.round(r)}°`], [t("games.ray-lab.critical"), `${Math.round(Math.asin(1 / n) / deg)}°`]]} />
          <Slider label={t("games.ray-lab.angle", { i })} value={i} min={0} max={80} step={2} onChange={setI} />
          <Choices label={t("games.ray-lab.from")}>
            <Chip selected={!inside} onClick={() => setInside(false)}>{t("games.ray-lab.airToGlass")}</Chip>
            <Chip selected={inside} onClick={() => setInside(true)}>{t("games.ray-lab.glassToAir")}</Chip>
          </Choices>
          <Button onClick={shine}>{t("games.ray-lab.shine")}</Button>
          <p className="text-sm text-muted">{t("games.ray-lab.blockFormula")}</p>
        </>
      )}
    </GameShell>
  );
}

/* ---------- Power Bill (G11 C10): kWh, units and fuses ---------- */

const APPLIANCES = {
  bulb: { w: 10, h: 6, e: "💡" }, fan: { w: 60, h: 8, e: "🌀" }, tv: { w: 100, h: 4, e: "📺" }, fridge: { w: 50, h: 24, e: "🧊" },
  iron: { w: 1000, h: 0.5, e: "👕" }, kettle: { w: 2000, h: 0.25, e: "🫖" }, riceCooker: { w: 500, h: 1, e: "🍚" }, ac: { w: 1500, h: 4, e: "❄️" },
} as const;
type Appliance = keyof typeof APPLIANCES;
const FUSES = [3, 5, 13] as const;
const MAINS = 230, RATE = 30;

/** The smallest standard fuse above the appliance's working current (I = P / V). */
export function fuseFor(watts: number) {
  const i = watts / MAINS;
  return FUSES.find((x) => x > i) ?? 13;
}
export const kwhPerDay = (a: Appliance) => (APPLIANCES[a].w / 1000) * APPLIANCES[a].h;

export function PowerBill({ back }: P) {
  const { cue, say, done, complete, t } = useGame("power-bill");
  const [on, setOn] = useState<Set<Appliance>>(new Set(["bulb", "fridge"]));
  const [fuseFor_, setFuseFor] = useState<Appliance>("kettle");
  const [rightFuses, setRightFuses] = useState<Set<Appliance>>(new Set());
  const day = [...on].reduce((s, a) => s + kwhPerDay(a), 0);
  const month = day * 30;

  const toggle = (a: Appliance) => { const n = new Set(on); if (n.has(a)) n.delete(a); else n.add(a); setOn(n); play("toggle"); };
  const bill = () => {
    play("poke");
    if (Math.abs(day - 1) < 1e-9 && complete("oneUnit")) return;
    if (on.size >= 5 && on.has("fridge") && month <= 90 && complete("budget")) return;
    say({ anim: "talk", say: t("games.power-bill.billSaid", { u: r2(month), rs: Math.round(month * RATE) }) });
  };
  const pickFuse = (amps: number) => {
    const w = APPLIANCES[fuseFor_].w, right = fuseFor(w);
    if (amps !== right) { say({ anim: "wrong", sound: "wrong", say: t(amps < right ? "games.power-bill.blows" : "games.power-bill.tooBig", { i: r2(w / MAINS) }) }); return; }
    const n = new Set(rightFuses).add(fuseFor_); setRightFuses(n);
    if (n.size >= 3 && complete("fuse")) return;
    play("correct"); say({ anim: "correct", say: t("games.power-bill.fuseRight", { i: r2(w / MAINS), f: amps }) });
  };

  return (
    <GameShell slug="power-bill" cue={cue} done={done} back={back} stage={
      <div className="grid grid-cols-4 gap-2">
        {(Object.keys(APPLIANCES) as Appliance[]).map((a) => (
          <button key={a} type="button" onClick={() => toggle(a)} aria-pressed={on.has(a)}
            className={`flex min-h-20 flex-col items-center justify-center rounded-xl border-2 p-1 text-center text-xs font-semibold
              ${on.has(a) ? "border-brand bg-[color-mix(in_srgb,var(--c-brand)_10%,var(--c-surface))]" : "border-line opacity-60"} focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand`}>
            <span aria-hidden="true" className="text-2xl">{APPLIANCES[a].e}</span>
            {t(`games.power-bill.items.${a}`)}
            <span className="font-normal text-muted">{APPLIANCES[a].w} W · {APPLIANCES[a].h} h</span>
          </button>
        ))}
      </div>
    }>
      <Readouts rows={[[t("games.power-bill.perDay"), `${r2(day)} kWh`], [t("games.power-bill.perMonth"), `${r2(month)} ${t("games.power-bill.units")}`], [t("games.power-bill.cost"), `Rs. ${Math.round(month * RATE).toLocaleString()}`]]} />
      <Button onClick={bill}>{t("games.power-bill.work")}</Button>
      <p className="text-sm text-muted">{t("games.power-bill.formula", { rate: RATE })}</p>
      <section className="flex flex-col gap-2 rounded-2xl border border-line bg-surface p-3" aria-labelledby="fuse">
        <h2 id="fuse" className="text-lg font-semibold">{t("games.power-bill.fuseTitle")}</h2>
        <Choices label={t("games.power-bill.which")}>
          {(Object.keys(APPLIANCES) as Appliance[]).map((a) => <Chip key={a} selected={fuseFor_ === a} onClick={() => setFuseFor(a)}>{rightFuses.has(a) ? "✓ " : ""}{APPLIANCES[a].e} {t(`games.power-bill.items.${a}`)}</Chip>)}
        </Choices>
        <Choices label={t("games.power-bill.pickFuse")}>
          {FUSES.map((x) => <Chip key={x} onClick={() => pickFuse(x)}>{x} A</Chip>)}
        </Choices>
        <p className="text-sm text-muted">{t("games.power-bill.fuseHint", { v: MAINS })}</p>
      </section>
    </GameShell>
  );
}

/* ---------- Diode Lab (G11 C11): bias, rectification and an LDR dusk switch ---------- */

export function DiodeLab({ back }: P) {
  const { cue, say, done, complete, t } = useGame("diode-lab");
  const [mode, setMode] = useState<"bias" | "rectify" | "dusk">("bias");
  const [forward, setForward] = useState(true);
  const [bridge, setBridge] = useState<"none" | "half" | "full">("none");
  const [light, setLight] = useState(80);
  const lit = forward;
  const dark = light < 30;

  const test = () => {
    play("toggle");
    if (mode === "bias") {
      if (!forward && complete("reverse")) return;
      if (forward && complete("forward")) return;
      say({ anim: "talk", say: t(forward ? "games.diode-lab.glows" : "games.diode-lab.blocked") });
    } else if (mode === "rectify") {
      if (bridge === "full" && complete("rectify")) return;
      say({ anim: "talk", say: t(`games.diode-lab.wave.${bridge}`) });
    } else {
      if (dark && complete("dusk")) return;
      say({ anim: "talk", say: t(dark ? "games.diode-lab.lampOn" : "games.diode-lab.lampOff") });
    }
  };

  const wave = (k: "none" | "half" | "full") => Array.from({ length: 121 }, (_, x) => {
    const s = Math.sin((x / 120) * 4 * Math.PI);
    const y = k === "none" ? s : k === "half" ? Math.max(0, s) : Math.abs(s);
    return `${20 + x * 2.3},${90 - y * 50}`;
  }).join(" ");

  const stage = mode === "bias" ? (
    <svg viewBox="0 0 320 180" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t(lit ? "games.diode-lab.glows" : "games.diode-lab.blocked")}>
      <rect x="40" y="40" width="240" height="100" fill="none" stroke="currentColor" strokeWidth="3" />
      <g transform="translate(60 140)"><rect x="-6" y="-12" width="30" height="24" fill="var(--c-surface)" /><line x1="0" y1="-10" x2="0" y2="10" stroke="currentColor" strokeWidth="3" /><line x1="8" y1="-5" x2="8" y2="5" stroke="currentColor" strokeWidth="3" /><text x="-2" y="-14" fontSize="10" fill="currentColor">+</text></g>
      <g transform={`translate(160 40) ${forward ? "" : "rotate(180)"}`}><rect x="-16" y="-14" width="32" height="28" fill="var(--c-surface)" /><path d="M-10 -10 L10 0 L-10 10 Z" fill="currentColor" /><line x1="10" y1="-10" x2="10" y2="10" stroke="currentColor" strokeWidth="3" /></g>
      <g transform="translate(280 90)">{lit ? <circle r="26" fill="#fde047" opacity="0.5" /> : null}<circle r="13" fill={lit ? "#fef08a" : "var(--c-surface)"} stroke="currentColor" strokeWidth="2" /><path d="M-8 -8 L8 8 M8 -8 L-8 8" stroke="currentColor" strokeWidth="2" /></g>
    </svg>
  ) : mode === "rectify" ? (
    <svg viewBox="0 0 320 180" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t(`games.diode-lab.wave.${bridge}`)}>
      <line x1="20" y1="90" x2="300" y2="90" stroke="currentColor" strokeOpacity="0.3" />
      <polyline points={wave(bridge)} fill="none" stroke="#2563eb" strokeWidth="3" />
      <text x="20" y="170" fontSize="10" fill="currentColor">{t(`games.diode-lab.bridges.${bridge}`)}</text>
    </svg>
  ) : (
    <svg viewBox="0 0 320 180" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t(dark ? "games.diode-lab.lampOn" : "games.diode-lab.lampOff")}>
      <rect width="320" height="180" rx="12" fill={`hsl(220 60% ${10 + light * 0.6}%)`} />
      <circle cx="270" cy={150 - light} r="18" fill={light > 30 ? "#fde047" : "#e2e8f0"} />
      <rect x="70" y="60" width="8" height="110" fill="#475569" />
      <path d="M74 60 q 30 -10 40 4" fill="none" stroke="#475569" strokeWidth="6" />
      {dark ? <circle cx="114" cy="74" r="30" fill="#fde047" opacity="0.4" /> : null}
      <circle cx="114" cy="70" r="9" fill={dark ? "#fef08a" : "#94a3b8"} />
      <text x="16" y="24" fontSize="11" fill="#fff">LDR: {dark ? t("games.diode-lab.highR") : t("games.diode-lab.lowR")}</text>
    </svg>
  );

  return (
    <GameShell slug="diode-lab" cue={cue} done={done} back={back} stage={stage}>
      <Choices label={t("games.diode-lab.mode")}>
        {(["bias", "rectify", "dusk"] as const).map((m) => <Chip key={m} selected={mode === m} onClick={() => setMode(m)}>{t(`games.diode-lab.modes.${m}`)}</Chip>)}
      </Choices>
      {mode === "bias" ? (
        <Choices label={t("games.diode-lab.diodeWay")}>
          <Chip selected={forward} onClick={() => setForward(true)}>{t("games.diode-lab.forward")}</Chip>
          <Chip selected={!forward} onClick={() => setForward(false)}>{t("games.diode-lab.reverse")}</Chip>
        </Choices>
      ) : mode === "rectify" ? (
        <Choices label={t("games.diode-lab.diodes")}>
          {(["none", "half", "full"] as const).map((b) => <Chip key={b} selected={bridge === b} onClick={() => setBridge(b)}>{t(`games.diode-lab.bridges.${b}`)}</Chip>)}
        </Choices>
      ) : (
        <Slider label={t("games.diode-lab.light", { n: light })} value={light} min={0} max={100} step={5} onChange={setLight} />
      )}
      <Button onClick={test}>{t("games.diode-lab.test")}</Button>
      <p className="text-sm text-muted">{t(`games.diode-lab.notes.${mode}`)}</p>
    </GameShell>
  );
}

/* ---------- Magnet Coil (G11 C13): electromagnets, poles and induction ---------- */

/** Paper clips an electromagnet lifts: grows with turns and current, far more with a soft-iron core. */
export function clips(turns: number, amps: number, core: boolean) {
  return Math.floor((turns / 10) * amps * (core ? 1 : 0.2));
}

export function MagnetCoil({ back }: P) {
  const { cue, say, done, complete, t } = useGame("magnet-coil");
  const [mode, setMode] = useState<"magnet" | "induce">("magnet");
  const [turns, setTurns] = useState(20);
  const [amps, setAmps] = useState(1);
  const [core, setCore] = useState(true);
  const [flip, setFlip] = useState(false);
  const [moving, setMoving] = useState<"in" | "out" | "still">("still");
  const [speed, setSpeed] = useState(1);
  const n = clips(turns, amps, core);
  const needle = moving === "still" ? 0 : (moving === "in" ? 1 : -1) * Math.min(60, speed * 15 * (turns / 20));

  const switchOn = () => {
    play("beep");
    if (n >= 10 && complete("ten")) return;
    if (!core && n >= 2 && complete("noCore")) return;
    say({ anim: n > 0 ? "correct" : "think", say: t("games.magnet-coil.lifted", { n }) });
  };
  const reverse = () => {
    setFlip(!flip); play("toggle");
    if (!complete("poles")) say({ anim: "idea", say: t("games.magnet-coil.swapped") });
  };
  const push = (d: "in" | "out") => {
    setMoving(d); play("poke");
    if (d === "out" && complete("induce")) return;
    say({ anim: "talk", say: t(d === "in" ? "games.magnet-coil.kickRight" : "games.magnet-coil.kickLeft") });
  };

  const stage = mode === "magnet" ? (
    <svg viewBox="0 0 320 190" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.magnet-coil.lifted", { n })}>
      {core ? <rect x="90" y="30" width="140" height="40" fill="#94a3b8" /> : null}
      {Array.from({ length: turns / 5 }, (_, k) => <ellipse key={k} cx={95 + k * (130 / (turns / 5))} cy="50" rx="5" ry="26" fill="none" stroke="#b45309" strokeWidth="3" />)}
      <text x="78" y="56" fontSize="16" fontWeight="700" textAnchor="end" fill={flip ? "#2563eb" : "#dc2626"}>{flip ? "S" : "N"}</text>
      <text x="242" y="56" fontSize="16" fontWeight="700" fill={flip ? "#dc2626" : "#2563eb"}>{flip ? "N" : "S"}</text>
      {Array.from({ length: Math.min(n, 18) }, (_, k) => <rect key={k} x={100 + (k % 9) * 14} y={78 + Math.floor(k / 9) * 16} width="6" height="14" rx="3" fill="none" stroke="#475569" strokeWidth="2" />)}
      {Array.from({ length: 18 - Math.min(n, 18) }, (_, k) => <rect key={k} x={100 + (k % 9) * 14} y={168} width="14" height="6" rx="3" fill="none" stroke="#475569" strokeWidth="2" />)}
      <line x1="0" y1="178" x2="320" y2="178" stroke="currentColor" strokeWidth="2" />
    </svg>
  ) : (
    <svg viewBox="0 0 320 190" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.magnet-coil.meter", { d: Math.round(needle) })}>
      {Array.from({ length: turns / 5 }, (_, k) => <ellipse key={k} cx={170 + k * (100 / (turns / 5))} cy="70" rx="5" ry="26" fill="none" stroke="#b45309" strokeWidth="3" />)}
      <g transform={`translate(${moving === "in" ? 150 : moving === "out" ? 40 : 90} 58)`}><rect width="40" height="24" fill="#dc2626" /><rect x="40" width="40" height="24" fill="#2563eb" /><text x="20" y="17" fontSize="13" fill="#fff" textAnchor="middle">N</text><text x="60" y="17" fontSize="13" fill="#fff" textAnchor="middle">S</text></g>
      <path d="M110 170 A50 50 0 0 1 210 170" fill="none" stroke="currentColor" strokeWidth="2" />
      <line x1="160" y1="170" x2={160 + Math.sin(needle * deg) * 45} y2={170 - Math.cos(needle * deg) * 45} stroke="#dc2626" strokeWidth="3" />
      <text x="160" y="186" fontSize="10" textAnchor="middle" fill="currentColor">G</text>
    </svg>
  );

  return (
    <GameShell slug="magnet-coil" cue={cue} done={done} back={back} stage={stage}>
      <Choices label={t("games.magnet-coil.mode")}>
        <Chip selected={mode === "magnet"} onClick={() => setMode("magnet")}>{t("games.magnet-coil.modes.magnet")}</Chip>
        <Chip selected={mode === "induce"} onClick={() => { setMode("induce"); setMoving("still"); }}>{t("games.magnet-coil.modes.induce")}</Chip>
      </Choices>
      <Slider label={t("games.magnet-coil.turns", { n: turns })} value={turns} min={10} max={50} step={10} onChange={setTurns} />
      {mode === "magnet" ? (
        <>
          <Readouts rows={[[t("games.magnet-coil.clips"), String(n)]]} />
          <Slider label={t("games.magnet-coil.current", { a: amps })} value={amps} min={1} max={3} onChange={setAmps} />
          <Choices label={t("games.magnet-coil.coreLabel")}>
            <Chip selected={core} onClick={() => setCore(true)}>{t("games.magnet-coil.iron")}</Chip>
            <Chip selected={!core} onClick={() => setCore(false)}>{t("games.magnet-coil.air")}</Chip>
          </Choices>
          <div className="flex flex-wrap gap-2">
            <Button onClick={switchOn}>{t("games.magnet-coil.on")}</Button>
            <Button variant="secondary" onClick={reverse}>{t("games.magnet-coil.reverse")}</Button>
          </div>
        </>
      ) : (
        <>
          <Slider label={t("games.magnet-coil.speed", { s: speed })} value={speed} min={1} max={4} onChange={setSpeed} />
          <div className="flex flex-wrap gap-2">
            <Button onClick={() => push("in")}>{t("games.magnet-coil.pushIn")}</Button>
            <Button variant="secondary" onClick={() => push("out")}>{t("games.magnet-coil.pullOut")}</Button>
            <Button variant="ghost" onClick={() => setMoving("still")}>{t("games.magnet-coil.hold")}</Button>
          </div>
        </>
      )}
      <p className="text-sm text-muted">{t(`games.magnet-coil.notes.${mode}`)}</p>
    </GameShell>
  );
}
