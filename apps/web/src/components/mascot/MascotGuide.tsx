"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { useT } from "@/i18n/provider";
import {
  ANIMS, COMPANION_ANIMS, COMPANION_POKE, frameStyle, LINE_COUNTS, pickVariant, type Mascot, type MascotAnim,
} from "@/lib/mascots";
import { bump, collect } from "@/lib/achievements";
import { BUDDIES, JELLY_HUES } from "@/lib/buddies";
import { play, setSoundOn, soundOn, type Sfx } from "@/lib/sfx";
import { useReducedMotion } from "@/lib/useLook";
import { MoveFx, useJellyHue } from "./Buddy";

/** Something for the guide to do: a new `key` starts it even if the same cue repeats. */
export type MascotCue = { key: number; anim: MascotAnim; say?: string | null; sound?: Sfx | null; stay?: boolean };

const POKES: MascotAnim[] = ["wave", "idea", "wink", "hop", "nod", "bow"];

/** Splits text into what the eye sees as characters, so Sinhala and Tamil letters type out whole. */
function graphemes(text: string): string[] {
  const Seg = (Intl as unknown as { Segmenter?: new (l?: string, o?: { granularity: string }) => { segment(s: string): Iterable<{ segment: string }> } }).Segmenter;
  return Seg ? Array.from(new Seg(undefined, { granularity: "grapheme" }).segment(text), (s) => s.segment) : Array.from(text);
}

/**
 * A Science guide (Kemi, Fiz or Bino) with a pixel speech bubble. Animations come from the sprite
 * atlas; tapping the guide makes it react with a sound. It is decoration: quiz feedback never depends
 * on it, the bubble is hidden from screen readers, and only a tap's line is announced.
 */
