import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = { title: "Privacy" };

// The contact address is set at launch (docs/launch.md). Sinhala and Tamil versions follow with stage 17.
const CONTACT = process.env.NEXT_PUBLIC_PRIVACY_EMAIL ?? "privacy@example.com";
const UPDATED = "28 November 2026";

export default function PrivacyPage() {
  return (
    <main className="prose-notes mx-auto flex max-w-2xl flex-col gap-4 px-4 py-10">
      <h1 className="text-3xl font-semibold">Privacy</h1>
      <p className="text-sm text-muted">Last updated {UPDATED}. Sinhala and Tamil versions are being prepared.</p>

      <h2 className="text-xl font-semibold">What we collect, and why</h2>
      <ul className="list-disc pl-5">
        <li><strong>Email address</strong>: to send your sign-in link and, if you want them, the weekly plan email. It is never shown to anyone else, including teachers.</li>
        <li><strong>Handle</strong> (5 letters or digits that you choose): the only name other people see, on leaderboards and in classes.</li>
        <li><strong>Grade, subjects, medium and exam year</strong>: to show the right chapters and plan your study.</li>
        <li><strong>Your answers and how long they took</strong>: to mark them, show your progress, build your plan and notebook, and keep leaderboards fair.</li>
        <li><strong>Files you upload</strong> to your library: kept private to you. We do not read, scan or process them beyond checking that they are really PDFs or photos. Location data is removed from photos on your phone before upload.</li>
      </ul>
      <p>We do not collect your real name, phone number, school records or location, and we do not use advertising or tracking cookies. The only cookies keep you signed in.</p>

      <h2 className="text-xl font-semibold">Where it is stored</h2>
      <p>On Supabase servers in Singapore (ap-southeast-1), encrypted in transit. The website is served by Vercel and printable papers by a service on Railway; neither keeps a copy of your data.</p>

      <h2 className="text-xl font-semibold">Who can see what</h2>
      <ul className="list-disc pl-5">
        <li><strong>You</strong>: everything about your own account, and you can download it from the Me page (&ldquo;Download my data&rdquo;).</li>
        <li><strong>A teacher of a class you joined</strong>: your handle, your answers&rsquo; accuracy and counts, progress on work they set, and sessions flagged as answered too fast. Never your email. You can leave a class at any time.</li>
        <li><strong>Other students</strong>: only your handle and weekly points on leaderboards, and only if you allow it (Me page).</li>
        <li><strong>Administrators</strong>: can see accounts to run the service and approve teachers. They sign in with two-step verification.</li>
      </ul>

      <h2 className="text-xl font-semibold">How long we keep it</h2>
      <p>As long as your account exists. When you delete your account (Me page), your account, answers, plans, notebook and uploaded files are deleted within 24 hours and you get a confirmation email. Backups expire within 30 days. Reports you sent about questions are kept without your name.</p>

      <h2 className="text-xl font-semibold">Your rights</h2>
      <p>Under the Personal Data Protection Act, No. 9 of 2022 (Sri Lanka), you can ask to see, correct or delete your data and to stop its use. Most of this you can do yourself on the Me page. For anything else, write to <a href={`mailto:${CONTACT}`}>{CONTACT}</a>. If you are under 16, please ask a parent or guardian to read this with you.</p>

      <p><Link href="/terms">Terms of use</Link> · <Link href="/">Back to the app</Link></p>
    </main>
  );
}
