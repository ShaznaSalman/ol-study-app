"use client";

import { useId, useState } from "react";

type WeekPoint = { week: string; label: string; value: number | null; n: number };

/** Percent (0-1) or whole seconds, using the caller's "{n} s" template. */
function formatter(kind: "percent" | "seconds", secondsTemplate: string) {
  const pct = new Intl.NumberFormat("en-LK", { style: "percent", maximumFractionDigits: 0 });
  return (v: number) => kind === "percent" ? pct.format(v) : secondsTemplate.replace("{n}", String(Math.round(v)));
}

/**
 * One measure over 12 weeks: a single 2 px line with markers, gaps for weeks without answers,
 * a hover/focus tooltip per week, and a table view. One series, so the title names it (no legend).
 * Accuracy and time are two separate charts on the same week axis, never one chart with two scales.
 */
export function WeekLine({ title, points, kind, secondsTemplate = "{n} s", max, noWeek, tableLabel, columns }: {
  title: string;
  points: WeekPoint[];
  kind: "percent" | "seconds";
  secondsTemplate?: string;
  max: number;
  noWeek: string;
  tableLabel: string;
  columns: [string, string, string];
}) {
  const id = useId();
  const format = formatter(kind, secondsTemplate);
  const [active, setActive] = useState<number | null>(null);
  const W = 320, H = 96, L = 36, R = 8, T = 8, B = 18;
  const x = (i: number) => L + (i * (W - L - R)) / Math.max(1, points.length - 1);
  const y = (v: number) => T + (1 - Math.min(v, max) / max) * (H - T - B);

  const runs: { i: number; v: number }[][] = [];
  let run: { i: number; v: number }[] = [];
  points.forEach((p, i) => {
    if (p.value === null) { if (run.length) runs.push(run); run = []; } else run.push({ i, v: p.value });
  });
  if (run.length) runs.push(run);
  const a = active !== null ? points[active] : null;

  return (
    <figure className="flex flex-col gap-1">
      <figcaption className="text-sm font-semibold">{title}</figcaption>
      <div className="relative">
        <svg viewBox={`0 0 ${W} ${H}`} className="h-auto w-full" role="img" aria-labelledby={`${id}-t`}
          onMouseLeave={() => setActive(null)}>
          <title id={`${id}-t`}>{title}</title>
          {[0, 0.5, 1].map((f) => (
            <g key={f}>
              <line x1={L} x2={W - R} y1={y(max * f)} y2={y(max * f)} className="stroke-line" strokeWidth={1} />
              <text x={L - 4} y={y(max * f) + 3} textAnchor="end" className="fill-muted" fontSize={9}>{format(max * f)}</text>
            </g>
          ))}
          <text x={L} y={H - 4} className="fill-muted" fontSize={9}>{points[0]?.label.replace(/^\D*/, "") ?? ""}</text>
          <text x={W - R} y={H - 4} textAnchor="end" className="fill-muted" fontSize={9}>
            {points.at(-1)?.label.replace(/^\D*/, "") ?? ""}
          </text>
          {active !== null ? <line x1={x(active)} x2={x(active)} y1={T} y2={H - B} className="stroke-muted" strokeWidth={1} strokeDasharray="2 2" /> : null}
          {runs.map((r, k) => r.length > 1 ? (
            <polyline key={k} fill="none" stroke="var(--c-chart)" strokeWidth={2} strokeLinejoin="round" strokeLinecap="round"
              points={r.map((p) => `${x(p.i)},${y(p.v)}`).join(" ")} />
          ) : null)}
          {points.map((p, i) => p.value !== null ? (
            <circle key={i} cx={x(i)} cy={y(p.value)} r={active === i ? 5 : 4} fill="var(--c-chart)"
              stroke="var(--c-surface)" strokeWidth={2} />
          ) : null)}
          {points.map((p, i) => (
            <rect key={`hit-${i}`} x={x(i) - (W - L - R) / (2 * Math.max(1, points.length - 1))} y={0}
              width={(W - L - R) / Math.max(1, points.length - 1)} height={H} fill="transparent"
              tabIndex={0} aria-label={`${p.label}: ${p.value !== null ? format(p.value) : noWeek}`}
              onMouseEnter={() => setActive(i)} onFocus={() => setActive(i)} onBlur={() => setActive(null)} />
          ))}
        </svg>
        {a ? (
          <div role="status" className="pointer-events-none absolute top-0 rounded-lg border border-line bg-surface px-2 py-1 text-sm shadow-sm"
            style={{ left: `${(x(active!) / W) * 100}%`, transform: `translateX(${active! > points.length / 2 ? "-100%" : "0"})` }}>
            <span className="block text-muted">{a.label}</span>
            <span className="font-semibold">{a.value !== null ? format(a.value) : noWeek}</span>
            {a.n ? <span className="text-muted"> · {a.n}</span> : null}
          </div>
        ) : null}
      </div>
      <details className="text-sm">
        <summary className="inline-flex min-h-11 cursor-pointer items-center text-brand-text">{tableLabel}</summary>
        <table className="w-full text-left">
          <thead><tr>{columns.map((c) => <th key={c} scope="col" className="py-1 font-semibold">{c}</th>)}</tr></thead>
          <tbody>
            {points.map((p) => (
              <tr key={p.week} className="border-t border-line">
                <td className="py-1">{p.label}</td>
                <td className="py-1">{p.value !== null ? format(p.value) : noWeek}</td>
                <td className="py-1">{p.n}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </details>
    </figure>
  );
}
