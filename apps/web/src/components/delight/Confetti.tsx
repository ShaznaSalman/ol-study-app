"use client";

import { useMemo } from "react";

const COLORS = ["#f5c542", "#e04a3a", "#3b82c4", "#3fa34d", "#a3367a", "#39e6c3", "#d9902f", "#7c5cc4"];

/** A burst of pixel confetti over the whole screen. Change `run` to fire it again; 0 shows nothing. */
export function Confetti({ run, count = 36 }: { run: number; count?: number }) {
  const bits = useMemo(() => Array.from({ length: count }, (_, i) => {
    // A simple sequence instead of Math.random so the same burst renders the same on every pass.
    const r = (n: number) => ((Math.sin((run % 997) * 7.1 + i * n) + 1) / 2);
    return {
      left: `${r(12.9) * 100}%`, color: COLORS[i % COLORS.length], x: `${(r(4.3) - 0.5) * 160}px`,
      rot: `${Math.round(r(8.7) * 720 - 360)}deg`, delay: `${r(2.1) * 0.5}s`, size: r(5.5) > 0.6 ? 10 : 6,
    };
  }), [run, count]);
  if (!run) return null;
  return (
    <div key={run} className="confetti" aria-hidden="true">
      {bits.map((b, i) => (
        <span key={i} style={{ left: b.left, background: b.color, width: b.size, height: b.size,
          "--x": b.x, "--r": b.rot, "--d": b.delay } as React.CSSProperties} />
      ))}
    </div>
  );
}
