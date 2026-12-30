import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    include: ["src/**/*.test.{ts,tsx}"],
    // No unit tests yet: story 1.4 adds the first one and removes this line.
    passWithNoTests: true,
  },
});
