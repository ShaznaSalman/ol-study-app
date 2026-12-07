"use client";

import { useEffect, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";

type InstallEvent = Event & { prompt: () => Promise<void>; userChoice: Promise<{ outcome: string }> };
const SEEN_KEY = "ol-install-prompt-seen";

function seen(): boolean {
  try { return localStorage.getItem(SEEN_KEY) === "1"; } catch { return false; }
}
function markSeen(): void {
  try { localStorage.setItem(SEEN_KEY, "1"); } catch { /* private mode: the banner may show again */ }
}

/** Android/Chrome install banner, shown once. iOS has no install event, so nothing is shown there. */
export function InstallPrompt() {
  const t = useT();
  const [event, setEvent] = useState<InstallEvent | null>(null);

  useEffect(() => {
    const onPrompt = (e: Event) => {
      e.preventDefault();
      if (!seen()) setEvent(e as InstallEvent);
    };
    window.addEventListener("beforeinstallprompt", onPrompt);
    return () => window.removeEventListener("beforeinstallprompt", onPrompt);
  }, []);

  if (!event) return null;
  const close = () => { markSeen(); setEvent(null); };
  return (
    <aside aria-label={t("install.title")}
      className="fixed inset-x-3 bottom-20 z-40 lg:bottom-6 lg:left-[18rem] mx-auto flex max-w-md items-center gap-3 rounded-2xl border border-line bg-surface p-3 shadow-lg">
      <div className="flex-1">
        <p className="font-semibold">{t("install.title")}</p>
        <p className="text-sm text-muted">{t("install.body")}</p>
      </div>
      <Button variant="ghost" onClick={close}>{t("common.dismiss")}</Button>
      <Button onClick={async () => { await event.prompt(); close(); }}>{t("install.button")}</Button>
    </aside>
  );
}
