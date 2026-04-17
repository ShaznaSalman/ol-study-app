import type { Metadata } from "next";
import { createT, toLocale } from "@/i18n";
import { getSession } from "@/lib/supabase/server";
import { TotpSetup } from "./TotpSetup";

export const metadata: Metadata = { title: "Two-step sign-in" };

export default async function SecurityPage({ searchParams }: { searchParams: Promise<{ next?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const { next } = await searchParams;
  return (
    <div className="flex flex-col gap-4">
      <h1 className="text-2xl font-semibold">{t("security.title")}</h1>
      <p className="text-base text-muted">{t("security.intro")}</p>
      <TotpSetup next={next ?? "/me"} />
    </div>
  );
}
