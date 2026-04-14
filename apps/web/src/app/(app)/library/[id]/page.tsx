import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { Viewer } from "@/components/library/Viewer";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Library" };

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/** Opens one of the student's own files (RLS: owner only). The page is kept by the service worker. */
export default async function LibraryFilePage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  if (!UUID_RE.test(id)) notFound();
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const { data: row } = await supabase.from("uploads").select("id, title, mime_type, storage_path, status").eq("id", id).maybeSingle();
  if (!row || row.status === "rejected") notFound();
  return (
    <div className="flex flex-col gap-4">
      <Link href="/library" className="min-h-11 content-center">← {t("library.back")}</Link>
      <h1 className="text-xl font-semibold">{row.title}</h1>
      <Viewer id={row.id} path={row.storage_path} mime={row.mime_type} title={row.title} />
    </div>
  );
}
