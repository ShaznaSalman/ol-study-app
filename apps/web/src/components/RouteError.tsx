"use client";

import { useEffect } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { reportError } from "@/lib/monitoring";

/** Shared body of every route's error.tsx: reports the error and offers a retry. */
export function RouteError({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  const t = useT();
  useEffect(() => { reportError(error); }, [error]);
  return (
    <div role="alert" className="mx-auto flex max-w-md flex-col items-center gap-4 px-4 py-16 text-center">
      <h1 className="text-xl font-semibold">{t("errors.pageTitle")}</h1>
      <p className="text-base text-muted">{t("errors.generic")}</p>
      <Button onClick={reset}>{t("common.retry")}</Button>
    </div>
  );
}
