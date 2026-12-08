"use client";

import Link from "next/link";
import { useState } from "react";
import { useT } from "@/i18n/provider";
import { play } from "@/lib/sfx";
import { getBrowserSupabase } from "@/lib/supabase/client";

export type Notice = { id: number; kind: string; payload: Record<string, unknown>; created_at: string; read_at: string | null };

/** The bell on Home: assignments, retake requests, badges. Opening it marks them read. */
export function Bell({ notices }: { notices: Notice[] }) {
  const t = useT();
  const [unread, setUnread] = useState(notices.filter((n) => !n.read_at).length);

  function text(n: Notice): string {
    const p = n.payload;
    if (n.kind === "assignment") return t("notifications.assignment", { target: String(p.target ?? ""), due: String(p.due ?? "") });
    if (n.kind === "retake") return t("notifications.retake", { teacher: String(p.teacher_handle ?? "") });
    if (n.kind === "badge") return t("notifications.badge", { badge: t(`badges.${String(p.badge)}`) });
    return t("notifications.teacher_approved");
  }
  const href = (n: Notice) => n.kind === "assignment" ? `/chapter/${String(n.payload.chapter_id ?? "")}`
    : n.kind === "badge" ? "/me" : n.kind === "teacher_approved" ? "/teach" : "/practise";

  return (
    <details className="relative" onToggle={(e) => {
      if ((e.currentTarget as HTMLDetailsElement).open) play("pop");
      if ((e.currentTarget as HTMLDetailsElement).open && unread) { setUnread(0); void getBrowserSupabase().rpc("mark_notifications_read"); }
    }}>
      <summary className="flex min-h-11 min-w-11 cursor-pointer list-none items-center justify-center rounded-xl border border-line"
        aria-label={`${t("notifications.title")}${unread ? `, ${t("notifications.unread", { n: unread })}` : ""}`}>
        <span aria-hidden="true" className={unread ? "bell-ring" : ""}>🔔</span>
        {unread ? <span className="ml-1 rounded-full bg-danger px-1.5 text-xs font-bold text-white" data-testid="bell-count">{unread}</span> : null}
      </summary>
      <div className="absolute right-0 z-30 mt-2 w-72 rounded-2xl border border-line bg-surface p-3 shadow-lg">
        {notices.length === 0 ? <p className="text-sm text-muted">{t("notifications.none")}</p> : (
          <ul className="flex flex-col gap-2">
            {notices.map((n) => (
              <li key={n.id}><Link href={href(n)} className={`block text-sm ${n.read_at ? "text-muted" : "font-semibold"}`}>{text(n)}</Link></li>
            ))}
          </ul>
        )}
      </div>
    </details>
  );
}
