import type { NextRequest } from "next/server";
import { getPublicEnv } from "@/lib/env";
import { buildCsp, newNonce } from "@/lib/security/csp";
import { updateSession } from "@/lib/supabase/middleware";

/**
 * Every page: a fresh CSP nonce (Next.js puts it on its own scripts when it sees it in the request's
 * Content-Security-Policy header), session refresh, sign-in redirects, two factors for /admin.
 */
export async function middleware(request: NextRequest) {
  const nonce = newNonce();
  const env = getPublicEnv();
  const csp = buildCsp(nonce, { supabaseUrl: env.supabaseUrl, contentServiceUrl: env.contentServiceUrl, dev: process.env.NODE_ENV !== "production" });
  const headers = new Headers(request.headers);
  headers.set("x-nonce", nonce);
  headers.set("Content-Security-Policy", csp);
  const response = await updateSession(request, headers);
  response.headers.set("Content-Security-Policy", csp);
  return response;
}

export const config = {
  // Everything except static files, the service worker, the manifest and icons.
  matcher: ["/((?!_next/static|_next/image|favicon.ico|sw.js|manifest.webmanifest|icons/|fonts/|.*\\.(?:png|svg|ico|webp|ttf|woff2)$).*)"],
};
