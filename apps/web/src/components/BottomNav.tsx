"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { FactButton } from "@/components/delight/FactButton";
import { MusicToggle } from "@/components/delight/MusicBox";
import { Buddy } from "@/components/mascot/Buddy";
import { Avatar } from "@/components/avatar/Avatar";
import { PixelIcon, type PixelIconName } from "@/components/ui/PixelIcon";
import { useT } from "@/i18n/provider";

type Item = { href: string; key: string; icon: PixelIconName };

const ITEMS: Item[] = [
  { href: "/", key: "nav.home", icon: "home" },
  { href: "/practise", key: "nav.practise", icon: "pencil" },
  { href: "/progress", key: "nav.progress", icon: "chart" },
  { href: "/plan", key: "nav.plan", icon: "calendar" },
  { href: "/me", key: "nav.me", icon: "person" },
];

/** Only in the sidebar (laptops and desktops): on a phone these are reached from Home. */
const MORE: Item[] = [
  { href: "/exam", key: "exam.title", icon: "timer" },
  { href: "/notebook", key: "notebook.link", icon: "notebook" },
  { href: "/past-papers", key: "pastPapers.link", icon: "folder" },
  { href: "/library", key: "library.link", icon: "books" },
  { href: "/leaderboard", key: "leaderboard.link", icon: "trophy" },
  { href: "/games", key: "games.link", icon: "gamepad" },
];

const TEACH: Item = { href: "/teach", key: "teach.link", icon: "board" };
const APP_NAME = process.env.NEXT_PUBLIC_APP_NAME ?? "OL Study App";

const isActive = (path: string, href: string) => (href === "/" ? path === "/" : path === href || path.startsWith(`${href}/`));

/**
 * Main navigation, styled like a retro game menu. Phones and tablets: a bar fixed to the bottom of the screen.
 * Laptops and desktops (lg and up): a sidebar on the left with every section; a ▶ cursor marks the current page.
 */
export function BottomNav({ teacher = false, handle = "", avatar = null }: {
  teacher?: boolean; handle?: string; avatar?: string | null;
}) {
  const t = useT();
  const path = usePathname();
  const more = teacher ? [...MORE, TEACH] : MORE;
  // "Me" shows the student's own avatar instead of an icon.
  const icon = (item: Item, className = "") => item.href === "/me"
    ? <Avatar code={avatar} handle={handle} size={24} className={`border ${className}`} />
    : <PixelIcon name={item.icon} size={24} className={className} />;
  const side = (item: Item) => {
    const active = isActive(path, item.href);
    return (
      <li key={item.href}>
        <Link href={item.href} aria-current={active ? "page" : undefined}
          className={`side-item wiggle-hover font-pixel flex min-h-11 items-center gap-2 border-2 px-2 text-[0.9375rem] no-underline
            ${active ? "border-frame bg-surface-muted text-brand-text" : "border-transparent text-ink hover:border-line hover:bg-surface-muted"}`}>
          <span aria-hidden="true" className={`w-3 text-sm ${active ? "pixel-cursor" : "invisible"}`}>▶</span>
          {icon(item)}
          {t(item.key)}
        </Link>
      </li>
    );
  };
  return (
    <>
      <nav aria-label={t("nav.main")}
        className="side-nav fixed inset-y-0 left-0 z-30 hidden w-[17rem] flex-col gap-1 overflow-y-auto border-r-4 border-frame bg-surface px-3 py-4 lg:flex">
        <Link href="/" className="font-pixel mb-3 flex items-center gap-2 px-2 text-xl font-bold text-ink no-underline">
          <PixelIcon name="gamepad" size={28} />{APP_NAME}
        </Link>
        <ul className="flex flex-col gap-1">{ITEMS.map(side)}</ul>
        <hr className="my-3 border-t-2 border-dashed border-line" />
        <ul className="flex flex-col gap-1">{more.map(side)}</ul>
        {/* A different visitor for each section and time of day. */}
        <div className="mt-auto flex items-end justify-center gap-3 pt-4">
          <span className="side-buddy"><Buddy place={`nav:${path.split("/")[1] ?? ""}`} scale={0.5} /></span>
          <div className="side-tools flex flex-col gap-2">
            <FactButton className="pixel-btn-plain" />
            <MusicToggle className="pixel-btn-plain" />
          </div>
        </div>
      </nav>
      <nav aria-label={t("nav.main")}
        className="fixed inset-x-0 bottom-0 z-30 border-t-4 border-frame bg-surface pb-[env(safe-area-inset-bottom)] lg:hidden">
        <ul className="mx-auto grid max-w-xl grid-cols-5">
          {ITEMS.map((item) => {
            const active = isActive(path, item.href);
            return (
              <li key={item.href}>
                <Link href={item.href} aria-current={active ? "page" : undefined}
                  className={`font-pixel flex min-h-14 flex-col items-center justify-center gap-0.5 text-sm no-underline
                    ${active ? "bg-surface-muted text-brand-text" : "text-muted"}`}>
                  {icon(item, active ? "pixel-hop" : "")}
                  {t(item.key)}
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>
    </>
  );
}
