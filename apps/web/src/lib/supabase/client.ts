"use client";

import { createBrowserClient } from "@supabase/ssr";
import type { SupabaseClient } from "@supabase/supabase-js";
import type { Database } from "@/lib/database.types";
import { getPublicEnv } from "@/lib/env";

let browserClient: SupabaseClient<Database> | undefined;

/** Supabase client for Client Components. Uses only the public anon key; sessions live in cookies. */
export function getBrowserSupabase(): SupabaseClient<Database> {
  const env = getPublicEnv();
  browserClient ??= createBrowserClient<Database>(env.supabaseUrl, env.supabaseAnonKey);
  return browserClient;
}
