"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { play } from "@/lib/sfx";
import { Chip, Choices, GameShell, Readouts, Slider, useGame } from "./GameShell";

type P = { back: string };

/* ---------- Food Test Lab (G10 C01) ---------- */

type Nutrient = "starch" | "sugar" | "protein" | "lipid";
const FOODS: Record<string, Nutrient[]> = {
  bread: ["starch"], potato: ["starch"], glucose: ["sugar"], appleJuice: ["sugar"], eggWhite: ["protein"],
  oil: ["lipid"], milk: ["sugar", "protein", "lipid"], groundnut: ["protein", "lipid"],
};
/** Each test: the nutrient it detects, and the colour before / after a positive result. */
const TESTS: Record<string, { finds: Nutrient; before: string; after: string }> = {
  iodine: { finds: "starch", before: "#c2771b", after: "#1e1b4b" },
  benedict: { finds: "sugar", before: "#2563eb", after: "#c2410c" },
  biuret: { finds: "protein", before: "#3b82f6", after: "#7e22ce" },
  sudan: { finds: "lipid", before: "#fca5a5", after: "#dc2626" },
};

export function FoodTests({ back }: P) {
  const { cue, say, done, complete, t } = useGame("food-tests");
  const [food, setFood] = useState("bread");
  const [test, setTest] = useState<string | null>(null);
  const [found, setFound] = useState<Record<string, Set<Nutrient>>>({});
  const result = test ? FOODS[food].includes(TESTS[test].finds) : null;

  const run = (name: string) => {
    setTest(name);
    const spec = TESTS[name];
    const positive = FOODS[food].includes(spec.finds);
    play("bloop");
    if (!positive) { say({ anim: "nod", say: t("games.food-tests.negative", { test: t(`games.food-tests.tests.${name}`) }) }); return; }
    const mine = new Set(found[food] ?? []).add(spec.finds);
    setFound({ ...found, [food]: mine });
    if (food === "milk" && mine.size === 3) { complete("milk"); return; }
    if (!complete(spec.finds)) say({ anim: "correct", sound: "correct", say: t(`games.food-tests.positive.${spec.finds}`) });
  };

  const colour = test ? (result ? TESTS[test].after : TESTS[test].before) : "#e2e8f0";
  return (
    <GameShell slug="food-tests" cue={cue} done={done} back={back} stage={
      <div className="flex flex-col items-center gap-2">
        <svg viewBox="0 0 100 200" className="h-[min(28dvh,220px)] w-auto" role="img" aria-label={t("games.food-tests.tubeLabel")}>
          <defs><clipPath id="ft"><path d="M30 10 V160 a20 20 0 0 0 40 0 V10 Z" /></clipPath></defs>
          <g clipPath="url(#ft)">
            <rect x="0" y="70" width="100" height="140" fill={colour} className="transition-[fill] duration-700" />
            {test === "sudan" && result ? <rect x="0" y="70" width="100" height="16" fill="#b91c1c" /> : null}
          </g>
          <path d="M30 10 V160 a20 20 0 0 0 40 0 V10" fill="none" stroke="currentColor" strokeWidth="3" />
        </svg>
        <p className="text-center text-base font-semibold" aria-live="polite">
          {test ? t(result ? `games.food-tests.positive.${TESTS[test].finds}` : "games.food-tests.noChange") : t("games.food-tests.pickTest")}
        </p>
      </div>
    }>
      <Choices label={t("games.food-tests.pickFood")}>
        {Object.keys(FOODS).map((f) => <Chip key={f} selected={food === f} onClick={() => { setFood(f); setTest(null); }}>{t(`games.food-tests.foods.${f}`)}</Chip>)}
      </Choices>
      <Choices label={t("games.food-tests.pickTestLabel")}>
        {Object.keys(TESTS).map((x) => <Chip key={x} selected={test === x} onClick={() => run(x)}>{t(`games.food-tests.tests.${x}`)}</Chip>)}
      </Choices>
      <p className="text-sm text-muted">{t("games.food-tests.found", { list: [...(found[food] ?? [])].map((n) => t(`games.food-tests.nutrients.${n}`)).join(", ") || "–" })}</p>
    </GameShell>
  );
}

