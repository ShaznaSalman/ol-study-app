"use client";

import { useSyncExternalStore } from "react";
import { useT } from "@/i18n/provider";

function subscribe(cb: () => void) {
  window.addEventListener("online", cb);
  window.addEventListener("offline", cb);
  return () => {
    window.removeEventListener("online", cb);
    window.removeEventListener("offline", cb);
  };
}

export function OfflineBanner() {
  const t = useT();
  const online = useSyncExternalStore(subscribe, () => navigator.onLine, () => true);
  if (online) return null;
  return (
    <p role="status" className="sticky top-0 z-50 bg-ink px-4 py-2 text-center text-sm text-surface">
      {t("offline.banner")}
    </p>
  );
}
