"use client";

import { useCallback, useRef, useState } from "react";
import { MascotGuide, type MascotCue } from "@/components/mascot/MascotGuide";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { LINE_COUNTS, MASCOTS, pickVariant, type Mascot } from "@/lib/mascots";

type Q = { stem: string; options: string[]; answer: number; why: string };

/** A few sample questions per guide, checked in the browser (the real quiz checks on the server). */
const QUESTIONS: Record<Mascot["id"], Q[]> = {
  kemi: [
    { stem: "Which bond forms when electrons are shared?", options: ["Ionic", "Covalent", "Metallic", "Hydrogen"], answer: 1, why: "Atoms share electron pairs in a covalent bond." },
    { stem: "What is the chemical formula of water?", options: ["H₂O", "CO₂", "O₂", "NaCl"], answer: 0, why: "Two hydrogen atoms and one oxygen atom." },
    { stem: "A solution with pH 2 is…", options: ["Neutral", "Basic", "Strongly acidic", "Salty"], answer: 2, why: "pH below 7 is acidic; 2 is strongly acidic." },
    { stem: "Raising the temperature usually makes a reaction…", options: ["Slower", "Faster", "Stop", "Unchanged"], answer: 1, why: "Particles collide more often and with more energy." },
  ],
  fiz: [
    { stem: "The unit of force is the…", options: ["Joule", "Watt", "Newton", "Pascal"], answer: 2, why: "Force is measured in newtons (N)." },
    { stem: "F = m × a is Newton's…", options: ["First law", "Second law", "Third law", "Law of gravity"], answer: 1, why: "The second law links force, mass and acceleration." },
    { stem: "Friction always acts…", options: ["With the motion", "Against the motion", "Upwards", "Nowhere"], answer: 1, why: "Friction opposes relative motion." },
    { stem: "V = I × R is…", options: ["Ohm's law", "Hooke's law", "Boyle's law", "Snell's law"], answer: 0, why: "Ohm's law relates voltage, current and resistance." },
  ],
  bino: [
    { stem: "Which organelle makes food in plant cells?", options: ["Nucleus", "Mitochondrion", "Chloroplast", "Vacuole"], answer: 2, why: "Chloroplasts carry out photosynthesis." },
    { stem: "DNA is found mainly in the…", options: ["Cell wall", "Nucleus", "Ribosome", "Cytoplasm"], answer: 1, why: "Chromosomes in the nucleus carry DNA." },
    { stem: "Photosynthesis gives off…", options: ["Oxygen", "Nitrogen", "Carbon dioxide", "Methane"], answer: 0, why: "Oxygen is released as water is split." },
    { stem: "The basic unit of life is the…", options: ["Tissue", "Organ", "Cell", "Atom"], answer: 2, why: "All living things are made of cells." },
  ],
};

