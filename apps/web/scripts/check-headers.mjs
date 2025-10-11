// Stage 18: security headers on a running deployment (CI: the local production build; before launch:
// the preview URL). Usage: node scripts/check-headers.mjs http://localhost:3000
const base = (process.argv[2] ?? "http://localhost:3000").replace(/\/$/, "");
const failures = [];
const check = (ok, what) => { console.log(`${ok ? "ok  " : "FAIL"} ${what}`); if (!ok) failures.push(what); };

for (const path of ["/login", "/privacy", "/library"]) {
  const res = await fetch(base + path, { redirect: "manual" });
  const h = (k) => res.headers.get(k) ?? "";
  const csp = h("content-security-policy");
  const scriptSrc = csp.split(";").map((d) => d.trim()).find((d) => d.startsWith("script-src")) ?? "";
  check(/'nonce-[A-Za-z0-9+/=]{16,}'/.test(scriptSrc), `${path}: CSP script-src has a nonce`);
  check(!scriptSrc.includes("'unsafe-inline'") && !scriptSrc.includes("'unsafe-eval'"), `${path}: no unsafe-inline/unsafe-eval for scripts`);
  check(csp.includes("frame-ancestors 'none'"), `${path}: frame-ancestors 'none'`);
  check(/max-age=\d{8,}; includeSubDomains; preload/.test(h("strict-transport-security")), `${path}: HSTS with preload`);
  check(h("x-content-type-options") === "nosniff", `${path}: X-Content-Type-Options nosniff`);
  check(h("referrer-policy") === "strict-origin-when-cross-origin", `${path}: Referrer-Policy`);
  const pp = h("permissions-policy");
  check(path === "/library" ? pp.includes("camera=(self)") : pp.includes("camera=()"), `${path}: Permissions-Policy camera ${path === "/library" ? "self" : "denied"}`);
  check(pp.includes("microphone=()") && pp.includes("geolocation=()"), `${path}: microphone and geolocation denied`);
}
const a = await fetch(base + "/login"), b = await fetch(base + "/login");
const nonce = (r) => /'nonce-([^']+)'/.exec(r.headers.get("content-security-policy") ?? "")?.[1];
check(nonce(a) && nonce(a) !== nonce(b), "a different nonce on every request");

if (failures.length) { console.error(`${failures.length} header check(s) failed`); process.exit(1); }
console.log("HEADERS OK");
