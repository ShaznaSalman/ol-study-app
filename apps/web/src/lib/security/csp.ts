/**
 * Content Security Policy (stage 18). Scripts run only with this request's nonce ('strict-dynamic'
 * lets those scripts load Next.js chunks); no 'unsafe-inline' for scripts. Inline style ATTRIBUTES
 * are still allowed (progress bars and charts set widths and colours that way); no inline <style>
 * from users exists. Everything else is limited to this site, Supabase and the content service.
 */
export function buildCsp(nonce: string, opts: { supabaseUrl: string; contentServiceUrl: string; dev: boolean }): string {
  const supabase = new URL(opts.supabaseUrl);
  const wss = `${supabase.protocol === "https:" ? "wss" : "ws"}://${supabase.host}`;
  const content = opts.contentServiceUrl ? new URL(opts.contentServiceUrl).origin : "";
  const directives: Record<string, string[]> = {
    "default-src": ["'self'"],
    "script-src": ["'self'", `'nonce-${nonce}'`, "'strict-dynamic'", ...(opts.dev ? ["'unsafe-eval'"] : [])],
    "style-src": ["'self'", "'unsafe-inline'"],
    "img-src": ["'self'", "data:", "blob:", supabase.origin],
    "font-src": ["'self'"],
    "connect-src": ["'self'", supabase.origin, wss, ...(content ? [content] : [])],
    "worker-src": ["'self'", "blob:"],
    "object-src": [supabase.origin],          // the textbook PDF (<object>) from a signed Storage URL
    "frame-src": ["'none'"],
    "frame-ancestors": ["'none'"],
    "base-uri": ["'self'"],
    "form-action": ["'self'"],
    "manifest-src": ["'self'"],
  };
  const csp = Object.entries(directives).map(([k, v]) => `${k} ${v.join(" ")}`).join("; ");
  return opts.dev ? csp : `${csp}; upgrade-insecure-requests`;
}

/** A fresh nonce per request (base64 of 16 random bytes). */
export function newNonce(): string {
  const bytes = crypto.getRandomValues(new Uint8Array(16));
  return btoa(String.fromCharCode(...bytes));
}
