/**
 * Science games, each hosted by a guide (Kemi, Fiz or Bino) and linked from the chapters it practises.
 * Text lives in i18n under games.<slug>; progress (challenges done) is kept on the device.
 */
import { MASCOTS, type Mascot } from "./mascots";

export type GameSlug =
  | "reaction-lab" | "atom-builder" | "mole-machine" | "carbon-chains" | "separation-station"
  | "force-track" | "seesaw" | "pressure-tank" | "energy-swing" | "circuit-builder" | "wave-maker" | "ray-lab"
  | "heat-lab" | "power-bill" | "diode-lab" | "magnet-coil"
  | "cell-explorer" | "pea-breeder" | "food-tests" | "life-check" | "key-quest" | "flower-parts" | "pondweed"
  | "body-journey" | "food-web";

type Game = { slug: GameSlug; icon: string; guide: Mascot; chapters: readonly string[]; challenges: readonly string[] };

const g = (slug: GameSlug, icon: string, guide: Mascot, chapters: string[], challenges: string[]): Game =>
  ({ slug, icon, guide, chapters: chapters.map((c) => `SL_OL.SCI.${c}`), challenges });

export const GAMES: readonly Game[] = [
  g("reaction-lab", "⚗️", MASCOTS.kemi, ["G10.C16", "G10.C17", "G11.C07", "G11.C08", "G11.C12"],
    ["pop", "milky", "relight", "precipitate", "displace", "cold", "neutralise"]),
  g("atom-builder", "⚛️", MASCOTS.kemi, ["G10.C03", "G10.C10"], ["carbon", "deuterium", "sodiumIon", "chloride", "argon"]),
  g("force-track", "🛷", MASCOTS.fiz, ["G10.C02", "G10.C04", "G10.C05", "G10.C09"], ["still", "a2", "minForce", "finish"]),
  g("seesaw", "⚖️", MASCOTS.fiz, ["G10.C11", "G10.C12"], ["level1", "level2", "level3", "level4", "level5"]),
  g("cell-explorer", "🔬", MASCOTS.bino, ["G10.C06", "G11.C01"], ["plant", "animal", "jobs"]),
  g("pea-breeder", "🌸", MASCOTS.bino, ["G10.C20"], ["square", "allPurple", "threeToOne", "oneToOne"]),
  g("mole-machine", "⚖️", MASCOTS.kemi, ["G10.C07"], ["water1", "co2half", "mg2", "nacl1"]),
  g("carbon-chains", "🔗", MASCOTS.kemi, ["G11.C14"], ["methane", "ethene", "propane", "butene", "bromine"]),
  g("separation-station", "🧫", MASCOTS.kemi, ["G11.C03"], ["basic", "advanced"]),
  g("pressure-tank", "🌊", MASCOTS.fiz, ["G10.C15"], ["deep", "mercury", "press"]),
  g("energy-swing", "🎢", MASCOTS.fiz, ["G10.C18"], ["conserve", "speed", "power"]),
  g("circuit-builder", "💡", MASCOTS.fiz, ["G10.C19"], ["light", "ohm", "seriesDim", "parallel"]),
  g("wave-maker", "〰️", MASCOTS.fiz, ["G11.C04"], ["lambda1", "longitudinal", "small"]),
  g("ray-lab", "🔦", MASCOTS.fiz, ["G11.C05"], ["sameSize", "camera", "magnifier", "bend", "tir"]),
  g("heat-lab", "🔥", MASCOTS.fiz, ["G11.C09"], ["rise10", "compare", "boil"]),
  g("power-bill", "🔌", MASCOTS.fiz, ["G11.C10"], ["oneUnit", "budget", "fuse"]),
  g("diode-lab", "🔋", MASCOTS.fiz, ["G11.C11"], ["forward", "reverse", "rectify", "dusk"]),
  g("magnet-coil", "🧲", MASCOTS.fiz, ["G11.C13"], ["ten", "noCore", "poles", "induce"]),
  g("food-tests", "🥖", MASCOTS.bino, ["G10.C01"], ["starch", "sugar", "protein", "lipid", "milk"]),
  g("life-check", "🌱", MASCOTS.bino, ["G10.C08"], ["alive", "traits"]),
  g("key-quest", "🔑", MASCOTS.bino, ["G10.C13"], ["vertebrates", "invertebrates", "all"]),
  g("flower-parts", "🌺", MASCOTS.bino, ["G10.C14"], ["label", "pollinate"]),
  g("pondweed", "🫧", MASCOTS.bino, ["G11.C02"], ["fastest", "hot", "dark", "co2"]),
  g("body-journey", "🫀", MASCOTS.bino, ["G11.C06"], ["food", "blood", "air", "reflex"]),
  g("food-web", "🦅", MASCOTS.bino, ["G11.C15"], ["land", "pond", "energy"]),
];

export function gameBySlug(slug: string): Game | null {
  return GAMES.find((x) => x.slug === slug) ?? null;
}

export function gamesForChapter(chapterId: string): Game[] {
  return GAMES.filter((x) => x.chapters.includes(chapterId));
}

const KEY = (slug: GameSlug) => `ol.games.${slug}`;

export function loadDone(slug: GameSlug): Set<string> {
  try { return new Set(JSON.parse(localStorage.getItem(KEY(slug)) ?? "[]") as string[]); } catch { return new Set(); }
}

export function saveDone(slug: GameSlug, done: Set<string>): void {
  try { localStorage.setItem(KEY(slug), JSON.stringify([...done])); } catch { /* not kept in private mode */ }
}
