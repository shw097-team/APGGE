export type GameStatus = "playing" | "won" | "lost";

export interface Vec2 {
  x: number;
  y: number;
}

export interface RuntimeMetrics {
  fps: number;
  frames: number;
  elapsed: number;
  triangles: number;
  calls: number;
  points: number;
  lines: number;
  width: number;
  height: number;
}

export interface ApggeDebugApi {
  id: string;
  ready: boolean;
  getState: () => unknown;
  getMetrics: () => RuntimeMetrics;
  getAssets?: () => { requested: number; loaded: number; failed: string[]; names: string[]; triangles: number; bytes: number; errors: string[] };
  getPgRuntime?: () => { consumed: number; total: number; version: string; digest: string; groups: Record<string, number>; worldObjects?: number };
  save: () => string;
  load: (payload: string) => boolean;
  restart: () => void;
  debug?: Record<string, (...args: unknown[]) => unknown>;
}

declare global {
  interface Window {
    __APGGE__?: ApggeDebugApi;
  }
}

export function clamp(value: number, min: number, max: number): number {
  return Math.min(max, Math.max(min, value));
}

export function lerp(a: number, b: number, t: number): number {
  return a + (b - a) * clamp(t, 0, 1);
}

export function createSeededRandom(seed: number): () => number {
  let state = (seed >>> 0) || 1;
  return () => {
    state |= 0;
    state = (state + 0x6d2b79f5) | 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function hashString(input: string): string {
  let hash = 14695981039346656037n;
  const prime = 1099511628211n;
  const mask = (1n << 64n) - 1n;
  for (let i = 0; i < input.length; i++) {
    hash ^= BigInt(input.charCodeAt(i));
    hash = (hash * prime) & mask;
  }
  return hash.toString(16).padStart(16, "0");
}

export function hashObject(value: unknown): string {
  return hashString(JSON.stringify(value));
}

const READONLY_DEBUG_KEYS = new Set(["position", "cellVisuals"]);

/**
 * QA mutators (load/restart/teleport/debug actions) are exposed only when the
 * page is opened in explicit QA mode (?qa=1 or localStorage apgge_qa_mode=1).
 * Normal production pages retain read-only state/position/metrics helpers.
 */
export function isQaMode(): boolean {
  if (typeof window === "undefined") return false;
  try {
    if (new URLSearchParams(window.location.search).get("qa") === "1") return true;
  } catch {
    // ignore malformed URL
  }
  try {
    return window.localStorage.getItem("apgge_qa_mode") === "1";
  } catch {
    return false;
  }
}

export function publishDebug(api: ApggeDebugApi): void {
  if (isQaMode()) {
    window.__APGGE__ = api;
    return;
  }
  const safe: ApggeDebugApi = {
    ...api,
    load: () => false,
    restart: () => {
      // QA-only mutator; production pages must not expose direct state resets.
    },
  };
  if (api.debug) {
    const readonly: Record<string, (...args: unknown[]) => unknown> = {};
    for (const [key, fn] of Object.entries(api.debug)) {
      if (READONLY_DEBUG_KEYS.has(key)) readonly[key] = fn;
    }
    safe.debug = readonly;
  }
  window.__APGGE__ = safe;
}

export function safeStorageGet(key: string): string | null {
  try {
    return window.localStorage.getItem(key);
  } catch {
    return null;
  }
}

export function safeStorageSet(key: string, value: string): boolean {
  try {
    window.localStorage.setItem(key, value);
    return true;
  } catch {
    return false;
  }
}
