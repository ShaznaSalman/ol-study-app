"use client";

import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { MascotGuide, type MascotCue } from "@/components/mascot/MascotGuide";
import { useT } from "@/i18n/provider";
import { collect, setCount, unlock } from "@/lib/achievements";
import { showFact } from "@/lib/facts";
import { GAMES, gameBySlug, loadDone, saveDone, type GameSlug } from "@/lib/games";
import { play } from "@/lib/sfx";
import type { MascotAnim } from "@/lib/mascots";
import type { Sfx } from "@/lib/sfx";

type Say = { anim: MascotAnim; say?: string | null; sound?: Sfx | null; stay?: boolean };

/** When a game last showed a fun fact (at most one every 3 minutes, across games). */
let lastFact = 0;

/** Guide cues and challenge progress for one game. */
export function useGame(slug: GameSlug) {
  const t = useT();
  const game = gameBySlug(slug)!;
  const key = useRef(0);
  const [cue, setCue] = useState<MascotCue>(() => ({ key: 0, anim: "wave", say: t(`games.${slug}.hello`) }));
  const say = useCallback((c: Say) => setCue({ ...c, key: ++key.current }), []);
  const [done, setDone] = useState<Set<string>>(() => new Set());
  const doneRef = useRef(done);
  doneRef.current = done;

  useEffect(() => { setDone(loadDone(slug)); collect("games", slug); }, [slug]);

  /** Marks a challenge done (once); the guide cheers, and celebrates when every challenge is done. */
  const complete = useCallback((id: string) => {
    if (doneRef.current.has(id)) return false;
    const next = new Set(doneRef.current).add(id);
    doneRef.current = next;
    setDone(next);
    saveDone(slug, next);
    const name = t(`games.${slug}.challenges.${id}`);
    const all = game.challenges.every((c) => next.has(c));
    if (all) say({ anim: "celebrate", sound: "celebrate", say: t("games.allDone"), stay: true });
    else say({ anim: "celebrate", sound: "celebrate", say: t("games.challengeDone", { name }) });
    // Badges for stars, and now and then a fun fact from this game's subject.
    unlock("first_star");
    if (all) unlock("game_master");
    setCount("stars", GAMES.reduce((n, g) => n + loadDone(g.slug).size, 0));
    if (Date.now() - lastFact > 180_000) {
      lastFact = Date.now();
      window.setTimeout(() => showFact(game.guide.strand), 2500);
    }
    return true;
  }, [game, slug, say, t]);

  return { game, cue, say, done, complete, t };
}

const MAX_HP = 5;

/** A pixel heart for the HUD: full, or an empty outline. */
function Heart({ full }: { full: boolean }) {
  return (
    <svg viewBox="0 0 9 8" className="heart" shapeRendering="crispEdges" aria-hidden="true">
      <path d="M1 0h2v1h1v1h1V1h1V0h2v1h1v3H8v1H7v1H6v1H5v1H4V7H3V6H2V5H1V4H0V1h1z" fill={full ? "#e04a3a" : "transparent"}
        stroke="#f4f1e8" strokeWidth="0.6" />
      {full ? <path d="M2 1h1v1H2z" fill="#ffb3a8" /> : null}
    </svg>
  );
}

type Pop = { id: number; text: string; color: string };

/**
 * Hearts, score and combo, worked out from the guide's reactions: a right answer ("correct") scores 10 (more in
 * a combo) and heals a heart, a finished challenge ("celebrate") scores 50 and heals fully, a mistake ("wrong")
 * costs a heart. Out of hearts, the companion patches you up after a moment: nobody loses a game for learning.
 */
