import { expect, test } from "@playwright/test";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

test("set up a plan, start an item, answer 10, return: done shows 10", async ({ page }) => {
  await signInWithMagicLink(page, uniqueEmail("plan"));
  await completeOnboarding(page, freeHandle());
  await page.getByRole("link", { name: "Plan" }).click();
  await page.getByRole("button", { name: "Make my plan" }).click();
  await expect(page.getByTestId("plan-status")).toBeVisible();

  const first = page.locator("section[aria-labelledby='this-week'] li").first();
  await expect(first.getByTestId("plan-done")).toHaveText(/^0 of \d+ done$/);
  const testId = await first.getAttribute("data-testid");
  // Start with 10 questions: the item's quiz form sends 20 when 20+ are left, so set 10 explicitly.
  await first.locator("input[name=count]").evaluate((el) => { (el as HTMLInputElement).value = "10"; });
  await first.getByRole("button", { name: "Start" }).click();
  await expect(page).toHaveURL(/\/quiz\/[0-9a-f-]{36}$/);

  for (let i = 1; i <= 10; i++) {
    await expect(page.getByText(`Question ${i} of 10`)).toBeVisible();
    await page.getByRole("group", { name: "Choose an answer" }).getByRole("button").first().click();
    await page.getByRole("button", { name: i < 10 ? "Next question" : "See my result" }).click();
  }
  await expect(page.getByRole("heading", { name: "Your result" })).toBeVisible();

  await page.goto("/plan");
  await expect(page.getByTestId(testId!).getByTestId("plan-done")).toHaveText(/^(10 of \d+ done|Done ✓)$/);
});
