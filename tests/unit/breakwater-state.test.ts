import { describe, expect, it } from "vitest";
import {
  BREAKWATER_TOTAL_BREAKERS,
  applyBreakwaterAction,
  createBreakwaterState,
  deserializeBreakwater,
  serializeBreakwater
} from "../../src/games/breakwater/state";

describe("Breakwater Protocol state machine", () => {
  it("creates a clean playable baseline", () => {
    const s = createBreakwaterState(7);
    expect(s.status).toBe("playing");
    expect(s.stability).toBe(100);
    expect(s.breakers).toEqual([false, false, false]);
    expect(s.cells).toBe(0);
    expect(s.gateOpen).toBe(false);
  });

  it("collects cells, repairs three breakers, opens gate and wins on extraction", () => {
    let s = createBreakwaterState(7);
    for (let i = 0; i < BREAKWATER_TOTAL_BREAKERS; i++) {
      s = applyBreakwaterAction(s, { type: "collectCell" });
      s = applyBreakwaterAction(s, { type: "repairBreaker", index: i });
    }
    expect(s.cells).toBe(0);
    expect(s.breakers).toEqual([true, true, true]);
    expect(s.gateOpen).toBe(true);
    s = applyBreakwaterAction(s, { type: "reachExtraction" });
    expect(s.status).toBe("won");
  });

  it("does not repair without a cell", () => {
    let s = createBreakwaterState(7);
    const before = s.breakers[0];
    s = applyBreakwaterAction(s, { type: "repairBreaker", index: 0 });
    expect(s.breakers[0]).toBe(before);
    expect(s.status).toBe("playing");
  });

  it("loses when time runs out or stability reaches zero", () => {
    let timed = applyBreakwaterAction(createBreakwaterState(7), { type: "tick", seconds: 9999 });
    expect(timed.status).toBe("lost");
    let damaged = applyBreakwaterAction(createBreakwaterState(7), { type: "damage", amount: 500 });
    expect(damaged.status).toBe("lost");
    expect(damaged.stability).toBe(0);
  });

  it("restarts and round-trips serialized state", () => {
    let s = createBreakwaterState(9);
    s = applyBreakwaterAction(s, { type: "collectCell" });
    s = applyBreakwaterAction(s, { type: "damage", amount: 25 });
    const clone = deserializeBreakwater(serializeBreakwater(s));
    expect(clone).toEqual(s);
    const reset = applyBreakwaterAction(s, { type: "restart" });
    expect(reset.status).toBe("playing");
    expect(reset.cells).toBe(0);
    expect(reset.stability).toBe(100);
  });

  it("rejects semantically invalid save payloads fail-closed", () => {
    const valid = JSON.parse(serializeBreakwater(createBreakwaterState(9)));
    const malformed = [
      { ...valid, cells: -1 },
      { ...valid, cells: 4 },
      { ...valid, cells: 1.5 },
      { ...valid, stability: 101 },
      { ...valid, stability: -1 },
      { ...valid, timeRemaining: -1 },
      { ...valid, score: -1 },
      { ...valid, steps: -1 },
      { ...valid, seed: null },
      { ...valid, gateOpen: true, breakers: [true, false, false] },
      { ...valid, status: "won", gateOpen: false, breakers: [false, false, false] },
      { ...valid, status: "playing", stability: 0 },
      { ...valid, status: "lost", stability: 100, timeRemaining: 100 },
      { ...valid, cells: 1, collectedCells: [false, false, false] },
      { ...valid, collectedCells: [true, false, true], cells: 1 },
      { ...valid, collectedCells: [true, false] }
    ];
    for (const payload of malformed) {
      expect(() => deserializeBreakwater(JSON.stringify(payload))).toThrow();
    }
  });

  it("tracks exact collected-cell provenance and rejects a same-count swap", () => {
    let s = createBreakwaterState(7);
    s = applyBreakwaterAction(s, { type: "collectCell", index: 1 });
    expect(s.collectedCells).toEqual([false, true, false]);
    expect(applyBreakwaterAction(s, { type: "collectCell", index: 1 })).toEqual(s);
    const bad = JSON.parse(serializeBreakwater(s));
    bad.collectedCells = [true, false, false];
    expect(() => deserializeBreakwater(JSON.stringify(bad))).toThrow();
  });
});
