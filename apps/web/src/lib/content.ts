import "server-only";
import type { Locale } from "@/i18n";

/** Shapes of the jsonb content columns (see services/content/content_service/models.py). */
export type Equation = { lhs: string; rhs?: string | null; trail?: string | null; num?: string | null; den?: string | null };
export type NoteSection = { heading: string; points?: string[]; equations?: Equation[]; images?: { path: string; caption?: string | null }[] };
export type PracticalSection = {
  heading: string;
  method?: string[];
  worked?: { problem: string; steps: string[]; answer: string }[];
  practice?: { problem: string; answer: string }[];
};

/** The student's medium first, then English: content may not be translated yet. */
export function pickMedium<T extends { medium: string }>(rows: T[] | null, medium: Locale): T | undefined {
  return rows?.find((r) => r.medium === medium) ?? rows?.find((r) => r.medium === "en");
}

export const mediums = (medium: Locale) => [...new Set([medium, "en"])];