export function MascotDemo() {
  const t = useT();
  const [mascot, setMascot] = useState<Mascot>(MASCOTS.kemi);
  const [index, setIndex] = useState(0);
  const [chosen, setChosen] = useState<number | null>(null);
  const [checking, setChecking] = useState(false);
  const [score, setScore] = useState(0);
  const [finished, setFinished] = useState(false);
  const key = useRef(0);
  const streak = useRef(0);
  const last = useRef<{ correct: number | null; wrong: number | null }>({ correct: null, wrong: null });
  const hello = (m: Mascot): MascotCue => ({ key: ++key.current, anim: "wave",
    say: t("mascot.hello", { name: m.name, subject: t(`mascot.subject.${m.strand}`) }) });
  const [cue, setCue] = useState<MascotCue | null>(() => hello(MASCOTS.kemi));
  const cueMascot = useCallback((c: Omit<MascotCue, "key">) => setCue({ ...c, key: ++key.current }), []);

  const qs = QUESTIONS[mascot.id];
  const q = qs[index];

  const pick = (m: Mascot) => {
    setMascot(m); setIndex(0); setChosen(null); setScore(0); setFinished(false); streak.current = 0;
    setCue(hello(m));
  };

  const choose = (i: number) => {
    if (chosen !== null || checking) return;
    setChecking(true);
    // Pretend server round trip, so the "thinking" pose shows.
    window.setTimeout(() => {
      setChecking(false);
      setChosen(i);
      if (i === q.answer) {
        setScore((s) => s + 1);
        streak.current += 1;
        if (streak.current >= 3) { cueMascot({ anim: "celebrate", sound: "celebrate", say: t("mascot.streak", { n: streak.current }) }); return; }
        const n = pickVariant(LINE_COUNTS.correct, last.current.correct); last.current.correct = n;
        cueMascot({ anim: "correct", sound: "correct", say: t(`mascot.correct${n}`) });
      } else {
        streak.current = 0;
        const n = pickVariant(LINE_COUNTS.wrong, last.current.wrong); last.current.wrong = n;
        cueMascot({ anim: "wrong", sound: "wrong", say: t(`mascot.wrong${n}`) });
      }
    }, 700);
  };

  const next = () => {
    if (index + 1 < qs.length) {
      setIndex(index + 1); setChosen(null);
      if (index + 2 === qs.length) cueMascot({ anim: "talk", say: t("mascot.last") });
      return;
    }
    setFinished(true);
    const pct = (score / qs.length) * 100;
    const subject = t(`mascot.subject.${mascot.strand}`);
    if (pct >= 75) cueMascot({ anim: "celebrate", sound: "celebrate", say: t("mascot.resultHigh", { subject }), stay: true });
    else if (pct >= 40) cueMascot({ anim: "hop", sound: "correct", say: t("mascot.resultMid"), stay: true });
    else cueMascot({ anim: "low", sound: "low", say: t("mascot.resultLow"), stay: true });
  };

  return (
    <div className="flex flex-col gap-5">
      <div role="group" aria-label="Choose a guide" className="flex gap-2">
        {Object.values(MASCOTS).map((m) => (
          <Button key={m.id} variant={m.id === mascot.id ? "primary" : "secondary"} onClick={() => pick(m)} className="flex-1">
            {m.emoji} {m.name} & {m.companion.name}
          </Button>
        ))}
      </div>

      <MascotGuide key={mascot.id} mascot={mascot} cue={cue} rest={checking ? "think" : "idle"} />

      {finished ? (
        <div className="flex flex-col gap-3 rounded-2xl border border-line bg-surface p-4">
          <p className="text-4xl font-bold">{score}<span className="text-2xl text-muted">/{qs.length}</span></p>
          <Button block onClick={() => pick(mascot)}>Play again</Button>
        </div>
      ) : (
        <>
          <p className="text-sm font-medium text-muted">Question {index + 1} of {qs.length}</p>
          <h1 className="text-xl font-semibold">{q.stem}</h1>
          <div className="flex flex-col gap-3">
            {q.options.map((o, i) => {
              const look = chosen === null ? "border-line bg-surface"
                : i === q.answer ? "border-success bg-success/10" : i === chosen ? "border-danger bg-danger/10" : "border-line bg-surface opacity-70";
              return (
                <button key={i} type="button" disabled={chosen !== null || checking} onClick={() => choose(i)}
                  className={`flex min-h-14 w-full items-center gap-3 rounded-2xl border-2 px-4 py-3 text-left ${look}`}>
                  <span className="flex size-7 shrink-0 items-center justify-center rounded-full border border-line text-sm font-semibold">
                    {chosen !== null && i === q.answer ? "✓" : chosen === i ? "✗" : i + 1}
                  </span>
                  {o}
                </button>
              );
            })}
          </div>
          {chosen !== null ? (
            <>
              <p className="text-base"><span className="font-semibold">Why: </span>{q.why}</p>
              <Button block onClick={next}>{index + 1 < qs.length ? "Next" : "See my result"}</Button>
            </>
          ) : null}
        </>
      )}
    </div>
  );
}
