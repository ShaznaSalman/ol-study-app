import type { Metadata } from "next";
import { createT } from "@/i18n";
import { LoginForm } from "./LoginForm";

export const metadata: Metadata = { title: "Sign in" };

export default async function LoginPage({ searchParams }: { searchParams: Promise<Record<string, string | undefined>> }) {
  const params = await searchParams;
  const t = createT("en");
  const notice = params.deleted ? t("login.deleted") : params.error === "link" ? t("login.linkExpired") : null;
  return (
    <main className="mx-auto flex min-h-dvh max-w-md flex-col justify-center gap-6 px-4 py-10">
      <header className="flex flex-col gap-2">
        <p className="text-sm font-medium uppercase tracking-wide text-brand-text">{process.env.NEXT_PUBLIC_APP_NAME ?? "OL Study App"}</p>
        <h1 className="text-2xl font-semibold">{t("login.title")}</h1>
        <p className="text-base text-muted">{t("login.intro")}</p>
      </header>
      {notice ? <p role="status" className="rounded-xl bg-surface-muted p-3 text-base">{notice}</p> : null}
      <LoginForm next={params.next} />
      <p className="text-sm text-muted">{t("login.privacy")}</p>
    </main>
  );
}
