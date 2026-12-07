import type { Metadata } from "next";
import { decideTeacher, setTeacherByEmail } from "@/app/(app)/teach/actions";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Teacher requests", robots: { index: false } };
export const dynamic = "force-dynamic";

type Req = { id: string; handle: string; email: string; school: string; note: string; created_at: string };

/** Admins only (the functions check again): approve teacher requests, or make a teacher by email. */
export default async function AdminTeachersPage({ searchParams }: { searchParams: Promise<{ error?: string; made?: string }> }) {
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  if (profile?.role !== "admin") return <EmptyState title={t("admin.onlyAdmins")} />;
  const sp = await searchParams;
  const { data } = await (await getServerSupabase()).rpc("admin_teacher_requests");
  const reqs = (data ?? []) as Req[];
  return (
    <div className="flex flex-col gap-5">
      <h1 className="text-2xl font-semibold">{t("admin.teachers")}</h1>
      {sp.made ? <p role="status" className="rounded-xl bg-surface-muted p-3">{t("admin.done", { handle: sp.made })}</p> : null}
      {sp.error ? <p role="alert" className="rounded-xl bg-surface-muted p-3">{t("admin.notFound")}</p> : null}
      {reqs.length === 0 ? <p className="text-muted">{t("admin.none")}</p> : (
        <ul className="grid gap-3 lg:grid-cols-2">
          {reqs.map((r) => (
            <li key={r.id} className="rounded-2xl border border-line bg-surface p-4">
              <p className="font-semibold"><span className="font-mono">{r.handle}</span> · {r.email}</p>
              <p>{r.school}</p>
              {r.note ? <p className="text-sm text-muted">{r.note}</p> : null}
              <div className="mt-2 flex gap-2">
                {[["1", t("admin.approve"), "primary"], ["0", t("admin.reject"), "secondary"]].map(([v, label, variant]) => (
                  <form key={v} action={decideTeacher}>
                    <input type="hidden" name="request_id" value={r.id} /><input type="hidden" name="approve" value={v} />
                    <Button type="submit" variant={variant as "primary" | "secondary"}>{label}</Button>
                  </form>
                ))}
              </div>
            </li>
          ))}
        </ul>
      )}
      <Card title={t("admin.byEmail")}>
        <form action={setTeacherByEmail} className="flex flex-wrap items-end gap-3">
          <label className="flex flex-col gap-1 font-medium">{t("admin.email")}
            <input type="email" name="email" required className="min-h-11 rounded-xl border border-line bg-surface px-3" /></label>
          <Button type="submit">{t("admin.make")}</Button>
        </form>
      </Card>
    </div>
  );
}
