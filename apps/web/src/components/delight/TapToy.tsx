"use client";

import { useRef, useState } from "react";
import { play, type Sfx } from "@/lib/sfx";
import { SECRET_EVENT } from "./Secret";

const EMOTES = ["❤️", "⭐", "😄", "✨", "🎵", "💫"];
const SOUNDS: Sfx[] = ["boing", "pop", "boing", "bubble"];

/**
 * Wraps a picture (an avatar) so tapping it makes it bounce with a sound and a little emoji. Tapped `secretTaps`
 * times quickly, it spins and opens the secret (see Secret). On the podium it is mouse-only (`focusable={false}`),
 * because that copy of the board is hidden from screen readers.
 */
export function TapToy({ children, label, secretTaps = 0, focusable = true }: {
  children: React.ReactNode; label: string; secretTaps?: number; focusable?: boolean;
}) {
  const [bounce, setBounce] = useState({ n: 0, spin: false, emote: "" });
  const taps = useRef({ n: 0, at: 0 });

  function tap() {
    const now = Date.now();
    const t = taps.current;
    t.n = now - t.at < 700 ? t.n + 1 : 1;
    t.at = now;
    if (secretTaps && t.n >= secretTaps) {
      t.n = 0;
      setBounce((b) => ({ n: b.n + 1, spin: true, emote: "🕹️" }));
      window.dispatchEvent(new Event(SECRET_EVENT));
      return;
    }
    play(SOUNDS[t.n % SOUNDS.length], false, 1 + Math.min(t.n, 6) * 0.08);
    setBounce((b) => ({ n: b.n + 1, spin: false, emote: EMOTES[(b.n + t.n) % EMOTES.length] }));
  }

  return (
    <button type="button" aria-label={label} title={label} onClick={tap} tabIndex={focusable ? undefined : -1}
      className="toy focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand">
      <span key={bounce.n} className={`toy-body ${bounce.n ? (bounce.spin ? "toy-spin" : "toy-hop") : ""}`}>{children}</span>
      {bounce.emote ? <span key={`e${bounce.n}`} aria-hidden="true" className="toy-emote">{bounce.emote}</span> : null}
    </button>
  );
}
