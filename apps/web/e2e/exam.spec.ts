import { expect, test, type Page } from "@playwright/test";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

async function startPaper(page: Page) {
  await signInWithMagicLink(page, uniqueEmail("exam"));
  await completeOnboarding(page, freeHandle());
  await page.goto("/exam");
  await page.getByRole("button", { name: "Start the 60-minute paper" }).click();
  await expect(page).toHaveURL(/\/exam\/[0-9a-f-]{36}$/);
}

test("a phone clock 2 hours wrong still starts the countdown at 60:00", async ({ page }) => {
  await page.clock.install({ time: new Date(Date.now() + 2 * 3_600_000) });
  await startPaper(page);
  // Rounded up to whole seconds: the first second shows 60:00 (59:59 only if the page was slow).
  await expect(page.getByTestId("countdown")).toHaveText(/^(60:00|59:5\d)$/);
  await expect(page.getByTestId("countdown")).not.toHaveText("00:00");
  await expect(page.getByText("Question 1 of 40")).toBeVisible();
});

test("submitting with 5 unanswered warns, then scores out of 40 with those 5 wrong", async ({ page }) => {
  await startPaper(page);
  for (let i = 1; i <= 35; i++) {
    await expect(page.getByText(`Question ${i} of 40`)).toBeVisible();
    await page.getByRole("group", { name: "Choose an answer" }).getByRole("button").first().click();
    await page.getByRole("button", { name: "Next", exact: true }).click();
  }
  await expect(page.getByTestId("nav-35")).toHaveAccessibleName(/answered/);
  await expect(page.getByTestId("nav-36")).toHaveAccessibleName("36");
  // no feedback during the paper
  await expect(page.getByText(/✓ Correct|✗ Not quite/)).toHaveCount(0);

  await page.getByRole("button", { name: "Submit paper" }).click();
  await expect(page.getByTestId("confirm-unanswered")).toHaveText("5 questions are not answered. They will be counted as wrong.");
  await page.getByRole("button", { name: "Yes, submit" }).click();

  await expect(page).toHaveURL(/\/exam\/[0-9a-f-]{36}\/result$/);
  await expect(page.getByTestId("exam-score")).toContainText("/40");
  await expect(page.getByText("Not answered", { exact: true })).toHaveCount(5);
  const totals = await page.getByTestId("per-chapter").locator("li").evaluateAll((els) => els.map((e) => Number(e.getAttribute("data-total"))));
  expect(totals.reduce((a, b) => a + b, 0)).toBe(40);
});