function useHud(cue: MascotCue) {
  const [hp, setHp] = useState(MAX_HP);
  const [score, setScore] = useState(0);
  const [combo, setCombo] = useState(0);
  const [ko, setKo] = useState(false);
  const [hit, setHit] = useState(0);
  const [healed, setHealed] = useState(0);
  const [pops, setPops] = useState<Pop[]>([]);
  const seen = useRef(cue.key);
  const state = useRef({ hp: MAX_HP, combo: 0 });

  useEffect(() => {
    if (cue.key === seen.current) return;
    seen.current = cue.key;
    const s = state.current;
    const pop = (text: string, color: string) => {
      const id = Date.now() + Math.random();
      setPops((p) => [...p.slice(-3), { id, text, color }]);
      window.setTimeout(() => setPops((p) => p.filter((x) => x.id !== id)), 1200);
    };
    if (cue.anim === "correct") {
      s.combo += 1;
      const pts = 10 * Math.min(s.combo, 5);
      s.hp = Math.min(MAX_HP, s.hp + 1);
      setScore((x) => x + pts);
      pop(`+${pts}`, "#1e7a3c");
      if (s.combo >= 2) {
        window.setTimeout(() => { pop(`COMBO ×${s.combo}`, "#b4461c"); play("coin"); }, 150);
      }
      if (s.combo >= 5) unlock("combo_5");
    } else if (cue.anim === "celebrate") {
      if (s.hp < MAX_HP) setHealed(Date.now());
      s.hp = MAX_HP;
      setScore((x) => x + 50);
      pop("+50 ⭐", "#a3367a");
    } else if (cue.anim === "wrong") {
      s.combo = 0;
      s.hp = Math.max(0, s.hp - 1);
      setHit(Date.now());
      pop("−1 ♥", "#b42318");
      if (s.hp === 0) {
        setKo(true);
        window.setTimeout(() => {
          state.current.hp = MAX_HP; setHp(MAX_HP); setKo(false); setHealed(Date.now()); play("heal"); unlock("comeback");
        }, 2200);
      }
    } else return;
    setHp(s.hp);
    setCombo(s.combo);
  }, [cue]);

  return { hp, score, combo, ko, hit, healed, pops };
}

/**
 * Frame shared by every game, laid out to fit the screen:
 * - computer (lg): two columns that fill the window height: title, HUD, guide and the picture (`stage`)
 *   on the left; controls (`children`) and the quest log on the right, scrolling on their own if long;
 * - phone: the picture stays pinned at the top while the controls scroll underneath it.
 */
export function GameShell({ slug, cue, done, back, stage, children }: {
  slug: GameSlug; cue: MascotCue; done: Set<string>; back: string; stage: React.ReactNode; children: React.ReactNode;
}) {
  const t = useT();
  const game = gameBySlug(slug)!;
  const count = game.challenges.filter((c) => done.has(c)).length;
  const hud = useHud(cue);
  const total = game.challenges.length;
  return (
    <div className="flex flex-col gap-3 lg:grid lg:h-[calc(100dvh-3rem)] lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)] lg:gap-6">
      <div className="flex min-h-0 flex-col gap-2">
        <div className="flex items-center gap-3">
          <Link href={back} aria-label={t("games.all")}
            className="pixel-btn flex size-11 shrink-0 items-center justify-center bg-surface text-lg text-ink no-underline hover:bg-surface-muted">◀</Link>
          <div className="min-w-0">
            <h1 className="truncate text-xl font-semibold lg:text-2xl"><span aria-hidden="true">{game.icon} </span>{t(`games.${slug}.title`)}</h1>
            <p className="text-sm text-muted">{t(`games.${slug}.intro`)}</p>
          </div>
        </div>

        <div className={`hud font-pixel flex flex-wrap items-center gap-x-4 gap-y-1 px-3 py-1.5 ${hud.hit ? "hud-shake" : ""}`}
          key={hud.hit} data-testid="game-hud">
          <span className={`flex items-center gap-0.5 ${hud.ko ? "ko-flash" : ""}`} role="img"
            aria-label={t("games.hearts", { n: hud.hp, max: MAX_HP })}>
            {Array.from({ length: MAX_HP }, (_, i) => (
              <span key={`${i}-${hud.healed}`} className={`inline-block ${hud.healed && i < hud.hp ? "heart-beat" : ""}`}><Heart full={i < hud.hp} /></span>
            ))}
          </span>
          <span className="text-sm tracking-wider">{t("games.score")} <b className="text-[#f5c542]">{String(hud.score).padStart(5, "0")}</b></span>
          {hud.combo >= 2 ? <span className="pixel-pop text-sm text-[#ffb38a]" aria-live="polite">{t("games.combo", { n: hud.combo })}</span> : null}
          <span className="ml-auto flex min-w-36 flex-1 items-center gap-2 text-sm sm:max-w-56">
            {t("games.level", { n: count + 1 })}
            <span className="hud-xp flex-1" role="progressbar" aria-valuemin={0} aria-valuemax={total} aria-valuenow={count}
              aria-label={`${t("games.xp")}: ${t("games.progress", { n: count, total })}`}>
              <div style={{ width: `${total ? (count / total) * 100 : 0}%` }} />
            </span>
          </span>
        </div>
        {hud.ko ? (
          <p role="status" className="font-pixel pixel-pop border-2 border-frame bg-surface-muted px-3 py-1 text-sm">
            {t("games.ko", { buddy: game.guide.companion.name })}
          </p>
        ) : null}

        <MascotGuide mascot={game.guide} cue={cue} scale={0.6} />
        <div className="game-stage z-10 flex items-center justify-center p-2 lg:relative
          max-lg:sticky max-lg:top-0 lg:min-h-0 lg:flex-1 lg:p-4">
          <div className="w-full max-w-xl">{stage}</div>
          <div aria-hidden="true" className="pointer-events-none absolute top-3 right-4 flex flex-col items-end">
            {hud.pops.map((p) => <span key={p.id} className="float-pop relative text-lg" style={{ color: p.color }}>{p.text}</span>)}
          </div>
        </div>
      </div>

      <div className="flex min-h-0 flex-col gap-3 lg:overflow-y-auto lg:pr-1 lg:pb-2">
        {children}
        <details className="border bg-surface p-3" open>
          <summary className="font-pixel flex min-h-11 cursor-pointer items-center gap-2 text-base font-semibold">
            <span aria-hidden="true">📜</span>{t("games.questLog")}
            <span className="font-normal text-muted">{t("games.progress", { n: count, total })}</span>
          </summary>
          <ul className="mt-1 flex flex-col gap-1.5">
            {game.challenges.map((c) => (
              <li key={c} className={`flex items-start gap-2 text-base ${done.has(c) ? "" : "text-muted"}`}>
                <span aria-hidden="true" className={done.has(c) ? "pixel-hop" : ""}>{done.has(c) ? "⭐" : "☆"}</span>
                <span className={done.has(c) ? "line-through decoration-2" : ""}>{t(`games.${slug}.challenges.${c}`)}<span className="sr-only">{done.has(c) ? `, ${t("games.doneLabel")}` : ""}</span></span>
              </li>
            ))}
          </ul>
        </details>
      </div>
    </div>
  );
}

