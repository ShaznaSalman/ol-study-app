/** Leaderboard handle rules, mirrored from the database (profiles.handle check and change_handle). */

export const HANDLE_LENGTH = 5;
const HANDLE_RE = /^[A-Z0-9]{5}$/;

/** What the input field does as the student types: capitals only, at most 5 characters. */
export function normalizeHandleInput(raw: string): string {
  return raw.toUpperCase().slice(0, HANDLE_LENGTH);
}

/** Client-side check before calling the server: exactly 5 capital letters or digits. */
export function isValidHandle(handle: string): boolean {
  return HANDLE_RE.test(handle);
}

/** Reads the retry date from an error detail such as "retry_after=2026-12-24T10:00:00Z". */
export function parseRetryAfter(details: string | null | undefined): Date | null {
  const m = details?.match(/retry_after=(\S+)/);
  if (!m) return null;
  const d = new Date(m[1]);
  return Number.isNaN(d.getTime()) ? null : d;
}
