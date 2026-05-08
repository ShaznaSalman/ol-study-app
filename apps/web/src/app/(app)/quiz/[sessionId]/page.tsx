import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { QuizRunner } from "@/components/quiz/QuizRunner";
import { createT, toLocale } from "@/i18n";
import { errorCode } from "@/lib/errors";
import { parseSessionState } from "@/lib/quiz/types";
import { getServerSupabase, getSession } from "@/lib/supabase/server";

export const metadata: Metadata = { title: "Quiz" };

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

/**
 * The quiz page receives only get_session_state's output: questions, options and the results of
 * questions ALREADY answered. Unanswered questions carry no answer of any kind.
 */
export default async function QuizPage({ params }: { params: Promise<{ sessionId: string }> }) {
  const { sessionId } = await params;
  if (!UUID_RE.test(sessionId)) notFound();
  const { profile } = await getSession();
  const t = createT(toLocale(profile?.medium));
  const supabase = await getServerSupabase();
  const { data, error } = await supabase.rpc("get_session_state", { p_session_id: sessionId });

  if (error || !data) {
    const code = errorCode(error);
    const text = code === "session_expired" ? t("quiz.expired") : code === "not_owner" ? t("quiz.notYours") : t("errors.generic");
    return (
      <div className="flex flex-col items-start gap-4 py-10">
        <p role="alert" className="text-base">{text}</p>
        <Link href="/practise" className="min-h-11 content-center font-medium">{t("quiz.back")}</Link>
      </div>
    );
  }
  return <QuizRunner initial={parseSessionState(data)} />;
}
