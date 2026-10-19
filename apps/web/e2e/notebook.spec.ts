import { expect, test, type Page } from "@playwright/test";
import { admin, SERVICE } from "./admin";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

/** Answers the running 10-question quiz: wrong where `wrong(i)` is true, right otherwise (answers looked up as admin). */
async function answerQuiz(page: Page, wrong: (i: number) => boolean) {
  await expect(page).toHaveURL(/\/quiz\/[0-9a-f-]{36}$/);
  const sessionId = page.url().split("/").pop()!;
  const served = await admin<{ question_id: string; position: number }[]>(
    `session_questions?session_id=eq.${sessionId}&select=question_id,position&order=position`);
  const ids = served.map((s) => s.question_id).join(",");
  const texts = await admin<{ question_id: string; options: string[] }[]>(`question_texts?question_id=in.(${ids})&medium=eq.en&select=question_id,options`);
  const keys = await admin<{ question_id: string; correct_index: number }[]>(`answer_keys?question_id=in.(${ids})&select=question_id,correct_index`);
  for (let i = 0; i < served.length; i++) {
    const q = served[i].question_id;
    const options = texts.find((x) => x.question_id === q)!.options;
    const correct = keys.find((k) => k.question_id === q)!.correct_index;
    const pick = wrong(i) ? (correct + 1) % options.length : correct;
    await expect(page.getByText(`Question ${i + 1} of ${served.length}`)).toBeVisible();
    await page.getByRole("group", { name: "Choose an answer" }).getByRole("button")
      .filter({ has: page.getByText(options[pick], { exact: true }) }).click();
    await page.getByRole("button", { name: i < served.length - 1 ? "Next question" : "See my result" }).click();
  }
  await expect(page.getByRole("heading", { name: "Your result" })).toBeVisible();
}

test("5 wrong answers are due tomorrow, then reviewing them makes the count fall", async ({ page }) => {
  test.skip(!SERVICE, "set E2E_SERVICE_ROLE_KEY (local supabase status) to run");
  const handle = freeHandle();
  await signInWithMagicLink(page, uniqueEmail("notebook"));
  await completeOnboarding(page, handle);
  const [me] = await admin<{ user_id: string }[]>(`profiles?handle=eq.${handle}&select=user_id`);

  await page.goto("/practise");
  await page.getByRole("button", { name: "Quick quiz" }).first().click();
  await answerQuiz(page, (i) => i < 5);

  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Due for review: 0" })).toBeVisible();

  // clock-advance helper: a day passes
  const rows = await admin<{ question_id: string; due_at: string }[]>(`review_queue?user_id=eq.${me.user_id}&select=question_id,due_at`);
  expect(rows).toHaveLength(5);
  for (const r of rows) {
    await admin(`review_queue?user_id=eq.${me.user_id}&question_id=eq.${r.question_id}`, {
      method: "PATCH", body: { due_at: new Date(Date.parse(r.due_at) - 86_400_000).toISOString() },
    });
  }
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Due for review: 5" })).toBeVisible();

  await page.getByRole("button", { name: "Review 10 now" }).click();
  await answerQuiz(page, () => false);
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Due for review: 0" })).toBeVisible();
  await page.goto("/notebook");
  await expect(page.getByTestId("nb-total")).toHaveText("5");       // still in the notebook, due in 3 days
});
