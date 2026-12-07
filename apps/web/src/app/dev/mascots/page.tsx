import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { MascotDemo } from "./MascotDemo";

export const metadata: Metadata = { title: "Science guides (dev preview)" };

/** Local preview of Kemi, Fiz and Bino with a pretend quiz. Development only: 404 in production. */
export default function MascotsDevPage() {
  if (process.env.NODE_ENV === "production") notFound();
  return (
    <main className="mx-auto flex min-h-dvh max-w-md flex-col gap-5 px-4 py-6">
      <p className="rounded-xl bg-surface-muted px-3 py-2 text-sm text-muted">
        Dev preview: sample questions, nothing is saved. This page does not exist in production.
      </p>
      <MascotDemo />
    </main>
  );
}
