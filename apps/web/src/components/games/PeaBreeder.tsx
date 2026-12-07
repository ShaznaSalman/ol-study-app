"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, GameShell, useGame } from "./GameShell";

type Genotype = "PP" | "Pp" | "pp";
const GENOTYPES: Genotype[] = ["PP", "Pp", "pp"];

/** The offspring genotype from two gametes (the dominant allele is written first). */
export function combine(a: string, b: string): Genotype {
  return [a, b].sort((x, y) => (x === y ? 0 : x === "P" ? -1 : 1)).join("") as Genotype;
}
const purple = (g: Genotype) => g.includes("P");

export function PeaBreeder({ back }: { back: string }) {
  const { cue, say, done, complete, t } = useGame("pea-breeder");
  const [mum, setMum] = useState<Genotype>("Pp");
  const [dad, setDad] = useState<Genotype>("pp");
  const [cells, setCells] = useState<(Genotype | null)[]>([null, null, null, null]);
  const [checked, setChecked] = useState(false);
  const [kids, setKids] = useState<Genotype[]>([]);
  const rows = [...mum], cols = [...dad];
  const answer = rows.flatMap((r) => cols.map((c) => combine(r, c)));

  const setParent = (which: "mum" | "dad", g: Genotype) => {
    (which === "mum" ? setMum : setDad)(g);
    setCells([null, null, null, null]); setChecked(false); setKids([]);
    play("bubble");
  };
  const cycle = (i: number) => {
    if (checked) return;
    const cur = cells[i];
    const next = cur === null ? "PP" : GENOTYPES[(GENOTYPES.indexOf(cur) + 1) % 3];
    setCells(cells.map((c, j) => (j === i ? next : c)));
    play("toggle");
  };
  const check = () => {
    setChecked(true);
    if (cells.every((c, i) => c === answer[i])) { if (!complete("square")) say({ anim: "correct", sound: "correct", say: t("games.pea-breeder.squareRight") }); }
    else say({ anim: "wrong", sound: "wrong", say: t("games.pea-breeder.squareWrong") });
  };
  const grow = () => {
    const out = Array.from({ length: 20 }, () => combine(rows[Math.floor(Math.random() * 2)], cols[Math.floor(Math.random() * 2)]));
    setKids(out);
    play("ribbit");
    const pair = [mum, dad].sort().join("×");
    if ((pair === "PP×pp")) complete("allPurple");
    else if (pair === "Pp×Pp") complete("threeToOne");
    else if (pair === "Pp×pp") complete("oneToOne");
    else say({ anim: "hop", sound: null, say: t("games.pea-breeder.grown") });
  };

  const nPurple = kids.filter(purple).length;
  const expectedPurple = answer.filter(purple).length;

  return (
    <GameShell slug="pea-breeder" cue={cue} done={done} back={back} stage={
      <div className="flex flex-col gap-2">
        <section aria-labelledby="punnett" className="flex flex-col gap-2">
          <h2 id="punnett" className="text-center text-lg font-semibold">{t("games.pea-breeder.square")}</h2>
          <p className="text-center text-sm text-muted">{t("games.pea-breeder.tapHint")}</p>
          <table className="mx-auto border-collapse text-center text-lg">
            <thead>
              <tr><th className="size-12" /><th className="size-16 font-bold text-brand-text">{cols[0]}</th><th className="size-16 font-bold text-brand-text">{cols[1]}</th></tr>
            </thead>
            <tbody>
              {rows.map((r, ri) => (
                <tr key={ri}>
                  <th className="font-bold text-brand-text">{r}</th>
                  {cols.map((c, ci) => {
                    const i = ri * 2 + ci, v = cells[i], wrong = checked && v !== answer[i];
                    return (
                      <td key={ci} className="p-1">
                        <button type="button" onClick={() => cycle(i)} aria-label={t("games.pea-breeder.cell", { a: r, b: c, v: v ?? "?" })}
                          className={`size-16 rounded-xl border-2 text-lg font-bold ${wrong ? "border-danger" : checked ? "border-success" : "border-line"}`}>
                          {v ?? "?"}{checked && wrong ? <span className="block text-xs text-danger">{answer[i]}</span> : null}
                        </button>
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
          <Button onClick={check} disabled={checked || cells.some((c) => c === null)}>{t("games.pea-breeder.check")}</Button>
        </section>
          {kids.length ? (
            <>
              <div className="grid grid-cols-10 gap-1" role="img" aria-label={t("games.pea-breeder.result", { p: nPurple, w: 20 - nPurple })}>
                {kids.map((k, i) => <span key={i} className="plant-grow flex justify-center" style={{ animationDelay: `${i * 40}ms` }}><Flower colour={purple(k) ? "purple" : "white"} size={28} /></span>)}
              </div>
              <p className="text-base font-semibold" aria-live="polite">{t("games.pea-breeder.result", { p: nPurple, w: 20 - nPurple })}</p>
            </>
          ) : null}
      </div>
    }>
      <p className="rounded-xl bg-surface-muted px-3 py-2 text-base">{t("games.pea-breeder.key")}</p>
      {(["mum", "dad"] as const).map((w) => (
        <fieldset key={w} className="flex flex-col gap-2">
          <legend className="mb-1 text-base font-semibold">{t(`games.pea-breeder.${w}`)}</legend>
          <div className="flex flex-wrap gap-2">
            {GENOTYPES.map((g) => (
              <Chip key={g} selected={(w === "mum" ? mum : dad) === g} onClick={() => setParent(w, g)}>
                <Flower colour={purple(g) ? "purple" : "white"} size={18} /> {g}
              </Chip>
            ))}
          </div>
        </fieldset>
      ))}

      <section aria-labelledby="grow" className="flex flex-col gap-2 rounded-2xl border border-line bg-surface p-4">
        <h2 id="grow" className="text-lg font-semibold">{t("games.pea-breeder.growTitle")}</h2>
        <p className="text-base">{t("games.pea-breeder.expected", { p: expectedPurple, w: 4 - expectedPurple })}</p>
        <Button onClick={grow}>{t("games.pea-breeder.grow")}</Button>
      </section>
    </GameShell>
  );
}

function Flower({ colour, size }: { colour: "purple" | "white"; size: number }) {
  const petal = colour === "purple" ? "#7e22ce" : "#f8fafc";
  return (
    <svg viewBox="0 0 20 24" width={size} height={size * 1.2} aria-hidden="true" className="inline-block align-middle">
      <rect x="9" y="12" width="2" height="12" fill="#15803d" />
      <rect x="11" y="17" width="5" height="2" fill="#22c55e" />
      {[[10, 3], [15, 8], [10, 13], [5, 8]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="4" fill={petal} stroke="#334155" strokeWidth="0.8" />)}
      <circle cx="10" cy="8" r="2.5" fill="#facc15" />
    </svg>
  );
}
