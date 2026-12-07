"use client";

import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { useT } from "@/i18n/provider";
import { unlock } from "@/lib/achievements";
import { music, type TrackId } from "@/lib/music";
import { useLook } from "@/lib/useLook";

/** Which track plays for a setting on a page: "auto" is calm, bouncy in the games, silent in a timed paper. */
export function trackFor(setting: string, path: string): TrackId | null {
  if (setting === "off") return null;
  if (setting === "chill" || setting === "arcade") return setting;
  if (/^\/exam\/[^/]+$/.test(path)) return null;
  return path.startsWith("/games") ? "arcade" : "chill";
}

/**
 * Plays the background music chosen in Look and feel. Browsers only allow sound after the student has clicked
 * or typed, so it starts at the first touch, then follows the page; it stops while the tab is hidden.
 */
export function MusicBox() {
  const [look] = useLook();
  const path = usePathname();
  const [touched, setTouched] = useState(false);

  useEffect(() => {
    if (touched) return;
    const go = () => setTouched(true);
    window.addEventListener("pointerdown", go, { once: true });
    window.addEventListener("keydown", go, { once: true });
    return () => { window.removeEventListener("pointerdown", go); window.removeEventListener("keydown", go); };
  }, [touched]);

  const track = trackFor(look.music, path);
  useEffect(() => {
    if (!touched || !track) { music.stop(); return; }
    unlock("dj");
    const sync = () => (document.hidden ? music.stop() : music.play(track));
    sync();
    document.addEventListener("visibilitychange", sync);
    return () => document.removeEventListener("visibilitychange", sync);
  }, [touched, track]);

  useEffect(() => () => music.stop(), []);
  return null;
}

/** The 🎵 button in the menu: turns the music on (Auto) or off. */
export function MusicToggle({ className = "" }: { className?: string }) {
  const t = useT();
  const [look, set] = useLook();
  const on = look.music !== "off";
  return (
    <button type="button" role="switch" aria-checked={on} onClick={() => set({ music: on ? "off" : "auto" })}
      className={`pixel-btn flex min-h-11 items-center gap-2 px-3 text-sm ${on ? "bg-brand text-white" : "bg-surface text-ink hover:bg-surface-muted"} ${className}`}>
      <span aria-hidden="true">{on ? "🎵" : "🔇"}</span>
      {t("music.label")}
      {on ? <span aria-hidden="true" className="music-bars"><i /><i /><i /></span> : null}
    </button>
  );
}
