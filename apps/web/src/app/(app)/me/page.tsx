import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { Avatar } from "@/components/avatar/Avatar";
import { AvatarEditor } from "@/components/avatar/AvatarEditor";
import { Card } from "@/components/ui/Card";
import { createT, toLocale } from "@/i18n";
import { formatDate } from "@/lib/format";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { BadgeCase, ServerBadgeWatcher } from "@/components/delight/BadgeCase";
import { LookSettings } from "@/components/settings/LookSettings";
import { ClassesCard } from "@/components/teach/ClassesCard";
import { AccountActions } from "./AccountActions";
import { HandleChanger } from "./HandleChanger";
import { Preferences } from "./Preferences";

export const metadata: Metadata = { title: "Me" };

const HANDLE_COOLDOWN_DAYS = 30;

export default async function MePage() {
  const { user, profile } = await getSession();
  if (!user || !profile) redirect("/login");
  const t = createT(toLocale(profile.medium));
  const level = profile.grade_id?.split(".").at(-1)?.replace("G", "");
  const nextChange = profile.handle_changed_at
    ? new Date(new Date(profile.handle_changed_at).getTime() + HANDLE_COOLDOWN_DAYS * 86_400_000)
    : null;
  const locked = nextChange && nextChange > new Date() ? formatDate(nextChange) : null;
  const supabase = await getServerSupabase();
  const [{ data: badges }, { data: classes }] = await Promise.all([
    supabase.from("user_badges").select("badge, awarded_at").order("awarded_at"),
    supabase.rpc("my_classes"),
  ]);
  const joined = (classes ?? []) as { class_id: string; name: string; teacher: string }[];

  return (
    <div className="grid gap-5 lg:grid-cols-2 lg:items-start">
      <h1 className="text-2xl font-semibold lg:col-span-2">{t("me.title")}</h1>
      <Card title={t("me.profile")}>
        <div className="flex items-start gap-4">
        <Avatar code={profile.avatar} handle={profile.handle} size={72} />
        <dl className="grid flex-1 grid-cols-2 gap-y-2 text-base">
          <dt className="text-muted">{t("handle.label")}</dt>
          <dd className="font-mono text-lg font-semibold tracking-widest">{profile.handle}</dd>
          {level ? (<><dt className="text-muted">{t("me.grade")}</dt><dd>{level}</dd></>) : null}
          {profile.exam_year ? (<><dt className="text-muted">{t("me.examYear")}</dt><dd>{profile.exam_year}</dd></>) : null}
        </dl>
        </div>
      </Card>
      <Card title={t("handle.change")}>
        <HandleChanger current={profile.handle} lockedUntil={locked} />
      </Card>
      <Card title={<><span aria-hidden="true">🧑‍🎨 </span>{t("avatar.title")}</>} className="lg:col-span-2">
        <p className="mb-4 text-sm text-muted">{t("avatar.hint")}</p>
        <AvatarEditor userId={profile.user_id} handle={profile.handle} code={profile.avatar} />
      </Card>
      <Card title={<><span aria-hidden="true">🎨 </span>{t("look.title")}</>} className="lg:col-span-2">
        <LookSettings />
      </Card>
      <Card title={t("onboarding.medium")}>
        <Preferences userId={profile.user_id} medium={profile.medium} leaderboard={profile.leaderboard_opt_in} planEmail={profile.plan_email} />
      </Card>
      <Card title={t("classes.title")}>
        <ClassesCard joined={joined} />
      </Card>
      <Card title={<><span aria-hidden="true">🏅 </span>{t("badges.title")}</>} className="lg:col-span-2">
        <BadgeCase earned={badges ?? []} />
        <ServerBadgeWatcher earned={(badges ?? []).map((b) => b.badge)} />
      </Card>
      <Card title={t("export.button")}>
        <p className="mb-3 text-sm text-muted">{t("export.hint")}</p>
        <a href="/api/me/export" className="inline-flex min-h-11 items-center pixel-btn rounded-xl bg-surface px-4 font-medium no-underline hover:bg-surface-muted" download>
          {t("export.button")}
        </a>
      </Card>
      <div className="flex flex-col gap-5 lg:col-span-2 lg:max-w-[calc(50%-0.625rem)]">
      {profile.role === "admin" ? <a href="/me/security" className="min-h-11 content-center">{t("security.title")}</a> : null}
      <AccountActions />
      </div>
      <p className="text-sm lg:col-span-2"><a href="/privacy">{t("legal.privacy")}</a> · <a href="/terms">{t("legal.terms")}</a></p>
    </div>
  );
}
