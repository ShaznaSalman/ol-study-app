"use client";

import { useEffect, useRef, useState } from "react";
import { play } from "@/lib/sfx";
import { GameShell, useGame } from "./GameShell";

const SYMBOLS = ["", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca"];
const MAX = { p: 20, n: 24, e: 20 };

/** Electrons fill shells of 2, 8, 8, 2 (the O/L model for the first 20 elements). */
export function shells(e: number): number[] {
  const out: number[] = [];
  for (const cap of [2, 8, 8, 2]) { if (e <= 0) break; out.push(Math.min(cap, e)); e -= cap; }
  return out;
}

const SUP: Record<string, string> = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "+": "⁺", "-": "⁻" };
const sup = (s: string) => [...s].map((c) => SUP[c] ?? c).join("");

/** The challenge each particle count matches, if any. */
const TARGETS: Record<string, [number, number, number]> = {
  carbon: [6, 6, 6], deuterium: [1, 1, 1], sodiumIon: [11, 12, 10], chloride: [17, 18, 18], argon: [18, 22, 18],
};

export function AtomBuilder({ back }: { back: string }) {
  const { cue, say, done, complete, t } = useGame("atom-builder");
  const [p, setP] = useState(1);
  const [n, setN] = useState(0);
  const [e, setE] = useState(1);
  const lastP = useRef(p);

  // Name a new element first; a challenge finished by the same change then cheers over it.
  useEffect(() => {
    if (p === lastP.current) return;
    lastP.current = p;
    say({ anim: "talk", say: t("games.atom-builder.isNow", { name: t(`games.atom-builder.el.${p}`) }) });
  }, [p, say, t]);
  useEffect(() => {
    for (const [id, [tp, tn, te]] of Object.entries(TARGETS)) if (p === tp && n === tn && e === te) complete(id);
  }, [p, n, e, complete]);

  const change = (which: "p" | "n" | "e", d: number) => {
    const set = { p: setP, n: setN, e: setE }[which];
    const cur = { p, n, e }[which];
    const next = Math.max(which === "p" ? 1 : 0, Math.min(MAX[which], cur + d));
    if (next !== cur) { set(next); play(d > 0 ? "bubble" : "toggle"); }
  };

  const charge = p - e;
  const chargeText = charge === 0 ? "" : `${Math.abs(charge) === 1 ? "" : Math.abs(charge)}${charge > 0 ? "+" : "-"}`;
  const config = shells(e);

  return (
    <GameShell slug="atom-builder" cue={cue} done={done} back={back} stage={
      <div className="flex flex-col items-center gap-2">
        <BohrModel p={p} n={n} config={config} label={t("games.atom-builder.modelLabel", { p, n, e })} />
        <p className="text-3xl font-bold" aria-live="polite">
          <span className="align-top text-base">{p + n}</span>
          <span className="sr-only"> </span>
          {SYMBOLS[p]}<span className="align-top text-xl">{sup(chargeText)}</span>
          <span className="ml-2 text-xl font-semibold">{t(`games.atom-builder.el.${p}`)}</span>
        </p>
        <dl className="grid w-full grid-cols-2 gap-x-4 gap-y-1 text-base">
          <dt className="text-muted">{t("games.atom-builder.atomicNumber")}</dt><dd className="font-semibold">{p}</dd>
          <dt className="text-muted">{t("games.atom-builder.massNumber")}</dt><dd className="font-semibold">{p + n}</dd>
          <dt className="text-muted">{t("games.atom-builder.charge")}</dt><dd className="font-semibold">{charge === 0 ? "0" : sup(chargeText)} {charge === 0 ? t("games.atom-builder.neutral") : t(charge > 0 ? "games.atom-builder.positive" : "games.atom-builder.negative")}</dd>
          <dt className="text-muted">{t("games.atom-builder.config")}</dt><dd className="font-semibold">{config.join(", ") || "–"}</dd>
        </dl>
      </div>
    }>
      <div className="grid grid-cols-3 gap-2">
        {(["p", "n", "e"] as const).map((k) => (
          <div key={k} className="flex flex-col items-center gap-1 rounded-2xl border border-line bg-surface p-2">
            <span className={`flex size-8 items-center justify-center rounded-full text-sm font-bold text-white ${k === "p" ? "bg-red-600" : k === "n" ? "bg-slate-500" : "bg-blue-600"}`} aria-hidden="true">
              {k === "p" ? "+" : k === "n" ? "0" : "−"}
            </span>
            <span className="text-sm font-semibold">{t(`games.atom-builder.${k}`)}</span>
            <span className="text-2xl font-bold">{{ p, n, e }[k]}</span>
            <div className="flex gap-1">
              <button type="button" onClick={() => change(k, -1)} aria-label={t("games.atom-builder.remove", { what: t(`games.atom-builder.${k}`) })}
                className="size-11 rounded-xl border border-line text-xl font-bold hover:bg-surface-muted">−</button>
              <button type="button" onClick={() => change(k, 1)} aria-label={t("games.atom-builder.addOne", { what: t(`games.atom-builder.${k}`) })}
                className="size-11 rounded-xl border border-line text-xl font-bold hover:bg-surface-muted">+</button>
            </div>
          </div>
        ))}
      </div>
    </GameShell>
  );
}

function BohrModel({ p, n, config, label }: { p: number; n: number; config: number[]; label: string }) {
  // Protons and neutrons, interleaved so both show throughout the nucleus.
  const nucleus: ("p" | "n")[] = [];
  for (let i = 0; i < Math.max(p, n); i++) { if (i < p) nucleus.push("p"); if (i < n) nucleus.push("n"); }
  return (
    <svg viewBox="-110 -110 220 220" className="h-[min(30dvh,260px)] w-auto" role="img" aria-label={label}>
      {[34, 56, 78, 100].map((r, i) => (
        <circle key={r} r={r} fill="none" stroke="currentColor" strokeOpacity={i < config.length ? 0.45 : 0.12} strokeDasharray="3 3" />
      ))}
      {nucleus.map((kind, i) => {
        const a = i * 2.4, r = 3.2 * Math.sqrt(i);
        return <circle key={i} cx={Math.cos(a) * r} cy={Math.sin(a) * r} r="4.5" fill={kind === "p" ? "#dc2626" : "#64748b"} stroke="#fff" strokeWidth="0.8" />;
      })}
      {config.map((count, s) => (
        <g key={s} className="atom-shell" style={{ animationDuration: `${8 + s * 4}s` }}>
          {Array.from({ length: count }, (_, i) => {
            const r = [34, 56, 78, 100][s], a = (i / count) * Math.PI * 2;
            return <circle key={i} cx={Math.cos(a) * r} cy={Math.sin(a) * r} r="5" fill="#2563eb" stroke="#fff" strokeWidth="1" />;
          })}
        </g>
      ))}
    </svg>
  );
}
