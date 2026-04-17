"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { getServerSupabase } from "@/lib/supabase/server";

const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;
const SUBJECT_RE = /^[A-Z_]+\.[A-Z]+$/;
const CHAPTER_RE = /^[A-Z_]+\.[A-Z]+\.G\d+\.C\d{2}$/;
const PLAN_ERRORS = ["exam_too_soon", "invalid_subjects", "invalid_minutes"];

/** Builds (or rebuilds) the student's plan. Works without JavaScript. */
export async function createPlan(formData: FormData): Promise<void> {
  const exam = String(formData.get("exam_date") ?? "");
  const subjects = formData.getAll("subjects").map(String).filter((s) => SUBJECT_RE.test(s));
  const custom = Number(formData.get("minutes_custom") || 0);
  const minutes = custom > 0 ? custom : Number(formData.get("minutes") ?? 20);
  if (!DATE_RE.test(exam)) redirect("/plan?error=exam_too_soon");

  const supabase = await getServerSupabase();
  const { error } = await supabase.rpc("build_plan", {
    p_exam_date: exam, p_subject_ids: subjects, p_minutes_per_day: Math.round(minutes),
  });
  if (error) redirect(`/plan?error=${PLAN_ERRORS.includes(error.message) ? error.message : "generic"}`);
  revalidatePath("/plan");
  redirect("/plan");
}

/** Removes a chapter from the plan, or adds it back; later weeks rebalance. */
export async function setPlanChapter(formData: FormData): Promise<void> {
  const chapter = String(formData.get("chapter") ?? "");
  const include = formData.get("include") === "1";
  if (CHAPTER_RE.test(chapter)) {
    const supabase = await getServerSupabase();
    await supabase.rpc("plan_set_chapter", { p_chapter_id: chapter, p_include: include });
  }
  revalidatePath("/plan");
  redirect("/plan");
}
