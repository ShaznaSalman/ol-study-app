import { describe, expect, it } from "vitest";
import { rosterCsv } from "./Roster";

describe("rosterCsv", () => {
  it("exports handles and numbers only (no emails or ids)", () => {
    const csv = rosterCsv(
      [{ handle: "ABCD1", answered_week: 10, accuracy_week: 0.8, last_active: "2026-11-28T05:00:00Z", grades: { Science: "A" }, flagged: 0 }],
      [{ chapter_id: "SL_OL.SCI.G10.C01", number: 1, title: "Cells, \"intro\"" }],
      [{ handle: "ABCD1", chapter_id: "SL_OL.SCI.G10.C01", answered: 10, accuracy: 0.8 }],
    );
    expect(csv).toBe("handle,answered_this_week,accuracy_this_week,last_active,grades,ch1 accuracy\nABCD1,10,80,2026-11-28T05:00:00Z,Science A,80");
    expect(csv).not.toMatch(/@|user_id|[0-9a-f]{8}-[0-9a-f]{4}/);
  });
});
