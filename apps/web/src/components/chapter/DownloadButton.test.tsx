import { describe, expect, it } from "vitest";
import { filenameFrom } from "./DownloadButton";

describe("filenameFrom", () => {
  it("reads the service's attachment file name", () => {
    expect(filenameFrom('attachment; filename="SL_OL.SCI.G10.C09-questions-en.pdf"', "x.pdf")).toBe("SL_OL.SCI.G10.C09-questions-en.pdf");
  });
  it("falls back when the header is missing", () => {
    expect(filenameFrom(null, "fallback.pdf")).toBe("fallback.pdf");
  });
});
