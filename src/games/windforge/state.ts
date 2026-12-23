/**
 * Windforge Ember Line — deterministic, DOM-free game state machine.
 *
 * The module is intentionally pure: every action returns a new state (or the
 * same state for a no-op), never mutates its input, and uses only seeded
 * arithmetic. This keeps the gameplay layer reproducible in unit tests,
 * browser sessions, save files and QA tooling.
 */

export type WindforgeStatus = "playing" | "won" | "lost";

export interface WindforgeOre {
  id: string;
  x: number;
  z: number;
  collected: boolean;
}

export interface WindforgeEnemy {
  id: string;
  x: number;
  z: number;
  hp: number;
  active: boolean;
}

export interface WindforgeState {
  status: WindforgeStatus;
  seed: number;
  player: { x: number; z: number };
  energy: number;
  coreIntegrity: number;
  wave: number;
  wavesCleared: number;
  maxWaves: number;
  elapsed: number;
  spawnCooldown: number;
  ore: WindforgeOre[];
  enemies: WindforgeEnemy[];
  score: number;
  events: string[];
}

export type WindforgeAction =
  | { type: "move"; dx: number; dz: number }
  | { type: "collect" }
  | { type: "repair" }
  | { type: "pulse" }
  | { type: "tick"; seconds: number }
  | { type: "restart" };

export const WINDFORGE_ARENA_HALF = 18;
export const WINDFORGE_COLLECT_RANGE = 1.8;
export const WINDFORGE_PULSE_RANGE = 9;
export const WINDFORGE_MAX_WAVES = 3;

export const WINDFORGE_ORE_COUNT = 12;
const CORE_X = 0;
const CORE_Z = 0;
const CORE_MAX_INTEGRITY = 100;
const INITIAL_SPAWN_COOLDOWN = 2;
const WAVE_DELAY = 1.5;
const REPAIR_AMOUNT = 26;
const ENEMY_ATTACK_RANGE = 1.8;
const MAX_EVENTS = 32;

const clamp = (value: number, min: number, max: number): number =>
  Math.min(max, Math.max(min, value));

/** Normalize floating point arithmetic and eliminate negative zero. */
const clean = (value: number): number => {
  const rounded = Math.round(value * 1_000_000) / 1_000_000;
  return Object.is(rounded, -0) ? 0 : rounded;
};

/** Small, fast, fully deterministic PRNG (mulberry32). */
function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function normalizeSeed(seed: number): number {
  return Number.isFinite(seed) ? Math.trunc(seed) : 1;
}

function appendEvents(existing: string[], additions: string[]): string[] {
  if (additions.length === 0) return [...existing];
  return [...existing, ...additions].slice(-MAX_EVENTS);
}

function makeOre(seed: number): WindforgeOre[] {
  const rng = mulberry32(seed ^ 0xa511e9b3);
  const ore: WindforgeOre[] = [];
  for (let i = 0; i < WINDFORGE_ORE_COUNT; i++) {
    // Stratified angles keep the field distributed while leaving the exact
    // layout seed-dependent and reproducible.
    const angle = (i / WINDFORGE_ORE_COUNT) * Math.PI * 2 + rng() * 0.34;
    // Keep the ore ring inside pulse-support distance of the core. This makes
    // every defensible position reachable by the player without abandoning
    // the core, and keeps the 9-unit pulse mechanic meaningful.
    const radius = 3.8 + rng() * 2.7;
    ore.push({
      id: `ore-${i + 1}`,
      x: clean(clamp(Math.cos(angle) * radius, -WINDFORGE_ARENA_HALF + 1, WINDFORGE_ARENA_HALF - 1)),
      z: clean(clamp(Math.sin(angle) * radius, -WINDFORGE_ARENA_HALF + 1, WINDFORGE_ARENA_HALF - 1)),
      collected: false
    });
  }
  return ore;
}

function makeSpawn(seed: number, wave: number, index: number): WindforgeEnemy {
  const rng = mulberry32((seed ^ Math.imul(wave + 17, 0x9e3779b1) ^ Math.imul(index + 1, 0x85ebca6b)) >>> 0);
  const angle = rng() * Math.PI * 2;
  const radius = 12.2 + rng() * 1.5;
  return {
    id: `enemy-${wave}-${index}`,
    x: clean(Math.cos(angle) * radius),
    z: clean(Math.sin(angle) * radius),
    hp: wave,
    active: true
  };
}

/**
 * Create the initial playable state. `seed` controls ore placement and enemy
 * spawn angles; calling with the same seed always yields an identical state.
 */
