import { readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { readPublicEnv } from "./env";

function walk(dir: string, out: string[] = []): string[] {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else if (/\.(ts|tsx|js|mjs)$/.test(name) && !/\.test\.(ts|tsx)$/.test(name)) out.push(p);
  }
  return out;
}

describe("secrets never reach the web app", () => {
  it("no file under src/ mentions a service-role key", () => {
    const offenders = walk(join(__dirname, "..")).filter((f) =>
      /service[_-]?role/i.test(readFileSync(f, "utf8").replace(/\/\/.*$/gm, "").replace(/\/\*[\s\S]*?\*\//g, ""))
    );
    expect(offenders).toEqual([]);
  });
});

describe("readPublicEnv", () => {
  it("returns the values when all required variables are present", () => {
    const env = readPublicEnv({
      NEXT_PUBLIC_SUPABASE_URL: "http://localhost:54321",
      NEXT_PUBLIC_SUPABASE_ANON_KEY: "anon",
    });
    expect(env.supabaseUrl).toBe("http://localhost:54321");
    expect(env.appName).toBe("OL Study App");
  });

  it("names the missing variable in its error", () => {
    expect(() => readPublicEnv({ NEXT_PUBLIC_SUPABASE_ANON_KEY: "anon" })).toThrow(/NEXT_PUBLIC_SUPABASE_URL/);
  });
});
