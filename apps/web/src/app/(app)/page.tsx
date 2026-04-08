import Link from "next/link";
import { startQuiz } from "@/app/(app)/practise/actions";
import { Assignments, type MyAssignment } from "@/components/home/Assignments";
import { Bell, type Notice } from "@/components/home/Bell";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export default async function HomePage() {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const level = profile?.grade_id?.split(".").at(-1)?.replace("G", "") ?? "";
  const supabase = await getServerSupabase();
  const [{ data }, { data: assignments }, { data: notices }] = await Promise.all([
    supabase.rpc("my_notebook", {}),
    supabase.rpc("my_assignments"),
    supabase.from("notifications").select("id, kind, payload, created_at, read_at").order("created_at", { ascending: false }).limit(20),
  ]);
  const due = (data as { due_today?: number; total?: number } | null)?.due_today ?? 0;
  const total = (data as { total?: number } | null)?.total ?? 0;

  return (
    <div className="flex flex-col gap-6">
      <header className="flex items-start justify-between gap-3">
        <div>
          <h1 className="text-2xl font-semibold">{t("home.greeting", { handle: profile?.handle ?? "" })}</h1>
          {level && profile?.exam_year ? (
            <p className="text-base text-muted">{t("home.subtitle", { grade: level, year: profile.exam_year })}</p>
          ) : null}
        </div>
        <Bell notices={(notices ?? []) as Notice[]} />
      </header>

      <Assignments items={(assignments ?? []) as MyAssignment[]} t={t} />

      <Card title={t("home.dueTitle", { n: due })}>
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
              <Link href="/notebook" className="inline-flex min-h-11 items-center rounded-xl border border-line px-4 font-medium no-underline">
                {t("home.openNotebook")}
              </Link>
            ) : null}
          </div>
        </div>
      </Card>

      <nav aria-label={t("home.quickLinks")} className="grid grid-cols-2 gap-3">
        {[["/practise", "✏️", "nav.practise"], ["/exam", "⏱️", "exam.title"], ["/notebook", "📒", "notebook.link"], ["/leaderboard", "🏆", "leaderboard.link"], ["/library", "📚", "library.link"], ["/past-papers", "🗂️", "pastPapers.link"]].map(([href, icon, key]) => (
          <Link key={href} href={href} className="flex min-h-14 items-center gap-2 rounded-2xl border border-line bg-surface p-3 font-medium text-ink no-underline">
            <span aria-hidden="true">{icon}</span>{t(key)}
          </Link>
        ))}
      </nav>
      {profile?.role === "teacher" || profile?.role === "admin" ? (
        <Link href="/teach" className="min-h-11 content-center font-medium">🧑‍🏫 {t("teach.link")}</Link>
      ) : null}
    </div>
  );
}
