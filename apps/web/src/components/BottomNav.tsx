"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useT } from "@/i18n/provider";

const ITEMS = [
  { href: "/", key: "home", icon: "🏠" },
  { href: "/practise", key: "practise", icon: "✏️" },
  { href: "/progress", key: "progress", icon: "📈" },
  { href: "/plan", key: "plan", icon: "🗓️" },
  { href: "/me", key: "me", icon: "👤" },
] as const;

export function BottomNav() {
  const t = useT();
  const path = usePathname();
  return (
    <nav aria-label={t("nav.main")}
      className="fixed inset-x-0 bottom-0 z-30 border-t border-line bg-surface pb-[env(safe-area-inset-bottom)]">
      <ul className="mx-auto grid max-w-md grid-cols-5">
        {ITEMS.map((item) => {
          const active = item.href === "/" ? path === "/" : path.startsWith(item.href);
          return (
            <li key={item.href}>
              <Link href={item.href} aria-current={active ? "page" : undefined}
                className={`flex min-h-14 flex-col items-center justify-center gap-0.5 text-sm no-underline
                  ${active ? "font-semibold text-brand-text" : "text-muted"}`}>
                <span aria-hidden="true" className="text-xl">{item.icon}</span>
                {t(`nav.${item.key}`)}
              </Link>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
