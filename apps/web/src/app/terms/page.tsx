import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = { title: "Terms" };

const CONTACT = process.env.NEXT_PUBLIC_PRIVACY_EMAIL ?? "privacy@example.com";

export default function TermsPage() {
  return (
    <main className="prose-notes mx-auto flex max-w-2xl flex-col gap-4 px-4 py-10">
      <h1 className="text-3xl font-semibold">Terms of use</h1>
      <p className="text-sm text-muted">Last updated 28 November 2026.</p>

      <h2 className="text-xl font-semibold">Who can use the app</h2>
      <p>The app is for students preparing for the G.C.E. Ordinary Level examination in Sri Lanka, and for their teachers. If you are under 16, you should use it with the agreement of a parent or guardian.</p>

      <h2 className="text-xl font-semibold">Fair use</h2>
      <ul className="list-disc pl-5">
        <li>Use your own account and choose a handle that is not rude or someone else&rsquo;s name.</li>
        <li>Do not try to get answers before answering, slow the service down, read other people&rsquo;s data or game the leaderboard. Sessions answered impossibly fast are left out of leaderboards.</li>
        <li>Upload only your own notes and books you are allowed to keep a copy of. Uploads are private and only for your study.</li>
      </ul>
      <p>We may suspend accounts that break these rules.</p>

      <h2 className="text-xl font-semibold">Content and copyright</h2>
      <p>Questions, notes and papers in the app were written for it and may be printed for personal study and classroom use. Textbook extracts belong to the Educational Publications Department, and past papers to the Department of Examinations, Sri Lanka; they are shown with attribution for study purposes. If you find a mistake, use &ldquo;Report a problem&rdquo; on the question.</p>

      <h2 className="text-xl font-semibold">No guarantee of results</h2>
      <p>The app helps you practise. Estimated grades are a guide from your recent answers, not a prediction of your examination result, and we cannot guarantee any result.</p>

      <h2 className="text-xl font-semibold">Contact</h2>
      <p><a href={`mailto:${CONTACT}`}>{CONTACT}</a></p>
      <p><Link href="/privacy">Privacy</Link> · <Link href="/">Back to the app</Link></p>
    </main>
  );
}
