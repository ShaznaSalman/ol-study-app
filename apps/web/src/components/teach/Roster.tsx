"use client";

import { useMemo, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";

export type Student = { handle: string; answered_week: number; accuracy_week: number | null; last_active: string | null; grades: Record<string, string>; flagged: number };
export type HeatCell = { handle: string; chapter_id: string; answered: number; accuracy: number };
export type Chapter = { chapter_id: string; number: number; title: string };

type Key = "handle" | "answered_week" | "accuracy_week" | "last_active";
const pct = (x: number | null) => (x === null ? "—" : `${Math.round(x * 100)}%`);
const dateFmt = new Intl.DateTimeFormat("en-LK", { day: "numeric", month: "short", timeZone: "Asia/Colombo" });

/** CSV of the roster and heat map: handles only, never names, emails or ids. */
export function rosterCsv(students: Student[], chapters: Chapter[], heat: HeatCell[]): string {
  const cell = (v: string | number) => (/[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : String(v));
  const acc = new Map(heat.map((h) => [`${h.handle}|${h.chapter_id}`, h]));
  const head = ["handle", "answered_this_week", "accuracy_this_week", "last_active", "grades", ...chapters.map((c) => `ch${c.number} accuracy`)];
  const rows = students.map((s) => [
    s.handle, s.answered_week, s.accuracy_week === null ? "" : Math.round(s.accuracy_week * 100), s.last_active ?? "",
    Object.entries(s.grades).map(([k, v]) => `${k} ${v}`).join("; "),
    ...chapters.map((c) => { const h = acc.get(`${s.handle}|${c.chapter_id}`); return h ? Math.round(h.accuracy * 100) : ""; }),
  ]);
  return [head, ...rows].map((r) => r.map(cell).join(",")).join("\n");
}

/** Sortable roster and the students x chapters heat map (one hue, darker = more accurate, number always shown). */
export function Roster({ students, chapters, heat, className }: { students: Student[]; chapters: Chapter[]; heat: HeatCell[]; className: string }) {
  const t = useT();
  const [key, setKey] = useState<Key>("handle");
  const [asc, setAsc] = useState(true);
  const sorted = useMemo(() => [...students].sort((a, b) => {
    const va = a[key] ?? -1, vb = b[key] ?? -1;
    return (va < vb ? -1 : va > vb ? 1 : 0) * (asc ? 1 : -1);
  }), [students, key, asc]);
  const byCell = new Map(heat.map((h) => [`${h.handle}|${h.chapter_id}`, h]));

  function sortBy(k: Key) { if (k === key) setAsc(!asc); else { setKey(k); setAsc(k === "handle"); } }
  function download() {
    const blob = new Blob([rosterCsv(students, chapters, heat)], { type: "text/csv" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `${className.replace(/[^A-Za-z0-9]+/g, "-")}-progress.csv`;
    a.click();
    URL.revokeObjectURL(a.href);
  }
  const th = (k: Key, label: string) => (
    <th scope="col" aria-sort={key === k ? (asc ? "ascending" : "descending") : "none"} className="py-2">
      <button type="button" onClick={() => sortBy(k)} className="min-h-11 font-semibold">{label}{key === k ? (asc ? " ▲" : " ▼") : ""}</button>
    </th>
  );

  return (
    <div className="flex flex-col gap-5">
      <div className="overflow-x-auto">
        <table className="w-full text-left text-base" data-testid="roster">
          <caption className="sr-only">{t("teach.roster")}</caption>
          <thead className="text-sm text-muted"><tr>
            {th("handle", t("teach.handle"))}{th("answered_week", t("teach.week"))}{th("accuracy_week", t("teach.accuracy"))}
            {th("last_active", t("teach.lastActive"))}<th scope="col">{t("teach.grades")}</th>
          </tr></thead>
          <tbody>
            {sorted.map((s) => (
              <tr key={s.handle} className="border-t border-line" data-testid={`roster-${s.handle}`}>
                <td className="py-2 font-mono tracking-wider">{s.handle}{s.flagged ? " 🚩" : ""}</td>
                <td>{s.answered_week}</td>
                <td>{pct(s.accuracy_week)}</td>
                <td>{s.last_active ? dateFmt.format(new Date(s.last_active)) : t("teach.never")}</td>
                <td>{Object.entries(s.grades).map(([k, v]) => `${k} ${v}`).join(", ") || "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <Button variant="secondary" className="self-start" onClick={download}>{t("teach.csv")}</Button>

      <section aria-labelledby="heat" className="flex flex-col gap-2">
        <h3 id="heat" className="font-semibold">{t("teach.heat")}</h3>
        <p className="text-sm text-muted">{t("teach.heatHint")}</p>
        <div className="overflow-x-auto">
          <table className="border-separate border-spacing-0.5 text-sm">
            <thead><tr><th scope="col" className="sr-only">{t("teach.handle")}</th>
              {chapters.map((c) => <th key={c.chapter_id} scope="col" title={c.title} className="min-w-11 font-semibold">{c.number}</th>)}</tr></thead>
            <tbody>
              {sorted.map((s) => (
                <tr key={s.handle}>
                  <th scope="row" className="pr-2 text-left font-mono">{s.handle}</th>
                  {chapters.map((c) => {
                    const h = byCell.get(`${s.handle}|${c.chapter_id}`);
                    const mix = h ? 10 + Math.round(h.accuracy * 50) : 0;      // 10-60% of the chart colour: text stays readable
                    return (
                      <td key={c.chapter_id} className="h-11 min-w-11 rounded text-center text-ink"
                        style={{ background: h ? `color-mix(in srgb, var(--c-chart) ${mix}%, var(--c-surface))` : "var(--c-surface-muted)" }}
                        title={`${s.handle} · ${c.title}`}>
                        {h ? <>{Math.round(h.accuracy * 100)}<span className="text-xs"> ({h.answered})</span></> : "·"}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
