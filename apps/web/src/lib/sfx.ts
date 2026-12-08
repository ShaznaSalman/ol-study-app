/**
 * 8-bit sound effects made with the Web Audio API (no audio files, nothing to download). Sounds
 * play only in answer to something the student did, and can be turned off; the choice is kept on
 * this device (localStorage "ol.sfx").
 */
export type Sfx = "poke" | "correct" | "wrong" | "celebrate" | "low" | "bubble" | "toggle" | "beep" | "bloop" | "ribbit"
  | "fanfare" | "sparkle" | "levelup" | "coin" | "heal" | "pop" | "tick" | "boing" | "chime" | "whoosh" | "star" | "secret";

type Note = { f: number; t: number; d: number; type?: OscillatorType; slide?: number; vol?: number };

const C5 = 523.25, D5 = 587.33, E5 = 659.25, F5 = 698.46, G5 = 783.99, A5 = 880, B5 = 987.77, C6 = 1046.5, E6 = 1318.5, G6 = 1568,
  G4 = 392, A4 = 440, E4 = 329.63;

/** Each sound as notes: frequency, start (s), duration (s), wave, optional pitch slide target. */
const SOUNDS: Record<Sfx, Note[]> = {
  poke: [{ f: 330, t: 0, d: 0.09, type: "square", slide: 660 }, { f: 660, t: 0.09, d: 0.06, type: "square" }],
  bubble: [{ f: 1200, t: 0, d: 0.04, type: "triangle", vol: 0.6 }, { f: 1600, t: 0.045, d: 0.04, type: "triangle", vol: 0.6 }],
  toggle: [{ f: 880, t: 0, d: 0.05, type: "square", vol: 0.5 }],
  // Companions: Robo beeps, Jelly bloops, Moss ribbits.
  beep: [{ f: 988, t: 0, d: 0.06, type: "square", vol: 0.6 }, { f: 1319, t: 0.08, d: 0.06, type: "square", vol: 0.6 },
    { f: 784, t: 0.16, d: 0.08, type: "square", vol: 0.6 }],
  bloop: [{ f: 300, t: 0, d: 0.12, type: "sine", slide: 900 }, { f: 700, t: 0.13, d: 0.1, type: "sine", slide: 350 }],
  ribbit: [{ f: 180, t: 0, d: 0.07, type: "sawtooth", slide: 240, vol: 0.7 }, { f: 200, t: 0.1, d: 0.12, type: "sawtooth", slide: 150, vol: 0.7 }],
  correct: [C5, E5, G5, C6].map((f, i) => ({ f, t: i * 0.07, d: i === 3 ? 0.18 : 0.07, type: "square" as const })),
  wrong: [{ f: A4, t: 0, d: 0.14, type: "sawtooth", vol: 0.5 }, { f: E4, t: 0.15, d: 0.25, type: "sawtooth", slide: 260, vol: 0.5 }],
  celebrate: [G4, C5, E5, G5, E5, G5, C6].map((f, i) => ({ f, t: i * 0.09, d: i === 6 ? 0.4 : 0.09, type: "square" as const })),
  low: [{ f: G4, t: 0, d: 0.18, type: "triangle" }, { f: E4, t: 0.2, d: 0.18, type: "triangle" }, { f: 262, t: 0.4, d: 0.35, type: "triangle", slide: 247 }],
  // A badge: a little royal fanfare with a harmony line.
  fanfare: [
    ...[G4, C5, E5, G5].map((f, i) => ({ f, t: i * 0.08, d: 0.08, type: "square" as const })),
    { f: C6, t: 0.34, d: 0.16, type: "square" }, { f: G5, t: 0.52, d: 0.08, type: "square" }, { f: C6, t: 0.62, d: 0.45, type: "square" },
    { f: E5, t: 0.62, d: 0.45, type: "triangle", vol: 0.7 }, { f: G5, t: 0.62, d: 0.45, type: "triangle", vol: 0.5 },
  ],
  // A fun fact: twinkly arpeggio going up.
  sparkle: [E6, G6, C6, E6, G6].map((f, i) => ({ f, t: i * 0.055, d: 0.07, type: "triangle" as const, vol: 0.55 })),
  levelup: [C5, E5, G5, C6, D5, F5, A5, D5 * 2, E5, G5, B5, E6].map((f, i) => ({ f, t: i * 0.06, d: i === 11 ? 0.35 : 0.06, type: "square" as const, vol: 0.8 })),
  coin: [{ f: B5, t: 0, d: 0.06, type: "square", vol: 0.7 }, { f: E6, t: 0.06, d: 0.22, type: "square", vol: 0.7 }],
  heal: [C5, E5, G5, C6, E6].map((f, i) => ({ f, t: i * 0.05, d: 0.1, type: "sine" as const, vol: 0.8 })),
  pop: [{ f: 600, t: 0, d: 0.05, type: "sine", slide: 1100, vol: 0.7 }],
  // A score counting up, or a slot-machine shuffle: one tiny click per step.
  tick: [{ f: 1760, t: 0, d: 0.02, type: "square", vol: 0.35 }],
  // Tapping an avatar: a springy cartoon bounce.
  boing: [{ f: 180, t: 0, d: 0.1, type: "square", slide: 520, vol: 0.6 }, { f: 520, t: 0.1, d: 0.14, type: "triangle", slide: 260, vol: 0.6 }],
  // A new colour theme: a soft bell chord.
  chime: [G5, C6, E6].map((f, i) => ({ f, t: i * 0.04, d: 0.5 - i * 0.08, type: "sine" as const, vol: 0.7 })),
  // Wiping things back to how they were.
  whoosh: [{ f: 1400, t: 0, d: 0.22, type: "sawtooth", slide: 160, vol: 0.25 }],
  // Each result star landing; played higher for each star.
  star: [{ f: E6, t: 0, d: 0.05, type: "square", vol: 0.6 }, { f: G6, t: 0.05, d: 0.14, type: "square", vol: 0.6 }],
  // The secret code: a little "you found it" tune.
  secret: [G5, A5, B5, C6, G5, C6, E6, G6].map((f, i) => ({ f, t: i * 0.075, d: i === 7 ? 0.4 : 0.07, type: "square" as const, vol: 0.75 })),
};