export function createWindforgeState(seed = 1): WindforgeState {
  const normalizedSeed = normalizeSeed(seed);
  return {
    status: "playing",
    seed: normalizedSeed,
    player: { x: 0, z: -3.5 },
    energy: 0,
    coreIntegrity: CORE_MAX_INTEGRITY,
    wave: 1,
    wavesCleared: 0,
    maxWaves: WINDFORGE_MAX_WAVES,
    elapsed: 0,
    spawnCooldown: INITIAL_SPAWN_COOLDOWN,
    ore: makeOre(normalizedSeed),
    enemies: [],
    score: 0,
    events: []
  };
}

function handleMove(state: WindforgeState, dx: number, dz: number): WindforgeState {
  if (state.status !== "playing") return state;
  const safeDx = Number.isFinite(dx) ? dx : 0;
  const safeDz = Number.isFinite(dz) ? dz : 0;
  if (safeDx === 0 && safeDz === 0) return state;

  const x = clean(clamp(state.player.x + safeDx, -WINDFORGE_ARENA_HALF, WINDFORGE_ARENA_HALF));
  const z = clean(clamp(state.player.z + safeDz, -WINDFORGE_ARENA_HALF, WINDFORGE_ARENA_HALF));
  if (x === state.player.x && z === state.player.z) return state;
  return { ...state, player: { x, z } };
}

function handleCollect(state: WindforgeState): WindforgeState {
  if (state.status !== "playing") return state;

  let closestIndex = -1;
  let closestDistance = Infinity;
  for (let i = 0; i < state.ore.length; i++) {
    const ore = state.ore[i];
    if (ore.collected) continue;
    const distance = Math.hypot(ore.x - state.player.x, ore.z - state.player.z);
    if (distance < WINDFORGE_COLLECT_RANGE && distance < closestDistance) {
      closestDistance = distance;
      closestIndex = i;
    }
  }
  if (closestIndex < 0) return state;

  const ore = state.ore[closestIndex];
  const nextOre = state.ore.map((entry, index) =>
    index === closestIndex ? { ...entry, collected: true } : { ...entry }
  );
  return {
    ...state,
    ore: nextOre,
    energy: state.energy + 1,
    score: state.score + 10,
    events: appendEvents(state.events, [`ore:${ore.id}:collected`])
  };
}

function handleRepair(state: WindforgeState): WindforgeState {
  if (state.status !== "playing") return state;
  if (state.energy < 1 || state.coreIntegrity >= CORE_MAX_INTEGRITY) return state;

  return {
    ...state,
    energy: state.energy - 1,
    coreIntegrity: clean(Math.min(CORE_MAX_INTEGRITY, state.coreIntegrity + REPAIR_AMOUNT)),
    events: appendEvents(state.events, ["repair:core"])
  };
}

function handlePulse(state: WindforgeState): WindforgeState {
  if (state.status !== "playing" || state.energy < 1) return state;

  let targetIndex = -1;
  let targetDistance = Infinity;
  for (let i = 0; i < state.enemies.length; i++) {
    const enemy = state.enemies[i];
    if (!enemy.active) continue;
    const distance = Math.hypot(enemy.x - state.player.x, enemy.z - state.player.z);
    if (distance <= WINDFORGE_PULSE_RANGE && distance < targetDistance) {
      targetDistance = distance;
      targetIndex = i;
    }
  }
  // A pulse with no target in range is a harmless no-op; it does not burn
  // energy or create misleading feedback events.
  if (targetIndex < 0) return state;

  const target = state.enemies[targetIndex];
  const remainingHp = Math.max(0, target.hp - 1);
  const killed = remainingHp <= 0;
  const events = [`pulse:hit:${target.id}`];
  let score = state.score + 20;
  let wavesCleared = state.wavesCleared;
  let wave = state.wave;
  let spawnCooldown = state.spawnCooldown;
  let status: WindforgeStatus = "playing";

  const enemies = state.enemies.map((enemy, index) => {
    if (index !== targetIndex) return { ...enemy };
    return { ...enemy, hp: remainingHp, active: !killed };
  });

  if (killed) {
    events.push(`enemy:defeated:${target.id}`);
    score += 80 + 40 * wave;
    const remainingActive = enemies.some((enemy) => enemy.active);
    if (!remainingActive) {
      wavesCleared += 1;
      score += 150 * Math.max(1, wave);
      events.push(`wave:${wave}:cleared`);
      if (wavesCleared >= state.maxWaves) {
        status = "won";
        wave = state.maxWaves;
        spawnCooldown = 0;
        score += 1000;
        events.push("game:won");
      } else {
        wave = Math.min(state.maxWaves, wavesCleared + 1);
        spawnCooldown = WAVE_DELAY;
      }
    }
  }

  return {
    ...state,
    status,
    energy: state.energy - 1,
    enemies,
    wavesCleared,
    wave,
    spawnCooldown,
    score,
    events: appendEvents(state.events, events)
  };
}

