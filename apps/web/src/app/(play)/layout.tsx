import { redirect } from "next/navigation";
import { BottomNav } from "@/components/BottomNav";
import { getSession } from "@/lib/supabase/server";

/**
 * Science games: behind sign-in like (app), but wide, so on a computer a game sits side by side
 * (picture left, controls right) and fits the screen instead of a phone-width column.
 */
export default async function PlayLayout({ children }: { children: React.ReactNode }) {
  const { user, profile } = await getSession();
  if (!user || !profile) redirect("/login");
  if (!profile.onboarded_at) redirect("/onboarding");
  return (
    <div className="flex min-h-dvh flex-col lg:pl-[17rem]">
      <main id="main" className="mx-auto w-full max-w-screen-2xl flex-1 px-4 pt-4 pb-24 lg:px-6 lg:pb-6">{children}</main>
      <BottomNav teacher={profile.role === "teacher" || profile.role === "admin"} />
    </div>
  );
}
