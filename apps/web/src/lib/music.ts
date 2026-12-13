/**
 * Background chiptune music, made live with the Web Audio API (no audio files). Short original loops:
 * - calm, for revising: "chill" (C Am F G), "lofi" (jazzy sevenths, soft beat), "space" (slow and dreamy),
 *   "rain" (gentle, in G);
 * - bouncy, for the Science games: "arcade" (Am F C G with drums), "island" (sunny marimba), "boss" (fast, E minor).
 * A playlist of several tracks moves to the next one every two loops (see MIXES).
 * Off unless the student turns it on (Me > Look and feel, or the 🎵 button in the menu), quiet, and it stops
 * while the tab is hidden.
 */
export type TrackId = "chill" | "lofi" | "space" | "rain" | "arcade" | "island" | "boss";

/** Track groups: Auto plays the calm mix while studying and the game mix in the games; Shuffle plays them all. */
export const MIXES = {
  calm: ["chill", "lofi", "rain", "space"],
  games: ["arcade", "island", "boss"],
  all: ["chill", "arcade", "lofi", "island", "rain", "boss", "space"],
} satisfies Record<string, TrackId[]>;

/** Loops of one track before a playlist moves on. */
const LOOPS_PER_TRACK = 2;

type Track = {
  bpm: number;
  /** One token per eighth note: a note ("E5"), "." rest, "-" hold the previous note. */
  lead: string;
  bass: string;
  /** One chord per bar, played as a soft arpeggio. */
  chords: string[];
  /** One token per eighth: k kick, s snare, h hat, . nothing. Repeats every bar. */
  drums?: string;
  leadWave: OscillatorType;
  leadVol: number;
  /** The soft arpeggio: square by default, quiet. */
  chordWave?: OscillatorType;
  chordVol?: number;
};

const bars = (...b: string[]) => b.join(" ");

const twice = (line: string) => `${line} ${line}`;

