import { describe, expect, it } from "vitest";
import {
  applyHoldoutAction,
  createHoldoutState,
  deserializeHoldout,
  serializeHoldout,
  type HoldoutState
} from "../../src/games/holdout/state";

describe("Signal Vault tactical state machine", () => {
  it("creates player, relays and enemies on a deterministic grid", () => {
    const s = createHoldoutState(5);
    expect(s.status).toBe("playing");
    expect(s.relays).toHaveLength(3);
    expect(s.enemies).toHaveLength(3);
    expect(s.actionPoints).toBe(2);
  });

  it("moves adjacent, captures relay and wins after three captures", () => {
    const base = createHoldoutState(5);
    const relay = base.relays[0];
    let s: HoldoutState = { ...base, player: { x: relay.x, y: relay.y } };
    s = applyHoldoutAction(s, { type: "capture" });
    expect(s.relays[0].captured).toBe(true);
    const two: HoldoutState = {
      ...s,
      relays: s.relays.map((r, i) => ({ ...r, captured: i < 2 })),
      player: { x: s.relays[2].x, y: s.relays[2].y },
      actionPoints: 2
    };
    const won = applyHoldoutAction(two, { type: "capture" });
    expect(won.status).toBe("won");
  });

  it("rejects non-adjacent move and allows adjacent move", () => {
    const s = createHoldoutState(5);
    const far = applyHoldoutAction(s, { type: "move", x: s.player.x + 3, y: s.player.y });
    expect(far.player).toEqual(s.player);
    const nx = s.player.x + 1 <= 4 ? s.player.x + 1 : s.player.x - 1;
    const near = applyHoldoutAction(s, { type: "move", x: nx, y: s.player.y });
    expect(near.player.x).toBe(nx);
    expect(near.actionPoints).toBe(1);
  });

  it("strikes an adjacent enemy and spends action points", () => {
    const base = createHoldoutState(5);
    const enemy = base.enemies[0];
    let s: HoldoutState = {
      ...base,
      player: { x: Math.max(0, enemy.x - 1), y: enemy.y },
      enemies: base.enemies.map((e, i) => ({ ...e, x: i === 0 ? enemy.x : e.x, y: i === 0 ? enemy.y : e.y, hp: i === 0 ? 1 : e.hp }))
    };
    s = applyHoldoutAction(s, { type: "strike", enemyId: s.enemies[0].id });
    expect(s.enemies[0].active).toBe(false);
    expect(s.actionPoints).toBe(1);
  });

  it("enemy phase damages player on adjacency and can cause loss", () => {
    const base = createHoldoutState(5);
    let s: HoldoutState = {
      ...base,
      health: 10,
      actionPoints: 0,
      player: { x: 2, y: 2 },
      enemies: [{ id: "e-adj", x: 2, y: 3, hp: 2, active: true }]
    };
    s = applyHoldoutAction(s, { type: "endTurn" });
    expect(s.health).toBeLessThan(10);
    expect(s.status).toBe("lost");
  });

  it("restarts and round-trips serialized state", () => {
    let s = createHoldoutState(11);
    s = applyHoldoutAction(s, { type: "endTurn" });
    const clone = deserializeHoldout(serializeHoldout(s));
    expect(clone).toEqual(s);
    const reset = applyHoldoutAction(s, { type: "restart" });
    expect(reset.turn).toBe(1);
    expect(reset.health).toBe(100);
    expect(reset.status).toBe("playing");
  });

  it("rejects semantically invalid save payloads fail-closed", () => {
    const s = createHoldoutState(5);
    const valid = JSON.parse(serializeHoldout(s));
    const invalidPayloads: Array<Record<string, unknown>> = [
      { ...valid, health: 999 },
      { ...valid, health: -1 },
      { ...valid, actionPoints: 99 },
      { ...valid, maxTurns: 9999 },
      { ...valid, turn: 99 },
      { ...valid, score: -5 },
      { ...valid, score: 500 },
      { ...valid, status: "won" },
      { ...valid, status: "lost" },
      { ...valid, relays: [valid.relays[0], valid.relays[0], valid.relays[2]] },
      {
        ...valid,
        enemies: [
          { ...valid.enemies[0], active: false, hp: 2 },
          valid.enemies[1],
          valid.enemies[2]
        ]
      },
      {
        ...valid,
        enemies: [
          { ...valid.enemies[0], active: true, hp: 0 },
          valid.enemies[1],
          valid.enemies[2]
        ]
      },
      {
        ...valid,
        enemies: [
          { ...valid.enemies[0], x: 0, y: 0 },
          { ...valid.enemies[1], x: 0, y: 0 },
          valid.enemies[2]
        ]
      }
    ];
    for (const payload of invalidPayloads) {
      expect(() => deserializeHoldout(JSON.stringify(payload))).toThrow();
    }
  });
});