/** A labelled group of choices. */
export function Choices({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <fieldset className="flex flex-col gap-1.5">
      <legend className="mb-1 text-base font-semibold"><span aria-hidden="true" className="text-brand-text">▸ </span>{label}</legend>
      <div className="flex flex-wrap gap-2">{children}</div>
    </fieldset>
  );
}

/** A slider with its value in the label. */
export function Slider({ label, value, min, max, step = 1, onChange, disabled }: {
  label: string; value: number; min: number; max: number; step?: number; onChange: (v: number) => void; disabled?: boolean;
}) {
  return (
    <label className="flex flex-col text-base font-semibold">
      {label}
      <input type="range" min={min} max={max} step={step} value={value} disabled={disabled}
        onChange={(e) => onChange(Number(e.target.value))} className="pixel-range h-10" />
    </label>
  );
}

/**
 * A choice button used across the games (44 px tall, clear selected state). Its label is in the plain font: names
 * like CuSO₄ or "Cow" must be read exactly, and the pixel font's capital C looks like an O at this size.
 */
export function Chip({ selected, onClick, children, disabled, label }: {
  selected?: boolean; onClick: () => void; children: React.ReactNode; disabled?: boolean; label?: string;
}) {
  return (
    <button type="button" onClick={onClick} disabled={disabled} aria-pressed={selected} aria-label={label}
      className={`pixel-btn pixel-btn-plain min-h-11 px-3 text-base disabled:opacity-50
        focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-brand
        ${selected ? "bg-brand text-white" : "bg-surface text-ink hover:bg-surface-muted"}`}>
      {children}
    </button>
  );
}

/** Name–value readouts (announced when they change). */
export function Readouts({ rows }: { rows: [string, string][] }) {
  return (
    <dl className="lcd grid grid-cols-[auto_1fr] gap-x-4 gap-y-0.5 px-4 py-2 text-base" aria-live="polite">
      {rows.map(([k, v]) => (<div key={k} className="contents"><dt className="text-muted">{k}</dt><dd className="font-semibold">{v}</dd></div>))}
    </dl>
  );
}
