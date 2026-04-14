import type { Metadata } from "next";
import Link from "next/link";
import { ScanNotes } from "@/components/library/ScanNotes";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Scan notes" };

export default async function ScanPage() {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const { data: subjects } = await (await getServerSupabase()).from("subjects").select("id, name").order("id");
  const mine = (subjects ?? []).filter((s) => !profile?.subject_ids.length || profile.subject_ids.includes(s.id));
  return (
    <div className="flex flex-col gap-4">
      <Link href="/library" className="min-h-11 content-center">← {t("library.back")}</Link>
      <h1 className="text-2xl font-semibold">{t("library.scanTitle")}</h1>
      <p className="text-base text-muted">{t("library.scanIntro")}</p>
      <ScanNotes subjects={mine} />
    </div>
  );
}
