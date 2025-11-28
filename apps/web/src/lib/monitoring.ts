/**
 * Error reporting. Sentry loads only when NEXT_PUBLIC_SENTRY_DSN is set, and never sends personal
 * data (no user ids, emails or IP addresses).
 */

let ready: Promise<typeof import("@sentry/browser") | null> | undefined;

function sentry() {
  const dsn = process.env.NEXT_PUBLIC_SENTRY_DSN;
  if (!dsn || typeof window === "undefined") return Promise.resolve(null);
  ready ??= import("@sentry/browser").then((S) => {
    S.init({ dsn, sendDefaultPii: false, tracesSampleRate: 0, environment: process.env.NODE_ENV });
    return S;
  }).catch(() => null);
  return ready;
}

export function reportError(error: unknown): void {
  if (process.env.NODE_ENV !== "production") console.error(error);
  void sentry().then((S) => S?.captureException(error));
}
