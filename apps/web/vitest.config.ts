import { fileURLToPath } from "node:url";
import { defineConfig } from "vitest/config";

export default defineConfig({
  // Unit tests never import CSS; skip PostCSS (Tailwind v4's plugin is Next-only).
  css: { postcss: {} },
  esbuild: { jsx: "automatic" },
  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
      // "server-only" throws outside React Server Components; tests may import server helpers.
      "server-only": fileURLToPath(new URL("./src/test/empty.ts", import.meta.url)),
    },
  },
  test: {
    environment: "node", // component tests opt in with `// @vitest-environment jsdom`
    include: ["src/**/*.test.ts", "src/**/*.test.tsx"],
  },
});
