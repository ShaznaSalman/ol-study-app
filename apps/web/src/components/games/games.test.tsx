// @vitest-environment jsdom
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { I18nProvider } from "@/i18n/provider";
import { GAMES, gamesForChapter } from "@/lib/games";
import { shells } from "./AtomBuilder";
import { push } from "./ForceTrack";
import { GamePlayer } from "./GamePlayer";
import { combine } from "./PeaBreeder";
import { LEVELS, moments } from "./Seesaw";
import { bubbleRate } from "./BioGames";
import { hydrocarbon, molarMass } from "./ChemGames";
import { circuit, heatUp } from "./PhysGames";
import { clips, fuseFor, kwhPerDay, lensImage, refract } from "./PhysGames2";

vi.mock("@/lib/sfx", async (orig) => ({ ...(await orig<typeof import("@/lib/sfx")>()), play: vi.fn() }));

const renderGame = (slug: (typeof GAMES)[number]["slug"]) =>
  render(<I18nProvider locale="en"><GamePlayer slug={slug} back="/games" /></I18nProvider>);

/** Text or labels that still show an i18n key mean a missing string. */
function missingKeys(): string[] {
  const texts = [document.body.textContent ?? "", ...[...document.querySelectorAll("[aria-label]")].map((e) => e.getAttribute("aria-label") ?? "")];
  return texts.flatMap((s) => s.match(/\b(games|mascot)\.[\w.-]+/g) ?? []);
}

beforeEach(() => localStorage.clear());
afterEach(cleanup);

