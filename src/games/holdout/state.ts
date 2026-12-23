/**
 * Signal Vault (holdout lane) — pure tactical state machine.
 *
 * No DOM, Three.js, timing, or other ambient state is referenced here. Every
 * operation returns a fresh state (or the original state for an invalid
 * action), so callers can safely use this module for saves, replays, tests and
 * deterministic headless simulation.
 */

export const HOLDOUT_GRID_SIZE = 5;
export const HOLDOUT_MAX_TURNS = 12;
export const HOLDOUT_START_HEALTH = 100;
export const HOLDOUT_START_ACTION_POINTS = 2;
export const HOLDOUT_RELAY_COUNT = 3;
export const HOLDOUT_ENEMY_COUNT = 3;
export const HOLDOUT_ENEMY_HP = 2;
export const HOLDOUT_STRIKE_DAMAGE = 2;
export const HOLDOUT_ENEMY_DAMAGE = 12;
export const HOLDOUT_CAPTURE_SCORE = 100;
export const HOLDOUT_KILL_SCORE = 25;

export type HoldoutStatus = "playing" | "won" | "lost";

export interface HoldoutPosition {
  x: number;
  y: number;
}

export interface HoldoutRelay extends HoldoutPosition {
  id: string;
  captured: boolean;
}

export interface HoldoutEnemy extends HoldoutPosition {
  id: string;
  hp: number;
  active: boolean;
}

export type HoldoutAction =
  | { type: "move"; x: number; y: number }
  | { type: "capture" }
  | { type: "strike"; enemyId: string }
  | { type: "endTurn" }
  | { type: "restart" };

export interface HoldoutState {
  status: HoldoutStatus;
  seed: number;
  turn: number;
  maxTurns: number;
  health: number;
  actionPoints: number;
  player: HoldoutPosition;
  relays: HoldoutRelay[];
  enemies: HoldoutEnemy[];
  score: number;
  events: string[];
}

function normalizeSeed(seed: number): number {
  if (!Number.isFinite(seed)) return 1;
  return Math.trunc(seed) >>> 0;
}

