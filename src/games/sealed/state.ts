import { clamp, createSeededRandom } from "../../engine/core";

export type SealedStatus = "playing" | "won" | "lost";

export interface SealedPoint {
  x: number;
  y: number;
}

export interface SealedShard extends SealedPoint {
  collected: boolean;
}

export interface SealedRelay extends SealedPoint {
  channeled: boolean;
}

export interface SealedState {
  gameId: string;
  seed: number;
  status: SealedStatus;
  turn: number;
  turnLimit: number;
  actionPoints: number;
  maxActionPoints: number;
  stability: number;
  shardsHeld: number;
  player: SealedPoint;
  shards: SealedShard[];
  relays: SealedRelay[];
  hazards: SealedPoint[];
  exit: SealedPoint;
  cols: number;
  rows: number;
  score: number;
}

export const SEALED_SAVE_KEY = "apgge.sealed-holdout.save.v1";
export const SEALED_SPEC_REVISION = "Tideglass Foundry/2026.12.23-r5";

function occupied(points: SealedPoint[], p: SealedPoint): boolean {
  return points.some((q) => q.x === p.x && q.y === p.y);
}

export function createSealedState(seed = 7331): SealedState {
  const rng = createSeededRandom(seed ^ 0x51e4d);
  const cols = 6;
  const rows = 6;
  const exit: SealedPoint = { x: cols - 1, y: rows - 1 };
  const used: SealedPoint[] = [{ x: 0, y: 0 }, exit];
  const pick = (): SealedPoint => {
    for (let guard = 0; guard < 500; guard++) {
      const p = { x: Math.floor(rng() * cols), y: Math.floor(rng() * rows) };
      if (!occupied(used, p)) {
        used.push(p);
        return p;
      }
    }
    throw new Error("sealed holdout layout exhausted");
  };
  const shards = Array.from({ length: 4 }, () => ({ ...pick(), collected: false }));
  const relays = Array.from({ length: 3 }, () => ({ ...pick(), channeled: false }));
  const hazards = Array.from({ length: 4 }, () => pick());
  return {
    gameId: "Tideglass Foundry",
    seed,
    status: "playing",
    turn: 1,
    turnLimit: 26,
    actionPoints: 3,
    maxActionPoints: 3,
    stability: 100,
    shardsHeld: 0,
    player: { x: 0, y: 0 },
    shards,
    relays,
    hazards,
    exit,
    cols,
    rows,
    score: 0,
  };
}

export type SealedAction =
  | { type: "move"; dx: number; dy: number }
  | { type: "collect" }
  | { type: "channel" }
  | { type: "rest" }
  | { type: "endTurn" };

function clone(state: SealedState): SealedState {
  return JSON.parse(JSON.stringify(state)) as SealedState;
}

function atPoint(p: SealedPoint, x: number, y: number): boolean {
  return p.x === x && p.y === y;
}

export function applySealedAction(state: SealedState, action: SealedAction): SealedState {
  if (state.status !== "playing") return state;
  const next = clone(state);
  if (action.type === "move") {
    if (next.actionPoints <= 0) return state;
    if (Math.abs(action.dx) + Math.abs(action.dy) !== 1) return state;
    const dx = Math.sign(action.dx);
    const dy = Math.sign(action.dy);
    const nx = clamp(next.player.x + dx, 0, next.cols - 1);
    const ny = clamp(next.player.y + dy, 0, next.rows - 1);
    if (nx === next.player.x && ny === next.player.y) return state;
    next.player = { x: nx, y: ny };
    next.actionPoints -= 1;
    if (occupied(next.hazards, next.player)) {
      next.stability = Math.max(0, next.stability - 8);
      if (next.stability <= 0) next.status = "lost";
    }
    if (
      atPoint(next.player, next.exit.x, next.exit.y) &&
      next.relays.every((r) => r.channeled)
    ) {
      next.status = "won";
      next.score += 100 + next.turn * 5 + Math.round(next.stability);
    }
    return next;
  }
  if (action.type === "collect") {
    const shard = next.shards.find((s) => !s.collected && atPoint(s, next.player.x, next.player.y));
    if (!shard) return state;
    shard.collected = true;
    next.shardsHeld += 1;
    next.score += 10;
    return next;
  }
  if (action.type === "channel") {
    if (next.actionPoints < 2 || next.shardsHeld <= 0) return state;
    const relay = next.relays.find((r) => !r.channeled && atPoint(r, next.player.x, next.player.y));
    if (!relay) return state;
    relay.channeled = true;
    next.shardsHeld -= 1;
    next.actionPoints -= 2;
    next.score += 25;
    return next;
  }
  if (action.type === "rest") {
    if (next.actionPoints <= 0 || next.stability >= 100) return state;
    next.actionPoints -= 1;
    next.stability = Math.min(100, next.stability + 4);
    return next;
  }
  // endTurn
  next.turn += 1;
  next.actionPoints = next.maxActionPoints;
  if (next.turn > next.turnLimit) next.status = "lost";
  return next;
}