describe("Science games", () => {
  it.each(GAMES.map((g) => g.slug))("%s renders with every string translated", (slug) => {
    renderGame(slug);
    expect(screen.getByTestId("mascot")).toBeTruthy();
    expect(missingKeys()).toEqual([]);
  });

  // Each run clicks every control of one game; on a busy machine that can pass the 5 s default.
  it.each(GAMES.map((g) => g.slug))("%s: every control can be used without a missing string", (slug) => {
    renderGame(slug);
    for (let i = 0; i < 40; i++) {
      const controls = screen.getAllByRole("button").filter((b) => !(b as HTMLButtonElement).disabled);
      fireEvent.click(controls[(i * 7) % controls.length]);
      expect(missingKeys(), `after click ${i}`).toEqual([]);
    }
  }, 20_000);

  it("every Science chapter has at least one game", () => {
    const SCI = join(__dirname, "../../../../../content/SL_OL/SCI");
    const ids = ["G10", "G11"].flatMap((grade) => readdirSync(join(SCI, grade)).filter((f) => /^ch\d+\.json$/.test(f))
      .map((f) => `SL_OL.SCI.${grade}.C${f.slice(2, 4)}`));
    expect(ids.length).toBe(35);
    expect(ids.filter((id) => gamesForChapter(id).length === 0)).toEqual([]);
  });

  it("links each game to Science chapters of its guide's strand", () => {
    const SCI = join(__dirname, "../../../../../content/SL_OL/SCI");
    const strand = { kemi: "Chemistry", fiz: "Physics", bino: "Biology" } as const;
    for (const g of GAMES) {
      for (const id of g.chapters) {
        const [, , grade, c] = id.split(".");
        const { chapter } = JSON.parse(readFileSync(join(SCI, grade, `ch${c.slice(1)}.json`), "utf8")) as { chapter: { strands: string } };
        expect(chapter.strands, id).toBe(strand[g.guide.id as keyof typeof strand]);
        expect(gamesForChapter(id)).toContain(g);
      }
    }
  });

  it("Reaction Lab: magnesium in acid makes hydrogen, which pops", () => {
    renderGame("reaction-lab");
    fireEvent.click(screen.getAllByRole("button", { name: "Dilute HCl" })[0]); // the liquid (it can also be added)
    fireEvent.click(screen.getByRole("button", { name: "Magnesium ribbon" }));
    fireEvent.click(screen.getByRole("button", { name: "Mix" }));
    expect(screen.getByText("Mg + 2HCl → MgCl₂ + H₂")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "🔥 Lighted splint" }));
    expect(screen.getAllByText(/Squeaky pop/).length).toBeGreaterThan(0);
    expect(JSON.parse(localStorage.getItem("ol.games.reaction-lab")!)).toContain("pop");
  });

  it("Atom Builder: six of each makes carbon-12", () => {
    renderGame("atom-builder");
    for (const what of ["Protons", "Neutrons", "Electrons"]) {
      const plus = screen.getByRole("button", { name: `Add one to the ${what}` });
      const target = what === "Protons" || what === "Electrons" ? 5 : 6; // starts at 1 proton, 0 neutrons, 1 electron
      for (let i = 0; i < target; i++) fireEvent.click(plus);
    }
    expect(JSON.parse(localStorage.getItem("ol.games.atom-builder")!)).toContain("carbon");
    expect(shells(11)).toEqual([2, 8, 1]);
  });

  it("Force Track physics: friction holds until the push exceeds μmg", () => {
    expect(push(12, 4, 0.3).moves).toBe(false);
    expect(push(13, 4, 0.3)).toMatchObject({ moves: true, friction: 12, resultant: 1 });
    expect(push(20, 4, 0.3).a).toBeCloseTo(2);
  });

  it("every Seesaw level can be balanced with its tray", () => {
    const slots = [1, 2, 3, 4];
    for (const { fixed, tray } of LEVELS) {
      const need = moments(fixed).acw - moments(fixed).cw;
      // Try every placement of each tray weight: unused, or 1-4 m on the right (moments only add clockwise).
      const options = tray.map((w) => [0, ...slots.map((d) => w * d)]);
      const sums = options.reduce<number[]>((acc, o) => acc.flatMap((s) => o.map((x) => s + x)), [0]);
      expect(sums).toContain(need);
    }
  });

  it("Pea Breeder writes the dominant allele first", () => {
    expect(combine("p", "P")).toBe("Pp");
    expect(combine("p", "p")).toBe("pp");
    expect(combine("P", "P")).toBe("PP");
  });

  it("physics and chemistry models give the textbook answers", () => {
    expect(circuit(6, 1, false, true).total).toBe(2);
    expect(circuit(3, 3, false, true).total).toBeCloseTo(1 / 3);
    expect(circuit(3, 2, true, true).each).toBe(1);
    expect(lensImage(20, 10)).toMatchObject({ v: 20, m: 1, real: true });
    expect(lensImage(5, 10).real).toBe(false);
    expect(refract(1.5, 1, 30)).toBeCloseTo(48.59, 1);
    expect(refract(1.5, 1, 42)).toBeNull();
    expect(heatUp("water", 0.5, 100, 210).rise).toBeCloseTo(10);
    expect(heatUp("water", 0.5, 1000, 180).boils).toBe(true);
    expect(fuseFor(2000)).toBe(13);
    expect(fuseFor(1000)).toBe(5);
    expect(kwhPerDay("iron") + kwhPerDay("kettle")).toBe(1);
    expect(clips(50, 3, true)).toBe(15);
    expect(clips(50, 3, false)).toBe(3);
    expect(molarMass("water")).toBe(18);
    expect(molarMass("nacl")).toBe(58.5);
    expect(hydrocarbon(4, true)).toMatchObject({ name: "butene", formula: "C₄H₈" });
    expect(hydrocarbon(1, false)).toMatchObject({ name: "methane", formula: "CH₄" });
    expect(hydrocarbon(1, true)).toBeNull();
    expect(bubbleRate(10, 30, "high").rate).toBeGreaterThanOrEqual(54);
  });

  it("Life Check: sorting every card finishes the round", () => {
    renderGame("life-check");
    const pairs: [string, string][] = [["Mango tree", "Living"], ["Mushroom", "Living"], ["Bacteria", "Living"], ["Dry seed", "Living"], ["Cow", "Living"],
      ["Fire", "Non-living"], ["Robot", "Non-living"], ["Salt crystal", "Non-living"], ["Car", "Non-living"], ["Cloud", "Non-living"]];
    for (const [item, bin] of pairs) {
      fireEvent.click(screen.getByRole("button", { name: item }));
      fireEvent.click(screen.getByRole("button", { name: new RegExp(`^${bin}( ✓|$)`) }));
    }
    expect(JSON.parse(localStorage.getItem("ol.games.life-check")!)).toContain("alive");
  });

  it("Food Chains: the steps must go in order", () => {
    renderGame("food-web");
    fireEvent.click(screen.getByRole("button", { name: "Frog" }));
    expect(screen.getAllByText(/not next/).length).toBeGreaterThan(0);
    for (const s of ["Grass", "Grasshopper", "Frog", "Snake", "Eagle"]) fireEvent.click(screen.getByRole("button", { name: s }));
    expect(JSON.parse(localStorage.getItem("ol.games.food-web")!)).toContain("land");
  });
});
