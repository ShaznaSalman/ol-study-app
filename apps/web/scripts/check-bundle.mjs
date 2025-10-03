// Stage 18 performance budget: JavaScript shipped to the quiz page under 200 kB gzipped.
// Reads the production build (.next) after `pnpm build`. Usage: node scripts/check-bundle.mjs
import { readFileSync, existsSync } from "node:fs";
import { gzipSync } from "node:zlib";
import path from "node:path";

const NEXT = path.resolve(".next");
const BUDGETS = { "/(app)/quiz/[sessionId]/page": 200_000, "/(app)/page": 200_000, "/(app)/practise/page": 200_000 };

const manifest = JSON.parse(readFileSync(path.join(NEXT, "app-build-manifest.json"), "utf8")).pages;
let failed = false;
for (const [route, budget] of Object.entries(BUDGETS)) {
  const files = [...new Set([...(manifest["/layout"] ?? []), ...(manifest["/(app)/layout"] ?? []), ...(manifest[route] ?? [])])]
    .filter((f) => f.endsWith(".js"));
  if (!files.length) { console.error(`FAIL ${route}: not in the build manifest`); failed = true; continue; }
  const bytes = files.reduce((sum, f) => {
    const p = path.join(NEXT, f);
    return sum + (existsSync(p) ? gzipSync(readFileSync(p)).length : 0);
  }, 0);
  const ok = bytes < budget;
  failed ||= !ok;
  console.log(`${ok ? "ok  " : "FAIL"} ${route}: ${(bytes / 1000).toFixed(1)} kB gzipped JS (budget ${budget / 1000} kB)`);
}
process.exit(failed ? 1 : 0);
