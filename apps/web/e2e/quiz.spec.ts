import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page, type Response } from "@playwright/test";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

const FEEDBACK = /^(✓ Correct|✗ Not quite)$/;
const ANSWER_FIELDS = /correct_index|correct_text/;

async function newStudentOnPractise(page: Page) {
  await signInWithMagicLink(page, uniqueEmail("quiz"));
  await completeOnboarding(page, freeHandle());
  await page.getByRole("link", { name: "Practise" }).click();
  await expect(page.getByRole("heading", { name: "Practise" })).toBeVisible();
}

async function startTen(page: Page) {
  await page.getByRole("button", { name: "Quick quiz" }).first().click();
  await expect(page).toHaveURL(/\/quiz\/[0-9a-f-]{36}$/);
  await expect(page.getByText("Question 1 of 10")).toBeVisible();
}

async function answerCurrent(page: Page) {
  await page.getByRole("group", { name: "Choose an answer" }).getByRole("button").first().click();
  await expect(page.getByText(FEEDBACK)).toBeVisible();
}

test("a 10-question quiz never sends an answer before it is marked, and ends with the right count", async ({ page }) => {
  await newStudentOnPractise(page);

  const seen: { url: string; body: string; isMark: boolean }[] = [];
  const record = async (r: Response) => {
    const ct = r.headers()["content-type"] ?? "";
    if (!/json|text|html|x-component/.test(ct)) return;
    const body = await r.text().catch(() => "");
    seen.push({ url: r.url(), body, isMark: /rpc\/(mark_answer|submit_session)/.test(r.url()) });
  };
  page.on("response", record);

  await startTen(page);
  for (let i = 1; i <= 10; i++) {
    await expect(page.getByText(`Question ${i} of 10`)).toBeVisible();
    // Before marking question i, no response other than earlier marking calls may carry an answer.
    const leaks = seen.filter((s) => !s.isMark && ANSWER_FIELDS.test(s.body));
    expect(leaks.map((l) => l.url)).toEqual([]);
    await answerCurrent(page);
    await page.getByRole("button", { name: i < 10 ? "Next question" : "See my result" }).click();
  }

  await expect(page.getByRole("heading", { name: "Your result" })).toBeVisible();
  const marks = seen.filter((s) => /rpc\/mark_answer/.test(s.url)).map((s) => JSON.parse(s.body) as { is_correct: boolean });
  const correct = marks.filter((m) => m.is_correct).length;
  expect(marks).toHaveLength(10);
  await expect(page.getByLabel(`${correct} out of 10`)).toBeVisible();
});

test("reloading after 3 answers resumes at question 4", async ({ page }) => {
  await newStudentOnPractise(page);
  await startTen(page);
  for (let i = 1; i <= 3; i++) {
    await answerCurrent(page);
    await page.getByRole("button", { name: "Next question" }).click();
  }
  await expect(page.getByText("Question 4 of 10")).toBeVisible();
  await page.reload();
  await expect(page.getByText("Question 4 of 10")).toBeVisible();
  // and Practise offers to continue it
  await page.goto("/practise");
  await expect(page.getByRole("link", { name: "Continue quiz" })).toBeVisible();
});

test("an answer given offline is saved when the connection returns", async ({ page, context }) => {
  await newStudentOnPractise(page);
  await startTen(page);
  for (let i = 1; i <= 4; i++) {
    await answerCurrent(page);
    await page.getByRole("button", { name: "Next question" }).click();
  }
  await expect(page.getByText("Question 5 of 10")).toBeVisible();
  await context.setOffline(true);
  await page.getByRole("group", { name: "Choose an answer" }).getByRole("button").first().click();
  await expect(page.getByText(/Saving…/)).toBeVisible();
  await context.setOffline(false);
  await expect(page.getByText(FEEDBACK)).toBeVisible({ timeout: 15_000 });
  await page.getByRole("button", { name: "Next question" }).click();
  await expect(page.getByText("Question 6 of 10")).toBeVisible();
});

test("the quiz page has no critical accessibility violations", async ({ page }) => {
  await newStudentOnPractise(page);
  await startTen(page);
  const before = await new AxeBuilder({ page }).analyze();
  await answerCurrent(page);
  const after = await new AxeBuilder({ page }).analyze();
  const critical = [...before.violations, ...after.violations].filter((v) => v.impact === "critical");
  expect(critical.map((v) => `${v.id}: ${v.help}`)).toEqual([]);
});
