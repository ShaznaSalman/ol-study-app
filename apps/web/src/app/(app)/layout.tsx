import { redirect } from "next/navigation";
import { BottomNav } from "@/components/BottomNav";
import { getSession } from "@/lib/supabase/server";

/**
 * Everything behind sign-in. Unfinished profiles go to onboarding first. Built for laptops and desktops first
 * (sidebar, wide content), and still works on a phone (one column, bottom bar).
 */
export default async function AppLayout({ children }: { children: React.ReactNode }) {
  const { user, profile } = await getSession();
  if (!user || !profile) redirect("/login");
  if (!profile.onboarded_at) redirect("/onboarding");
  return (
    <div className="flex min-h-dvh flex-col lg:pl-[17rem]">
      <main id="main" className="mx-auto w-full max-w-xl flex-1 px-4 pt-6 pb-28 md:max-w-3xl lg:max-w-6xl lg:px-8 lg:pt-8 lg:pb-12">{children}</main>
      <BottomNav teacher={profile.role === "teacher" || profile.role === "admin"} handle={profile.handle} avatar={profile.avatar} />
    </div>
  );
}