function handleTick(state: WindforgeState, seconds: number): WindforgeState {
  if (state.status !== "playing") return state;
  if (!Number.isFinite(seconds) || seconds <= 0) return state;

  const dt = seconds;
  const elapsed = clean(state.elapsed + dt);
  let spawnCooldown = clean(Math.max(0, state.spawnCooldown - dt));
  const events: string[] = [];

  // Advance and resolve all active enemies. Damage is integrated against the
  // remaining time after movement reaches the core perimeter.
  let coreDamage = 0;
  let hasActiveEnemy = false;
  const enemies = state.enemies.map((enemy) => {
    if (!enemy.active) return { ...enemy };
    hasActiveEnemy = true;

    const next = { ...enemy };
    const distance = Math.hypot(next.x - CORE_X, next.z - CORE_Z);
    const speed = 1.2 + 0.15 * state.wave;
    const dps = 12 + 2 * state.wave;

    if (distance > ENEMY_ATTACK_RANGE) {
      const travelNeeded = distance - ENEMY_ATTACK_RANGE;
      const travelPossible = speed * dt;
      if (travelPossible < travelNeeded) {
        const scale = (distance - travelPossible) / distance;
        next.x = clean(next.x * scale);
        next.z = clean(next.z * scale);
      } else {
        const ux = next.x / distance;
        const uz = next.z / distance;
        next.x = clean(ux * ENEMY_ATTACK_RANGE);
        next.z = clean(uz * ENEMY_ATTACK_RANGE);
        const remainingTime = dt - travelNeeded / speed;
        if (remainingTime > 0) coreDamage += dps * remainingTime;
      }
    } else {
      coreDamage += dps * dt;
    }
    return next;
  });

  let coreIntegrity = state.coreIntegrity;
  if (coreDamage > 0) {
    coreIntegrity = clean(Math.max(0, coreIntegrity - coreDamage));
    events.push("core:hit");
    if (coreIntegrity <= 0) {
      coreIntegrity = 0;
      events.push("game:lost");
      return {
        ...state,
        status: "lost",
        elapsed,
        spawnCooldown,
        coreIntegrity,
        enemies,
        events: appendEvents(state.events, events)
      };
    }
  }

  let wave = state.wave;
  let wavesCleared = state.wavesCleared;
  let status: WindforgeStatus = "playing";

  if (!hasActiveEnemy) {
    if (wavesCleared >= state.maxWaves) {
      status = "won";
      events.push("game:won");
    } else if (spawnCooldown <= 0) {
      const nextWave = Math.min(state.maxWaves, wavesCleared + 1);
      wave = nextWave;
      enemies.push(makeSpawn(state.seed, nextWave, state.enemies.length + 1));
      spawnCooldown = WAVE_DELAY;
      events.push(`wave:${nextWave}:spawned`);
    }
  }

  return {
    ...state,
    status,
    elapsed,
    spawnCooldown,
    coreIntegrity,
    enemies,
    wave,
    wavesCleared,
    events: appendEvents(state.events, events)
  };
}

/**
 * Apply one gameplay action. The input state is never mutated. Invalid or
 * out-of-phase actions are treated as safe no-ops.
 */
export function applyWindforgeAction(state: WindforgeState, action: WindforgeAction): WindforgeState {
  switch (action.type) {
    case "move":
      return handleMove(state, action.dx, action.dz);
    case "collect":
      return handleCollect(state);
    case "repair":
      return handleRepair(state);
    case "pulse":
      return handlePulse(state);
    case "tick":
      return handleTick(state, action.seconds);
    case "restart":
      return createWindforgeState(state.seed);
    default:
      return state;
  }
}

/** Serialize a state to a deterministic JSON save string. */
export function serializeWindforge(state: WindforgeState): string {
  return JSON.stringify(state);
}

