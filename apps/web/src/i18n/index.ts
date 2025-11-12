/**
 * All UI text goes through t(). English is complete; Sinhala and Tamil start empty and fall back to
 * English per key until translated (stage 17).
 */
import en from "./en.json";
import si from "./si.json";
import ta from "./ta.json";

export type Locale = "en" | "si" | "ta";
const LOCALES: readonly Locale[] = ["en", "si", "ta"];

type Dict = { [key: string]: string | Dict };
const DICTS: Record<Locale, Dict> = { en, si, ta };

function lookup(dict: Dict, key: string): string | undefined {
  let node: string | Dict | undefined = dict;
  for (const part of key.split(".")) {
    if (typeof node !== "object" || node === null) return undefined;
    node = node[part];
  }
  return typeof node === "string" ? node : undefined;
}

type Vars = Record<string, string | number>;
export type TFunction = (key: string, vars?: Vars) => string;

/** Translator for a locale: falls back to English, then to the key itself (so gaps are visible). */
export function createT(locale: Locale): TFunction {
  return (key, vars) => {
    const text = lookup(DICTS[locale], key) ?? lookup(DICTS.en, key) ?? key;
    return vars ? text.replace(/\{(\w+)\}/g, (m, name: string) => (name in vars ? String(vars[name]) : m)) : text;
  };
}

export function toLocale(value: string | null | undefined): Locale {
  return (LOCALES as readonly string[]).includes(value ?? "") ? (value as Locale) : "en";
}