/* ---------- Key Quest (G10 C13): a dichotomous key ---------- */

type KeyNode = { q: string; yes: string; no: string } | { group: string };
const KEY: Record<string, KeyNode> = {
  start: { q: "backbone", yes: "feathers", no: "jointedLegs" },
  feathers: { q: "feathers", yes: "birds", no: "fur" },
  fur: { q: "fur", yes: "mammals", no: "fins" },
  fins: { q: "fins", yes: "fish", no: "moistSkin" },
  moistSkin: { q: "moistSkin", yes: "amphibians", no: "reptiles" },
  jointedLegs: { q: "jointedLegs", yes: "sixLegs", no: "annelids" },
  sixLegs: { q: "sixLegs", yes: "insects", no: "arachnids" },
  birds: { group: "birds" }, mammals: { group: "mammals" }, fish: { group: "fish" }, amphibians: { group: "amphibians" },
  reptiles: { group: "reptiles" }, insects: { group: "insects" }, arachnids: { group: "arachnids" }, annelids: { group: "annelids" },
};
const ANIMALS: Record<string, { emoji: string; group: string; traits: Record<string, boolean> }> = {
  parrot: { emoji: "🦜", group: "birds", traits: { backbone: true, feathers: true } },
  cat: { emoji: "🐈", group: "mammals", traits: { backbone: true, feathers: false, fur: true } },
  tilapia: { emoji: "🐟", group: "fish", traits: { backbone: true, feathers: false, fur: false, fins: true } },
  frog: { emoji: "🐸", group: "amphibians", traits: { backbone: true, feathers: false, fur: false, fins: false, moistSkin: true } },
  cobra: { emoji: "🐍", group: "reptiles", traits: { backbone: true, feathers: false, fur: false, fins: false, moistSkin: false } },
  butterfly: { emoji: "🦋", group: "insects", traits: { backbone: false, jointedLegs: true, sixLegs: true } },
  spider: { emoji: "🕷️", group: "arachnids", traits: { backbone: false, jointedLegs: true, sixLegs: false } },
  earthworm: { emoji: "🪱", group: "annelids", traits: { backbone: false, jointedLegs: false } },
};
const VERTEBRATES = ["parrot", "cat", "tilapia", "frog", "cobra"];

export function KeyQuest({ back }: P) {
  const { cue, say, done, complete, t } = useGame("key-quest");
  const [animal, setAnimal] = useState("frog");
  const [node, setNode] = useState("start");
  const [path, setPath] = useState<string[]>([]);
  const [named, setNamed] = useState<Set<string>>(new Set());
  const here = KEY[node];
  const a = ANIMALS[animal];

  const pick = (x: string) => { setAnimal(x); setNode("start"); setPath([]); play("bubble"); };
  const answer = (yes: boolean) => {
    if ("group" in here) return;
    if (a.traits[here.q] !== yes) { say({ anim: "wrong", sound: "wrong", say: t("games.key-quest.lookAgain") }); return; }
    const next = yes ? here.yes : here.no;
    setPath([...path, `${t(`games.key-quest.q.${here.q}`)} ${yes ? "✓" : "✗"}`]);
    setNode(next);
    const end = KEY[next];
    if ("group" in end) {
      const now = new Set(named).add(animal);
      setNamed(now);
      if (VERTEBRATES.every((v) => now.has(v)) && complete("vertebrates")) return;
      if (Object.keys(ANIMALS).filter((x) => !VERTEBRATES.includes(x)).every((v) => now.has(v)) && complete("invertebrates")) return;
      if (now.size === Object.keys(ANIMALS).length && complete("all")) return;
      say({ anim: "correct", sound: "correct", say: t("games.key-quest.itIs", { group: t(`games.key-quest.groups.${end.group}`) }) });
    } else play("toggle");
  };

  return (
    <GameShell slug="key-quest" cue={cue} done={done} back={back} stage={
      <div className="flex flex-col items-center gap-2 text-center">
        <span className="text-7xl" aria-hidden="true">{a.emoji}</span>
        <p className="text-lg font-semibold">{t(`games.key-quest.animals.${animal}`)}</p>
        <ol className="flex flex-wrap justify-center gap-1 text-sm">{path.map((s, i) => <li key={i} className="rounded-lg bg-surface-muted px-2 py-0.5">{s}</li>)}</ol>
        <p className="text-xl font-bold" aria-live="polite">
          {"group" in here ? `→ ${t(`games.key-quest.groups.${here.group}`)}` : t(`games.key-quest.q.${here.q}`)}
        </p>
        {"group" in here ? null : (
          <div className="flex gap-2"><Button onClick={() => answer(true)}>{t("games.yes")}</Button><Button variant="secondary" onClick={() => answer(false)}>{t("games.no")}</Button></div>
        )}
      </div>
    }>
      <Choices label={t("games.key-quest.pickAnimal")}>
        {Object.entries(ANIMALS).map(([k, v]) => <Chip key={k} selected={animal === k} onClick={() => pick(k)}>{named.has(k) ? "✓ " : ""}{v.emoji} {t(`games.key-quest.animals.${k}`)}</Chip>)}
      </Choices>
      <p className="text-sm text-muted">{t("games.key-quest.how")}</p>
    </GameShell>
  );
}