const TRACKS: Record<TrackId, Track> = {
  chill: {
    bpm: 84,
    lead: [
      "E5 - - G5 E5 - D5 C5", "E5 - - - A4 - C5 -", "F5 - E5 - D5 - C5 -", "D5 - - - G4 - - -",
      "E5 - G5 - C6 - B5 -", "A5 - G5 - E5 - C5 -", "F5 - A5 - G5 - F5 -", "E5 - D5 - B4 - D5 -",
    ].join(" "),
    bass: twice("C3 - - - G3 - - - A2 - - - E3 - - - F2 - - - C3 - - - G2 - - - D3 - - -"),
    chords: ["C4 E4 G4", "A3 C4 E4", "F3 A3 C4", "G3 B3 D4", "C4 E4 G4", "A3 C4 E4", "F3 A3 C4", "G3 B3 D4"],
    leadWave: "triangle",
    leadVol: 0.9,
  },
  arcade: {
    bpm: 140,
    lead: [
      "A5 - E5 A5 C6 - B5 A5", "C6 - A5 - F5 - A5 -", "G5 - E5 G5 C6 - G5 E5", "D5 - G5 - B5 - D6 -",
      "A5 C6 A5 E5 A5 - G5 A5", "F5 A5 C6 A5 F5 - E5 F5", "E5 G5 C6 G5 E5 - D5 E5", "D5 - B4 - G4 - B4 D5",
    ].join(" "),
    bass: twice("A2 A2 A3 A2 A2 A2 A3 A2 F2 F2 F3 F2 F2 F2 F3 F2 C3 C3 C4 C3 C3 C3 C4 C3 G2 G2 G3 G2 G2 G2 G3 G2"),
    chords: ["A4 C5 E5", "F4 A4 C5", "C5 E5 G5", "G4 B4 D5", "A4 C5 E5", "F4 A4 C5", "C5 E5 G5", "G4 B4 D5"],
    drums: "k h s h k k s h",
    leadWave: "square",
    leadVol: 0.55,
  },
  lofi: {
    bpm: 78,
    lead: bars("A4 - C5 - E5 - D5 C5", "B4 - - - G4 - . .", "A4 - F4 - A4 C5 D5 -", "E5 - - - . . G4 -",
      "A4 - C5 - E5 - G5 E5", "D5 - B4 - G4 - B4 D5", "C5 - A4 - F4 - A4 C5", "E5 - - - - - . ."),
    bass: twice("F2 - - - F2 - C3 - E2 - - - E2 - B2 - D2 - - - D2 - A2 - C2 - - - C2 - G2 -"),
    chords: ["F3 A3 C4 E4", "E3 G3 B3 D4", "D3 F3 A3 C4", "C3 E3 G3 B3", "F3 A3 C4 E4", "E3 G3 B3 D4", "D3 F3 A3 C4", "C3 E3 G3 B3"],
    drums: "k . h . s . h .",
    leadWave: "sine",
    leadVol: 1,
    chordWave: "triangle",
    chordVol: 0.2,
  },
  space: {
    bpm: 66,
    lead: bars("D5 - - - - - F5 -", "E5 - - - D5 - - -", "C5 - - - - - A4 -", "G4 - - - - - - -",
      "D5 - - - A5 - - -", "G5 - F5 - D5 - - -", "C5 - - - F5 - E5 -", "C5 - - - - - . ."),
    bass: twice("D2 - - - - - - - Bb1 - - - - - - - F2 - - - - - - - C2 - - - - - - -"),
    chords: ["D4 F4 A4", "Bb3 D4 F4", "F3 A3 C4", "C4 E4 G4", "D4 F4 A4", "Bb3 D4 F4", "F3 A3 C4", "C4 E4 G4"],
    leadWave: "sine",
    leadVol: 0.9,
    chordWave: "sine",
    chordVol: 0.25,
  },
  rain: {
    bpm: 72,
    lead: bars("B4 - D5 - G5 - - -", "F#5 - E5 - D5 - - -", "E5 - G5 - B5 - A5 G5", "E5 - - - . . . .",
      "B4 - D5 - G5 - A5 -", "B5 - A5 - F#5 - D5 -", "E5 - D5 - B4 - G4 -", "C5 - - - - - . ."),
    bass: twice("G2 - - - D3 - - - D2 - - - A2 - - - E2 - - - B2 - - - C2 - - - G2 - - -"),
    chords: ["G3 B3 D4", "D3 F#3 A3", "E3 G3 B3", "C3 E3 G3", "G3 B3 D4", "D3 F#3 A3", "E3 G3 B3", "C3 E3 G3"],
    leadWave: "triangle",
    leadVol: 0.8,
    chordWave: "triangle",
    chordVol: 0.22,
  },
  island: {
    bpm: 112,
    lead: bars("E5 G5 . G5 E5 . C5 .", "F5 A5 . A5 C6 . A5 .", "G5 . B5 . D6 . B5 G5", "E5 - C5 - . . G4 .",
      "A4 C5 E5 . A5 . E5 .", "F5 . A5 . C6 A5 F5 .", "D5 . G5 . B5 . D6 .", "C6 - . . G5 . C6 ."),
    bass: bars("C3 . G2 . C3 . G2 .", "F2 . C3 . F2 . C3 .", "G2 . D3 . G2 . D3 .", "C3 . G2 . C3 - - -",
      "A2 . E3 . A2 . E3 .", "F2 . C3 . F2 . C3 .", "G2 . D3 . G2 . B2 .", "C3 . G2 . C3 - - -"),
    chords: ["C4 E4 G4", "F4 A4 C5", "G4 B4 D5", "C4 E4 G4", "A3 C4 E4", "F4 A4 C5", "G4 B4 D5", "C4 E4 G4"],
    drums: "k h . h s h . h",
    leadWave: "sine",
    leadVol: 1,
  },
  boss: {
    bpm: 156,
    lead: bars("E5 . E5 G5 B5 - A5 G5", "E5 - G5 - C6 - B5 G5", "F#5 . F#5 A5 D6 - C6 A5", "B5 - - - D#5 - F#5 -",
      "E5 G5 B5 E6 B5 G5 E5 G5", "C6 - B5 - G5 - E5 -", "D5 F#5 A5 D6 A5 F#5 D5 F#5", "B5 - A5 - G5 - F#5 -"),
    bass: twice(bars("E2 E2 E3 E2 E2 E2 E3 E2", "C2 C2 C3 C2 C2 C2 C3 C2", "D2 D2 D3 D2 D2 D2 D3 D2", "B1 B1 B2 B1 B1 B1 B2 B1")),
    chords: ["E4 G4 B4", "C4 E4 G4", "D4 F#4 A4", "B3 D#4 F#4", "E4 G4 B4", "C4 E4 G4", "D4 F#4 A4", "B3 D#4 F#4"],
    drums: "k h s h k k s s",
    leadWave: "square",
    leadVol: 0.5,
  },
};

