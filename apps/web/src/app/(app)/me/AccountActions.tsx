"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Field } from "@/components/ui/Field";
import { Sheet } from "@/components/ui/Sheet";
import { useT } from "@/i18n/provider";
import { errorCode } from "@/lib/errors";
import { getBrowserSupabase } from "@/lib/supabase/client";

/** Removes pages the service worker saved for offline use, so the next person on this phone sees nothing. */
async function clearOfflinePages() {
  try {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => (k.startsWith("ol-pages-") || k.startsWith("ol-library-"))).map((k) => caches.delete(k)));
  } catch { /* no Cache API: nothing stored */ }
}

export function AccountActions() {
  const t = useT();
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const [typed, setTyped] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const word = t("me.deleteConfirmWord");

  async function signOut() {
    await getBrowserSupabase().auth.signOut();
    await clearOfflinePages();
    router.replace("/login");
    router.refresh();
  }

  async function deleteAccount() {
    setBusy(true);
    setError(null);
    const supabase = getBrowserSupabase();
    const { error: err } = await supabase.rpc("delete_my_account");
    if (err) { setBusy(false); setError(t(`errors.${errorCode(err)}`)); return; }
    await supabase.auth.signOut();
    await clearOfflinePages();
    router.replace("/login?deleted=1");
    router.refresh();
  }

  return (
    <>
      <Button variant="secondary" block onClick={signOut}>{t("me.signOut")}</Button>
      <Card title={t("me.dangerZone")}>
        <p className="mb-3 text-base text-muted">{t("me.deleteIntro")}</p>
        <Button variant="danger" onClick={() => setOpen(true)}>{t("me.deleteButton")}</Button>
      </Card>
      <Sheet open={open} onClose={() => { setOpen(false); setTyped(""); }} title={t("me.deleteButton")}>
        <p className="text-base">{t("me.deleteIntro")}</p>
        <Field label={t("me.deleteConfirmLabel")} value={typed} autoComplete="off" autoCapitalize="characters"
          onChange={(e) => setTyped(e.target.value)} error={error} />
        <div className="flex gap-3">
          <Button variant="secondary" className="flex-1" onClick={() => { setOpen(false); setTyped(""); }}>{t("common.cancel")}</Button>
          <Button variant="danger" className="flex-1" disabled={typed.trim() !== word} busy={busy} onClick={deleteAccount}>
            {busy ? t("me.deleting") : t("me.deleteNow")}
          </Button>
        </div>
      </Sheet>
    </>
  );
}
