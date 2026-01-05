"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useToast } from "@/components/ui/Toast";
import { useT } from "@/i18n/provider";
import { photosToPdf, uploadToLibrary } from "@/lib/library/client";
import { formatBytes } from "@/lib/library/uploads";

type Page = { id: string; file: File; url: string };

/** Several photos of handwritten pages -> reorder -> one PDF made on the phone -> library. */
export function ScanNotes({ subjects }: { subjects: { id: string; name: string }[] }) {
  const t = useT();
  const toast = useToast();
  const router = useRouter();
  const [pages, setPages] = useState<Page[]>([]);
  const [title, setTitle] = useState(t("library.scanName"));
  const [subject, setSubject] = useState(subjects[0]?.id ?? "");
  const [busy, setBusy] = useState(false);
  useEffect(() => () => pages.forEach((p) => URL.revokeObjectURL(p.url)), [pages]);

  function add(files: FileList | null) {
    const next = Array.from(files ?? []).filter((f) => f.type.startsWith("image/"))
      .map((file) => ({ id: crypto.randomUUID(), file, url: URL.createObjectURL(file) }));
    setPages((p) => [...p, ...next]);
  }
  function move(i: number, d: -1 | 1) {
    setPages((p) => {
      const j = i + d;
      if (j < 0 || j >= p.length) return p;
      const copy = [...p];
      [copy[i], copy[j]] = [copy[j], copy[i]];
      return copy;
    });
  }

  async function save() {
    setBusy(true);
    try {
      const pdf = await photosToPdf(pages.map((p) => p.file));
      const res = await uploadToLibrary(new File([pdf], `${title}.pdf`, { type: "application/pdf" }), title.trim() || t("library.scanName"), subject || null);
      if ("error" in res) {
        toast(res.error === "quota_exceeded" ? t("library.quota", { remaining: formatBytes(res.remaining ?? 0) })
          : res.error === "too_large" ? t("library.tooLarge") : t("library.failed"), "error");
        return;
      }
      toast(t("library.uploaded"), "success");
      router.push("/library");
      router.refresh();
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="flex flex-col gap-4">
      <input id="scan-input" type="file" accept="image/*" capture="environment" multiple className="sr-only" onChange={(e) => { add(e.target.files); e.target.value = ""; }} />
      <label htmlFor="scan-input" className="inline-flex min-h-11 cursor-pointer items-center self-start rounded-xl bg-brand px-4 font-medium text-white">
        📷 {t("library.takePhoto")}
      </label>
      {pages.length ? <p className="text-sm text-muted">{t("library.scanPages", { n: pages.length })}</p> : null}
      <ol className="grid grid-cols-2 gap-3 sm:grid-cols-3">
        {pages.map((p, i) => (
          <li key={p.id} className="flex flex-col gap-1 rounded-xl border border-line bg-surface p-2">
            {/* eslint-disable-next-line @next/next/no-img-element -- a local preview of the photo */}
            <img src={p.url} alt={t("library.page", { n: i + 1 })} className="aspect-[3/4] w-full rounded object-cover" />
            <div className="flex justify-between">
              <Button variant="ghost" aria-label={t("library.up")} onClick={() => move(i, -1)} disabled={i === 0}>↑</Button>
              <Button variant="ghost" aria-label={t("library.remove")} onClick={() => setPages((ps) => ps.filter((x) => x.id !== p.id))}>✕</Button>
              <Button variant="ghost" aria-label={t("library.down")} onClick={() => move(i, 1)} disabled={i === pages.length - 1}>↓</Button>
            </div>
          </li>
        ))}
      </ol>
      {pages.length ? (
        <div className="flex flex-col gap-3">
          <label className="flex flex-col gap-1 text-base font-medium">
            {t("library.titleLabel")}
            <input value={title} maxLength={200} onChange={(e) => setTitle(e.target.value)} className="min-h-11 rounded-xl border border-line bg-surface px-3" />
          </label>
          <label className="flex flex-col gap-1 text-base font-medium">
            {t("library.move")}
            <select value={subject} onChange={(e) => setSubject(e.target.value)} className="min-h-11 rounded-xl border border-line bg-surface px-3">
              {subjects.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}
              <option value="">{t("library.noSubject")}</option>
            </select>
          </label>
          <Button onClick={() => void save()} busy={busy} className="self-start">{t("library.scanSave")}</Button>
        </div>
      ) : null}
    </div>
  );
}
