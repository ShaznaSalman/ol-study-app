"use client";

import { useEffect, useRef, useState } from "react";
import { Buddy } from "@/components/mascot/Buddy";
import { useToast } from "@/components/ui/Toast";
import { useT } from "@/i18n/provider";
import { unlock } from "@/lib/achievements";
import { BUDDIES, type BuddyId } from "@/lib/buddies";
import { DEFAULT_LOOK, LOOK_OPTIONS, motionReduced, type Look, type LookKey } from "@/lib/look";
import { frameStyle } from "@/lib/mascots";
import { play } from "@/lib/sfx";
import { useLook } from "@/lib/useLook";

/** A screen of pixel blocks sweeping corner to corner while the colours change underneath. */
function Wipe({ run }: { run: number }) {
  if (!run) return null;
  return (
    <div key={run} className="look-wipe" aria-hidden="true">
      {Array.from({ length: 96 }, (_, i) => <i key={i} style={{ "--d": ((i % 12) + Math.floor(i / 12)) * 15 } as React.CSSProperties} />)}
    </div>
  );
}

/** Swatches for the theme picker: page, brand and title-shadow colours (light mode), as in globals.css. */
const SWATCH: Record<Look["theme"], [string, string, string]> = {
  classic: ["#f7f9fc", "#1f5f99", "#f5c542"],
  candy: ["#fdf6fb", "#a3367a", "#7fd8cf"],
  forest: ["#f4f8f0", "#2f6b3a", "#f2b84b"],
  sunset: ["#fdf7f1", "#b4461c", "#ffd166"],
  arcade: ["#f6f4fd", "#5b3cc4", "#39e6c3"],
  pocket: ["#e6eecb", "#2f5d2f", "#9bbc0f"],
};

/** The i18n group holding each setting's option names (look.<group>.<option>). */
const NAMES: Record<LookKey, string> = {
  theme: "themes", scheme: "schemes", font: "fonts", size: "sizes", bg: "bgs", motion: "motions", buddy: "buddies",
  music: "musics",
};

const SIZE_PX: Record<Look["size"], string> = { s: "14px", m: "16px", l: "18px", xl: "20px" };
const FONT_SAMPLE: Record<Look["font"], string> = {
  pixel: "\"OL Pixel\", sans-serif", terminal: "ui-monospace, Consolas, monospace", plain: "system-ui, sans-serif",
  readable: "system-ui, sans-serif", allpixel: "\"OL Pixel\", sans-serif", handwriting: "\"OL Hand\", cursive",
  scribble: "\"OL Scribble\", cursive", comic: "\"OL Comic\", sans-serif", bubbly: "\"OL Bubbly\", sans-serif",
};

/** A row of pixel-style radio chips for one setting. */
function Pick<K extends LookKey>({ name, value, onPick, render }: {
  name: K; value: Look[K]; onPick: (v: Look[K]) => void; render?: (v: Look[K]) => React.ReactNode;
}) {
  const t = useT();
  return (
    <fieldset className="flex flex-col gap-1.5">
      <legend className="mb-1 text-base font-semibold">{t(`look.${name}`)}</legend>
      <div className="flex flex-wrap gap-2">
        {(LOOK_OPTIONS[name] as unknown as readonly Look[K][]).map((v) => (
          <label key={v}
            className="flex min-h-11 cursor-pointer items-center gap-2 border-2 border-line bg-surface px-3 text-base
              has-[:checked]:border-frame has-[:checked]:bg-surface-muted has-[:checked]:font-semibold has-[:checked]:shadow-[3px_3px_0_var(--c-shadow)]
              has-[:focus-visible]:outline has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-brand">
            <input type="radio" name={`look-${name}`} value={v} checked={value === v} onChange={() => onPick(v)} className="sr-only" />
            <span aria-hidden="true" className="w-3 text-xs">{value === v ? "▶" : ""}</span>
            {render ? render(v) : null}
            {t(`look.${NAMES[name]}.${v}`)}
          </label>
        ))}
      </div>
    </fieldset>
  );
}

/**
 * Me > Look and feel: theme, light/dark, font, text size, background, motion and the visiting buddy. Every change
 * shows straight away and is kept on this device (lib/look.ts).
 */
