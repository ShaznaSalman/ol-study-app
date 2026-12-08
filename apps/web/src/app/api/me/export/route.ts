import { NextResponse } from "next/server";
import { getServerSupabase } from "@/lib/supabase/server";

/**
 * GET /api/me/export: everything stored about the signed-in student, as JSON (stage 18).
 * Uses the student's own session, so RLS limits every query to their rows.
 */
export async function GET() {
  const supabase = await getServerSupabase();
  const { data: auth } = await supabase.auth.getUser();
  const user = auth.user;
  if (!user) return NextResponse.json({ error: "not_signed_in" }, { status: 401 });

  const own = <T,>(q: PromiseLike<{ data: T | null }>) => q.then((r) => r.data ?? []);
  const [profile, attempts, sessions, plans, planItems, uploads, badges, notebook, notifications, classes] = await Promise.all([
    supabase.from("profiles").select("handle, avatar, role, grade_id, medium, exam_year, subject_ids, leaderboard_opt_in, plan_email, created_at, onboarded_at")
      .eq("user_id", user.id).maybeSingle().then((r) => r.data),
    own(supabase.from("attempts").select("question_id, chosen_index, chosen_text, is_correct, time_ms, served_at, answered_at").eq("user_id", user.id).order("answered_at")),
    own(supabase.from("sessions").select("id, mode, chapter_id, started_at, ends_at, submitted_at, flagged, flag_reason").eq("user_id", user.id).order("started_at")),
    own(supabase.from("plans").select("id, exam_date, subject_ids, minutes_per_day, active, created_at").eq("user_id", user.id)),
    own(supabase.from("plan_items").select("plan_id, week_start, kind, chapter_id, grade_id, target_questions, done_questions")),
    own(supabase.from("uploads").select("title, subject_id, size_bytes, mime_type, status, created_at").eq("user_id", user.id)),
    own(supabase.from("user_badges").select("badge, awarded_at").eq("user_id", user.id)),
    own(supabase.from("review_queue").select("question_id, due_at, interval_days, streak, times_wrong").eq("user_id", user.id)),
    own(supabase.from("notifications").select("kind, payload, created_at, read_at").eq("user_id", user.id)),
    supabase.rpc("my_classes").then((r) => r.data ?? []),
  ]);
  const body = {
    exported_at: new Date().toISOString(), email: user.email, profile, classes, sessions, attempts, plans, plan_items: planItems,
    mistakes_notebook: notebook, uploads, badges, notifications,
    note: "Uploaded files themselves are in your library; this file lists them.",
  };
  return new NextResponse(JSON.stringify(body, null, 2), {
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Content-Disposition": `attachment; filename="my-ol-study-data-${new Date().toISOString().slice(0, 10)}.json"`,
      "Cache-Control": "private, no-store",
    },
  });
}
