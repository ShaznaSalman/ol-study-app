import { expect } from "@playwright/test";

/*
 * Test-only access to local Supabase with the service-role key from `supabase status`
 * (E2E_SERVICE_ROLE_KEY). The app itself never holds this key.
 */
const API = process.env.NEXT_PUBLIC_SUPABASE_URL ?? "http://127.0.0.1:54321";
export const SERVICE = process.env.E2E_SERVICE_ROLE_KEY ?? "";

export async function admin<T>(pathAndQuery: string, init: { method?: string; body?: unknown } = {}): Promise<T> {
  const res = await fetch(`${API}/rest/v1/${pathAndQuery}`, {
    method: init.method ?? "GET",
    headers: { apikey: SERVICE, Authorization: `Bearer ${SERVICE}`, "Content-Type": "application/json", Prefer: "return=representation" },
    body: init.body === undefined ? undefined : JSON.stringify(init.body),
  });
  expect(res.ok, `${pathAndQuery}: ${res.status} ${await res.clone().text()}`).toBe(true);
  const text = await res.text();
  return (text ? JSON.parse(text) : null) as T;
}
