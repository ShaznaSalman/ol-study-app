"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useRef, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useToast } from "@/components/ui/Toast";
import { useT } from "@/i18n/provider";
import { removeCachedFile } from "@/lib/library/cache";
import { uploadToLibrary } from "@/lib/library/client";
import { formatBytes } from "@/lib/library/uploads";
import { getBrowserSupabase } from "@/lib/supabase/client";

export type LibraryItem = {
  id: string; title: string; subject_id: string | null; size_bytes: number; mime_type: string; status: string;
  reject_reason: string | null; created_at: string; storage_path: string; thumb_path: string | null; thumbUrl: string | null;
};

const dateFmt = new Intl.DateTimeFormat("en-LK", { day: "numeric", month: "short", year: "numeric", timeZone: "Asia/Colombo" });

export function LibraryClient({ items, subjects, usage }: {
  items: LibraryItem[];
  subjects: { id: string; name: string }[];
  usage: { used: number; quota: number; remaining: number };
}) {
  const t = useT();
  const toast = useToast();
  const router = useRouter();
  const input = useRef<HTMLInputElement>(null);
  const [subject, setSubject] = useState<string>(subjects[0]?.id ?? "");
  const [busy, setBusy] = useState<string | null>(null);
  const [editing, setEditing] = useState<string | null>(null);
  const full = usage.remaining <= 0;

  async function onFiles(files: FileList | null) {
    for (const file of Array.from(files ?? [])) {
      setBusy(t("library.uploading", { name: file.name }));
      const title = file.name.replace(/\.[a-z0-9]+$/i, "").slice(0, 200) || t("library.scanName");
      const res = await uploadToLibrary(file, title, subject || null);
      if ("error" in res) {
        toast(res.error === "quota_exceeded" ? t("library.quota", { remaining: formatBytes(res.remaining ?? 0) })
          : res.error === "too_large" ? t("library.tooLarge") : res.error === "invalid_type" ? t("library.wrongType")
          : t("library.failed"), "error");
      } else {
        toast(t("library.uploaded"), "success");
      }
    }
    setBusy(null);
    if (input.current) input.current.value = "";
    router.refresh();
  }

  async function update(id: string, patch: { title?: string; subject_id?: string | null }) {
    const { error } = await getBrowserSupabase().from("uploads").update(patch).eq("id", id);
    if (error) toast(t("errors.generic"), "error");
    setEditing(null);
    router.refresh();
  }

  async function remove(item: LibraryItem) {
    if (!window.confirm(t("library.deleteConfirm", { title: item.title }))) return;
    const supabase = getBrowserSupabase();
    await supabase.storage.from("uploads").remove([item.storage_path, ...(item.thumb_path ? [item.thumb_path] : [])]);
    await supabase.from("uploads").delete().eq("id", item.id);
    await removeCachedFile(item.id);
    router.refresh();
  }

  const groups = [...subjects.map((s) => ({ id: s.id as string | null, name: s.name })), { id: null, name: t("library.noSubject") }]
    .map((g) => ({ ...g, items: items.filter((i) => (i.subject_id ?? null) === g.id) }))
    .filter((g) => g.items.length);

  return (
    <div className="flex flex-col gap-5">
      <div>
        <div className="h-2 overflow-hidden rounded-full bg-surface-muted" role="progressbar" aria-valuemin={0}
          aria-valuemax={usage.quota} aria-valuenow={usage.used}
          aria-label={t("library.usage", { used: formatBytes(usage.used), quota: formatBytes(usage.quota) })}>
          <div className={`h-full rounded-full ${full ? "bg-danger" : "bg-brand"}`} style={{ width: `${Math.min(100, (usage.used / usage.quota) * 100)}%` }} />
        </div>
        <p className="mt-1 text-sm text-muted" data-testid="usage">{t("library.usage", { used: formatBytes(usage.used), quota: formatBytes(usage.quota) })}</p>
        {full ? <p role="alert" className="text-base text-danger">{t("library.full")}</p> : null}
      </div>

      <div className="flex flex-wrap items-end gap-2">
        <label className="flex flex-col gap-1 text-sm">
          {t("library.move")}
          <select value={subject} onChange={(e) => setSubject(e.target.value)} className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base">
            {subjects.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}
            <option value="">{t("library.noSubject")}</option>
          </select>
        </label>
        <input ref={input} type="file" accept="image/*,application/pdf" multiple className="sr-only" id="library-file"
          onChange={(e) => void onFiles(e.target.files)} disabled={full || !!busy} />
        <label htmlFor="library-file" aria-disabled={full || !!busy}
          className={`inline-flex min-h-11 cursor-pointer items-center rounded-xl bg-brand px-4 font-medium text-white ${full || busy ? "pointer-events-none opacity-60" : ""}`}>
          {t("library.add")}
        </label>
        <Link href="/library/scan" className="inline-flex min-h-11 items-center pixel-btn rounded-xl bg-surface px-4 font-medium no-underline hover:bg-surface-muted">
          📷 {t("library.scan")}
        </Link>
      </div>
      {busy ? <p role="status" className="text-base">{busy}</p> : null}

      {items.length === 0 ? <p className="text-base text-muted">{t("library.empty")}</p> : groups.map((g) => (
        <section key={g.id ?? "none"} className="flex flex-col gap-3">
          <h2 className="text-lg font-semibold">{g.name}</h2>
          <ul className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
            {g.items.map((item) => (
              <li key={item.id} className="flex gap-3 rounded-2xl border border-line bg-surface p-3" data-testid={`upload-${item.title}`}>
                <div className="flex h-20 w-16 shrink-0 items-center justify-center overflow-hidden rounded-lg bg-surface-muted">
                  {item.thumbUrl
                    // eslint-disable-next-line @next/next/no-img-element -- short-lived signed URL, private file
                    ? <img src={item.thumbUrl} alt="" className="h-full w-full object-cover" />
                    : <span aria-hidden="true" className="text-2xl">{item.mime_type === "application/pdf" ? "📄" : "🖼️"}</span>}
                </div>
                <div className="min-w-0 flex-1">
                  {editing === item.id ? (
                    <form className="flex flex-col gap-2" onSubmit={(e) => {
                      e.preventDefault();
                      const v = new FormData(e.currentTarget).get("title");
                      if (typeof v === "string" && v.trim()) void update(item.id, { title: v.trim().slice(0, 200) });
                    }}>
                      <label className="sr-only" htmlFor={`t-${item.id}`}>{t("library.titleLabel")}</label>
                      <input id={`t-${item.id}`} name="title" defaultValue={item.title} maxLength={200} autoFocus
                        className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base" />
                      <div className="flex gap-2">
                        <Button type="submit">{t("library.save")}</Button>
                        <Button variant="ghost" onClick={() => setEditing(null)}>{t("library.cancel")}</Button>
                      </div>
                    </form>
                  ) : (
                    <>
                      {item.status === "rejected" ? <p className="truncate font-semibold">{item.title}</p>
                        : <Link href={`/library/${item.id}`} className="block truncate font-semibold">{item.title}</Link>}
                      <p className="text-sm text-muted">{formatBytes(item.size_bytes)} · {dateFmt.format(new Date(item.created_at))}</p>
                      {item.status === "pending" ? <p className="text-sm">{t("library.checking")}</p> : null}
                      {item.status === "rejected" ? (
                        <p role="alert" className="text-sm text-danger" data-testid="rejected">
                          {t("library.rejected", { reason: t(`library.reason_${item.reject_reason ?? "not_allowed_type"}`) })}
                        </p>
                      ) : null}
                      <div className="mt-1 flex flex-wrap items-center gap-1">
                        {item.status !== "rejected" ? <Button variant="ghost" onClick={() => setEditing(item.id)}>{t("library.rename")}</Button> : null}
                        {item.status !== "rejected" ? (
                          <select aria-label={t("library.move")} value={item.subject_id ?? ""}
                            onChange={(e) => void update(item.id, { subject_id: e.target.value || null })}
                            className="min-h-11 rounded-xl border border-line bg-surface px-2 text-sm">
                            {subjects.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}
                            <option value="">{t("library.noSubject")}</option>
                          </select>
                        ) : null}
                        <Button variant="ghost" onClick={() => void remove(item)}>{t("library.delete")}</Button>
                      </div>
                    </>
                  )}
                </div>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