export function MascotGuide({ mascot, cue, rest = "idle", scale = 0.75 }: {
  mascot: Mascot;
  cue?: MascotCue | null;
  /** What the guide does between cues ("think" while an answer is being checked). */
  rest?: MascotAnim;
  scale?: number;
}) {
  const t = useT();
  const reduced = useReducedMotion();
  const [anim, setAnim] = useState<MascotAnim>(cue?.anim ?? rest);
  const [step, setStep] = useState(0);
  const [line, setLine] = useState<{ text: string; key: number; who: string } | null>(
    cue?.say ? { text: cue.say, key: cue.key, who: mascot.name } : null);
  /** The companion's own tap reaction (frame number in COMPANION_POKE), or null to follow the guide. */
  const [buddyStep, setBuddyStep] = useState<number | null>(null);
  const lastBuddy = useRef<number | null>(null);
  const [typed, setTyped] = useState(0);
  const [announce, setAnnounce] = useState("");
  const [sound, setSound] = useState(true);
  const lastPoke = useRef<number | null>(null);
  const pokeKey = useRef(1_000_000);
  const stay = useRef(cue?.stay ?? false);
  /** When the companion's special move started (0: not moving). It plays on a right answer and when tapped. */
  const [buddyMove, setBuddyMove] = useState(0);
  const [hue, nextHue] = useJellyHue();

  useEffect(() => { setSound(soundOn()); }, []);

  // A new cue: switch animation, show its line, play its sound.
  useEffect(() => {
    if (!cue) return;
    setAnim(cue.anim);
    setStep(0);
    stay.current = cue.stay ?? false;
    setBuddyStep(null);
    if (cue.say) setLine({ text: cue.say, key: cue.key, who: mascot.name });
    if (cue.sound) play(cue.sound);
    if (cue.anim === "correct" || cue.anim === "celebrate") setBuddyMove(Date.now());
  }, [cue, mascot.name]);

  useEffect(() => {
    if (!buddyMove) return;
    const id = window.setTimeout(() => setBuddyMove(0), 1600);
    return () => window.clearTimeout(id);
  }, [buddyMove]);

  // Between cues the guide rests (idle, or thinking while an answer is checked).
  const spec = ANIMS[anim];
  useEffect(() => {
    if (ANIMS[anim].loop && anim !== rest) { setAnim(rest); setStep(0); }
  }, [rest, anim]);

  // Step through frames; a one-shot animation hands back to the resting one.
  useEffect(() => {
    const id = window.setTimeout(() => {
      if (step + 1 < spec.frames.length) setStep(step + 1);
      else if (spec.loop) setStep(0);
      else { setAnim(rest); setStep(0); }
    }, 1000 / spec.fps);
    return () => window.clearTimeout(id);
  }, [step, spec, rest]);

  // The companion's tap reaction plays through, then it follows its guide again.
  useEffect(() => {
    if (buddyStep === null) return;
    const id = window.setTimeout(() => setBuddyStep(buddyStep + 1 < COMPANION_POKE.length ? buddyStep + 1 : null), 220);
    return () => window.clearTimeout(id);
  }, [buddyStep]);

  // Type the line out, then let it fade away after a while (unless it should stay).
  const chars = line ? graphemes(line.text) : [];
  useEffect(() => {
    if (!line) return;
    if (reduced) { setTyped(Number.MAX_SAFE_INTEGER); }
    else {
      setTyped(0);
      const id = window.setInterval(() => setTyped((n) => n + 1), 28);
      const stop = window.setTimeout(() => window.clearInterval(id), 28 * (line.text.length + 2));
      return () => { window.clearInterval(id); window.clearTimeout(stop); };
    }
  }, [line, reduced]);
  useEffect(() => {
    if (!line || stay.current) return;
    const id = window.setTimeout(() => setLine(null), Math.max(4000, line.text.length * 90));
    return () => window.clearTimeout(id);
  }, [line]);

  const poke = useCallback(() => {
    const n = pickVariant(LINE_COUNTS.poke, lastPoke.current);
    lastPoke.current = n;
    const text = t(`mascot.${mascot.id}.poke${n}`);
    setAnim(POKES[Math.floor(Math.random() * POKES.length)]);
    setStep(0);
    stay.current = false;
    setLine({ text, key: ++pokeKey.current, who: mascot.name });
    setAnnounce(`${mascot.name}: ${text}`);
    play("poke");
    bump("pokes");
    collect("met", mascot.id);
  }, [mascot, t]);

  const buddy = mascot.companion;
  const pokeBuddy = useCallback(() => {
    const n = pickVariant(LINE_COUNTS.buddy, lastBuddy.current);
    lastBuddy.current = n;
    const text = t(`mascot.${buddy.id}.poke${n}`);
    setBuddyStep(0);
    setBuddyMove(Date.now());
    if (buddy.id === "jelly") nextHue();
    stay.current = false;
    setLine({ text, key: ++pokeKey.current, who: buddy.name });
    setAnnounce(`${buddy.name}: ${text}`);
    play(buddy.sound);
    bump("pokes");
    collect("met", buddy.id);
  }, [buddy, t, nextHue]);

  const toggleSound = () => {
    const next = !sound;
    setSound(next);
    setSoundOn(next);
    if (next) play("toggle", true);
  };

  const frame = reduced ? spec.frames[0] : spec.frames[Math.min(step, spec.frames.length - 1)];
  const box = frameStyle(mascot, frame, scale);
  const follow = COMPANION_ANIMS[anim];
  const buddyFrame = reduced ? follow[0] : buddyStep !== null ? COMPANION_POKE[buddyStep] : follow[step % follow.length];
  const buddyBox = frameStyle(buddy, buddyFrame, scale * 0.72);
  const subject = t(`mascot.subject.${mascot.strand}`);

  return (
    <div className="flex items-end gap-1" data-testid="mascot" data-mascot={mascot.id} data-anim={anim}>
      <button type="button" onClick={poke}
        aria-label={t("mascot.label", { name: mascot.name, subject })}
        className="relative shrink-0 rounded-xl p-1 focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand"
        style={{ minHeight: box.height }}>
        <span aria-hidden="true"
          className={`mascot-sprite block ${anim === rest && !reduced ? "mascot-bob" : ""}`}
          style={{ ...box, imageRendering: scale >= 1 ? "pixelated" : "auto" }} />
        <span aria-hidden="true" className="mx-auto -mt-1.5 block h-1.5 w-3/5 rounded-[50%] bg-black/15" />
      </button>

      <button type="button" onClick={pokeBuddy} data-testid="companion" data-companion={buddy.id}
        aria-label={t("mascot.companionLabel", { name: buddy.name, guide: mascot.name })}
        className="relative -ml-3 mb-6 shrink-0 self-end rounded-xl p-0.5 focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand">
        <span aria-hidden="true" className={`mascot-sprite block ${buddyMove ? BUDDIES[buddy.id].fx : reduced ? "" : "companion-float"}`}
          style={{ ...buddyBox, filter: buddy.id === "jelly" ? `hue-rotate(${JELLY_HUES[hue]}deg)` : undefined }} />
        <MoveFx who={buddy.id} run={reduced ? 0 : buddyMove} />
      </button>

      <div className="min-w-0 flex-1 self-center" aria-hidden="true">
        {line ? (
          <p key={line.key} className="pixel-bubble pixel-pop">
            <span className="mr-1 text-xs font-bold tracking-wide text-muted uppercase">{line.who}</span>
            <br />
            {/* The full line holds the bubble's size; the typed part is drawn over it. */}
            <span className="relative block">
              <span className="invisible">{line.text}</span>
              <span className="absolute inset-0">{chars.slice(0, typed).join("")}</span>
            </span>
            <svg className="pixel-bubble-tail" width="16" height="16" viewBox="0 0 4 4" shapeRendering="crispEdges">
              <path d="M3 0h1v1H3zM2 1h1v1H2zM1 2h1v1H1zM0 3h4v1H0z" className="fill-ink" />
              <path d="M3 1h1v2H2V2h1z" className="fill-surface" />
            </svg>
          </p>
        ) : null}
      </div>

      <button type="button" role="switch" onClick={toggleSound} aria-checked={sound} aria-label={t("mascot.sound")}
        title={t("mascot.sound")}
        className="flex size-11 shrink-0 items-center justify-center self-start rounded-xl text-lg hover:bg-surface-muted
          focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand">
        <span aria-hidden="true">{sound ? "🔊" : "🔇"}</span>
      </button>
      <span className="sr-only" aria-live="polite">{announce}</span>
    </div>
  );
}
