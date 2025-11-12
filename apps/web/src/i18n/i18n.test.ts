import { describe, expect, it } from "vitest";
import en from "./en.json";
import si from "./si.json";
import ta from "./ta.json";
import { createT, toLocale } from "./index";

function keys(obj: object, prefix = ""): string[] {
  return Object.entries(obj).flatMap(([k, v]) =>
    typeof v === "object" && v !== null ? keys(v, `${prefix}${k}.`) : [`${prefix}${k}`]);
}

describe("t()", () => {
  it("translates and fills variables", () => {
    expect(createT("en")("home.greeting", { handle: "TEST1" })).toBe("Hi, TEST1");
  });
  it("falls back to English for Sinhala and Tamil until translated", () => {
    expect(createT("si")("nav.home")).toBe("Home");
    expect(createT("ta")("nav.me")).toBe("Me");
  });
  it("shows the key when a string is missing everywhere", () => {
    expect(createT("en")("nope.missing")).toBe("nope.missing");
  });
  it("maps unknown media to English", () => {
    expect(toLocale("si")).toBe("si");
    expect(toLocale("fr")).toBe("en");
    expect(toLocale(null)).toBe("en");
  });
  it("Sinhala and Tamil files only use keys that exist in English", () => {
    const enKeys = new Set(keys(en));
    expect(keys(si).filter((k) => !enKeys.has(k))).toEqual([]);
    expect(keys(ta).filter((k) => !enKeys.has(k))).toEqual([]);
  });
});
