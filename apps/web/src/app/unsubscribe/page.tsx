import type { Metadata } from "next";
import Link from "next/link";
import { createT } from "@/i18n";
import { getServerSupabase } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Email preferences", robots: { index: false } };
export const dynamic = "force-dynamic";

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** One-click opt-out from the weekly plan email; works signed out (the token is the secret). */
export default async function UnsubscribePage({ searchParams }: { searchParams: Promise<{ token?: string }> }) {
  const t = createT("en");
  const { token } = await searchParams;
  let ok = false;
  if (token && UUID_RE.test(token)) {
    const supabase = await getServerSupabase();
    const { data } = await supabase.rpc("unsubscribe_plan_email", { p_token: token });
    ok = data === true;
  }
  return (
    <main className="mx-auto flex max-w-md flex-col gap-4 px-4 py-12">
      <h1 className="text-2xl font-semibold">{t("unsubscribe.title")}</h1>
      <p role="status" className="text-base">{ok ? t("unsubscribe.done") : t("unsubscribe.invalid")}</p>
      <Link href="/" className="min-h-11 content-center font-medium">{t("unsubscribe.back")}</Link>
    </main>
  );
}
