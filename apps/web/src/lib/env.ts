/**
 * Typed access to environment variables.
 *
 * Client code may import only this module. Anything secret belongs in the content service or
 * in server-only code, and is never prefixed NEXT_PUBLIC_.
 */

type PublicEnv = {
  supabaseUrl: string;
  supabaseAnonKey: string;
  appName: string;
  /** Content service (PDF downloads); empty when not configured, which hides download buttons. */
  contentServiceUrl: string;
};

function required(name: string, value: string | undefined): string {
  if (!value) {
    throw new Error(`Missing environment variable ${name}. See apps/web/.env.example.`);
  }
  return value;
}

/** Builds the public environment from a plain record; exported for tests. */
export function readPublicEnv(source: Record<string, string | undefined>): PublicEnv {
  return {
    supabaseUrl: required("NEXT_PUBLIC_SUPABASE_URL", source.NEXT_PUBLIC_SUPABASE_URL),
    supabaseAnonKey: required("NEXT_PUBLIC_SUPABASE_ANON_KEY", source.NEXT_PUBLIC_SUPABASE_ANON_KEY),
    appName: source.NEXT_PUBLIC_APP_NAME ?? "OL Study App",
    contentServiceUrl: (source.NEXT_PUBLIC_CONTENT_SERVICE_URL ?? "").replace(/\/$/, ""),
  };
}

let cached: PublicEnv | undefined;

/** Public environment, validated on first use (not at import time). */
export function getPublicEnv(): PublicEnv {
  // Next.js inlines NEXT_PUBLIC_* only when referenced literally, hence the explicit keys.
  cached ??= readPublicEnv({
    NEXT_PUBLIC_SUPABASE_URL: process.env.NEXT_PUBLIC_SUPABASE_URL,
    NEXT_PUBLIC_SUPABASE_ANON_KEY: process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY,
    NEXT_PUBLIC_APP_NAME: process.env.NEXT_PUBLIC_APP_NAME,
    NEXT_PUBLIC_CONTENT_SERVICE_URL: process.env.NEXT_PUBLIC_CONTENT_SERVICE_URL,
  });
  return cached;
}
