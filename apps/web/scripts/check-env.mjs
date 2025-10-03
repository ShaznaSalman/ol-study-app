// Fails `dev` and `build` early when a required variable is missing.
// Only NEXT_PUBLIC_* variables may be read by client code; see src/lib/env.ts.
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";

const REQUIRED = ["NEXT_PUBLIC_SUPABASE_URL", "NEXT_PUBLIC_SUPABASE_ANON_KEY"];

// Load .env.local the same way Next.js does, so this check matches what the app will see.
for (const file of [".env.local", ".env"]) {
  const path = resolve(process.cwd(), file);
  if (!existsSync(path)) continue;
  for (const line of readFileSync(path, "utf8").split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (m && process.env[m[1]] === undefined) process.env[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
}

const missing = REQUIRED.filter((k) => !process.env[k]);
if (missing.length) {
  console.error(
    `\nMissing environment variables: ${missing.join(", ")}\n` +
      `Copy apps/web/.env.example to apps/web/.env.local and fill them in.\n`
  );
  process.exit(1);
}
if (Object.keys(process.env).some((k) => /SERVICE_ROLE/i.test(k) && k.startsWith("NEXT_PUBLIC_"))) {
  console.error("\nA NEXT_PUBLIC_ variable contains a service-role key. Remove it: it would ship to browsers.\n");
  process.exit(1);
}
