"use server";

import { redirect } from "next/navigation";
import { errorCode } from "@/lib/errors";
import { getServerSupabase } from "@/lib/supabase/server";

const CHAPTER_RE = /^[A-Z_]+\.[A-Z]+\.G\d+\.C\d{2}$/;

/**
 * Starts a quick quiz (10 or 20) or a review of the mistakes notebook (one chapter or all), then opens it. The quiz page only
 * ever receives what start_session returns: questions and options, never answers.
 */
export async function startQuiz(formData: FormData): Promise<void> {
  const chapter = String(formData.get("chapter") ?? "");
  const mode = formData.get("mode") === "review" ? "review" : "quick";
  const count = Number(formData.get("count") ?? 10) === 20 ? 20 : 10;
  // A review across every chapter (Home, notebook) sends no chapter.
  const allChapters = mode === "review" && chapter === "";
  if (!allChapters && !CHAPTER_RE.test(chapter)) redirect("/practise?error=chapter_not_found");

  const supabase = await getServerSupabase();
  const { data, error } = await supabase.rpc("start_session", {
    p_mode: mode, p_chapter_id: allChapters ? undefined : chapter, p_count: count,
    p_include_past: mode === "quick" && formData.get("include_past") === "1",
  });
  const sessionId = (data as { session_id?: string } | null)?.session_id;
  if (error || !sessionId) redirect(`/practise?error=${errorCode(error)}`);
  redirect(`/quiz/${sessionId}`);
}

const PAST_RE = /^[A-Z_]+\.[A-Z]+\.PP\d{4}\.(EN|SI|TA)$/;

/** Sits a published past Paper I online (40 questions in official order, timed). */
export async function startPastPaper(formData: FormData): Promise<void> {
  const id = String(formData.get("paper") ?? "");
  if (!PAST_RE.test(id)) redirect("/past-papers?error=paper_not_found");
  const supabase = await getServerSupabase();
  const { data, error } = await supabase.rpc("start_past_paper", { p_past_paper_id: id });
  const sessionId = (data as { session_id?: string } | null)?.session_id;
  if (error || !sessionId) redirect("/past-papers?error=" + errorCode(error));
  redirect("/exam/" + sessionId);
}
