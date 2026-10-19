import { expect, test } from "@playwright/test";
import { admin, SERVICE } from "./admin";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

/** A test paper per subject (the seed has one chapter of each), imported like real content. */
async function seedPaper(subject: "SCI" | "ICT", chapter: string) {
  const id = `SL_OL.${subject}.PP2001.EN`;
  const questions = Array.from({ length: 40 }, (_, i) => ({
    id: `${id}.Q${String(i + 1).padStart(2, "0")}`, stem: `E2E official ${subject} question ${i + 1}?`,
    options: ["one", "two", "three", "four"], chapter_id: chapter,
  }));
  await admin("rpc/import_past_paper", { method: "POST", body: { p_publish: true, p_payload: {
    paper: { id, subject: `SL_OL.${subject}`, year: 2001, medium: "en", duration_min: 60 }, reviewed_by: "E2E reviewer",
    questions, answer_keys: Object.fromEntries(questions.map((q) => [q.id, { correct_index: 0 }])),
  } } });
}

test("sit a past paper, submit, see /40 with a chapter breakdown, and the sitting is listed", async ({ page }) => {
  test.skip(!SERVICE, "set E2E_SERVICE_ROLE_KEY (local supabase status) to run");
  test.setTimeout(180_000);
  await seedPaper("SCI", "SL_OL.SCI.G10.C01");
  await seedPaper("ICT", "SL_OL.ICT.G11.C01");
  await signInWithMagicLink(page, uniqueEmail("past"));
  await completeOnboarding(page, freeHandle());

  await page.goto("/past-papers");
  await page.locator("[data-testid^='past-SL_OL.'][data-testid$='PP2001.EN']").first().getByRole("button", { name: "Sit online" }).click();
  await expect(page).toHaveURL(/\/exam\/[0-9a-f-]{36}$/);
  await expect(page.getByTestId("paper-title")).toContainText("2001 Paper I");
  await expect(page.getByText("Question 1 of 40")).toBeVisible();
  await expect(page.getByText("E2E official", { exact: false }).first()).toContainText("question 1?");   // official order

  for (let i = 1; i <= 40; i++) {
    await page.getByRole("group", { name: "Choose an answer" }).getByRole("button").first().click();
    if (i < 40) await page.getByRole("button", { name: "Next", exact: true }).click();
  }
  await page.getByRole("button", { name: "Submit paper" }).click();
  await page.getByRole("button", { name: "Yes, submit" }).click();
  await expect(page).toHaveURL(/\/result$/);
  await expect(page.getByTestId("exam-score")).toContainText("/40");
  const totals = await page.getByTestId("per-chapter").locator("li").evaluateAll((els) => els.map((e) => Number(e.getAttribute("data-total"))));
  expect(totals.reduce((a, b) => a + b, 0)).toBe(40);

  await page.goto("/past-papers");
  await expect(page.getByTestId("sittings")).toContainText("/40");
});