/* ---------- Flower Parts (G10 C14) ---------- */

const FLOWER_PARTS: Record<string, [number, number]> = {
  petal: [62, 70], sepal: [92, 196], anther: [124, 48], filament: [128, 100], stigma: [160, 34], style: [160, 92], ovary: [160, 168], receptacle: [160, 212],
};

export function FlowerParts({ back }: P) {
  const { cue, say, done, complete, t } = useGame("flower-parts");
  const [pick, setPick] = useState<string | null>(null);
  const [labelled, setLabelled] = useState<Set<string>>(new Set());
  const [pollen, setPollen] = useState<"none" | "picked" | "landed">("none");
  const parts = Object.keys(FLOWER_PARTS);

  const place = (part: string) => {
    if (labelled.has(part)) return;
    if (!pick) { say({ anim: "talk", say: t("games.flower-parts.pickFirst") }); return; }
    if (pick !== part) { say({ anim: "wrong", sound: "wrong", say: t("games.flower-parts.notThere") }); return; }
    const next = new Set(labelled).add(part);
    setLabelled(next); setPick(null);
    if (next.size === parts.length) { if (!complete("label")) say({ anim: "celebrate", sound: "celebrate", say: t("games.flower-parts.allDone") }); }
    else say({ anim: "correct", sound: "correct", say: t(`games.flower-parts.jobs.${part}`) });
  };
  const pollinate = (part: string) => {
    if (pollen === "none" && part === "anther") { setPollen("picked"); play("bloop"); say({ anim: "idea", say: t("games.flower-parts.gotPollen") }); }
    else if (pollen === "picked" && part === "stigma") { setPollen("landed"); if (!complete("pollinate")) say({ anim: "correct", sound: "correct", say: t("games.flower-parts.pollinated") }); }
    else if (pollen === "picked") say({ anim: "wrong", sound: "wrong", say: t("games.flower-parts.notStigma") });
  };

  return (
    <GameShell slug="flower-parts" cue={cue} done={done} back={back} stage={
      <svg viewBox="0 0 320 240" className="w-full max-lg:max-h-[34dvh]" role="img" aria-label={t("games.flower-parts.drawing")}>
        <rect x="156" y="200" width="8" height="40" fill="#15803d" />
        <ellipse cx="160" cy="206" rx="30" ry="9" fill="#65a30d" />
        <path d="M130 200 L96 186 L132 192 Z M190 200 L224 186 L188 192 Z" fill="#16a34a" />
        <path d="M130 196 C70 190 40 110 70 60 C100 110 120 150 140 190 Z M190 196 C250 190 280 110 250 60 C220 110 200 150 180 190 Z" fill="#f472b6" stroke="#be185d" strokeWidth="2" />
        <ellipse cx="160" cy="172" rx="20" ry="18" fill="#a3e635" stroke="#4d7c0f" strokeWidth="2" />
        {[150, 160, 170].map((x) => <circle key={x} cx={x} cy={174} r="3.5" fill="#fef9c3" stroke="#65a30d" />)}
        <rect x="157" y="56" width="6" height="100" fill="#84cc16" />
        <ellipse cx="160" cy="48" rx="12" ry="7" fill={pollen === "landed" ? "#facc15" : "#65a30d"} stroke="#3f6212" strokeWidth="2" />
        {[[124, 50, 134, 190], [196, 50, 186, 190]].map(([x, y, bx, by], i) => (
          <g key={i}><line x1={x} y1={y + 6} x2={bx} y2={by} stroke="#facc15" strokeWidth="3" /><ellipse cx={x} cy={y} rx="9" ry="6" fill="#f59e0b" stroke="#92400e" strokeWidth="1.5" /></g>
        ))}
        {pollen === "picked" ? <circle cx="300" cy="20" r="8" fill="#facc15" stroke="#92400e" /> : null}
        {parts.map((p, i) => {
          const [x, y] = FLOWER_PARTS[p]; const ok = labelled.has(p);
          return (
            <g key={p}>
              <circle cx={x} cy={y} r="10" fill={ok ? "#16a34a" : "#0f172a"} stroke="#fff" strokeWidth="2" />
              <text x={x} y={y + 4} textAnchor="middle" fontSize="10" fontWeight="700" fill="#fff">{ok ? "✓" : i + 1}</text>
              {ok ? <text x={x < 160 ? x - 14 : x + 14} y={y + 4} textAnchor={x < 160 ? "end" : "start"} fontSize="10" fontWeight="700" fill="currentColor" stroke="var(--c-surface)" strokeWidth="3" paintOrder="stroke">{t(`games.flower-parts.parts.${p}`)}</text> : null}
            </g>
          );
        })}
      </svg>
    }>
      <div className="grid grid-cols-4 gap-1" role="group" aria-label={t("games.flower-parts.markers")}>
        {parts.map((p, i) => (
          <button key={p} type="button" onClick={() => place(p)} disabled={labelled.has(p)} aria-label={t("games.flower-parts.marker", { n: i + 1 })}
            className={`min-h-11 rounded-lg border-2 font-semibold ${labelled.has(p) ? "border-success text-success" : pick ? "border-brand" : "border-line"}`}>
            {labelled.has(p) ? "✓" : i + 1}
          </button>
        ))}
      </div>
      <Choices label={t("games.flower-parts.labels")}>
        {parts.filter((p) => !labelled.has(p)).map((p) => <Chip key={p} selected={pick === p} onClick={() => setPick(pick === p ? null : p)}>{t(`games.flower-parts.parts.${p}`)}</Chip>)}
      </Choices>
      <Choices label={t("games.flower-parts.beTheBee")}>
        <Chip onClick={() => pollinate("anther")} selected={pollen === "picked"}>🐝 {t("games.flower-parts.parts.anther")}</Chip>
        <Chip onClick={() => pollinate("stigma")} disabled={pollen === "none"}>🐝 {t("games.flower-parts.parts.stigma")}</Chip>
        <Chip onClick={() => setPollen("none")}>↺</Chip>
      </Choices>
    </GameShell>
  );
}