const KEY = "ol.sfx";
let ctx: AudioContext | null = null;

export function soundOn(): boolean {
  try { return localStorage.getItem(KEY) !== "off"; } catch { return true; }
}

export function setSoundOn(on: boolean): void {
  try { localStorage.setItem(KEY, on ? "on" : "off"); } catch { /* private mode: not kept */ }
}

function audio(): AudioContext | null {
  if (typeof window === "undefined") return null;
  const Ctor = window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
  if (!Ctor) return null;
  ctx ??= new Ctor();
  if (ctx.state === "suspended") void ctx.resume();
  return ctx;
}

/**
 * Plays a sound unless sound is off or the browser has no Web Audio. Never throws. `pitch` scales every note
 * (1.5 is a fifth up), so repeated sounds such as result stars can climb.
 */
export function play(name: Sfx, force = false, pitch = 1): void {
  if (!force && !soundOn()) return;
  try {
    const ac = audio();
    if (!ac) return;
    const master = ac.createGain();
    master.gain.value = 0.08;
    master.connect(ac.destination);
    const now = ac.currentTime + 0.01;
    for (const n of SOUNDS[name]) {
      const osc = ac.createOscillator();
      const g = ac.createGain();
      osc.type = n.type ?? "square";
      osc.frequency.setValueAtTime(n.f * pitch, now + n.t);
      if (n.slide) osc.frequency.linearRampToValueAtTime(n.slide * pitch, now + n.t + n.d);
      // A short envelope so notes click less but still sound "chippy".
      g.gain.setValueAtTime(0, now + n.t);
      g.gain.linearRampToValueAtTime(n.vol ?? 1, now + n.t + 0.005);
      g.gain.setValueAtTime(n.vol ?? 1, now + n.t + n.d * 0.7);
      g.gain.linearRampToValueAtTime(0, now + n.t + n.d);
      osc.connect(g).connect(master);
      osc.start(now + n.t);
      osc.stop(now + n.t + n.d + 0.02);
    }
  } catch { /* sound is decoration: ignore any audio failure */ }
}
