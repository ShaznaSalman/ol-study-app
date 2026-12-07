import type { Metadata } from "next";
import { revalidatePath } from "next/cache";
import { Button } from "@/components/ui/Button";
import { EmptyState } from "@/components/ui/EmptyState";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Question reports", robots: { index: false } };
export const dynamic = "force-dynamic";

type Report = { id: number; question_id: string; reason: string; note: string; stem: string | null; created_at: string };

async function resolve(f: FormData) {
  "use server";
  const id = Number(f.get("id"));
  if (Number.isInteger(id)) await (await getServerSupabase()).rpc("resolve_content_report", { p_id: id });
  revalidatePath("/admin/reports");
}

/** Admins (two-factor): problems students reported with questions. Fix the content file, then resolve. */
export default async function ReportsPage() {
  const { profile } = await getSession();
  if (profile?.role !== "admin") return <EmptyState title="Admins only." />;
  const { data } = await (await getServerSupabase()).rpc("admin_content_reports");
  const reports = (data ?? []) as Report[];
  return (
    <div className="flex flex-col gap-4">
      <h1 className="text-2xl font-semibold">Question reports</h1>
      {reports.length === 0 ? <p className="text-muted">No open reports.</p> : (
        <ul className="grid gap-3 lg:grid-cols-2">
          {reports.map((r) => (
            <li key={r.id} className="rounded-2xl border border-line bg-surface p-4">
              <p className="font-mono text-sm">{r.question_id} · {r.reason} · {r.created_at.slice(0, 10)}</p>
              <p className="font-medium">{r.stem}</p>
              {r.note ? <p className="text-sm text-muted">{r.note}</p> : null}
              <form action={resolve} className="mt-2"><input type="hidden" name="id" value={r.id} /><Button type="submit" variant="secondary">Resolved</Button></form>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
