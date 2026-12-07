import type { Metadata } from "next";
import Link from "next/link";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { archiveClass, createClass, requestTeacher } from "./actions";

export const metadata: Metadata = { title: "Teach" };
export const dynamic = "force-dynamic";

const input = "min-h-11 rounded-xl border border-line bg-surface px-3 text-base";

export default async function TeachPage({ searchParams }: { searchParams: Promise<{ error?: string; sent?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const sp = await searchParams;
  const supabase = await getServerSupabase();
  const isTeacher = profile?.role === "teacher" || profile?.role === "admin";

  if (!isTeacher) {
    const { data: reqs } = await supabase.from("teacher_requests").select("status").eq("status", "pending");
    return (
      <div className="flex flex-col gap-5 lg:max-w-2xl">
        <h1 className="text-2xl font-semibold">{t("teach.applyTitle")}</h1>
        <p className="text-base text-muted">{t("teach.applyIntro")}</p>
        {sp.sent ? <p role="status" className="rounded-xl bg-surface-muted p-3">{t("teach.requested")}</p> : null}
        {reqs?.length ? <p className="text-base font-medium">{t("teach.pending")}</p> : (
          <form action={requestTeacher} className="flex flex-col gap-3">
            <label className="flex flex-col gap-1 font-medium">{t("teach.school")}
              <input name="school" required minLength={2} maxLength={120} className={input} /></label>
            <label className="flex flex-col gap-1 font-medium">{t("teach.note")}
              <textarea name="note" maxLength={500} rows={3} className={`${input} py-2`} /></label>
            <Button type="submit" className="self-start">{t("teach.apply")}</Button>
          </form>
        )}
      </div>
    );
  }

  const [{ data: classes }, { data: grades }] = await Promise.all([
    supabase.from("classes").select("id, name, code, archived, grade_id, grades(label, subjects(name)), class_members(count)")
      .eq("teacher_id", profile!.user_id).order("archived").order("created_at", { ascending: false }),
    supabase.from("grades").select("id, label, subjects(name)").order("id"),
  ]);
  const gradeName = (g: { label: string; subjects: { name: string } | null } | null) => g ? `${g.subjects?.name ?? ""} ${g.label}` : "";

  return (
    <div className="flex flex-col gap-5">
      <h1 className="text-2xl font-semibold">{t("teach.title")}</h1>
      {sp.error ? <p role="alert" className="rounded-xl bg-surface-muted p-3">{t("teach.errors_generic")}</p> : null}
      <Card title={t("teach.create")}>
        <form action={createClass} className="flex flex-wrap items-end gap-3">
          <label className="flex flex-col gap-1 font-medium">{t("teach.className")}
            <input name="name" required maxLength={80} className={input} /></label>
          <label className="flex flex-col gap-1 font-medium">{t("teach.grade")}
            <select name="grade" className={input}>
              {(grades ?? []).map((g) => <option key={g.id} value={g.id}>{gradeName(g as never)}</option>)}
            </select></label>
          <Button type="submit">{t("teach.create")}</Button>
        </form>
      </Card>
      <section className="flex flex-col gap-3">
        <h2 className="text-lg font-semibold">{t("teach.classes")}</h2>
        {!classes?.length ? <p className="text-muted">{t("teach.noClasses")}</p> : (
          <ul className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
            {classes.map((c) => (
              <li key={c.id} className={`flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-line bg-surface p-4 ${c.archived ? "opacity-70" : ""}`}>
                <div>
                  <Link href={`/teach/${c.id}`} className="text-lg font-semibold">{c.name}</Link>
                  <p className="text-sm text-muted">
                    {gradeName(c.grades as never)} · {t("teach.members", { n: (c.class_members as unknown as { count: number }[])[0]?.count ?? 0 })}
                    {c.archived ? ` · ${t("teach.archived")}` : ""}
                  </p>
                  <p className="text-sm">{t("teach.code")}: <span className="font-mono text-base font-semibold tracking-widest">{c.code}</span></p>
                </div>
                <form action={archiveClass}>
                  <input type="hidden" name="class_id" value={c.id} />
                  <input type="hidden" name="archived" value={c.archived ? "0" : "1"} />
                  <Button type="submit" variant="ghost">{c.archived ? t("teach.unarchive") : t("teach.archive")}</Button>
                </form>
              </li>
            ))}
          </ul>
        )}
      </section>
      {profile?.role === "admin" ? <Link href="/admin/teachers" className="min-h-11 content-center">{t("admin.teachers")}</Link> : null}
    </div>
  );
}
