import Link from "next/link";
import { startQuiz } from "@/app/(app)/practise/actions";
import { Avatar } from "@/components/avatar/Avatar";
import { Assignments, type MyAssignment } from "@/components/home/Assignments";
import { Bell, type Notice } from "@/components/home/Bell";
import { HomeBuddy } from "@/components/home/HomeBuddy";
import { ServerBadgeWatcher } from "@/components/delight/BadgeCase";
import { TapToy } from "@/components/delight/TapToy";
import { DailyFact, FactButton } from "@/components/delight/FactButton";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { PixelIcon, type PixelIconName } from "@/components/ui/PixelIcon";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

const QUICK: [string, PixelIconName, string][] = [
  ["/practise", "pencil", "nav.practise"], ["/exam", "timer", "exam.title"], ["/notebook", "notebook", "notebook.link"],
  ["/leaderboard", "trophy", "leaderboard.link"], ["/library", "books", "library.link"], ["/past-papers", "folder", "pastPapers.link"],
  ["/games", "gamepad", "games.link"],
];

export default async function HomePage() {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const level = profile?.grade_id?.split(".").at(-1)?.replace("G", "") ?? "";
  const supabase = await getServerSupabase();
  const [{ data }, { data: assignments }, { data: notices }, { data: badges }] = await Promise.all([
    supabase.rpc("my_notebook", {}),
    supabase.rpc("my_assignments"),
    supabase.from("notifications").select("id, kind, payload, created_at, read_at").order("created_at", { ascending: false }).limit(20),
    supabase.from("user_badges").select("badge"),
  ]);
  const due = (data as { due_today?: number; total?: number } | null)?.due_today ?? 0;
  const total = (data as { total?: number } | null)?.total ?? 0;

  return (
    <div className="flex flex-col gap-6">
      <header className="flex items-start justify-between gap-3">
        <div>
          <div className="flex items-center gap-3">
            <TapToy label={t("avatar.tapMe")} secretTaps={7}>
              <Avatar code={profile?.avatar} handle={profile?.handle ?? ""} size={56} />
            </TapToy>
            <div>
              <h1 className="text-2xl font-semibold">{t("home.greeting", { handle: profile?.handle ?? "" })} <span aria-hidden="true">👋</span></h1>
              {level && profile?.exam_year ? (
                <p className="text-base text-muted">{t("home.subtitle", { grade: level, year: profile.exam_year })}</p>
              ) : null}
            </div>
          </div>
          <HomeBuddy />
          <DailyFact />
          <ServerBadgeWatcher earned={(badges ?? []).map((b) => b.badge)} />
        </div>
        <Bell notices={(notices ?? []) as Notice[]} />
      </header>

      <div className="grid gap-6 lg:grid-cols-[minmax(0,3fr)_minmax(0,2fr)] lg:items-start">
      <div className="flex flex-col gap-6">
      <Assignments items={(assignments ?? []) as MyAssignment[]} t={t} />

      <Card title={<><span aria-hidden="true">{due ? "📬 " : "✅ "}</span>{t("home.dueTitle", { n: due })}</>}>
        <div data-testid="due-card">
          <p className="mb-3 text-base text-muted">{due ? t("home.dueBody") : t("home.dueNone")}</p>
          <div className="flex flex-wrap gap-2">
            {due ? (
              <form action={startQuiz}>
                <input type="hidden" name="chapter" value="" />
                <input type="hidden" name="mode" value="review" />
                <input type="hidden" name="count" value="10" />
                <Button type="submit">{t("home.startReview")}</Button>
              </form>
            ) : null}
            {total ? (
              <Link href="/notebook" className="inline-flex min-h-11 items-center pixel-btn rounded-xl bg-surface px-4 font-medium no-underline hover:bg-surface-muted">
                {t("home.openNotebook")}
              </Link>
            ) : null}
          </div>
        </div>
      </Card>
      </div>

      <div className="flex flex-col gap-3">
      <nav aria-label={t("home.quickLinks")} className="grid grid-cols-[repeat(auto-fill,minmax(min(100%,11rem),1fr))] gap-3">
        {QUICK.map(([href, icon, key]) => (
          <Link key={href} href={href}
            className="wiggle-hover font-pixel flex min-h-14 items-center gap-3 rounded-2xl border border-line bg-surface p-3 text-ink no-underline hover:-translate-y-0.5 hover:bg-surface-muted">
            <PixelIcon name={icon} size={28} />{t(key)}
          </Link>
        ))}
      </nav>
      <FactButton className="self-start lg:hidden" />
      {profile?.role === "teacher" || profile?.role === "admin" ? (
        <Link href="/teach" className="font-pixel flex min-h-11 items-center gap-2"><PixelIcon name="board" size={24} />{t("teach.link")}</Link>
      ) : null}
      </div>
      </div>
    </div>
  );
}
