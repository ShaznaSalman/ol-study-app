/**
 * Screenshots of the signed-in app for the documentation, against mock-supabase.cjs.
 *   node tools/doc-screenshots/shoot-app.cjs <out dir> [only,these,names]
 * Needs the app on http://localhost:3000 (pnpm dev) and the mock on :54321.
 */
const path = require("node:path");
const { chromium } = require(path.join(__dirname, "../../apps/web/node_modules/@playwright/test"));
const { USERS, S, sessionCookie, quiet } = require("./ids.cjs");

const BASE = "http://localhost:3000";
const OUT = process.argv[2];
const ONLY = process.argv[3] ? new Set(process.argv[3].split(",")) : null;

// [file name, user, path, viewport ("desk" | "phone"), optional steps(page)]
const SCI11 = "SL_OL.SCI.G11";
const SHOTS = [
  ["home", "student", "/", "desk"],
  ["home-phone", "student", "/", "phone"],
  ["practise", "student", "/practise", "desk"],
  ["chapter-notes", "student", `/chapter/${SCI11}.C07/notes`, "desk"],
  ["chapter-activities", "student", `/chapter/${SCI11}.C07/activities`, "desk"],
  ["chapter-games", "student", `/chapter/${SCI11}.C07/games`, "desk"],
  ["chapter-papers", "student", `/chapter/${SCI11}.C07/papers`, "desk"],
  ["chapter-textbook", "student", `/chapter/${SCI11}.C07/textbook`, "desk"],
  ["chapter-quiz", "student", `/chapter/${SCI11}.C07`, "desk"],
  ["chapter-practical", "student", "/chapter/SL_OL.ICT.G10.C05/practical", "desk"],
  ["quiz", "student", `/quiz/${S.quiz}`, "desk"],
  ["quiz-phone", "student", `/quiz/${S.quiz}`, "phone"],
  ["exam-setup", "student", "/exam", "desk"],
  ["exam-running", "student", `/exam/${S.exam}`, "desk"],
  ["exam-result", "student", `/exam/${S.done}/result`, "desk"],
  ["past-papers", "student", "/past-papers", "desk"],
  ["notebook", "student", "/notebook", "desk"],
  ["notebook-chapter", "student", "/notebook?chapter=SL_OL.SCI.G11.C01", "desk"],
  ["progress", "student", "/progress", "desk"],
  ["progress-chapter", "student", `/progress/${SCI11}.C07`, "desk"],
  ["plan", "student", "/plan", "desk"],
  ["leaderboard", "student", "/leaderboard", "desk"],
  ["library", "student", "/library", "desk"],
  ["library-scan", "student", "/library/scan", "desk"],
  ["me", "student", "/me", "desk"],
  ["me-security", "student", "/me/security", "desk"],
  ["games-signed-in", "student", "/games", "desk"],
  ["teach", "teacher", "/teach", "desk"],
  ["teach-class", "teacher", "/teach/c1a55000-0000-4000-8000-000000000001", "desk"],
  ["teach-apply", "student", "/teach", "desk"],
  ["admin-teachers", "admin", "/admin/teachers", "desk"],
  ["admin-reports", "admin", "/admin/reports", "desk"],
];

(async () => {
  const browser = await chromium.launch({ channel: "msedge" });
  const sizes = { desk: { viewport: { width: 1366, height: 768 } }, phone: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true } };
  for (const [name, who, url, size] of SHOTS) {
    if (ONLY && !ONLY.has(name)) continue;
    const ctx = await browser.newContext(sizes[size]);
    await ctx.addCookies([sessionCookie(USERS[who])]);
    await quiet(ctx);
    const page = await ctx.newPage();
    const errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    try {
      await page.goto(BASE + url, { waitUntil: name.startsWith("exam-running") ? "load" : "networkidle", timeout: 120000 });
      await page.addStyleTag({ content: "nextjs-portal{display:none!important}" });
      await page.waitForTimeout(2500);
      const dismiss = page.getByRole("button", { name: "Dismiss" });
      if (await dismiss.count().catch(() => 0)) await dismiss.first().click().catch(() => {});
      if (size === "desk") {
        const h = await page.evaluate(() => document.documentElement.scrollHeight);
        await page.setViewportSize({ width: 1366, height: Math.min(Math.max(768, h), 1700) });
        await page.waitForTimeout(400);
      }
      await page.screenshot({ path: path.join(OUT, `${name}.png`) });
      console.log("ok", name, page.url().replace(BASE, ""), errors.length ? "ERR " + errors[0].slice(0, 120) : "");
    } catch (e) { console.log("FAIL", name, e.message.slice(0, 160)); }
    await ctx.close();
  }
  await browser.close();
})();
