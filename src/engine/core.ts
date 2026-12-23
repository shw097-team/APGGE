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
  getPgRuntime?: () => { consumed: number; total: number; version: string; digest: string; groups: Record<string, number> };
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

export function publishDebug(api: ApggeDebugApi): void {
  window.__APGGE__ = api;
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
