import Link from "next/link";
import { createT } from "@/i18n";

export default function NotFound() {
  const t = createT("en");
  return (
    <main className="mx-auto flex min-h-dvh max-w-md flex-col items-center justify-center gap-4 px-4 text-center">
      <h1 className="text-xl font-semibold">{t("errors.notFound")}</h1>
      <Link href="/" className="min-h-11 content-center text-base font-medium">{t("nav.home")}</Link>
    </main>
  );
}