/** Deserialize and validate a Windforge save string. */
export function deserializeWindforge(serialized: string): WindforgeState {
  if (typeof serialized !== "string") {
    throw new TypeError("Windforge state must be a JSON string");
  }
  const parsed: unknown = JSON.parse(serialized);
  if (parsed === null || typeof parsed !== "object" || Array.isArray(parsed)) {
    throw new Error("Invalid Windforge save: expected a state object");
  }
  const candidate = parsed as Record<string, unknown>;
  const finite = (value: unknown): value is number =>
    typeof value === "number" && Number.isFinite(value);
  const record = (value: unknown): value is Record<string, unknown> =>
    value !== null && typeof value === "object" && !Array.isArray(value);
  const inArena = (value: unknown): value is number =>
    finite(value) && value >= -WINDFORGE_ARENA_HALF && value <= WINDFORGE_ARENA_HALF;
  if (
    (candidate.status !== "playing" && candidate.status !== "won" && candidate.status !== "lost") ||
    !finite(candidate.seed) ||
    !Number.isInteger(candidate.seed) ||
    !Number.isInteger(candidate.energy) ||
    (candidate.energy as number) < 0 ||
    (candidate.energy as number) > WINDFORGE_ORE_COUNT ||
    !finite(candidate.coreIntegrity) ||
    candidate.coreIntegrity < 0 ||
    candidate.coreIntegrity > 100 ||
    !Number.isInteger(candidate.wave) ||
    !Number.isInteger(candidate.wavesCleared) ||
    !Number.isInteger(candidate.maxWaves) ||
    candidate.maxWaves !== WINDFORGE_MAX_WAVES ||
    (candidate.wave as number) < 1 ||
    (candidate.wave as number) > (candidate.maxWaves as number) ||
    (candidate.wavesCleared as number) < 0 ||
    (candidate.wavesCleared as number) > (candidate.maxWaves as number) ||
    (candidate.wavesCleared as number) > (candidate.wave as number) ||
    !finite(candidate.elapsed) ||
    candidate.elapsed < 0 ||
    !finite(candidate.spawnCooldown) ||
    candidate.spawnCooldown < 0 ||
    !finite(candidate.score) ||
    candidate.score < 0 ||
    !record(candidate.player) ||
    !inArena(candidate.player.x) ||
    !inArena(candidate.player.z) ||
    !Array.isArray(candidate.ore) ||
    candidate.ore.length !== WINDFORGE_ORE_COUNT ||
    !Array.isArray(candidate.enemies) ||
    candidate.enemies.length > 64 ||
    !Array.isArray(candidate.events)
  ) {
    throw new Error("Invalid Windforge save: missing or malformed fields");
  }

  const ore: WindforgeOre[] = candidate.ore.map((entry, index) => {
    if (
      !record(entry) ||
      typeof entry.id !== "string" ||
      entry.id.length === 0 ||
      !inArena(entry.x) ||
      !inArena(entry.z) ||
      typeof entry.collected !== "boolean"
    ) {
      throw new Error(`Invalid Windforge save: malformed ore[${index}]`);
    }
    return { id: entry.id, x: entry.x, z: entry.z, collected: entry.collected };
  });
  if (new Set(ore.map((entry) => entry.id)).size !== ore.length) {
    throw new Error("Invalid Windforge save: duplicate ore ids");
  }
  const enemies: WindforgeEnemy[] = candidate.enemies.map((entry, index) => {
    if (
      !record(entry) ||
      typeof entry.id !== "string" ||
      entry.id.length === 0 ||
      !inArena(entry.x) ||
      !inArena(entry.z) ||
      !finite(entry.hp) ||
      entry.hp < 0 ||
      typeof entry.active !== "boolean"
    ) {
      throw new Error(`Invalid Windforge save: malformed enemies[${index}]`);
    }
    return { id: entry.id, x: entry.x, z: entry.z, hp: entry.hp, active: entry.active };
  });
  if (new Set(enemies.map((entry) => entry.id)).size !== enemies.length) {
    throw new Error("Invalid Windforge save: duplicate enemy ids");
  }
  const events = candidate.events.map((event, index) => {
    if (typeof event !== "string") {
      throw new Error(`Invalid Windforge save: malformed events[${index}]`);
    }
    return event;
  });

  const status = candidate.status as WindforgeStatus;
  const coreIntegrity = candidate.coreIntegrity as number;
  const wavesCleared = candidate.wavesCleared as number;
  const maxWaves = candidate.maxWaves as number;
  if (
    (status === "won" && wavesCleared < maxWaves) ||
    (status === "playing" && (coreIntegrity <= 0 || wavesCleared >= maxWaves)) ||
    (status === "lost" && coreIntegrity > 0)
  ) {
    throw new Error("Invalid Windforge save: status invariant failed");
  }

  return {
    status,
    seed: candidate.seed as number,
    player: { x: candidate.player.x as number, z: candidate.player.z as number },
    energy: candidate.energy as number,
    coreIntegrity,
    wave: candidate.wave as number,
    wavesCleared,
    maxWaves,
    elapsed: candidate.elapsed as number,
    spawnCooldown: candidate.spawnCooldown as number,
    ore,
    enemies,
    score: candidate.score as number,
    events
  };
}
