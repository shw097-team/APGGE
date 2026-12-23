export const BREAKWATER_TOTAL_BREAKERS = 3;
export const BREAKWATER_INITIAL_TIME = 300;

export type BreakwaterStatus = "playing" | "won" | "lost";
export type BreakwaterBreakers = [boolean, boolean, boolean];

export type BreakwaterAction =
  | { type: "collectCell"; index?: number }
  | { type: "repairBreaker"; index: number }
  | { type: "reachExtraction" }
  | { type: "damage"; amount: number }
  | { type: "heal"; amount: number }
  | { type: "tick"; seconds: number }
  | { type: "restart" };

export interface BreakwaterState {
  status: BreakwaterStatus;
  stability: number;
  timeRemaining: number;
  cells: number;
  collectedCells: BreakwaterBreakers;
  breakers: BreakwaterBreakers;
  gateOpen: boolean;
  score: number;
  steps: number;
  seed: number;
  events: string[];
}

function normalizeSeed(seed: number): number {
  return Number.isFinite(seed) ? Math.trunc(seed) : 1;
}

function cloneState(state: BreakwaterState): BreakwaterState {
  return {
    status: state.status,
    stability: state.stability,
    timeRemaining: state.timeRemaining,
    cells: state.cells,
    collectedCells: [state.collectedCells[0], state.collectedCells[1], state.collectedCells[2]],
    breakers: [state.breakers[0], state.breakers[1], state.breakers[2]],
    gateOpen: state.gateOpen,
    score: state.score,
    steps: state.steps,
    seed: state.seed,
    events: [...state.events]
  };
}

function positiveAmount(value: number): number {
  return Number.isFinite(value) && value > 0 ? value : 0;
}

export function createBreakwaterState(seed = 1): BreakwaterState {
  return {
    status: "playing",
    stability: 100,
    timeRemaining: BREAKWATER_INITIAL_TIME,
    cells: 0,
    collectedCells: [false, false, false],
    breakers: [false, false, false],
    gateOpen: false,
    score: 0,
    steps: 0,
    seed: normalizeSeed(seed),
    events: []
  };
}

export function applyBreakwaterAction(
  state: BreakwaterState,
  action: BreakwaterAction
): BreakwaterState {
  if (action.type === "restart") {
    return createBreakwaterState(state.seed);
  }

  // A finished run is immutable until an explicit restart.
  if (state.status !== "playing") {
    return cloneState(state);
  }

  switch (action.type) {
    case "collectCell": {
      if (state.cells >= BREAKWATER_TOTAL_BREAKERS) {
        return cloneState(state);
      }
      const requested = action.index;
      const index =
        requested === undefined
          ? state.collectedCells.findIndex((value) => !value)
          : Math.trunc(requested);
      if (
        !Number.isInteger(index) ||
        index < 0 ||
        index >= BREAKWATER_TOTAL_BREAKERS ||
        state.collectedCells[index]
      ) {
        return cloneState(state);
      }
      const collectedCells: BreakwaterBreakers = [
        state.collectedCells[0],
        state.collectedCells[1],
        state.collectedCells[2]
      ];
      collectedCells[index as 0 | 1 | 2] = true;
      return {
        ...cloneState(state),
        cells: state.cells + 1,
        collectedCells,
        score: state.score + 10,
        steps: state.steps + 1,
        events: [...state.events, `cell-collected:${index}`]
      };
    }

    case "repairBreaker": {
      const index = action.index;
      if (
        !Number.isInteger(index) ||
        index < 0 ||
        index >= BREAKWATER_TOTAL_BREAKERS ||
        state.cells <= 0 ||
        state.breakers[index]
      ) {
        return cloneState(state);
      }

      const breakers: BreakwaterBreakers = [
        state.breakers[0],
        state.breakers[1],
        state.breakers[2]
      ];
      breakers[index as 0 | 1 | 2] = true;
      const gateOpen = breakers.every(Boolean);
      const events = [...state.events, `breaker-repaired:${index}`];
      if (gateOpen && !state.gateOpen) {
        events.push("gate-opened");
      }

      return {
        ...cloneState(state),
        cells: state.cells - 1,
        breakers,
        gateOpen,
        score: state.score + 100,
        steps: state.steps + 1,
        events
      };
    }

    case "reachExtraction": {
      if (!state.gateOpen) {
        return cloneState(state);
      }
      return {
        ...cloneState(state),
        status: "won",
        score: state.score + 500,
        steps: state.steps + 1,
        events: [...state.events, "extraction-reached"]
      };
    }

    case "damage": {
      const amount = positiveAmount(action.amount);
      if (amount === 0) {
        return cloneState(state);
      }
      const stability = Math.max(0, state.stability - amount);
      const lost = stability <= 0;
      const events = [...state.events, `damaged:${amount}`];
      if (lost) {
        events.push("stability-depleted");
      }
      return {
        ...cloneState(state),
        status: lost ? "lost" : state.status,
        stability,
        steps: state.steps + 1,
        events
      };
    }

    case "heal": {
      const amount = positiveAmount(action.amount);
      if (amount === 0 || state.stability >= 100) {
        return cloneState(state);
      }
      return {
        ...cloneState(state),
        stability: Math.min(100, state.stability + amount),
        steps: state.steps + 1,
        events: [...state.events, `healed:${amount}`]
      };
    }

    case "tick": {
      const seconds = positiveAmount(action.seconds);
      if (seconds === 0) {
        return cloneState(state);
      }
      const timeRemaining = Math.max(0, state.timeRemaining - seconds);
      const lost = timeRemaining <= 0;
      const events = [...state.events, `ticked:${seconds}`];
      if (lost) {
        events.push("time-expired");
      }
      return {
        ...cloneState(state),
        status: lost ? "lost" : state.status,
        timeRemaining,
        steps: state.steps + 1,
        events
      };
    }

    default:
      return cloneState(state);
  }
}

