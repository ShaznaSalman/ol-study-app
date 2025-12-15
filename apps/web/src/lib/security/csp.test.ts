import { describe, expect, it } from "vitest";
import { buildCsp, newNonce } from "./csp";

describe("buildCsp", () => {
  const csp = buildCsp("abc123", { supabaseUrl: "https://proj.supabase.co", contentServiceUrl: "https://content.example/", dev: false });
  const directive = (name: string) => csp.split("; ").find((d) => d.startsWith(`${name} `)) ?? "";

  it("allows scripts only with the nonce, never inline", () => {
    expect(directive("script-src")).toBe("script-src 'self' 'nonce-abc123' 'strict-dynamic'");
    expect(directive("script-src")).not.toContain("unsafe-inline");
    expect(directive("script-src")).not.toContain("unsafe-eval");
  });
  it("limits connections to the site, Supabase (https and wss) and the content service", () => {
    expect(directive("connect-src")).toBe("connect-src 'self' https://proj.supabase.co wss://proj.supabase.co https://content.example");
  });
  it("forbids framing and upgrades insecure requests in production", () => {
    expect(directive("frame-ancestors")).toBe("frame-ancestors 'none'");
    expect(csp.endsWith("upgrade-insecure-requests")).toBe(true);
  });
  it("makes a different nonce every time", () => {
    expect(newNonce()).not.toBe(newNonce());
    expect(newNonce()).toMatch(/^[A-Za-z0-9+/]{22}==$/);
  });
});
