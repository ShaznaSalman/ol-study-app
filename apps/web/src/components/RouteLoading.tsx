import { createT } from "@/i18n";

/** Shared body of every route's loading.tsx: a skeleton that keeps the layout from jumping. */
export function RouteLoading() {
  return (
    <div role="status" aria-live="polite" className="flex flex-col gap-4 px-4 py-6">
      <span className="sr-only">{createT("en")("common.loading")}</span>
      <div className="h-8 w-2/3 animate-pulse rounded-lg bg-surface-muted" />
      <div className="h-32 animate-pulse rounded-2xl bg-surface-muted" />
      <div className="h-20 animate-pulse rounded-2xl bg-surface-muted" />
    </div>
  );
}
