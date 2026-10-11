import { expect, test, type Page } from "@playwright/test";
import { admin, SERVICE } from "./admin";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

async function answerTen(page: Page) {
  await page.goto("/practise");
  await page.getByRole("button", { name: "Quick quiz" }).first().click();
  for (let i = 1; i <= 10; i++) {
    await expect(page.getByText(`Question ${i} of 10`)).toBeVisible();
    await page.getByRole("group", { name: "Choose an answer" }).getByRole("button").first().click();
    await page.getByRole("button", { name: i < 10 ? "Next question" : "See my result" }).click();
  }
  await expect(page.getByRole("heading", { name: "Your result" })).toBeVisible();
}

test("opting out on /me removes the student from the board and shows their private rank", async ({ page }) => {
  test.skip(!SERVICE, "set E2E_SERVICE_ROLE_KEY (local supabase status) to run");
  const handle = freeHandle();
  await signInWithMagicLink(page, uniqueEmail("board"));
  await completeOnboarding(page, handle);

  // put the student in a class taught by the seeded teacher (class boards have no minimum size)
  const [me] = await admin<{ user_id: string; grade_id: string }[]>(`profiles?handle=eq.${handle}&select=user_id,grade_id`);
  const [teacher] = await admin<{ user_id: string }[]>("profiles?handle=eq.TEAC1&select=user_id");
  const code = Array.from({ length: 6 }, () => "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"[Math.floor(Math.random() * 32)]).join("");
  const [cls] = await admin<{ id: string }[]>("classes", { method: "POST", body: { teacher_id: teacher.user_id, name: "E2E board", code, grade_id: me.grade_id } });
  await admin("class_members", { method: "POST", body: { class_id: cls.id, user_id: me.user_id } });

  await answerTen(page);
  await answerTen(page);
  await admin("rpc/refresh_leaderboard_now", { method: "POST", body: {} });

  await page.goto(`/leaderboard?scope=class:${cls.id}&week=this`);
  await expect(page.getByTestId("board")).toContainText(handle);

  await page.goto("/me");
  await page.getByRole("switch", { name: /Show me on leaderboards/ }).uncheck();
  await expect(page.getByText("Saved")).toBeVisible();

  await page.goto(`/leaderboard?scope=class:${cls.id}&week=this`);
  await expect(page.getByTestId("board").or(page.getByText("Nobody is ranked yet this week."))).not.toContainText(handle);
  await expect(page.getByTestId("my-standing")).toContainText("Your private rank: 1");
});
