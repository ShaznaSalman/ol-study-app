"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { useT } from "@/i18n/provider";
import { bump, collect } from "@/lib/achievements";
import { BUDDIES, EMOTES, JELLY_HUES, pickBuddy, type BuddyId } from "@/lib/buddies";
import { frameStyle } from "@/lib/mascots";
import { play } from "@/lib/sfx";
import { useLook, useReducedMotion } from "@/lib/useLook";

const HUE_KEY = "ol-jelly-hue";
const HUE_EVENT = "ol-jelly-hue";

/** Jelly's current colour (an index into JELLY_HUES), shared by every Jelly on the page and kept on this device. */
export function useJellyHue(): [number, () => void] {
  const [hue, setHue] = useState(0);
  useEffect(() => {
    const read = () => { try { setHue(Number(localStorage.getItem(HUE_KEY)) % JELLY_HUES.length || 0); } catch { /* default */ } };
    read();
    window.addEventListener(HUE_EVENT, read);
    return () => window.removeEventListener(HUE_EVENT, read);
  }, []);
  const next = useCallback(() => {
    setHue((h) => {
      const n = (h + 1) % JELLY_HUES.length;
      try { localStorage.setItem(HUE_KEY, String(n)); } catch { /* this visit only */ }
      window.setTimeout(() => collect("hues", String(n)), 0);
      return n;
    });
    window.setTimeout(() => window.dispatchEvent(new Event(HUE_EVENT)), 0);
  }, []);
  return [hue, next];
}

/** Pictures that burst out of a buddy during its special move (hidden when motion is reduced). */
export function MoveFx({ who, run }: { who: BuddyId; run: number }) {
  if (!run) return null;
  const spec = BUDDIES[who];
  return (
    <span key={run} aria-hidden="true" className="fx-layer">
      {spec.particles.map((p, i) => (
        <span key={i} className="fx-particle" style={{ "--dx": `${(i - 2) * 16}px`, "--d": `${i * 0.12}s` } as React.CSSProperties}>{p}</span>
      ))}
      {who === "robo" ? <span className="fx-scanline" /> : null}
    </span>
  );
}

/**
 * One character on their own, somewhere in the app. Who it is depends on the place and the time of day (or the
 * buddy picked in Me > Look and feel). It idles, shows an emote now and then, and does its special move when
 * tapped (and sometimes by itself). Purely decoration: nothing depends on it, and it can be switched off.
 */
export function Buddy({ place, who: forced, scale = 0.6, say, emotes = true, flip = false, className = "" }: {
  place: string;
  who?: BuddyId;
  scale?: number;
  /** A line in a speech bubble beside the buddy. */
  say?: string;
  emotes?: boolean;
  /** Face the other way. */
  flip?: boolean;
  className?: string;
}) {
  const t = useT();
  const [look] = useLook();
  const reduced = useReducedMotion();
  const [who, setWho] = useState<BuddyId | null>(null);
  const [step, setStep] = useState(0);
  const [moving, setMoving] = useState(0);
  const [emote, setEmote] = useState<string | null>(null);
  const [used, setUsed] = useState<string | null>(null);
  const [hue, nextHue] = useJellyHue();
  const busy = useRef(false);

  // Picked after mounting: it depends on the clock and this device's settings, which the server can't see.
  useEffect(() => { setWho(forced ?? pickBuddy(place, look.buddy)); }, [forced, place, look.buddy]);

  const spec = who ? BUDDIES[who] : null;
  const frames = spec ? (moving ? spec.move : spec.idle) : [0];

  useEffect(() => {
    if (!spec || reduced) return;
    const id = window.setTimeout(() => {
      if (step + 1 < frames.length) setStep(step + 1);
      else { setStep(0); if (moving) { setMoving(0); busy.current = false; } }
    }, moving ? 200 : 330);
    return () => window.clearTimeout(id);
  }, [step, frames.length, moving, spec, reduced]);

  const doMove = (fromTap: boolean) => {
    if (!spec || !who) return;
    if (busy.current && !fromTap) return;
    busy.current = true;
    setStep(0);
    setMoving(Date.now());
    if (who === "jelly") nextHue();
    if (fromTap) {
      play(spec.sound);
      bump("pokes");
      collect("met", who);
      setUsed(t("buddy.used", { name: spec.name, move: t(`buddy.moves.${who}`) }));
    }
    if (reduced) window.setTimeout(() => { setMoving(0); busy.current = false; }, 1200);
  };

  const doMoveRef = useRef(doMove);
  doMoveRef.current = doMove;

  // Now and then: an emote, and (with motion on) the special move by itself.
  useEffect(() => {
    if (!who || !emotes) return;
    let alive = true;
    let timer = 0;
    const tick = () => {
      if (!alive) return;
      const roll = Math.random();
      if (roll < 0.25 && !reduced) doMoveRef.current(false);
      else {
        setEmote(EMOTES[Math.floor(Math.random() * EMOTES.length)]);
        window.setTimeout(() => alive && setEmote(null), 2400);
      }
      timer = window.setTimeout(tick, 8000 + Math.random() * 9000);
    };
    timer = window.setTimeout(tick, 2500 + Math.random() * 4000);
    return () => { alive = false; window.clearTimeout(timer); };
  }, [who, emotes, reduced]);
  useEffect(() => {
    if (!used) return;
    const id = window.setTimeout(() => setUsed(null), 2200);
    return () => window.clearTimeout(id);
  }, [used]);

  if (look.buddy === "off" && !forced) return null;
  // Same size before and after mounting, so nothing below jumps.
  const box = spec ? frameStyle(spec.atlas, frames[Math.min(step, frames.length - 1)], scale * spec.scale) : null;
  const filter = who === "jelly" ? `hue-rotate(${JELLY_HUES[hue]}deg)` : undefined;

  return (
    <div className={`relative flex items-end gap-1 ${className}`} data-testid="buddy" data-buddy={who ?? ""}>
      <button type="button" onClick={() => doMove(true)} disabled={!spec}
        aria-label={spec ? t("buddy.label", { name: spec.name, move: t(`buddy.moves.${who}`) }) : undefined}
        className="relative shrink-0 p-1 focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand"
        style={{ minHeight: `${Math.round(150 * scale)}px`, minWidth: `${Math.round(70 * scale)}px` }}>
        {spec && box ? (
          <>
            {emote ? <span aria-hidden="true" className="emote-bubble pixel-pop">{emote}</span> : null}
            <span aria-hidden="true" style={{ display: "block", transform: flip ? "scaleX(-1)" : undefined }}>
              <span className={`mascot-sprite block ${moving ? spec.fx : !reduced ? "mascot-bob" : ""}`}
                style={{ ...box, filter, imageRendering: "pixelated" }} />
            </span>
            <span aria-hidden="true" className="mx-auto -mt-1 block h-1.5 w-3/5 rounded-[50%] bg-black/15" />
            <MoveFx who={who!} run={reduced ? 0 : moving} />
          </>
        ) : null}
      </button>
      {say && spec ? (
        <p className="pixel-bubble pixel-pop mb-4 min-w-0 self-center" aria-hidden="true">
          <span className="block text-xs font-bold tracking-wide text-muted uppercase">{spec.name}</span>
          {say}
        </p>
      ) : null}
      {used ? <span className="move-banner font-pixel pixel-pop" aria-hidden="true">{used}</span> : null}
      <span className="sr-only" aria-live="polite">{used ?? ""}</span>
    </div>
  );
}
