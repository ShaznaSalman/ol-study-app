import { expect, test, type Page } from "@playwright/test";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

async function answer(page: Page, count: 10 | 20) {
  await expect(page).toHaveURL(/\/quiz\/[0-9a-f-]{36}$/);
  for (let i = 1; i <= count; i++) {
    await expect(page.getByText(`Question ${i} of ${count}`)).toBeVisible();
    await page.getByRole("group", { name: "Choose an answer" }).getByRole("button").first().click();
    await page.getByRole("button", { name: i < count ? "Next question" : "See my result" }).click();
  }
  await expect(page.getByRole("heading", { name: "Your result" })).toBeVisible();
}

test("a teacher's class: join by code, roster shows answers, an assignment reaches 100%", async ({ browser }) => {
  test.setTimeout(180_000);
  const teacher = await (await browser.newContext()).newPage();
  const student = await (await browser.newContext()).newPage();

  // teacher (seeded teacher@dev.test) creates a class for the student's grade
  await signInWithMagicLink(teacher, "teacher@dev.test");
  await teacher.goto("/teach");
  await teacher.getByLabel("Class name").fill("E2E 11A");
  await teacher.getByLabel("Grade").selectOption({ index: 0 });

  // the student signs up first so we can pick the same grade as their onboarding (Grade 11)
  const handle = freeHandle();
  await signInWithMagicLink(student, uniqueEmail("pupil"));
  await completeOnboarding(student, handle);
  const gradeValue = await teacher.getByLabel("Grade").locator("option", { hasText: "Grade 11" }).first().getAttribute("value");
  await teacher.getByLabel("Grade").selectOption(gradeValue!);
  await teacher.getByRole("button", { name: "Create class" }).click();
  await expect(teacher).toHaveURL(/\/teach\/[0-9a-f-]{36}$/);
  const code = (await teacher.getByTestId("class-code").textContent())!.trim();

  // student joins: confirmation names the class and the teacher's handle
  await student.goto("/me");
  await student.getByLabel("Class code").fill(code);
  await student.getByRole("button", { name: "Check code" }).click();
  await expect(student.getByText(/Join E2E 11A .* taught by TEAC1\?/)).toBeVisible();
  await student.getByRole("button", { name: "Join", exact: true }).click();
  await expect(student.getByText("E2E 11A")).toBeVisible();

  // 10 answers show on the roster after a refresh
  await student.goto("/practise");
  await student.getByRole("button", { name: "Quick quiz" }).first().click();
  await answer(student, 10);
  await teacher.reload();
  await expect(teacher.getByTestId(`roster-${handle}`)).toContainText("10");

  // assignment of 30 on the first chapter
  const chapter = await teacher.getByLabel("Chapter").locator("option").first().getAttribute("value");
  await teacher.getByLabel("Questions").fill("30");
  await teacher.getByLabel("Due date").fill(new Date(Date.now() + 7 * 86_400_000).toISOString().slice(0, 10));
  await teacher.getByRole("button", { name: "Set this work" }).click();

  await student.goto("/");
  const card = student.getByTestId("my-assignments");
  await expect(card).toBeVisible();
  await expect(card.getByTestId("assignment-done")).toHaveText("0 of 30 done");
  for (const n of [20, 10] as const) {
    await student.goto(`/chapter/${chapter}`);
    await student.getByText(`${n} questions`).click();
    await student.getByRole("button", { name: "Quick quiz" }).click();
    await answer(student, n);
  }
  await teacher.reload();
  await expect(teacher.getByTestId(`progress-${handle}`)).toContainText("100%");
});
