/** Countdown helpers: all deadlines come from the server; the client clock only measures elapsed time. */

/** Offset to add to Date.now() to get server time, from one request's send/receive times. */
export function clockOffset(serverMs: number, sentAt: number, receivedAt: number): number {
  return serverMs - (sentAt + receivedAt) / 2;
}

/** Milliseconds left until `endsAt`, given the measured offset; never negative. */
export function remainingMs(endsAt: string, offsetMs: number, clientNow: number = Date.now()): number {
  return Math.max(0, Date.parse(endsAt) - (clientNow + offsetMs));
}

/** "60:00", "09:05", "00:00": whole seconds rounded up, so the start shows the full hour. */
export function formatCountdown(ms: number): string {
  const total = Math.ceil(Math.max(0, ms) / 1000);
  return `${String(Math.floor(total / 60)).padStart(2, "0")}:${String(total % 60).padStart(2, "0")}`;
}

/** "42 min 7 s" for time used. */
export function formatDuration(ms: number): string {
  const s = Math.round(Math.max(0, ms) / 1000);
  const m = Math.floor(s / 60);
  return m ? `${m} min ${s % 60} s` : `${s} s`;
}
