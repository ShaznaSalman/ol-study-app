/**
 * Notes markup to React (never to raw HTML strings, so nothing is injected).
 *   **bold** -> <strong>, [[highlight]] -> <mark>   (may nest: **[[term]]**)
 *   x^{2} -> <sup>, x_{n} -> <sub>                   (the authoring format)
 *   CO2 -> CO<sub>2</sub>                            (chemistry only, real formulae only)
 * URLs are left exactly as written. Equations use formatScience (no ** parsing), so asterisks in
 * them stay untouched.
 */
import { Fragment, type ReactNode } from "react";

const ELEMENTS = new Set(("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr " +
  "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os " +
  "Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm").split(" "));
/** Single-element formulae worth subscripting (B12 is a vitamin, C3 a cell reference: left alone). */
const MOLECULES = new Set(["H2", "N2", "O2", "O3", "F2", "Cl2", "Br2", "I2", "S8", "P4"]);
const FORMULA_CANDIDATE = /(?<![A-Za-z])([A-Z][A-Za-z0-9()]*\d[A-Za-z0-9()]*)(?![A-Za-z0-9])/g;
const URL_RE = /(https?:\/\/[^\s)]+|www\.[^\s)]+)/g;

/** Splits a candidate into element symbols; null when it is not a chemical formula. */
function elementsOf(token: string): string[] | null {
  const symbols: string[] = [];
  let depth = 0;
  for (let i = 0; i < token.length;) {
    const ch = token[i];
    if (ch === "(") { depth++; i++; continue; }
    if (ch === ")") { if (--depth < 0) return null; i++; continue; }
    if (/\d/.test(ch)) { if (i === 0) return null; i++; continue; }
    const two = token.slice(i, i + 2);
    if (/^[A-Z][a-z]$/.test(two) && ELEMENTS.has(two)) { symbols.push(two); i += 2; continue; }
    if (/^[A-Z]$/.test(ch) && ELEMENTS.has(ch)) { symbols.push(ch); i += 1; continue; }
    return null;
  }
  return depth === 0 ? symbols : null;
}

function isFormula(token: string): boolean {
  const symbols = elementsOf(token);
  if (!symbols) return false;
  return symbols.length >= 2 || MOLECULES.has(token);
}

function formulaNodes(token: string, key: string): ReactNode {
  const parts = token.split(/(\d+)/).filter(Boolean);
  return (
    <Fragment key={key}>
      {parts.map((p, i) => (/^\d+$/.test(p) && i > 0 ? <sub key={i}>{p}</sub> : p))}
    </Fragment>
  );
}

/** Sub/superscripts and (optionally) chemical formulae in plain text. */
export function formatScience(text: string, chem = true, keyPrefix = "s"): ReactNode[] {
  const out: ReactNode[] = [];
  const re = /\^\{([^}]*)\}|_\{([^}]*)\}/g;
  let last = 0;
  let m: RegExpExecArray | null;
  const pushPlain = (s: string, k: string) => {
    if (!s) return;
    if (!chem) { out.push(s); return; }
    let at = 0;
    for (const f of s.matchAll(FORMULA_CANDIDATE)) {
      const idx = f.index ?? 0;
      if (!isFormula(f[1])) continue;
      if (idx > at) out.push(s.slice(at, idx));
      out.push(formulaNodes(f[1], `${k}-f${idx}`));
      at = idx + f[1].length;
    }
    if (at < s.length) out.push(s.slice(at));
  };
  while ((m = re.exec(text))) {
    pushPlain(text.slice(last, m.index), `${keyPrefix}-${last}`);
    out.push(m[1] !== undefined ? <sup key={`${keyPrefix}-sup${m.index}`}>{m[1]}</sup> : <sub key={`${keyPrefix}-sub${m.index}`}>{m[2]}</sub>);
    last = m.index + m[0].length;
  }
  pushPlain(text.slice(last), `${keyPrefix}-${last}`);
  return out;
}

/** Full inline markup: URLs untouched, then **bold** and [[highlight]] (nestable), then science. */
export function renderInline(text: string, { chem = true }: { chem?: boolean } = {}, keyPrefix = "m"): ReactNode[] {
  const out: ReactNode[] = [];
  text.split(URL_RE).forEach((chunk, ci) => {
    if (ci % 2 === 1) { out.push(chunk); return; }                       // a URL: exactly as written
    const re = /\*\*(.+?)\*\*|\[\[(.+?)\]\]/g;
    let last = 0;
    let m: RegExpExecArray | null;
    while ((m = re.exec(chunk))) {
      out.push(...formatScience(chunk.slice(last, m.index), chem, `${keyPrefix}${ci}-${last}`));
      const key = `${keyPrefix}${ci}-${m.index}`;
      out.push(m[1] !== undefined
        ? <strong key={key}>{renderInline(m[1], { chem }, key + "b")}</strong>
        : <mark key={key}>{renderInline(m[2], { chem }, key + "h")}</mark>);
      last = m.index + m[0].length;
    }
    out.push(...formatScience(chunk.slice(last), chem, `${keyPrefix}${ci}-${last}`));
  });
  return out;
}
