"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { getPublicEnv } from "@/lib/env";
import { getBrowserSupabase } from "@/lib/supabase/client";

/** File name from Content-Disposition (the service sends ASCII-safe names). */
export function filenameFrom(header: string | null, fallback: string): string {
  const m = header?.match(/filename="?([^";]+)"?/i);
  return m ? m[1] : fallback;
}

/**
 * Downloads a watermarked PDF from the content service. The request carries the user's Supabase
 * access token in the Authorization header (never in the URL), so the file is saved from a blob.
 */
export function DownloadButton({ path, fallbackName, label, variant = "secondary" }: {
  path: string;
  fallbackName: string;
  label?: string;
  variant?: "primary" | "secondary";
}) {
  const t = useT();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const base = getPublicEnv().contentServiceUrl;
  if (!base) return null;

  async function download() {
    setBusy(true); setError(null);
    try {
      const { data } = await getBrowserSupabase().auth.getSession();
      const token = data.session?.access_token;
      if (!token) { setError(t("chapter.downloadSignIn")); return; }
      const res = await fetch(`${base}${path}`, { headers: { Authorization: `Bearer ${token}` } });
      if (res.status === 401) { setError(t("chapter.downloadSignIn")); return; }
      if (!res.ok) { setError(t("chapter.downloadFailed")); return; }
      const url = URL.createObjectURL(await res.blob());
      const a = document.createElement("a");
      a.href = url;
      a.download = filenameFrom(res.headers.get("Content-Disposition"), fallbackName);
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
    } catch {
      setError(t("chapter.downloadFailed"));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="flex flex-col items-end gap-1">
      <Button variant={variant} busy={busy} onClick={() => void download()}>
        {busy ? t("chapter.downloading") : (label ?? t("chapter.download"))}
      </Button>
      {error ? <p role="alert" className="text-sm text-danger">{error}</p> : null}
    </div>
  );
}
