"use client";

import { useEffect, useRef, useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, GameShell, useGame } from "./GameShell";

const G = 10; // N/kg, as in O/L questions
const TRACK = 20; // m
const TIME = 3; // s
const SURFACES = { ice: 0.02, wood: 0.3, sandpaper: 0.6 } as const;
type Surface = keyof typeof SURFACES;

/** Forces on a block pushed from rest: friction matches the push until it reaches μmg, then stays at μmg. */
export function push(force: number, mass: number, mu: number) {
  const maxFriction = mu * mass * G;
  const moves = force > maxFriction;
  const friction = moves ? maxFriction : force;
  const resultant = force - friction;
  const a = resultant / mass;
  const tEnd = a > 0 ? Math.min(TIME, Math.sqrt((2 * TRACK) / a)) : TIME; // stops at the end of the track
  return { moves, friction, resultant, a, tEnd, v: a * tEnd, s: 0.5 * a * tEnd * tEnd };
}

const round = (x: number) => Math.round(x * 100) / 100;

export function ForceTrack({ back }: { back: string }) {
  const { cue, say, done, complete, t } = useGame("force-track");
  const [force, setForce] = useState(30);
  const [mass, setMass] = useState(5);
  const [surface, setSurface] = useState<Surface>("wood");
  const [time, setTime] = useState(0);
  const [running, setRunning] = useState(false);
  const raf = useRef(0);
  const r = push(force, mass, SURFACES[surface]);

  useEffect(() => () => cancelAnimationFrame(raf.current), []);

  const go = () => {
    setRunning(true);
    play("poke");
    const reduced = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
    const start = performance.now();
    const tick = (now: number) => {
      const s = reduced ? r.tEnd : Math.min(r.tEnd, (now - start) / 1000);
      setTime(s);
      if (s < r.tEnd) raf.current = requestAnimationFrame(tick);
      else finish();
    };
    raf.current = requestAnimationFrame(tick);
  };

  const finish = () => {
    setRunning(false);
    if (!r.moves) {
      say({ anim: "wrong", sound: "wrong", say: t("games.force-track.stuck", { f: round(r.friction) }) });
      if (force > 0) complete("still");
      return;
    }
    say({ anim: "correct", sound: "correct", say: t("games.force-track.moved", { a: round(r.a) }) });
    if (Math.abs(r.a - 2) < 1e-9) complete("a2");
    if (mass === 4 && surface === "wood" && force === 13) complete("minForce");
    if (r.s >= TRACK - 1e-9 && r.tEnd <= TIME) complete("finish");
  };

  const reset = (fn: () => void) => { if (running) return; fn(); setTime(0); };
  const x = 0.5 * r.a * time * time;
  const v = r.a * time;

  return (
    <GameShell slug="force-track" cue={cue} done={done} back={back} stage={
      <div>
        <Track x={x} mass={mass} force={force} friction={r.friction} surface={surface}
          label={t("games.force-track.trackLabel", { x: round(x), v: round(v) })} />
        <VTGraph a={r.a} tEnd={r.tEnd} time={time} label={t("games.force-track.graphLabel")} t={t} />
      </div>
    }>

      <dl className="grid grid-cols-2 gap-x-4 gap-y-1 rounded-2xl border border-line bg-surface p-4 text-base" aria-live="polite">
        <dt className="text-muted">{t("games.force-track.friction")}</dt><dd className="font-semibold">{round(r.friction)} N</dd>
        <dt className="text-muted">{t("games.force-track.resultant")}</dt><dd className="font-semibold">{round(r.resultant)} N</dd>
        <dt className="text-muted">{t("games.force-track.accel")}</dt><dd className="font-semibold">{round(r.a)} m/s²</dd>
        <dt className="text-muted">{t("games.force-track.speed")}</dt><dd className="font-semibold">{round(v)} m/s</dd>
        <dt className="text-muted">{t("games.force-track.distance")}</dt><dd className="font-semibold">{round(x)} m</dd>
      </dl>

      <label className="flex flex-col gap-1 text-base font-semibold">
        {t("games.force-track.force", { f: force })}
        <input type="range" min={0} max={60} value={force} disabled={running} onChange={(e) => reset(() => setForce(Number(e.target.value)))} className="h-11 accent-[var(--c-brand)]" />
      </label>
      <label className="flex flex-col gap-1 text-base font-semibold">
        {t("games.force-track.mass", { m: mass })}
        <input type="range" min={1} max={10} value={mass} disabled={running} onChange={(e) => reset(() => setMass(Number(e.target.value)))} className="h-11 accent-[var(--c-brand)]" />
      </label>
      <fieldset className="flex flex-col gap-2">
        <legend className="mb-1 text-base font-semibold">{t("games.force-track.surface")}</legend>
        <div className="flex flex-wrap gap-2">
          {(Object.keys(SURFACES) as Surface[]).map((s) => (
            <Chip key={s} selected={surface === s} disabled={running} onClick={() => reset(() => setSurface(s))}>
              {t(`games.force-track.surfaces.${s}`)} (μ = {SURFACES[s]})
            </Chip>
          ))}
        </div>
      </fieldset>
      <Button block onClick={() => { setTime(0); go(); }} busy={running}>{t("games.force-track.go")}</Button>
      <p className="text-sm text-muted">{t("games.force-track.formula")}</p>
    </GameShell>
  );
}

