import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    include: ["src/**/*.test.{ts,tsx}"],
    coverage: {
      provider: "v8",
      // List every source file, also the ones no test loads yet.
      include: ["src/**/*.{ts,tsx}"],
      exclude: ["src/**/*.test.{ts,tsx}", "src/**/*.d.ts"],
      // Vitest hides fully covered files when an AI tool runs it; always show all.
      reporter: [["text", { skipFull: false }]],
    },
  },
});
