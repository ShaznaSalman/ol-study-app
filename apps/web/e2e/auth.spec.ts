import { expect, test } from "@playwright/test";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

test("sign in with a magic link, onboard, stay signed in, sign out", async ({ page }) => {
  // TEST1 as the acceptance test asks; a random handle on reruns against the same database.
  const handle = process.env.E2E_FIRST_HANDLE ?? "TEST1";
  await signInWithMagicLink(page, uniqueEmail("student"));
  await completeOnboarding(page, handle);
  await expect(page.getByRole("heading", { name: `Hi, ${handle}` })).toBeVisible();

  await page.reload();
  await expect(page.getByRole("heading", { name: `Hi, ${handle}` })).toBeVisible();

  await page.getByRole("link", { name: "Me" }).click();
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page).toHaveURL(/\/login/);
  await page.goto("/me");
  await expect(page).toHaveURL(/\/login\?next=%2Fme/);
});

test("a second handle change within 30 days shows the next available date", async ({ page }) => {
  await signInWithMagicLink(page, uniqueEmail("changer"));
  await completeOnboarding(page, freeHandle());
  await page.goto("/me");

  const field = page.getByLabel("Handle", { exact: true });
  const first = freeHandle();
  await field.fill(first);
  await expect(page.getByText(`${first} is available.`)).toBeVisible();
  await page.getByRole("button", { name: "Change handle" }).click();
  await expect(page.getByText(`Your handle is now ${first}.`)).toBeVisible();

  const second = freeHandle();
  await field.fill(second);
  await expect(page.getByText(`${second} is available.`)).toBeVisible();
  await page.getByRole("button", { name: "Change handle" }).click();
  await expect(page.getByRole("alert")).toContainText(/Next change available on .+\d{4}/);
});

test("signed-out visitors are sent to sign in, keeping where they wanted to go", async ({ page }) => {
  await page.goto("/progress");
  await expect(page).toHaveURL(/\/login\?next=%2Fprogress$/);
  await expect(page.getByRole("heading", { name: "Sign in" })).toBeVisible();
});
