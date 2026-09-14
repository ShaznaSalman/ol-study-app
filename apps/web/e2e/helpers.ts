import { expect, type Page } from "@playwright/test";

const MAIL = process.env.E2E_MAIL_URL ?? "http://127.0.0.1:54324";

type MailpitList = { messages?: { ID: string; To: { Address: string }[]; Created: string }[] };

/** Newest sign-in link sent to `email` by local Supabase (Mailpit, falling back to Inbucket). */
async function latestLink(email: string, since: number): Promise<string | null> {
  const mp = await fetch(`${MAIL}/api/v1/messages?limit=50`).catch(() => null);
  if (mp?.ok) {
    const list = (await mp.json()) as MailpitList;
    const msg = list.messages?.find((m) => m.To.some((t) => t.Address === email) && Date.parse(m.Created) >= since - 2000);
    if (!msg) return null;
    const full = (await (await fetch(`${MAIL}/api/v1/message/${msg.ID}`)).json()) as { HTML?: string; Text?: string };
    return extractLink(full.HTML ?? full.Text ?? "");
  }
  const box = email.split("@")[0];
  const ib = await fetch(`${MAIL}/api/v1/mailbox/${box}`).catch(() => null);
  if (!ib?.ok) return null;
  const items = (await ib.json()) as { id: string; date: string }[];
  const item = items.filter((i) => Date.parse(i.date) >= since - 2000).at(-1);
  if (!item) return null;
  const full = (await (await fetch(`${MAIL}/api/v1/mailbox/${box}/${item.id}`)).json()) as { body: { html?: string; text?: string } };
  return extractLink(full.body.html ?? full.body.text ?? "");
}

function extractLink(body: string): string | null {
  const m = body.match(/https?:\/\/[^\s"'<>]+\/auth\/v1\/verify[^\s"'<>]+/);
  return m ? m[0].replace(/&amp;/g, "&") : null;
}

/** Requests a magic link on /login and follows it, ending signed in. */
export async function signInWithMagicLink(page: Page, email: string): Promise<void> {
  const since = Date.now();
  await page.goto("/login");
  await page.getByLabel("Email address").fill(email);
  await page.getByRole("button", { name: "Send me a sign-in link" }).click();
  await expect(page.getByRole("status")).toContainText("Check your email");
  let link: string | null = null;
  await expect.poll(async () => (link = await latestLink(email, since)), { timeout: 20_000 }).not.toBeNull();
  await page.goto(link!);
}

export function uniqueEmail(prefix: string): string {
  return `${prefix}.${Date.now()}.${Math.floor(Math.random() * 1e6)}@e2e.test`;
}

/** A handle unlikely to be taken: TEST1 for the first run, random afterwards on reruns. */
export function freeHandle(): string {
  const chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
  return Array.from({ length: 5 }, () => chars[Math.floor(Math.random() * chars.length)]).join("");
}

/** Fills /onboarding (Grade 11, its first subject, default medium and year) with the given handle. */
export async function completeOnboarding(page: Page, handle: string) {
  await expect(page).toHaveURL(/\/onboarding$/);
  await page.getByRole("radio", { name: /Grade 11/ }).check();
  await page.getByRole("checkbox").first().check();
  const field = page.getByLabel("Your handle");
  await field.fill(handle.toLowerCase());          // the field forces capitals
  await expect(field).toHaveValue(handle);
  await expect(page.getByText(`${handle} is available.`)).toBeVisible();
  await page.getByRole("button", { name: "Start studying" }).click();
  await expect(page).toHaveURL(/\/$/);
}
