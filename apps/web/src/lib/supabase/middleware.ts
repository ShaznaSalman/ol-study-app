import { createServerClient } from "@supabase/ssr";
import { type NextRequest, NextResponse } from "next/server";
import type { Database } from "@/lib/database.types";
import { getPublicEnv } from "@/lib/env";

/** Paths anyone may open without signing in. */
const PUBLIC_PATHS = ["/login", "/auth", "/offline", "/unsubscribe", "/privacy", "/terms"];

function isPublicPath(pathname: string): boolean {
  // /dev holds local previews (e.g. the Science guides); it never opens in production.
  if (process.env.NODE_ENV !== "production" && (pathname === "/dev" || pathname.startsWith("/dev/"))) return true;
  return PUBLIC_PATHS.some((p) => pathname === p || pathname.startsWith(p + "/"));
}

/**
 * Refreshes the Supabase session on every request and keeps signed-out users away from app pages.
 * Cookies are set by @supabase/ssr; in production they are Secure and SameSite=Lax.
 */
export async function updateSession(request: NextRequest, headers: Headers = request.headers): Promise<NextResponse> {
  const env = getPublicEnv();
  let response = NextResponse.next({ request: { headers } });
  const supabase = createServerClient<Database>(env.supabaseUrl, env.supabaseAnonKey, {
    cookies: {
      getAll: () => request.cookies.getAll(),
      setAll: (items) => {
        for (const { name, value } of items) request.cookies.set(name, value);
        response = NextResponse.next({ request: { headers } });
        for (const { name, value, options } of items) response.cookies.set(name, value, options);
      },
    },
  });

  // Do not put code between createServerClient and getUser: it would break session refresh.
  const { data } = await supabase.auth.getUser();
  const { pathname, search } = request.nextUrl;

  if (!data.user && !isPublicPath(pathname)) {
    const url = request.nextUrl.clone();
    url.pathname = "/login";
    url.search = pathname === "/" ? "" : `?next=${encodeURIComponent(pathname + search)}`;
    return NextResponse.redirect(url);
  }
  // Admin pages need a two-factor session (the database checks again: app.require_admin).
  if (data.user && pathname.startsWith("/admin")) {
    const { data: aal } = await supabase.auth.mfa.getAuthenticatorAssuranceLevel();
    if (aal?.currentLevel !== "aal2") {
      const url = request.nextUrl.clone();
      url.pathname = "/me/security";
      url.search = `?next=${encodeURIComponent(pathname + search)}`;
      return NextResponse.redirect(url);
    }
  }
  if (data.user && pathname === "/login") {
    const url = request.nextUrl.clone();
    url.pathname = "/";
    url.search = "";
    return NextResponse.redirect(url);
  }
  return response;
}
