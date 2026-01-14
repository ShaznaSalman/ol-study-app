/**
 * 30-day accuracy sparkline as inline SVG (no chart library). Days without answers are gaps, not
 * zeros; a single answered day is drawn as a dot. The accessible summary is given by the caller.
 */
type DayPoint = { day: string; attempts: number; correct: number };

export function lastNDays(n: number, now: Date = new Date()): string[] {
  const fmt = new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Colombo", year: "numeric", month: "2-digit", day: "2-digit" });
  const today = new Date(`${fmt.format(now)}T00:00:00Z`);
  return Array.from({ length: n }, (_, i) => new Date(today.getTime() - (n - 1 - i) * 86400000).toISOString().slice(0, 10));
}

export function Sparkline({ points, label, days = 30 }: { points: DayPoint[]; label: string; days?: number }) {
  const W = 300, H = 64, PAD = 4;
  const by = new Map(points.map((p) => [p.day, p]));
  const series = lastNDays(days).map((day, i) => {
    const p = by.get(day);
    return { i, value: p && p.attempts ? p.correct / p.attempts : null };
  });
  const x = (i: number) => PAD + (i * (W - 2 * PAD)) / (days - 1);
  const y = (v: number) => H - PAD - v * (H - 2 * PAD);

  // Split into runs of consecutive answered days.
  const runs: { i: number; value: number }[][] = [];
  let run: { i: number; value: number }[] = [];
  for (const s of series) {
    if (s.value === null) { if (run.length) runs.push(run); run = []; }
    else run.push({ i: s.i, value: s.value });
  }
  if (run.length) runs.push(run);

  return (
    <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={label} className="h-16 w-full text-brand" preserveAspectRatio="none">
      <line x1={PAD} x2={W - PAD} y1={y(0.75)} y2={y(0.75)} className="stroke-line" strokeDasharray="4 4" strokeWidth={1} />
      {runs.map((r, k) => r.length === 1
        ? <circle key={k} cx={x(r[0].i)} cy={y(r[0].value)} r={3} fill="currentColor" />
        : <polyline key={k} fill="none" stroke="currentColor" strokeWidth={2} strokeLinejoin="round" strokeLinecap="round"
            vectorEffect="non-scaling-stroke" points={r.map((p) => `${x(p.i)},${y(p.value)}`).join(" ")} />)}
    </svg>
  );
}
