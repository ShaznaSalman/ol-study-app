"use server";

import { redirect } from "next/navigation";
import { errorCode } from "@/lib/errors";
import { getServerSupabase } from "@/lib/supabase/server";

const GRADE_RE = /^[A-Z_]+\.[A-Z]+\.G\d+$/;
const CHAPTER_RE = /^[A-Z_]+\.[A-Z]+\.G\d+\.C\d{2}$/;

/** Starts a 40-question, 60-minute Paper I for a grade (optionally only some chapters), then opens it. */
export async function startExam(formData: FormData): Promise<void> {
  const grade = String(formData.get("grade") ?? "");
  if (!GRADE_RE.test(grade)) redirect("/exam?error=chapter_not_found");
  // Only chapters of the chosen grade count; the database checks again.
  const chapters = formData.getAll("chapters").map(String).filter((c) => CHAPTER_RE.test(c) && c.startsWith(`${grade}.`));

  const supabase = await getServerSupabase();
  const { data, error } = await supabase.rpc("start_timed_paper", {
    p_grade_id: grade, p_chapter_ids: chapters.length ? chapters : undefined,
  });
  const sessionId = (data as { session_id?: string } | null)?.session_id;
  if (error || !sessionId) redirect(`/exam?error=${errorCode(error)}`);
  redirect(`/exam/${sessionId}`);
}
