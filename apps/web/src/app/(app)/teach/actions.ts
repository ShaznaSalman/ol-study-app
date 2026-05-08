"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { getServerSupabase } from "@/lib/supabase/server";

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const GRADE_RE = /^[A-Z_]+\.[A-Z]+\.G\d+$/;
const CHAPTER_RE = /^[A-Z_]+\.[A-Z]+\.G\d+\.C\d{2}$/;
const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;

const str = (f: FormData, k: string) => String(f.get(k) ?? "").trim();

export async function requestTeacher(f: FormData) {
  const supabase = await getServerSupabase();
  const { error } = await supabase.rpc("request_teacher", { p_school: str(f, "school").slice(0, 120), p_note: str(f, "note").slice(0, 500) });
  redirect(error ? "/teach?error=generic" : "/teach?sent=1");
}

export async function createClass(f: FormData) {
  const grade = str(f, "grade");
  if (!GRADE_RE.test(grade)) redirect("/teach?error=generic");
  const supabase = await getServerSupabase();
  const { data, error } = await supabase.rpc("create_class", { p_name: str(f, "name").slice(0, 80), p_grade_id: grade });
  const id = (data as { id?: string } | null)?.id;
  if (error || !id) redirect("/teach?error=generic");
  redirect(`/teach/${id}`);
}

export async function archiveClass(f: FormData) {
  const id = str(f, "class_id");
  if (UUID_RE.test(id)) {
    const supabase = await getServerSupabase();
    await supabase.rpc("archive_class", { p_class_id: id, p_archived: f.get("archived") === "1" });
  }
  revalidatePath("/teach");
  redirect("/teach");
}

export async function createAssignment(f: FormData) {
  const id = str(f, "class_id");
  const chapter = str(f, "chapter");
  const due = str(f, "due");
  const target = Number(f.get("target"));
  if (!UUID_RE.test(id) || !CHAPTER_RE.test(chapter) || !DATE_RE.test(due)) redirect(`/teach/${id}?error=generic`);
  const supabase = await getServerSupabase();
  const { error } = await supabase.rpc("create_assignment", { p_class_id: id, p_chapter_id: chapter, p_target: target, p_due: due });
  redirect(error ? `/teach/${id}?error=generic` : `/teach/${id}`);
}

export async function flagAction(f: FormData) {
  const id = str(f, "class_id");
  const session = str(f, "session_id");
  if (UUID_RE.test(session)) {
    const supabase = await getServerSupabase();
    if (f.get("action") === "retake") await supabase.rpc("request_retake", { p_session_id: session });
    else await supabase.rpc("mark_flag_reviewed", { p_session_id: session });
  }
  revalidatePath(`/teach/${id}`);
  redirect(`/teach/${id}#flagged`);
}

export async function decideTeacher(f: FormData) {
  const id = str(f, "request_id");
  if (UUID_RE.test(id)) {
    const supabase = await getServerSupabase();
    await supabase.rpc("decide_teacher_request", { p_request_id: id, p_approve: f.get("approve") === "1" });
  }
  revalidatePath("/admin/teachers");
  redirect("/admin/teachers");
}

export async function setTeacherByEmail(f: FormData) {
  const supabase = await getServerSupabase();
  const { data, error } = await supabase.rpc("admin_set_teacher", { p_email: str(f, "email").slice(0, 254) });
  redirect(error ? "/admin/teachers?error=not_found" : `/admin/teachers?made=${encodeURIComponent(String(data))}`);
}