const SURFACE_LOOK: Record<Surface, string> = { ice: "#bfe6ff", wood: "#b7814a", sandpaper: "#c9b48a" };

function Track({ x, mass, force, friction, surface, label }: {
  x: number; mass: number; force: number; friction: number; surface: Surface; label: string;
}) {
  const px = 92 + (x / TRACK) * 200; // room on the left for the push arrow
  const size = 22 + mass * 2;
  const arrow = (n: number) => Math.max(16, Math.min(70, n * 1.4));
  return (
    <svg viewBox="0 0 340 128" className="w-full" role="img" aria-label={label}>
      <rect x="10" y="80" width="320" height="12" fill={SURFACE_LOOK[surface]} />
      {surface === "sandpaper" ? Array.from({ length: 64 }, (_, i) => <rect key={i} x={12 + i * 5} y={80 + (i % 3)} width="2" height="2" fill="#7c6a45" />) : null}
      <line x1={292 + 22 + mass * 2} y1="50" x2={292 + 22 + mass * 2} y2="92" stroke="#16a34a" strokeWidth="3" strokeDasharray="4 3" />
      <text x={292 + 22 + mass * 2} y="44" textAnchor="middle" fontSize="10" fill="currentColor">20 m</text>
      <g transform={`translate(${px} ${80 - size})`}>
        <rect width={size} height={size} rx="3" fill="#f59e0b" stroke="#92400e" strokeWidth="2" />
        <text x={size / 2} y={size / 2 + 4} textAnchor="middle" fontSize="10" fontWeight="700" fill="#451a03">{mass} kg</text>
        {force > 0 ? <Arrow x={-2} y={size / 2} len={-arrow(force)} colour="#2563eb" text={`${force} N`} /> : null}
        {friction > 0 ? <Arrow x={size / 2} y={size + 18} len={-arrow(friction)} colour="#dc2626" text={`${Math.round(friction * 10) / 10} N`} flip below /> : null}
      </g>
    </svg>
  );
}

/** A force arrow; len < 0 draws to the left of x (the push comes from behind, so it points right). */
function Arrow({ x, y, len, colour, text, flip, below }: { x: number; y: number; len: number; colour: string; text: string; flip?: boolean; below?: boolean }) {
  const from = flip ? x : x + len, to = flip ? x + len : x;
  const dir = to > from ? 1 : -1;
  return (
    <g>
      <line x1={from} y1={y} x2={to - dir * 6} y2={y} stroke={colour} strokeWidth="3" />
      <path d={`M${to} ${y} l${-dir * 8} -5 v10 z`} fill={colour} />
      <text x={(from + to) / 2} y={below ? y + 13 : y - 6} textAnchor="middle" fontSize="9" fontWeight="700" fill={colour}>{text}</text>
    </g>
  );
}

function VTGraph({ a, tEnd, time, label, t }: { a: number; tEnd: number; time: number; label: string; t: (k: string) => string }) {
  const vMax = Math.max(5, Math.ceil(a * tEnd / 5) * 5);
  const X = (s: number) => 34 + (s / TIME) * 280, Y = (v: number) => 120 - (v / vMax) * 100;
  return (
    <svg viewBox="0 0 330 145" className="mt-1 w-full max-lg:max-h-[18dvh]" role="img" aria-label={label}>
      <line x1="34" y1="20" x2="34" y2="120" stroke="currentColor" />
      <line x1="34" y1="120" x2="318" y2="120" stroke="currentColor" />
      {[0, 1, 2, 3].map((s) => <text key={s} x={X(s)} y="134" fontSize="9" textAnchor="middle" fill="currentColor">{s}</text>)}
      <text x="4" y={Y(vMax) + 3} fontSize="9" fill="currentColor">{vMax}</text>
      <text x="318" y="143" fontSize="9" textAnchor="end" fill="currentColor">{t("games.force-track.tAxis")}</text>
      <text x="38" y="14" fontSize="9" fill="currentColor">{t("games.force-track.vAxis")}</text>
      <polyline points={`${X(0)},${Y(0)} ${X(time)},${Y(a * time)}`} fill="none" stroke="#2563eb" strokeWidth="3" />
    </svg>
  );
}