export function serializeBreakwater(state: BreakwaterState): string {
  return JSON.stringify(cloneState(state));
}

export function deserializeBreakwater(serialized: string): BreakwaterState {
  if (typeof serialized !== "string") {
    throw new TypeError("Breakwater state must be a JSON string");
  }

  const parsed: unknown = JSON.parse(serialized);
  if (typeof parsed !== "object" || parsed === null || Array.isArray(parsed)) {
    throw new TypeError("Invalid Breakwater state payload");
  }

  const candidate = parsed as Record<string, unknown>;
  const validStatus =
    candidate.status === "playing" ||
    candidate.status === "won" ||
    candidate.status === "lost";
  const validBreakers =
    Array.isArray(candidate.breakers) &&
    candidate.breakers.length === BREAKWATER_TOTAL_BREAKERS &&
    candidate.breakers.every((value) => typeof value === "boolean");
  const validEvents =
    Array.isArray(candidate.events) &&
    candidate.events.every((value) => typeof value === "string");
  const validCollected =
    Array.isArray(candidate.collectedCells) &&
    candidate.collectedCells.length === BREAKWATER_TOTAL_BREAKERS &&
    candidate.collectedCells.every((value) => typeof value === "boolean");
  const numericFields = [
    "stability",
    "timeRemaining",
    "cells",
    "score",
    "steps",
    "seed"
  ] as const;

  if (
    !validStatus ||
    !validBreakers ||
    !validCollected ||
    !validEvents ||
    typeof candidate.gateOpen !== "boolean" ||
    !numericFields.every(
      (field) =>
        typeof candidate[field] === "number" &&
        Number.isFinite(candidate[field] as number)
    )
  ) {
    throw new TypeError("Invalid Breakwater state payload");
  }

  const breakers = candidate.breakers as boolean[];
  const collectedCells = candidate.collectedCells as boolean[];
  const stability = candidate.stability as number;
  const timeRemaining = candidate.timeRemaining as number;
  const cells = candidate.cells as number;
  const score = candidate.score as number;
  const steps = candidate.steps as number;
  const seed = candidate.seed as number;
  const gateOpen = candidate.gateOpen;
  const status = candidate.status as BreakwaterStatus;
  const gateConsistent = gateOpen === breakers.every(Boolean);
  const collectedConsistent =
    collectedCells.filter(Boolean).length ===
    breakers.filter(Boolean).length + cells;
  const eventCollected = [false, false, false];
  let hasIndexedCellEvent = false;
  for (const event of candidate.events as string[]) {
    const match = /^cell-collected:([0-2])$/.exec(event);
    if (match) {
      hasIndexedCellEvent = true;
      eventCollected[Number(match[1])] = true;
    }
  }
  const eventProvenanceConsistent =
    !hasIndexedCellEvent ||
    eventCollected.every((value, index) => value === collectedCells[index]);
  const statusConsistent =
    (status === "playing" && stability > 0 && timeRemaining > 0) ||
    (status === "won" && gateOpen && stability > 0 && timeRemaining > 0) ||
    (status === "lost" && (stability <= 0 || timeRemaining <= 0));

  if (
    stability < 0 ||
    stability > 100 ||
    timeRemaining < 0 ||
    !Number.isInteger(cells) ||
    cells < 0 ||
    cells > BREAKWATER_TOTAL_BREAKERS ||
    score < 0 ||
    !Number.isInteger(steps) ||
    steps < 0 ||
    !Number.isFinite(seed) ||
    !gateConsistent ||
    !collectedConsistent ||
    !eventProvenanceConsistent ||
    !statusConsistent
  ) {
    throw new TypeError("Invalid Breakwater state payload: semantic invariant failed");
  }

  return {
    status,
    stability,
    timeRemaining,
    cells,
    collectedCells: [
      collectedCells[0],
      collectedCells[1],
      collectedCells[2]
    ],
    breakers: [
      breakers[0],
      breakers[1],
      breakers[2]
    ],
    gateOpen,
    score,
    steps,
    seed,
    events: [...(candidate.events as string[])]
  };
}