export function sealedStateHash(state: SealedState): string {
  // Deterministic compact state fingerprint used by tests/evidence.
  let h = 2166136261 >>> 0;
  const text = JSON.stringify(state);
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h.toString(16).padStart(8, "0");
}

export function serializeSealedState(state: SealedState): string {
  return JSON.stringify({ version: 1, spec: SEALED_SPEC_REVISION, state });
}

export function deserializeSealedState(raw: string): SealedState | null {
  try {
    const parsed = JSON.parse(raw) as { version?: unknown; spec?: unknown; state?: unknown };
    if (parsed.version !== 1 || parsed.spec !== SEALED_SPEC_REVISION || !parsed.state || typeof parsed.state !== "object") return null;
    const s = parsed.state as Partial<SealedState>;
    if (s.gameId !== "Tideglass Foundry" || s.seed !== 7331) return null;
    if (!["playing", "won", "lost"].includes(String(s.status))) return null;
    if (s.turnLimit !== 26 || s.maxActionPoints !== 3 || s.cols !== 6 || s.rows !== 6) return null;
    if (!Number.isInteger(s.turn) || (s.turn as number) < 1 || (s.turn as number) > 27) return null;
    if (!Number.isInteger(s.actionPoints) || (s.actionPoints as number) < 0 || (s.actionPoints as number) > 3) return null;
    if (!Number.isFinite(s.stability) || (s.stability as number) < 0 || (s.stability as number) > 100) return null;
    if (!Number.isInteger(s.shardsHeld) || (s.shardsHeld as number) < 0 || (s.shardsHeld as number) > 4) return null;
    if (!s.player || !Number.isInteger(s.player.x) || !Number.isInteger(s.player.y) || s.player.x < 0 || s.player.x >= 6 || s.player.y < 0 || s.player.y >= 6) return null;
    if (!Array.isArray(s.shards) || s.shards.length !== 4 || !Array.isArray(s.relays) || s.relays.length !== 3) return null;
    if (!Array.isArray(s.hazards) || s.hazards.length !== 4) return null;
    if (!s.exit || s.exit.x !== 5 || s.exit.y !== 5) return null;
    const canonical = createSealedState(7331);
    const shards = s.shards as SealedShard[];
    if (shards.some((x, i) => !Number.isInteger(x.x) || !Number.isInteger(x.y) || x.x < 0 || x.x >= 6 || x.y < 0 || x.y >= 6 || typeof x.collected !== "boolean" || x.x !== canonical.shards[i].x || x.y !== canonical.shards[i].y)) return null;
    const collected = shards.filter((x) => x.collected).length;
    const relays = s.relays as SealedRelay[];
    if (relays.some((x, i) => !Number.isInteger(x.x) || !Number.isInteger(x.y) || x.x < 0 || x.x >= 6 || x.y < 0 || x.y >= 6 || typeof x.channeled !== "boolean" || x.x !== canonical.relays[i].x || x.y !== canonical.relays[i].y)) return null;
    const channeled = relays.filter((x) => x.channeled).length;
    if (channeled > collected) return null;
    if (collected - channeled !== s.shardsHeld) return null;
    const hazards = s.hazards as SealedPoint[];
    if (hazards.some((x, i) => !Number.isInteger(x.x) || !Number.isInteger(x.y) || x.x < 0 || x.x >= 6 || x.y < 0 || x.y >= 6 || x.x !== canonical.hazards[i].x || x.y !== canonical.hazards[i].y)) return null;
    if (!Number.isInteger(s.score) || (s.score as number) < 0) return null;
    const atExit = s.player.x === 5 && s.player.y === 5;
    const allRelays = channeled === 3;
    if (s.status === "won" && (!allRelays || !atExit || (s.stability as number) <= 0 || (s.turn as number) > 26)) return null;
    if (s.status === "lost" && !((s.stability as number) <= 0 || (s.turn as number) > 26)) return null;
    if (s.status === "playing" && ((s.stability as number) <= 0 || (s.turn as number) > 26 || (allRelays && atExit))) return null;
    return s as SealedState;
  } catch {
    return null;
  }
}
