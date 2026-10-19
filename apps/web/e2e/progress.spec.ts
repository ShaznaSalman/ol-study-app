import { expect, test, type Page } from "@playwright/test";
import { admin, SERVICE } from "./admin";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

/*
 * Stage 8. To answer exactly 80% right, the test (never the app) looks the answers up with the
 * local service-role key from `supabase status` (E2E_SERVICE_ROLE_KEY).
 */
async function newStudent(page: Page, prefix: string) {
  await signInWithMagicLink(page, uniqueEmail(prefix));
  await completeOnboarding(page, freeHandle());
}

test("after 20 answers at 80% in a chapter, /progress shows 80% and grade A", async ({ page }) => {
  test.skip(!SERVICE, "set E2E_SERVICE_ROLE_KEY (local supabase status) to run");
  await newStudent(page, "progress");
  await page.getByRole("link", { name: "Practise" }).click();
  await page.getByText("20 questions").first().click();
  await page.getByRole("button", { name: "Quick quiz" }).first().click();
  await expect(page).toHaveURL(/\/quiz\/[0-9a-f-]{36}$/);
  const sessionId = page.url().split("/").pop()!;

  const [session] = await admin<{ chapter_id: string }[]>(`sessions?id=eq.${sessionId}&select=chapter_id`);
  const served = await admin<{ question_id: string; position: number }[]>(
    `session_questions?session_id=eq.${sessionId}&select=question_id,position&order=position`);
  expect(served).toHaveLength(20);
  const ids = served.map((s) => s.question_id).join(",");
  const texts = await admin<{ question_id: string; options: string[] }[]>(`question_texts?question_id=in.(${ids})&medium=eq.en&select=question_id,options`);
  const keys = await admin<{ question_id: string; correct_index: number }[]>(`answer_keys?question_id=in.(${ids})&select=question_id,correct_index`);
  const optionsOf = new Map(texts.map((t) => [t.question_id, t.options]));
  const keyOf = new Map(keys.map((k) => [k.question_id, k.correct_index]));

  for (let i = 0; i < 20; i++) {
    await expect(page.getByText(`Question ${i + 1} of 20`)).toBeVisible();
    const q = served[i].question_id;
    const options = optionsOf.get(q)!;
    const correct = keyOf.get(q)!;
    const choose = i % 5 === 4 ? (correct + 1) % options.length : correct;   // wrong on every 5th: 16 of 20 right
    await page.getByRole("group", { name: "Choose an answer" }).getByRole("button")
      .filter({ has: page.getByText(options[choose], { exact: true }) }).click();
    await expect(page.getByText(i % 5 === 4 ? "✗ Not quite" : "✓ Correct", { exact: true })).toBeVisible();
    await page.getByRole("button", { name: i < 19 ? "Next question" : "See my result" }).click();
  }
  await expect(page.getByRole("heading", { name: "Your result" })).toBeVisible();

  await page.goto("/progress");
  const row = page.getByTestId(`progress-${session.chapter_id}`);
  await expect(row).toContainText("20 of");
  await expect(row).toContainText("80% correct");
  await expect(row.getByLabel("Estimated grade A")).toBeVisible();
  await expect(page.getByTestId("week-summary")).toContainText("20 questions answered");

  await row.click();
  await expect(page.getByRole("heading", { name: "By topic" })).toBeVisible();
  await expect(page.getByRole("img", { name: /Daily accuracy for the last 30 days: 16 of 20 correct/ })).toBeVisible();
});

test("notes opened once online still render offline after navigating away and back", async ({ page, context }) => {
  await newStudent(page, "notes");
  const notesUrl = "/chapter/SL_OL.SCI.G10.C01/notes";
  await page.goto(notesUrl);
  await page.evaluate(async () => { await navigator.serviceWorker.ready; });
  await page.reload();                                   // now controlled by the service worker, so it is cached
  await expect(page.getByTestId("notes")).toBeVisible();
  const firstHeading = await page.getByTestId("notes").getByRole("heading", { level: 2 }).first().innerText();

  await context.setOffline(true);
  await page.goto("/offline");
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
  await page.goto(notesUrl);
  await expect(page.getByTestId("notes")).toBeVisible();
  await expect(page.getByTestId("notes").getByRole("heading", { level: 2 }).first()).toHaveText(firstHeading);
  await context.setOffline(false);
});
