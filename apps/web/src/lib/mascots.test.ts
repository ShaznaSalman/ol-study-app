import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { ANIMS, COMPANION_ANIMS, COMPANION_POKE, COMPANIONS, frameStyle, MASCOTS, mascotForChapter, pickVariant } from "./mascots";

const SCI = join(__dirname, "../../../../content/SL_OL/SCI");
const GUIDE: Record<string, string> = { Chemistry: "kemi", Physics: "fiz", Biology: "bino" };

describe("mascots", () => {
  it("gives every Science chapter the guide for its strand (checked against the content files)", () => {
    for (const grade of readdirSync(SCI)) {
      for (const file of readdirSync(join(SCI, grade)).filter((f) => /^ch\d+\.json$/.test(f))) {
        const { chapter } = JSON.parse(readFileSync(join(SCI, grade, file), "utf8")) as { chapter: { id: string; strands: string } };
        expect(mascotForChapter(chapter.id)?.id, chapter.id).toBe(GUIDE[chapter.strands]);
      }
    }
  });

  it("has no guide for ICT, past papers or unknown chapters", () => {
    expect(mascotForChapter("SL_OL.ICT.G10.C01")).toBeNull();
    expect(mascotForChapter(null)).toBeNull();
    expect(mascotForChapter("SL_OL.SCI.G10.C99")).toBeNull();
  });

  it("only uses frames that exist in the 8 x 4 atlas", () => {
    for (const a of Object.values(ANIMS)) for (const f of a.frames) expect(f >= 0 && f < 32).toBe(true);
  });

  it("pairs each guide with a companion whose frames exist in its 6 x 2 atlas", () => {
    expect([MASCOTS.kemi.companion.name, MASCOTS.fiz.companion.name, MASCOTS.bino.companion.name]).toEqual(["Jelly", "Robo", "Moss"]);
    for (const frames of [...Object.values(COMPANION_ANIMS), COMPANION_POKE]) for (const f of frames) expect(f >= 0 && f < 12).toBe(true);
    expect(frameStyle(COMPANIONS.robo, 7, 1).backgroundPosition).toBe("-89px -116px"); // row 1, column 1
  });

  it("positions a frame by its column and row", () => {
    const s = frameStyle(MASCOTS.fiz, 9, 1); // row 1, column 1
    expect(s.backgroundPosition).toBe("-86px -157px");
    expect(s.backgroundSize).toBe(`${86 * 8}px ${157 * 4}px`);
  });

  it("never picks the same line twice in a row", () => {
    expect(pickVariant(3, 2, () => 0.4)).not.toBe(2); // 0.4 * 3 -> 2, moved on to 3
    expect(pickVariant(3, null, () => 0.99)).toBe(3);
    expect(pickVariant(1, 1)).toBe(1);
  });
});
