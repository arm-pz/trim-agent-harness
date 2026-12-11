// Shaped like pi-mono tools/bash.ts, settings-defaults.ts and tools/truncate.ts.
const MAX_TIMEOUT_MS = 2_147_483_647;
export const settings = {
  compaction: { enabled: true, reserveTokens: 16384, keepRecentTokens: 20000 },
  retry: { enabled: true, maxRetries: 3 },
};
export const DEFAULT_MAX_LINES = 2000;
export const DEFAULT_MAX_BYTES = 50 * 1024; // 50KB