/** Small deterministic PRNG; kept local so this module has zero dependencies. */
function mulberry32(seed: number): () => number {
  let value = seed >>> 0;
  return () => {
    value = (value + 0x6d2b79f5) | 0;
    let mixed = Math.imul(value ^ (value >>> 15), 1 | value);
    mixed = (mixed + Math.imul(mixed ^ (mixed >>> 7), 61 | mixed)) ^ mixed;
    return ((mixed ^ (mixed >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffled<T>(items: readonly T[], random: () => number): T[] {
  const copy = [...items];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function samePosition(a: HoldoutPosition, b: HoldoutPosition): boolean {
  return a.x === b.x && a.y === b.y;
}

function inGrid(x: number, y: number): boolean {
  return (
    Number.isInteger(x) &&
    Number.isInteger(y) &&
    x >= 0 &&
    x < HOLDOUT_GRID_SIZE &&
    y >= 0 &&
    y < HOLDOUT_GRID_SIZE
  );
}

function manhattan(a: HoldoutPosition, b: HoldoutPosition): number {
  return Math.abs(a.x - b.x) + Math.abs(a.y - b.y);
}

function appendEvents(state: HoldoutState, additions: readonly string[]): string[] {
  return [...state.events, ...additions];
}

/**
 * Creates a deterministic initial Signal Vault position for a seed. Spawn
 * cells are distinct, every relay is reachable, and every enemy starts off
 * the left-most column so the player always has a legal adjacent approach.
 */
export function createHoldoutState(seed = 1): HoldoutState {
  const normalizedSeed = normalizeSeed(seed);
  const random = mulberry32(normalizedSeed ^ 0x9e3779b9);

  const allCells: HoldoutPosition[] = [];
  for (let y = 0; y < HOLDOUT_GRID_SIZE; y += 1) {
    for (let x = 0; x < HOLDOUT_GRID_SIZE; x += 1) {
      allCells.push({ x, y });
    }
  }

  const playerCandidates: HoldoutPosition[] = [
    { x: 0, y: 1 },
    { x: 0, y: 2 },
    { x: 0, y: 3 },
    { x: 1, y: 2 },
  ];
  const player = shuffled(playerCandidates, random)[0];

  const relayCells = shuffled(
    allCells.filter((cell) => !samePosition(cell, player)),
    random,
  ).slice(0, HOLDOUT_RELAY_COUNT);
  const relays: HoldoutRelay[] = relayCells.map((cell, index) => ({
    id: `relay-${index + 1}`,
    x: cell.x,
    y: cell.y,
    captured: false,
  }));

  const enemyCells = shuffled(
    allCells.filter(
      (cell) =>
        cell.x >= 1 &&
        !samePosition(cell, player) &&
        !relayCells.some((relay) => samePosition(relay, cell)),
    ),
    random,
  ).slice(0, HOLDOUT_ENEMY_COUNT);
  const enemies: HoldoutEnemy[] = enemyCells.map((cell, index) => ({
    id: `enemy-${index + 1}`,
    x: cell.x,
    y: cell.y,
    hp: HOLDOUT_ENEMY_HP,
    active: true,
  }));

  return {
    status: "playing",
    seed: normalizedSeed,
    turn: 1,
    maxTurns: HOLDOUT_MAX_TURNS,
    health: HOLDOUT_START_HEALTH,
    actionPoints: HOLDOUT_START_ACTION_POINTS,
    player: { x: player.x, y: player.y },
    relays,
    enemies,
    score: 0,
    events: [],
  };
}

function moveAction(
  state: HoldoutState,
  action: Extract<HoldoutAction, { type: "move" }>,
): HoldoutState {
  if (state.actionPoints <= 0) return state;
  if (!inGrid(action.x, action.y)) return state;
  const destination = { x: action.x, y: action.y };
  if (manhattan(state.player, destination) !== 1) return state;

  return {
    ...state,
    player: destination,
    actionPoints: state.actionPoints - 1,
    events: appendEvents(state, [
      `Turn ${state.turn}: moved to (${destination.x}, ${destination.y}).`,
    ]),
  };
}

function captureAction(state: HoldoutState): HoldoutState {
  if (state.actionPoints <= 0) return state;

  const relayIndex = state.relays.findIndex(
    (relay) =>
      !relay.captured && relay.x === state.player.x && relay.y === state.player.y,
  );
  if (relayIndex < 0) return state;

  const relays = state.relays.map((relay, index) =>
    index === relayIndex ? { ...relay, captured: true } : relay,
  );
  const capturedCount = relays.filter((relay) => relay.captured).length;
  const won = capturedCount >= HOLDOUT_RELAY_COUNT;
  const relayId = relays[relayIndex].id;

  return {
    ...state,
    relays,
    actionPoints: state.actionPoints - 1,
    score: state.score + HOLDOUT_CAPTURE_SCORE,
    status: won ? "won" : "playing",
    events: appendEvents(state, [
      won
        ? `Turn ${state.turn}: ${relayId} captured — all relays secured, Signal Vault won.`
        : `Turn ${state.turn}: ${relayId} captured (${capturedCount}/${HOLDOUT_RELAY_COUNT}).`,
    ]),
  };
}

function strikeAction(
  state: HoldoutState,
  action: Extract<HoldoutAction, { type: "strike" }>,
): HoldoutState {
  if (state.actionPoints <= 0) return state;

  const enemyIndex = state.enemies.findIndex(
    (enemy) => enemy.id === action.enemyId,
  );
  if (enemyIndex < 0) return state;

  const target = state.enemies[enemyIndex];
  if (!target.active || manhattan(state.player, target) !== 1) return state;

  const hp = Math.max(0, target.hp - HOLDOUT_STRIKE_DAMAGE);
  const killed = hp <= 0;
  const enemies = state.enemies.map((enemy, index) =>
    index === enemyIndex ? { ...enemy, hp, active: !killed } : enemy,
  );

  return {
    ...state,
    enemies,
    actionPoints: state.actionPoints - 1,
    score: state.score + (killed ? HOLDOUT_KILL_SCORE : 0),
    events: appendEvents(state, [
      killed
        ? `Turn ${state.turn}: ${target.id} neutralized.`
        : `Turn ${state.turn}: struck ${target.id} (${hp} HP remaining).`,
    ]),
  };
}

function candidateSteps(
  enemy: HoldoutEnemy,
  player: HoldoutPosition,
): HoldoutPosition[] {
  const dx = Math.sign(player.x - enemy.x);
  const dy = Math.sign(player.y - enemy.y);
  const horizontal =
    dx === 0 ? null : { x: enemy.x + dx, y: enemy.y };
  const vertical =
    dy === 0 ? null : { x: enemy.x, y: enemy.y + dy };

  if (horizontal && vertical) {
    return Math.abs(player.x - enemy.x) >= Math.abs(player.y - enemy.y)
      ? [horizontal, vertical]
      : [vertical, horizontal];
  }
  if (horizontal) return [horizontal];
  if (vertical) return [vertical];
  return [];
}

function endTurnAction(state: HoldoutState): HoldoutState {
  const nextTurn = state.turn + 1;
  const enemies = state.enemies.map((enemy) => ({ ...enemy }));
  const events = appendEvents(state, [`Turn ${state.turn} ended.`]);
  let health = state.health;

  for (let index = 0; index < enemies.length; index += 1) {
    const enemy = enemies[index];
    if (!enemy.active || health <= 0) continue;

    const distance = manhattan(enemy, state.player);
    if (distance <= 1) {
      health = Math.max(0, health - HOLDOUT_ENEMY_DAMAGE);
      events.push(
        `Enemy ${enemy.id} attacked for ${HOLDOUT_ENEMY_DAMAGE} damage.`,
      );
      continue;
    }

    const blockedByAlly = (cell: HoldoutPosition): boolean =>
      enemies.some(
        (other, otherIndex) =>
          otherIndex !== index &&
          other.active &&
          other.x === cell.x &&
          other.y === cell.y,
      );
    const destination = candidateSteps(enemy, state.player).find(
      (cell) =>
        inGrid(cell.x, cell.y) &&
        !samePosition(cell, state.player) &&
        !blockedByAlly(cell),
    );

    if (destination) {
      enemy.x = destination.x;
      enemy.y = destination.y;
      events.push(
        `Enemy ${enemy.id} advanced to (${destination.x}, ${destination.y}).`,
      );
    }
  }

  const lost = health <= 0 || nextTurn > state.maxTurns;
  if (lost) {
    events.push(
      health <= 0
        ? `Turn ${nextTurn}: operator health depleted — Signal Vault lost.`
        : `Turn ${nextTurn}: turn limit exceeded — Signal Vault lost.`,
    );
  }

  return {
    ...state,
    status: lost ? "lost" : state.status,
    turn: nextTurn,
    actionPoints: HOLDOUT_START_ACTION_POINTS,
    health,
    enemies,
    events,
  };
}

/**
 * Applies one player command. Invalid, unaffordable or post-game commands are
 * rejected by returning the exact input state; valid commands return a fresh
 * state and never mutate the input.
 */
export function applyHoldoutAction(
  state: HoldoutState,
  action: HoldoutAction,
): HoldoutState {
  if (action.type === "restart") return createHoldoutState(state.seed);
  if (state.status !== "playing") return state;

  switch (action.type) {
    case "move":
      return moveAction(state, action);
    case "capture":
      return captureAction(state);
    case "strike":
      return strikeAction(state, action);
    case "endTurn":
      return endTurnAction(state);
    default:
      return state;
  }
}

/** JSON-safe, lossless persistence for the complete Signal Vault state. */
export function serializeHoldout(state: HoldoutState): string {
  return JSON.stringify(state);
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function isCoordinate(value: unknown): value is number {
  return (
    typeof value === "number" &&
    Number.isInteger(value) &&
    value >= 0 &&
    value < HOLDOUT_GRID_SIZE
  );
}

function invalid(path: string, detail: string): never {
  throw new Error(`Invalid Signal Vault state at ${path}: ${detail}`);
}

/**
 * Parses and validates serialized state into a fresh object graph. Unknown or
 * malformed payloads fail closed with a descriptive error.
 */
export function deserializeHoldout(serialized: string): HoldoutState {
  if (typeof serialized !== "string") {
    invalid("$", "payload must be a JSON string");
  }

  let parsed: unknown;
  try {
    parsed = JSON.parse(serialized);
  } catch (error) {
    invalid("$", `malformed JSON (${error instanceof Error ? error.message : "parse error"})`);
  }
  if (!isRecord(parsed)) invalid("$", "root must be an object");

  const status = parsed.status;
  if (status !== "playing" && status !== "won" && status !== "lost") {
    invalid("status", "expected playing, won, or lost");
  }

  const seed = parsed.seed;
  if (typeof seed !== "number" || !Number.isFinite(seed)) {
    invalid("seed", "expected a finite number");
  }

  const turn = parsed.turn;
  const maxTurns = parsed.maxTurns;
  if (maxTurns !== HOLDOUT_MAX_TURNS) {
    invalid("maxTurns", `expected fixed ${HOLDOUT_MAX_TURNS}`);
  }
  if (
    typeof turn !== "number" ||
    !Number.isInteger(turn) ||
    turn < 1 ||
    turn > HOLDOUT_MAX_TURNS + 1
  ) {
    invalid("turn", `expected an integer in 1..${HOLDOUT_MAX_TURNS + 1}`);
  }

  const health = parsed.health;
  if (
    typeof health !== "number" ||
    !Number.isFinite(health) ||
    health < 0 ||
    health > HOLDOUT_START_HEALTH
  ) {
    invalid("health", `expected a finite number in 0..${HOLDOUT_START_HEALTH}`);
  }

  const actionPoints = parsed.actionPoints;
  if (
    typeof actionPoints !== "number" ||
    !Number.isInteger(actionPoints) ||
    actionPoints < 0 ||
    actionPoints > HOLDOUT_START_ACTION_POINTS
  ) {
    invalid("actionPoints", `expected an integer in 0..${HOLDOUT_START_ACTION_POINTS}`);
  }

  const score = parsed.score;
  if (typeof score !== "number" || !Number.isFinite(score) || score < 0) {
    invalid("score", "expected a non-negative finite number");
  }

  const rawPlayer = parsed.player;
  if (!isRecord(rawPlayer)) invalid("player", "expected an object");
  if (!isCoordinate(rawPlayer.x) || !isCoordinate(rawPlayer.y)) {
    invalid("player", "expected grid coordinates in 0..4");
  }

  const rawRelays = parsed.relays;
  if (!Array.isArray(rawRelays) || rawRelays.length !== HOLDOUT_RELAY_COUNT) {
    invalid("relays", `expected exactly ${HOLDOUT_RELAY_COUNT} relays`);
  }
  const relays: HoldoutRelay[] = rawRelays.map((rawRelay, index) => {
    const path = `relays[${index}]`;
    if (!isRecord(rawRelay)) invalid(path, "expected an object");
    if (typeof rawRelay.id !== "string" || rawRelay.id.length === 0) {
      invalid(`${path}.id`, "expected a non-empty string");
    }
    if (!isCoordinate(rawRelay.x) || !isCoordinate(rawRelay.y)) {
      invalid(path, "expected grid coordinates in 0..4");
    }
    if (typeof rawRelay.captured !== "boolean") {
      invalid(`${path}.captured`, "expected a boolean");
    }
    return {
      id: rawRelay.id,
      x: rawRelay.x,
      y: rawRelay.y,
      captured: rawRelay.captured,
    };
  });
  if (new Set(relays.map((relay) => relay.id)).size !== HOLDOUT_RELAY_COUNT) {
    invalid("relays", "relay ids must be unique");
  }
  if (new Set(relays.map((relay) => `${relay.x},${relay.y}`)).size !== HOLDOUT_RELAY_COUNT) {
    invalid("relays", "relay positions must be unique");
  }

  const rawEnemies = parsed.enemies;
  if (!Array.isArray(rawEnemies) || rawEnemies.length !== HOLDOUT_ENEMY_COUNT) {
    invalid("enemies", `expected exactly ${HOLDOUT_ENEMY_COUNT} enemies`);
  }
  const enemies: HoldoutEnemy[] = rawEnemies.map((rawEnemy, index) => {
    const path = `enemies[${index}]`;
    if (!isRecord(rawEnemy)) invalid(path, "expected an object");
    if (typeof rawEnemy.id !== "string" || rawEnemy.id.length === 0) {
      invalid(`${path}.id`, "expected a non-empty string");
    }
    if (!isCoordinate(rawEnemy.x) || !isCoordinate(rawEnemy.y)) {
      invalid(path, "expected grid coordinates in 0..4");
    }
    if (
      typeof rawEnemy.hp !== "number" ||
      !Number.isFinite(rawEnemy.hp) ||
      rawEnemy.hp < 0
    ) {
      invalid(`${path}.hp`, "expected a finite number >= 0");
    }
    if (typeof rawEnemy.active !== "boolean") {
      invalid(`${path}.active`, "expected a boolean");
    }
    if (rawEnemy.active && rawEnemy.hp <= 0) {
      invalid(`${path}.hp`, "an active enemy must have positive hp");
    }
    if (!rawEnemy.active && rawEnemy.hp !== 0) {
      invalid(`${path}.hp`, "an inactive enemy must have zero hp");
    }
    return {
      id: rawEnemy.id,
      x: rawEnemy.x,
      y: rawEnemy.y,
      hp: rawEnemy.hp,
      active: rawEnemy.active,
    };
  });
  if (new Set(enemies.map((enemy) => enemy.id)).size !== HOLDOUT_ENEMY_COUNT) {
    invalid("enemies", "enemy ids must be unique");
  }
  const activeEnemyCells = enemies
    .filter((enemy) => enemy.active)
    .map((enemy) => `${enemy.x},${enemy.y}`);
  if (new Set(activeEnemyCells).size !== activeEnemyCells.length) {
    invalid("enemies", "active enemy positions must be unique");
  }

  const rawEvents = parsed.events;
  if (
    !Array.isArray(rawEvents) ||
    !rawEvents.every((event): event is string => typeof event === "string")
  ) {
    invalid("events", "expected an array of strings");
  }

  const capturedCount = relays.filter((relay) => relay.captured).length;
  const lostByHealth = health <= 0;
  const lostByTurns = turn > maxTurns;
  if (status === "won") {
    if (capturedCount !== HOLDOUT_RELAY_COUNT || lostByHealth || lostByTurns) {
      invalid("status", "won requires all relays captured while alive within the turn limit");
    }
  } else if (status === "lost") {
    if (!lostByHealth && !lostByTurns) {
      invalid("status", "lost requires health <= 0 or turn > maxTurns");
    }
  } else if (
    capturedCount === HOLDOUT_RELAY_COUNT ||
    lostByHealth ||
    lostByTurns
  ) {
    invalid("status", "playing state is inconsistent with capture/health/turn invariants");
  }
  const expectedScore =
    capturedCount * HOLDOUT_CAPTURE_SCORE +
    (HOLDOUT_ENEMY_COUNT - enemies.filter((enemy) => enemy.active).length) * HOLDOUT_KILL_SCORE;
  if (score !== expectedScore) {
    invalid("score", `expected deterministic score ${expectedScore}`);
  }

  return {
    status,
    seed,
    turn,
    maxTurns,
    health,
    actionPoints,
    player: { x: rawPlayer.x, y: rawPlayer.y },
    relays,
    enemies,
    score,
    events: [...rawEvents],
  };
}