export function LookSettings() {
  const t = useT();
  const toast = useToast();
  const [look, set] = useLook();
  const [wipe, setWipe] = useState(0);
  const timers = useRef<number[]>([]);
  useEffect(() => () => timers.current.forEach((x) => window.clearTimeout(x)), []);
  const later = (ms: number, f: () => void) => { timers.current.push(window.setTimeout(f, ms)); };

  /** Colour changes get a chime and a pixel wipe over the new colours; the rest a click, a buddy its own call. */
  const change = (patch: Partial<Look>, sound: Parameters<typeof play>[0], wiped: boolean) => {
    set(patch);
    play(sound);
    if (!wiped || motionReduced()) return;
    setWipe(Date.now());
    later(900, () => setWipe(0));
  };
  const pick = <K extends LookKey>(k: K) => (v: Look[K]) => {
    const colour = k === "theme" || k === "scheme" || k === "bg";
    const sound = colour ? "chime" : k === "buddy" && v in BUDDIES ? BUDDIES[v as BuddyId].sound : "toggle";
    change({ [k]: v } as Partial<Look>, sound, colour);
    if (k === "theme" && v !== "classic") unlock("stylist");
  };

  return (
    <div className="grid gap-5 xl:grid-cols-[minmax(0,1fr)_18rem]">
      <Wipe run={wipe} />
      <div className="flex flex-col gap-5">
        <p className="text-sm text-muted">{t("look.hint")}</p>
        <Pick name="theme" value={look.theme} onPick={pick("theme")} render={(v) => (
          <span aria-hidden="true" className="flex border-2 border-frame">
            {SWATCH[v].map((c) => <span key={c} className="block size-3.5" style={{ background: c }} />)}
          </span>
        )} />
        <Pick name="scheme" value={look.scheme} onPick={pick("scheme")} />
        <Pick name="font" value={look.font} onPick={pick("font")} render={(v) => (
          <span aria-hidden="true" className="text-lg leading-none" style={{ fontFamily: FONT_SAMPLE[v] }}>Aa</span>
        )} />
        <Pick name="size" value={look.size} onPick={pick("size")} render={(v) => (
          <span aria-hidden="true" className="leading-none font-bold" style={{ fontSize: SIZE_PX[v] }}>A</span>
        )} />
        <Pick name="bg" value={look.bg} onPick={pick("bg")} />
        <Pick name="motion" value={look.motion} onPick={pick("motion")} />
        <Pick name="music" value={look.music} onPick={pick("music")} />
        <Pick name="buddy" value={look.buddy} onPick={pick("buddy")} render={(v) => v in BUDDIES ? (
          <span aria-hidden="true" className="mascot-sprite block" style={frameStyle(BUDDIES[v as BuddyId].atlas, 0, v === "jelly" || v === "robo" || v === "moss" ? 0.24 : 0.17)} />
        ) : null} />
        <button type="button" className="pixel-btn min-h-11 self-start bg-surface px-4 text-ink hover:bg-surface-muted"
          onClick={() => { change(DEFAULT_LOOK, "whoosh", true); toast(t("look.resetDone"), "success"); }}>
          ↺ {t("look.reset")}
        </button>
      </div>

      <aside aria-label={t("look.preview")} className="flex flex-col gap-3 xl:sticky xl:top-6 xl:self-start">
        <h3 className="text-base">{t("look.preview")}</h3>
        <div className="border bg-surface p-4">
          <p className="text-sm text-muted">{t("look.previewTitle")}</p>
          <p className="mb-3 text-base font-semibold">{t("look.previewBody")}</p>
          <div className="mb-3 h-3" role="progressbar" aria-valuemin={0} aria-valuemax={10} aria-valuenow={6} aria-label="6 / 10">
            <div className="h-full bg-brand" style={{ width: "60%" }} />
          </div>
          <span className="pixel-btn inline-flex min-h-11 items-center bg-brand px-4 text-white">{t("look.previewButton")}</span>
        </div>
        <Buddy place="me" say={t("buddy.lines.me")} scale={0.55} />
      </aside>
    </div>
  );
}
