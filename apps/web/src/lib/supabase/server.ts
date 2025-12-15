import "server-only";

import { createServerClient } from "@supabase/ssr";
import type { SupabaseClient, User } from "@supabase/supabase-js";
import { cookies } from "next/headers";
import { cache } from "react";
import type { Database, Tables } from "@/lib/database.types";
import { getPublicEnv } from "@/lib/env";

/**
 * Supabase client for Server Components, Server Actions and Route Handlers.
 * Acts as the signed-in user (anon key + their session cookie). This app never holds a secret key.
 */
export async function getServerSupabase(): Promise<SupabaseClient<Database>> {
  const env = getPublicEnv();
  const store = await cookies();
  return createServerClient<Database>(env.supabaseUrl, env.supabaseAnonKey, {
    cookies: {
      getAll: () => store.getAll(),
      setAll: (items) => {
        try {
          for (const { name, value, options } of items) store.set(name, value, options);
        } catch {
          // Server Components cannot set cookies; the middleware refreshes the session instead.
        }
      },
    },
  });
}

type Profile = Tables<"profiles">;

/** The signed-in user and their profile, once per request. getUser() verifies the token with Supabase. */
export const getSession = cache(async (): Promise<{ user: User | null; profile: Profile | null }> => {
  const supabase = await getServerSupabase();
  const { data } = await supabase.auth.getUser();
  if (!data.user) return { user: null, profile: null };
  const { data: profile } = await supabase.from("profiles").select("*").eq("user_id", data.user.id).maybeSingle();
  return { user: data.user, profile: profile ?? null };
});