/** For tests: every track's lines, to check they parse and fill whole bars. */
export const TRACK_LINES = Object.fromEntries(Object.entries(TRACKS).map(([id, t]) => [id, { lead: t.lead, bass: t.bass, chords: t.chords, drums: t.drums }]));

const SEMI: Record<string, number> = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };

/** "A4" → 440 Hz; "C#5", "Bb3" also work. */
export function noteFreq(name: string): number {
  const m = /^([A-G])([#b]?)(\d)$/.exec(name);
  if (!m) throw new Error(`bad note ${name}`);
  const midi = 12 * (Number(m[3]) + 1) + SEMI[m[1]] + (m[2] === "#" ? 1 : m[2] === "b" ? -1 : 0);
  return 440 * 2 ** ((midi - 69) / 12);
}

type Ev = { f: number; steps: number };

/** A line of tokens as notes with lengths in eighths; rests give null. */
export function parseLine(line: string): (Ev | null)[] {
  const tokens = line.trim().split(/\s+/);
  const out: (Ev | null)[] = tokens.map(() => null);
  let last = -1;
  tokens.forEach((tok, i) => {
    if (tok === "-") { if (last >= 0) out[last]!.steps++; return; }
    if (tok === ".") { last = -1; return; }
    out[i] = { f: noteFreq(tok), steps: 1 };
    last = i;
  });
  return out;
}

class Player {
  private ac: AudioContext | null = null;
  private master: GainNode | null = null;
  private noise: AudioBuffer | null = null;
  private timer = 0;
  private step = 0;
  private next = 0;
  private track: TrackId | null = null;
  private list: TrackId[] = [];
  private loops = 0;
  private parsed: { lead: (Ev | null)[]; bass: (Ev | null)[]; chords: number[][]; drums: string[] } | null = null;

  private ctx(): AudioContext | null {
    if (typeof window === "undefined") return null;
    if (!this.ac) {
      const Ctor = window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
      if (!Ctor) return null;
      this.ac = new Ctor();
      this.master = this.ac.createGain();
      this.master.gain.value = 0;
      this.master.connect(this.ac.destination);
      const len = this.ac.sampleRate * 0.3;
      this.noise = this.ac.createBuffer(1, len, this.ac.sampleRate);
      const data = this.noise.getChannelData(0);
      for (let i = 0; i < len; i++) data[i] = Math.random() * 2 - 1;
    }
    if (this.ac.state === "suspended") void this.ac.resume();
    return this.ac;
  }

  get playing() { return this.track; }

  /** Plays one track, or a playlist that moves on every few loops (a playlist already playing carries on). */
  play(ids: TrackId | TrackId[], volume = 0.05) {
    const ac = this.ctx();
    if (!ac || !this.master) return;
    const list = Array.isArray(ids) ? ids : [ids];
    if (this.track && list.join() === this.list.join()) return;
    this.list = list;
    this.load(list[Math.floor(Math.random() * list.length)]);
    this.next = ac.currentTime + 0.1;
    this.master.gain.cancelScheduledValues(ac.currentTime);
    this.master.gain.setValueAtTime(this.master.gain.value, ac.currentTime);
    this.master.gain.linearRampToValueAtTime(volume, ac.currentTime + 1.2);
    window.clearInterval(this.timer);
    this.timer = window.setInterval(() => this.tick(), 25);
  }

  private load(id: TrackId) {
    const t = TRACKS[id];
    this.parsed = {
      lead: parseLine(t.lead), bass: parseLine(t.bass),
      chords: t.chords.map((c) => c.split(" ").map(noteFreq)), drums: (t.drums ?? "").split(" "),
    };
    this.track = id;
    this.step = 0;
    this.loops = 0;
  }

  stop() {
    window.clearInterval(this.timer);
    this.timer = 0;
    this.track = null;
    this.list = [];
    if (this.ac && this.master) {
      const now = this.ac.currentTime;
      this.master.gain.cancelScheduledValues(now);
      this.master.gain.setValueAtTime(this.master.gain.value, now);
      this.master.gain.linearRampToValueAtTime(0, now + 0.4);
    }
  }

  private tick() {
    const ac = this.ac;
    if (!ac || !this.track || !this.parsed) return;
    while (this.next < ac.currentTime + 0.15) {
      const t = TRACKS[this.track];
      const eighth = 60 / t.bpm / 2;
      this.schedule(this.step, this.next, eighth, t);
      this.next += eighth;
      this.step = (this.step + 1) % this.parsed.lead.length;
      if (this.step === 0 && this.list.length > 1 && ++this.loops >= LOOPS_PER_TRACK) {
        this.load(this.list[(this.list.indexOf(this.track) + 1) % this.list.length]);
        this.next += eighth * 2;    // a short breath between songs
      }
    }
  }

  private tone(f: number, at: number, dur: number, wave: OscillatorType, vol: number) {
    const ac = this.ac!;
    const osc = ac.createOscillator();
    const g = ac.createGain();
    osc.type = wave;
    osc.frequency.setValueAtTime(f, at);
    g.gain.setValueAtTime(0, at);
    g.gain.linearRampToValueAtTime(vol, at + 0.01);
    g.gain.setValueAtTime(vol, at + dur * 0.6);
    g.gain.linearRampToValueAtTime(0, at + dur * 0.95);
    osc.connect(g).connect(this.master!);
    osc.start(at);
    osc.stop(at + dur);
  }

  private hit(kind: string, at: number) {
    const ac = this.ac!;
    if (kind === "k") {
      const osc = ac.createOscillator();
      const g = ac.createGain();
      osc.frequency.setValueAtTime(150, at);
      osc.frequency.exponentialRampToValueAtTime(40, at + 0.12);
      g.gain.setValueAtTime(0.9, at);
      g.gain.exponentialRampToValueAtTime(0.001, at + 0.14);
      osc.connect(g).connect(this.master!);
      osc.start(at);
      osc.stop(at + 0.15);
      return;
    }
    if (kind !== "s" && kind !== "h") return;
    const src = ac.createBufferSource();
    src.buffer = this.noise;
    const filter = ac.createBiquadFilter();
    filter.type = kind === "h" ? "highpass" : "bandpass";
    filter.frequency.value = kind === "h" ? 7000 : 1800;
    const g = ac.createGain();
    const len = kind === "h" ? 0.04 : 0.12;
    g.gain.setValueAtTime(kind === "h" ? 0.25 : 0.5, at);
    g.gain.exponentialRampToValueAtTime(0.001, at + len);
    src.connect(filter).connect(g).connect(this.master!);
    src.start(at);
    src.stop(at + len + 0.01);
  }

  private schedule(step: number, at: number, eighth: number, t: Track) {
    const p = this.parsed!;
    const lead = p.lead[step];
    if (lead) this.tone(lead.f, at, lead.steps * eighth, t.leadWave, t.leadVol);
    const bass = p.bass[step % p.bass.length];
    if (bass) this.tone(bass.f, at, bass.steps * eighth, "triangle", 0.8);
    const chord = p.chords[Math.floor(step / 8) % p.chords.length];
    this.tone(chord[step % chord.length] * (step % 4 === 3 ? 2 : 1), at, eighth * 0.9, t.chordWave ?? "square", t.chordVol ?? 0.12);
    if (p.drums.length > 1) this.hit(p.drums[step % p.drums.length], at);
  }
}

export const music = new Player();
