/**
 * Look and feel: colour theme, light or dark, fonts, text size, page background, motion, the buddy who
 * pops up around the app, and background music. Kept on this device only (localStorage), so it works signed out and offline.
 * Applied as data-* attributes on <html>; globals.css does the rest. LOOK_SCRIPT runs before the first
 * paint so a saved theme never flashes the default one first.
 */
export const LOOK_OPTIONS = {
  theme: ["classic", "candy", "forest", "sunset", "arcade", "pocket"],
  scheme: ["system", "light", "dark"],
  font: ["pixel", "terminal", "plain", "readable", "allpixel", "handwriting", "scribble", "comic", "bubbly"],
  size: ["s", "m", "l", "xl"],
  bg: ["grid", "dots", "stars", "checker", "crt", "plain"],
  motion: ["full", "calm"],
  buddy: ["random", "kemi", "fiz", "bino", "jelly", "robo", "moss", "off"],
  music: ["off", "auto", "shuffle", "chill", "lofi", "rain", "space", "arcade", "island", "boss"],
} as const;

type Options = typeof LOOK_OPTIONS;
export type Look = { [K in keyof Options]: Options[K][number] };
export type LookKey = keyof Look;

export const DEFAULT_LOOK: Look = {
  theme: "classic", scheme: "system", font: "pixel", size: "m", bg: "grid", motion: "full", buddy: "random", music: "off",
};

const LOOK_KEY = "ol-look";
const EVENT = "ol-look";

/** A saved look, with anything missing or unknown replaced by the default. */
export function parseLook(raw: string | null | undefined): Look {
  let data: Record<string, unknown> = {};
  try { data = raw ? (JSON.parse(raw) as Record<string, unknown>) : {}; } catch { /* keep defaults */ }
  const look = { ...DEFAULT_LOOK };
  for (const k of Object.keys(LOOK_OPTIONS) as LookKey[]) {
    const v = data?.[k];
    if ((LOOK_OPTIONS[k] as readonly unknown[]).includes(v)) (look as Record<LookKey, string>)[k] = v as string;
  }
  return look;
}

export function loadLook(): Look {
  try { return parseLook(localStorage.getItem(LOOK_KEY)); } catch { return { ...DEFAULT_LOOK }; }
}

/** Writes the look onto <html>. `dark` is whether the system is in dark mode (for scheme "system"). */
function applyLook(look: Look, root: HTMLElement, dark: boolean) {
  const d = root.dataset;
  d.theme = look.theme;
  d.scheme = look.scheme === "system" ? (dark ? "dark" : "light") : look.scheme;
  d.font = look.font;
  d.size = look.size;
  d.bg = look.bg;
  d.motion = look.motion;
}

export function saveLook(look: Look) {
  try { localStorage.setItem(LOOK_KEY, JSON.stringify(look)); } catch { /* private mode: this visit only */ }
  applyLook(look, document.documentElement, matchMedia("(prefers-color-scheme: dark)").matches);
  window.dispatchEvent(new CustomEvent(EVENT, { detail: look }));
}

/** Calls back whenever the look changes on this page. */
export function onLook(cb: (look: Look) => void) {
  const fn = (e: Event) => cb((e as CustomEvent<Look>).detail);
  window.addEventListener(EVENT, fn);
  return () => window.removeEventListener(EVENT, fn);
}

/**
 * Inline script for <head>: the same as applyLook, without imports, and it keeps "system" in step when the
 * computer switches between light and dark.
 */
export const LOOK_SCRIPT = `(function(){try{var o=${JSON.stringify(LOOK_OPTIONS)},d=${JSON.stringify(DEFAULT_LOOK)},s={};
try{s=JSON.parse(localStorage.getItem(${JSON.stringify(LOOK_KEY)})||"{}")||{}}catch(e){}
var l={};for(var k in o){l[k]=o[k].indexOf(s[k])>=0?s[k]:d[k]}
var r=document.documentElement,m=matchMedia("(prefers-color-scheme: dark)");
function a(){var c=l.scheme==="system"?(m.matches?"dark":"light"):l.scheme;r.dataset.theme=l.theme;r.dataset.scheme=c;
r.dataset.font=l.font;r.dataset.size=l.size;r.dataset.bg=l.bg;r.dataset.motion=l.motion}
a();m.addEventListener&&m.addEventListener("change",function(){try{l=Object.assign(l,JSON.parse(localStorage.getItem(${JSON.stringify(LOOK_KEY)})||"{}"))}catch(e){}a()});
}catch(e){}})();`;

/** True when moving pictures should stay still: the system asks for less motion, or the "calm" setting is on. */
export function motionReduced(): boolean {
  if (typeof window === "undefined") return false;
  return document.documentElement.dataset.motion === "calm" || !!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
}
