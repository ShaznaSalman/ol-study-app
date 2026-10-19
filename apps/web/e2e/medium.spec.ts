import { expect, test } from "@playwright/test";
import { admin, SERVICE } from "./admin";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

const TA = "ஒளிச்சேர்க்கை";

/*
 * Stage 17. Content: a Tamil translation of every question in the seeded Science chapter (test data
 * marked as such; real translations come reviewed from content/). The UI half of the acceptance test
 * ("no English except badges and handles") needs reviewed ta.json strings, so that part is fixme.
 */
test("switching to Tamil serves Tamil questions and notes; switching back keeps progress", async ({ page }) => {
  test.skip(!SERVICE, "set E2E_SERVICE_ROLE_KEY (local supabase status) to run");
  const chapter = "SL_OL.SCI.G10.C01";
  const qs = await admin<{ id: string }[]>(`questions?chapter_id=eq.${chapter}&source=eq.original&select=id`);
  const texts = await admin<{ question_id: string; options: string[] | null }[]>(
    `question_texts?question_id=in.(${qs.map((q) => q.id).join(",")})&medium=eq.en&select=question_id,options`);
  await admin("rpc/import_translation", { method: "POST", body: { p_payload: {
    chapter_id: chapter, medium: "ta", reviewed_by: "E2E test data", reviewed_on: "2026-11-28",
    questions: Object.fromEntries(texts.map((t, i) => [t.question_id, {
      stem: `${TA} கேள்வி ${i + 1}`, options: t.options ? t.options.map((_, k) => `விடை ${k + 1}`) : null }])),
    notes: { intro: "அறிமுகம்", sections: [{ heading: `${TA} குறிப்புகள்`, points: ["முதல் குறிப்பு"] }] },
  } } });

  await signInWithMagicLink(page, uniqueEmail("tamil"));
  await completeOnboarding(page, freeHandle());
  await page.goto("/me");
  await page.locator("select#medium").selectOption("ta");
  await expect(page.getByText("Saved")).toBeVisible();

  await page.goto(`/chapter/${chapter}`);
  await page.getByRole("button", { name: /Quick quiz|விரைவு/ }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(TA);
  await page.getByRole("group").getByRole("button").first().click();
  await page.goto(`/chapter/${chapter}/notes`);
  await expect(page.getByTestId("notes")).toContainText(`${TA} குறிப்புகள்`);

  await page.goto("/progress");
  const before = await page.getByTestId(`progress-${chapter}`).textContent();
  await page.goto("/me");
  await page.locator("select#medium").selectOption("en");
  await page.goto("/progress");
  await expect(page.getByTestId(`progress-${chapter}`)).toHaveText(before!);       // one progress record across mediums
});

test.fixme("in Tamil, no English is shown except badges and handles", async () => {
  // Needs src/i18n/ta.json filled and reviewed by a bilingual teacher (stage 17 constraint).
});
