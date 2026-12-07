/*
 * Service worker: caches the app shell and static assets so the app opens offline.
 * - Static assets (/_next/static, icons, fonts, sprites, manifest): cache first (their names change on every build;
 *   bump VERSION when a file in /icons, /fonts or /sprites changes).
 * - Page navigations: network first; if offline, the cached copy of that page, else /offline.
 * - Supabase, API and anything cross-origin: never cached (always fresh, never stored on the device).
 */
const VERSION = "v2";
const SHELL = `ol-shell-${VERSION}`;
const STATIC = `ol-static-${VERSION}`;
const PAGES = `ol-pages-${VERSION}`;
const SHELL_URLS = ["/offline", "/manifest.webmanifest", "/icons/icon-192.png", "/icons/icon-512.png"];

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(SHELL).then((c) => c.addAll(SHELL_URLS)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => ![SHELL, STATIC, PAGES].includes(k)).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;        // Supabase and other hosts: untouched
  if (url.pathname.startsWith("/auth/") || url.pathname.startsWith("/api/")) return;

  if (url.pathname.startsWith("/_next/static/") || url.pathname.startsWith("/icons/") || url.pathname.startsWith("/fonts/") || url.pathname.startsWith("/sprites/") || url.pathname === "/manifest.webmanifest") {
    event.respondWith(
      caches.match(req).then((hit) => hit || fetch(req).then((res) => {
        if (res.ok) { const copy = res.clone(); caches.open(STATIC).then((c) => c.put(req, copy)); }
        return res;
      }))
    );
    return;
  }

  if (req.mode === "navigate") {
    event.respondWith(
      fetch(req)
        .then((res) => {
          // Keep a copy of successful pages for offline reading; never cache redirects or errors.
          if (res.ok && res.type === "basic") { const copy = res.clone(); caches.open(PAGES).then((c) => c.put(req, copy)); }
          return res;
        })
        .catch(() => caches.match(req).then((hit) => hit || caches.match("/offline")))
    );
  }
});
