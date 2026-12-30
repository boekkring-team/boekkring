import { defineConfig } from "@playwright/test";

// Minimal on purpose: story 1.5 adds the first test and the web server,
// story 1.16 adds the viewports and WebKit.
export default defineConfig({
  testDir: "./e2e",
  use: { baseURL: "http://localhost:3000" },
});
