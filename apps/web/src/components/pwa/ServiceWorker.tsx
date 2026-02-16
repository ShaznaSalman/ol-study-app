"use client";

import { useEffect } from "react";

/** Registers /sw.js in production builds (development stays uncached so changes show at once). */
export function ServiceWorker() {
  useEffect(() => {
    if (process.env.NODE_ENV !== "production" || !("serviceWorker" in navigator)) return;
    navigator.serviceWorker.register("/sw.js", { scope: "/" }).catch(() => {
      // An unsupported or blocked worker only loses offline support; the app still works.
    });
  }, []);
  return null;
}
