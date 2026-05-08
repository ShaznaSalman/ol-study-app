import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { DownloadButton } from "@/components/chapter/DownloadButton";
import { Roster, type Chapter, type HeatCell, type Student } from "@/components/teach/Roster";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { createT, toLocale } from "@/i18n";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { createAssignment, flagAction } from "../actions";

export const metadata: Metadata = { title: "Class" };
export const dynamic = "force-dynamic";

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const input = "min-h-11 rounded-xl border border-line bg-surface px-3 text-base";

type Assignment = { id: string; chapter_id: string; chapter_title: string; target: number; due_date: string;
  students: { handle: string; done: number; percent: number }[] };
type Flagged = { session_id: string; handle: string; date: string; median_ms: number | null; score: number; total: number;
  reviewed: boolean; retake_requested: boolean };

/** One class, for its teacher only (every function checks ownership; students appear by handle only). */
export default async function ClassPage({ params, searchParams }: { params: Promise<{ classId: string }>; searchParams: Promise<{ error?: string }> }) {
  const { classId } = await params;
  if (!UUID_RE.test(classId)) notFound();
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const sp = await searchParams;
  const supabase = await getServerSupabase();
  const { data: cls } = await supabase.from("classes").select("id, name, code, teacher_id, grade_id").eq("id", classId).maybeSingle();
  if (!cls || (cls.teacher_id !== profile?.user_id && profile?.role !== "admin")) notFound();

  const [roster, progress, flagged] = await Promise.all([
    supabase.rpc("class_roster", { p_class_id: classId }),
    supabase.rpc("assignment_progress", { p_class_id: classId }),
    supabase.rpc("class_flagged_sessions", { p_class_id: classId }),
  ]);
  const r = (roster.data ?? { students: [], chapters: [], heat: [] }) as { students: Student[]; chapters: Chapter[]; heat: HeatCell[] };
  const assignments = (progress.data ?? []) as Assignment[];
  const flags = (flagged.data ?? []) as Flagged[];
  const today = new Date().toISOString().slice(0, 10);

  return (
    <div className="flex flex-col gap-5">
      <Link href="/teach" className="min-h-11 content-center">← {t("teach.classes")}</Link>
      <header>
        <h1 className="text-2xl font-semibold">{cls.name}</h1>
        <p className="text-base">{t("teach.code")}: <span className="font-mono text-xl font-bold tracking-widest" data-testid="class-code">{cls.code}</span></p>
        <p className="text-sm text-muted">{t("teach.shareCode")} · {t("teach.members", { n: r.students.length })}</p>
      </header>
      {sp.error ? <p role="alert" className="rounded-xl bg-surface-muted p-3">{t("teach.errors_generic")}</p> : null}

      <Card title={t("teach.roster")}>
        <Roster students={r.students} chapters={r.chapters} heat={r.heat} className={cls.name} />
      </Card>

      <Card title={t("teach.assignments")}>
        <form action={createAssignment} className="mb-4 flex flex-wrap items-end gap-3">
          <input type="hidden" name="class_id" value={classId} />
          <label className="flex flex-col gap-1 font-medium">{t("teach.chapter")}
            <select name="chapter" className={input}>{r.chapters.map((c) => <option key={c.chapter_id} value={c.chapter_id}>{c.number}. {c.title}</option>)}</select></label>
          <label className="flex flex-col gap-1 font-medium">{t("teach.target")}
            <input name="target" type="number" min={5} max={500} defaultValue={30} required className={`${input} w-24`} /></label>
          <label className="flex flex-col gap-1 font-medium">{t("teach.due")}
            <input name="due" type="date" min={today} required className={input} /></label>
          <Button type="submit">{t("teach.setWork")}</Button>
        </form>
        {assignments.length === 0 ? <p className="text-muted">{t("teach.noAssignments")}</p> : (
          <ul className="flex flex-col gap-4" data-testid="assignments">
            {assignments.map((a) => (
              <li key={a.id}>
                <p className="font-semibold">{a.chapter_title} · {a.target} · {t("teach.due")}: {a.due_date}</p>
                <ul className="mt-1 grid grid-cols-1 gap-1 sm:grid-cols-2">
                  {a.students.map((s) => (
                    <li key={s.handle} className="flex justify-between gap-2 rounded-lg bg-surface-muted px-3 py-1 text-sm" data-testid={`progress-${s.handle}`}>
                      <span className="font-mono">{s.handle}</span>
                      <span>{t("teach.completion", { done: s.done, target: a.target, percent: s.percent })}</span>
                    </li>
                  ))}
                </ul>
              </li>
            ))}
          </ul>
        )}
      </Card>

      <Card title={t("teach.printSet")}>
        <p className="mb-3 text-sm text-muted">{t("teach.printHint")}</p>
        <ul className="flex flex-col gap-2">
          {r.chapters.map((c) => (
            <li key={c.chapter_id} className="flex flex-wrap items-center justify-between gap-2">
              <span>{c.number}. {c.title}</span>
              <DownloadButton path={`/chapters/${c.chapter_id}/class-set?class_id=${classId}`} fallbackName={`${c.chapter_id}-class-set.pdf`} label={t("teach.printSet")} />
            </li>
          ))}
        </ul>
      </Card>

      <Card title={t("teach.flagged")}>
        <div id="flagged">
          <p className="mb-3 text-sm text-muted">{t("teach.flaggedHint")}</p>
          {flags.length === 0 ? <p className="text-muted">{t("teach.noFlagged")}</p> : (
            <ul className="flex flex-col gap-3">
              {flags.map((f) => (
                <li key={f.session_id} className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-line p-3">
                  <span>
                    <span className="font-mono font-semibold">{f.handle}</span> · {f.date.slice(0, 10)} ·{" "}
                    {f.median_ms !== null ? t("teach.median", { s: (f.median_ms / 1000).toFixed(1) }) : ""} · {t("teach.score", { score: f.score, total: f.total })}
                  </span>
                  <span className="flex gap-2">
                    <form action={flagAction}>
                      <input type="hidden" name="class_id" value={classId} /><input type="hidden" name="session_id" value={f.session_id} />
                      <input type="hidden" name="action" value="retake" />
                      <Button type="submit" variant="secondary" disabled={f.retake_requested}>{f.retake_requested ? t("teach.retakeSent") : t("teach.retake")}</Button>
                    </form>
                    <form action={flagAction}>
                      <input type="hidden" name="class_id" value={classId} /><input type="hidden" name="session_id" value={f.session_id} />
                      <input type="hidden" name="action" value="reviewed" />
                      <Button type="submit" variant="ghost" disabled={f.reviewed}>{f.reviewed ? t("teach.reviewedDone") : t("teach.reviewed")}</Button>
                    </form>
                  </span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </Card>
    </div>
  );
}
