import type { Metadata } from "next";
import { LibraryClient, type LibraryItem } from "@/components/library/LibraryClient";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Library" };
export const dynamic = "force-dynamic";

/** The student's own uploads (owner-only rows and objects; thumbnails by one-hour signed URLs). */
export default async function LibraryPage() {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const [{ data: rows }, { data: subjects }, { data: usage }] = await Promise.all([
    supabase.from("uploads").select("id, title, subject_id, size_bytes, mime_type, status, reject_reason, created_at, storage_path, thumb_path")
      .order("created_at", { ascending: false }),
    supabase.from("subjects").select("id, name").order("id"),
    supabase.rpc("my_upload_usage"),
  ]);
  const thumbs = (rows ?? []).filter((r) => r.thumb_path && r.status !== "rejected").map((r) => r.thumb_path!);
  const signed = thumbs.length ? (await supabase.storage.from("uploads").createSignedUrls(thumbs, 3600)).data ?? [] : [];
  const urlFor = new Map(signed.map((s) => [s.path, s.signedUrl]));
  const items: LibraryItem[] = (rows ?? []).map((r) => ({ ...r, thumbUrl: r.thumb_path ? urlFor.get(r.thumb_path) ?? null : null }));
  const mySubjects = (subjects ?? []).filter((s) => !profile?.subject_ids.length || profile.subject_ids.includes(s.id));
  const u = (usage as { used: number; quota: number; remaining: number } | null) ?? { used: 0, quota: 104857600, remaining: 104857600 };

  return (
    <div className="flex flex-col gap-5">
      <header className="flex flex-col gap-1">
        <h1 className="text-2xl font-semibold">{t("library.title")}</h1>
        <p className="text-base text-muted">{t("library.intro")}</p>
      </header>
      <LibraryClient items={items} subjects={mySubjects} usage={u} />
    </div>
  );
}
