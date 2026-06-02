import type { Metadata } from "next";
import { createT } from "@/i18n";

export const metadata: Metadata = { title: "Offline" };
export const dynamic = "force-static";

/** Served by the service worker when a page is opened without a connection and was never cached. */
export default function OfflinePage() {
  const t = createT("en");
  return (
    <main className="mx-auto flex min-h-dvh max-w-md flex-col items-center justify-center gap-3 px-4 text-center">
      <span aria-hidden="true" className="text-5xl">📡</span>
      <h1 className="text-xl font-semibold">{t("offline.title")}</h1>
      <p className="text-base text-muted">{t("offline.body")}</p>
    </main>
  );
}
