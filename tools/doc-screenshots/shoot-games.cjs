/**
 * Screenshots for the documentation's sign-in, guides and Science games sections.
 *   node tools/doc-screenshots/shoot-games.cjs <out dir> [only,these,names]
 * Needs the app on http://localhost:3000 (pnpm dev) and mock-supabase.cjs on :54321. Games are shot on the real
 * signed-in pages (/games/<slug>) so they show the app's menu; the guides demo uses the dev-only /dev/mascots page.
 */
const path = require("node:path");
const { chromium } = require(path.join(__dirname, "../../apps/web/node_modules/@playwright/test"));
const { USERS, sessionCookie, quiet } = require("./ids.cjs");

const BASE = "http://localhost:3000";
const OUT = process.argv[2];
const ONLY = process.argv[3] ? new Set(process.argv[3].split(",")) : null;
const GAMES = ["reaction-lab", "atom-builder", "mole-machine", "carbon-chains", "separation-station", "force-track", "seesaw",
  "pressure-tank", "energy-swing", "circuit-builder", "wave-maker", "ray-lab", "heat-lab", "power-bill", "diode-lab", "magnet-coil",
  "cell-explorer", "pea-breeder", "food-tests", "life-check", "key-quest", "flower-parts", "pondweed", "body-journey", "food-web"];
/** One short interaction per game, so the guide is shown reacting. "/regex/" matches a button name loosely. */
const PLAY = {
  "reaction-lab": ["Dilute HCl", "Magnesium ribbon", "Mix", "/Lighted splint/"],
  "atom-builder": [], "mole-machine": ["+10 g", "+1 g", "−1 g"], "carbon-chains": ["C=C", "Build"],
  "separation-station": ["Sand and water", "Filtration"], "force-track": [], "seesaw": [],
  "pressure-tank": ["Read the gauge"], "energy-swing": ["Let go!"], "circuit-builder": ["Close the switch"],
  "wave-maker": ["Measure"], "ray-lab": ["Look at the image"], "heat-lab": ["Switch on the heater"],
  "power-bill": ["/Fan.*60 W/", "Work out the bill"], "diode-lab": ["Test it"], "magnet-coil": ["Switch on"],
  "cell-explorer": [], "pea-breeder": ["Grow!"], "food-tests": ["Iodine"], "life-check": ["Mushroom", "Living"],
  "key-quest": ["Yes"], "flower-parts": ["Petal"], "pondweed": ["Count bubbles"], "body-journey": ["Mouth"], "food-web": ["Grass"],
};

const want = (name) => !ONLY || ONLY.has(name);

async function prep(page) {
  await page.addStyleTag({ content: "nextjs-portal{display:none!important}" }).catch(() => {});
  const d = page.getByRole("button", { name: "Dismiss" });
  if (await d.count()) await d.first().click().catch(() => {});
}

(async () => {
  const browser = await chromium.launch({ channel: "msedge" });
  const desk = { viewport: { width: 1366, height: 768 } };
  const phone = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true };
  const ctx = async (size, signedIn) => {
    const c = await browser.newContext(size);
    if (signedIn) await c.addCookies([sessionCookie(USERS.student)]);
    await quiet(c, { games: true });
    return c;
  };
  const contexts = { desk: await ctx(desk, true), phone: await ctx(phone, true), deskOut: await ctx(desk, false), phoneOut: await ctx(phone, false) };

  const shot = async (c, url, file, steps = [], full = false) => {
    if (!want(file)) return;
    const page = await c.newPage();
    try {
      await page.goto(BASE + url, { waitUntil: "networkidle", timeout: 120000 });
      await page.waitForTimeout(1500); await prep(page);
      for (const s of steps) {
        const b = page.getByRole("button", s.startsWith("/") ? { name: new RegExp(s.slice(1, -1)) } : { name: s, exact: true });
        if (await b.count()) await b.first().click().catch(() => console.log("skip", file, s)); else console.log("missing", file, s);
        await page.waitForTimeout(400);
      }
      await page.waitForTimeout(steps.length ? 2600 : 2000); await prep(page);
      await page.screenshot({ path: path.join(OUT, `${file}.png`), fullPage: full });
      console.log("ok", file);
    } catch (e) { console.log("FAIL", file, e.message.slice(0, 160)); }
    await page.close();
  };

  await shot(contexts.deskOut, "/login", "login");
  await shot(contexts.phoneOut, "/login", "login-phone");
  await shot(contexts.desk, "/games", "hub", [], true);
  await shot(contexts.phone, "/games", "hub-phone");
  await shot(contexts.deskOut, "/dev/mascots", "mascots", [], true);
  for (const g of GAMES) await shot(contexts.desk, `/games/${g}`, `game-${g}`, PLAY[g]);
  await shot(contexts.phone, "/games/reaction-lab", "phone-reaction-lab", PLAY["reaction-lab"]);
  await shot(contexts.phone, "/games/circuit-builder", "phone-circuit-builder");

  // The guides demo quiz on /dev/mascots: a right answer, a wrong one, the result, then Fiz and Bino with Moss.
  if (["quiz-correct", "quiz-wrong", "quiz-result", "guide-fiz", "guide-bino-moss"].some(want)) {
    const page = await contexts.deskOut.newPage();
    const open = async () => { await page.goto(BASE + "/dev/mascots", { waitUntil: "networkidle" }); await prep(page); await page.waitForTimeout(1500); };
    const snap = async (f) => { await page.waitForTimeout(2600); await page.screenshot({ path: path.join(OUT, `${f}.png`) }); console.log("ok", f); };
    await open();
    await page.getByRole("button", { name: /Covalent/ }).click(); await snap("quiz-correct");
    await page.getByRole("button", { name: "Next" }).click(); await page.waitForTimeout(500);
    for (let q = 0; q < 3; q++) {
      const opts = page.locator("button:has(span)").filter({ hasText: /^[1-4]/ });
      await (q === 0 ? opts.nth(1) : opts.first()).click(); await page.waitForTimeout(600);
      if (q === 0) await snap("quiz-wrong");
      await page.getByRole("button", { name: /Next|See my result/ }).click(); await page.waitForTimeout(500);
    }
    await snap("quiz-result");
    await open(); await page.getByRole("button", { name: /Fiz/ }).click(); await snap("guide-fiz");
    await page.getByRole("button", { name: /Bino/ }).click(); await page.getByTestId("companion").click(); await snap("guide-bino-moss");
  }
  await browser.close();
})();
