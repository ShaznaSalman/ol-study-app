import { defineConfig, devices } from "@playwright/test";

/**
 * End-to-end tests against local Supabase (`supabase start`) and a production build of the app.
 * Magic-link emails are read from the local mail catcher (Mailpit/Inbucket on port 54324).
 */
const PORT = Number(process.env.E2E_PORT ?? 3000);

export default defineConfig({
  testDir: "./e2e",
  fullyParallel: false,
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI ? [["github"], ["html", { open: "never" }]] : "list",
  use: {
    baseURL: `http://localhost:${PORT}`,
    trace: "retain-on-failure",
    locale: "en-LK",
    timezoneId: "Asia/Colombo",
  },
  projects: [{ name: "mobile-chrome", use: { ...devices["Pixel 5"] } }],
  webServer: {
    command: `pnpm start --port ${PORT}`,
    url: `http://localhost:${PORT}/login`,
    reuseExistingServer: !process.env.CI,
    timeout: 120_000,
  },
});
