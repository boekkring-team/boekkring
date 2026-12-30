import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Keep `next dev` from writing its own block into AGENTS.md; the team owns that file.
  agentRules: false,
  experimental: { agentUpgrade: false },
};

export default nextConfig;
