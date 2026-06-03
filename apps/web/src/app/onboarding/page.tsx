import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { createT, toLocale } from "@/i18n";
import { colomboYear } from "@/lib/format";
import { getServerSupabase, getSession } from "@/lib/supabase/server";
import { OnboardingForm, type GradeOption, type SubjectOption } from "./OnboardingForm";

export const metadata: Metadata = { title: "Set up your profile" };

export default async function OnboardingPage() {
  const { user, profile } = await getSession();
  if (!user || !profile) redirect("/login");
  if (profile.onboarded_at) redirect("/");

  const supabase = await getServerSupabase();
  const [{ data: grades }, { data: subjects }] = await Promise.all([
    supabase.from("grades").select("id, label, subject_id").order("id"),
    supabase.from("subjects").select("id, name").order("name"),
  ]);
  const t = createT(toLocale(profile.medium));

  // Grades are stored per subject (SL_OL.SCI.G10, SL_OL.ICT.G10 ...). The student picks a level
  // ("Grade 10") and subjects; the form then stores the grade row of their first subject.
  const levels: GradeOption[] = [...new Set((grades ?? []).map((g) => g.label))]
    .map((label) => ({ label, rows: (grades ?? []).filter((g) => g.label === label).map((g) => ({ id: g.id, subjectId: g.subject_id })) }));
  const subjectOptions: SubjectOption[] = (subjects ?? []).map((s) => ({ id: s.id, name: s.name }));

  return (
    <main className="mx-auto flex min-h-dvh max-w-md flex-col gap-6 px-4 py-8">
      <header className="flex flex-col gap-2">
        <h1 className="text-2xl font-semibold">{t("onboarding.title")}</h1>
        <p className="text-base text-muted">{t("onboarding.intro")}</p>
      </header>
      <OnboardingForm levels={levels} subjects={subjectOptions} initialHandle={profile.handle} thisYear={colomboYear()} />
    </main>
  );
}
