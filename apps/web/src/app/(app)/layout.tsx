import { redirect } from "next/navigation";
import { BottomNav } from "@/components/BottomNav";
import { getSession } from "@/lib/supabase/server";

/** Everything behind sign-in. Unfinished profiles go to onboarding first. */
export default async function AppLayout({ children }: { children: React.ReactNode }) {
  const { user, profile } = await getSession();
  if (!user || !profile) redirect("/login");
  if (!profile.onboarded_at) redirect("/onboarding");
  return (
    <div className="mx-auto flex min-h-dvh max-w-md flex-col">
      <main id="main" className="flex-1 px-4 pt-6 pb-28">{children}</main>
      <BottomNav />
    </div>
  );
}