/* ---------- Pondweed Lab (G11 C02): limiting factors of photosynthesis ---------- */

/** Bubbles per minute from Elodea: the scarcest factor limits the rate; enzymes slow when cold and break above 40 °C. */
export function bubbleRate(distanceCm: number, tempC: number, co2: "low" | "high") {
  const light = Math.min(1, (10 / distanceCm) ** 2 * 1.2);
  const carbon = co2 === "high" ? 1 : 0.35;
  const temp = tempC <= 30 ? Math.max(0.1, (tempC - 5) / 25) : tempC <= 40 ? 1 - (tempC - 30) * 0.03 : Math.max(0, 0.7 - (tempC - 40) * 0.14);
  const factors = { light, carbon, temp };
  const limit = (Object.keys(factors) as (keyof typeof factors)[]).reduce((m, k) => (factors[k] < factors[m] ? k : m), "light");
  return { rate: Math.round(60 * Math.min(light, carbon, temp)), limit };
}

export function Pondweed({ back }: P) {
  const { cue, say, done, complete, t } = useGame("pondweed");
  const [d, setD] = useState(30);
  const [temp, setTemp] = useState(25);
  const [co2, setCo2] = useState<"low" | "high">("low");
  const { rate, limit } = bubbleRate(d, temp, co2);

  const count = () => {
    play("bloop");
    if (rate >= 54) { if (complete("fastest")) return; }
    if (temp >= 45 && complete("hot")) return;
    if (d >= 50 && rate <= 6 && complete("dark")) return;
    if (limit === "carbon" && d <= 15 && co2 === "low" && complete("co2")) return;
    say({ anim: rate > 30 ? "correct" : "think", say: t("games.pondweed.counted", { n: rate, limit: t(`games.pondweed.limits.${limit}`) }) });
  };
  const bubbles = Math.min(12, Math.round(rate / 5));
  return (
    <GameShell slug="pondweed" cue={cue} done={done} back={back} stage={
      <div className="flex flex-col items-center gap-1">
        <svg viewBox="0 0 320 200" className="w-full max-lg:max-h-[30dvh]" role="img" aria-label={t("games.pondweed.drawing", { n: rate })}>
          <g transform={`translate(${20 + (50 - d) * 2.6} 60)`}>
            <path d="M0 0 h30 l10 30 h-50 z" fill="#94a3b8" />
            <circle cx="15" cy="34" r="8" fill="#fde047" opacity={Math.min(1, 300 / (d * d) + 0.2)} />
          </g>
          <rect x="180" y="40" width="110" height="150" rx="6" fill="#bae6fd" fillOpacity="0.5" stroke="currentColor" strokeWidth="2" />
          <path d="M235 180 C225 150 245 120 232 90 M235 180 C250 150 222 125 240 100" stroke="#16a34a" strokeWidth="4" fill="none" />
          <path d="M205 120 L235 92 L265 120" fill="none" stroke="currentColor" strokeWidth="2" />
          <rect x="230" y="20" width="10" height="72" fill="none" stroke="currentColor" strokeWidth="2" />
          {Array.from({ length: bubbles }, (_, i) => (
            <circle key={i} cx={233 + (i % 3) * 2} cy={88} r="2.5" fill="#fff" stroke="#0284c7" className="lab-bubble" style={{ animationDelay: `${i * (1.2 / Math.max(1, bubbles))}s`, animationDuration: "1.2s" }} />
          ))}
          <text x="100" y="190" textAnchor="middle" fontSize="12" fill="currentColor">{d} cm</text>
        </svg>
      </div>
    }>
      <Readouts rows={[[t("games.pondweed.rate"), `${rate} / min`], [t("games.pondweed.limiting"), t(`games.pondweed.limits.${limit}`)]]} />
      <Slider label={t("games.pondweed.distance", { d })} value={d} min={10} max={50} onChange={setD} />
      <Slider label={t("games.pondweed.temp", { t: temp })} value={temp} min={5} max={50} onChange={setTemp} />
      <Choices label={t("games.pondweed.co2")}>
        {(["low", "high"] as const).map((c) => <Chip key={c} selected={co2 === c} onClick={() => setCo2(c)}>{t(`games.pondweed.co2${c === "low" ? "Low" : "High"}`)}</Chip>)}
      </Choices>
      <Button onClick={count}>{t("games.pondweed.count")}</Button>
    </GameShell>
  );
}
