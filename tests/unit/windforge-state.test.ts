import { describe, expect, it } from "vitest";
import {
  applyWindforgeAction,
  createWindforgeState,
  deserializeWindforge,
  serializeWindforge,
  type WindforgeState
} from "../../src/games/windforge/state";

function stepToward(s: WindforgeState, tx: number, tz: number): WindforgeState {
  const dx = tx - s.player.x;
  const dz = tz - s.player.z;
  return applyWindforgeAction(s, { type: "move", dx: Math.max(-0.7, Math.min(0.7, dx)), dz: Math.max(-0.7, Math.min(0.7, dz)) });
}

describe("Windforge Ember Line state machine", () => {
  it("creates a playable baseline with ore and intact core", () => {
    const s = createWindforgeState(3);
    expect(s.status).toBe("playing");
    expect(s.coreIntegrity).toBe(100);
    expect(s.ore.length).toBeGreaterThanOrEqual(3);
    expect(s.wavesCleared).toBe(0);
  });

  it("collects ore and repairs core", () => {
    let s = createWindforgeState(3);
    const ore = s.ore[0];
    s = { ...s, player: { x: ore.x, z: ore.z } };
    s = applyWindforgeAction(s, { type: "collect" });
    expect(s.energy).toBe(1);
    expect(s.ore[0].collected).toBe(true);
    s = { ...s, coreIntegrity: 50 };
    s = applyWindforgeAction(s, { type: "repair" });
    expect(s.coreIntegrity).toBeGreaterThan(50);
    expect(s.energy).toBe(0);
  });

  it("pulse kills an enemy and consumes energy", () => {
    const base = createWindforgeState(3);
    let s: WindforgeState = {
      ...base,
      energy: 1,
      enemies: [{ id: "e-test", x: base.player.x + 2, z: base.player.z, hp: 1, active: true }]
    };
    s = applyWindforgeAction(s, { type: "pulse" });
    expect(s.energy).toBe(0);
    expect(s.enemies[0].active).toBe(false);
    expect(s.wavesCleared).toBe(1);
  });

  it("can complete three waves through real actions", () => {
    let s = createWindforgeState(17);
    for (let i = 0; i < 30000 && s.status === "playing"; i++) {
      const active = s.enemies.filter((e) => e.active);
      const uncollected = s.ore.find((o) => !o.collected);
      if (active.length > 0) {
        if (s.energy > 0) s = applyWindforgeAction(s, { type: "pulse" });
        else if (uncollected) s = stepToward(s, uncollected.x, uncollected.z);
      } else if (s.energy > 0 && s.coreIntegrity < 70) {
        s = applyWindforgeAction(s, { type: "repair" });
      } else if (uncollected) {
        s = stepToward(s, uncollected.x, uncollected.z);
      }
      if (uncollected && Math.hypot(uncollected.x - s.player.x, uncollected.z - s.player.z) < 1.8) {
        s = applyWindforgeAction(s, { type: "collect" });
      }
      s = applyWindforgeAction(s, { type: "tick", seconds: 0.05 });
    }
    expect(s.status).toBe("won");
    expect(s.wavesCleared).toBe(3);
  });

  it("loses when the core is destroyed and supports restart/serialization", () => {
    const base = createWindforgeState(3);
    let s: WindforgeState = {
      ...base,
      coreIntegrity: 1,
      enemies: [{ id: "e-hit", x: 0, z: 0, hp: 99, active: true }],
      player: { x: 18, z: 18 }
    };
    s = applyWindforgeAction(s, { type: "tick", seconds: 1 });
    expect(s.status).toBe("lost");
    const clone = deserializeWindforge(serializeWindforge(s));
    expect(clone).toEqual(s);
    const reset = applyWindforgeAction(s, { type: "restart" });
    expect(reset.status).toBe("playing");
    expect(reset.coreIntegrity).toBe(100);
  });

  it("rejects semantically invalid save payloads fail-closed", () => {
    const valid = JSON.parse(serializeWindforge(createWindforgeState(3)));
    const malformed = [
      { ...valid, energy: -1 },
      { ...valid, energy: 1.5 },
      { ...valid, coreIntegrity: -1 },
      { ...valid, coreIntegrity: 101 },
      { ...valid, coreIntegrity: null },
      { ...valid, wave: 0 },
      { ...valid, wave: 4 },
      { ...valid, wavesCleared: -1 },
      { ...valid, wavesCleared: 4 },
      { ...valid, maxWaves: 0 },
      { ...valid, maxWaves: 4 },
      { ...valid, energy: 13 },
      { ...valid, status: "playing", wavesCleared: 3, wave: 3 },
      { ...valid, ore: [valid.ore[0], valid.ore[0], ...valid.ore.slice(2)] },
      { ...valid, elapsed: -1 },
      { ...valid, spawnCooldown: -1 },
      { ...valid, score: -1 },
      { ...valid, seed: null },
      { ...valid, player: { x: 999, z: 0 } },
      { ...valid, ore: [{ id: "", x: 0, z: 0, collected: false }] },
      { ...valid, ore: [{ id: "ore-1", x: null, z: 0, collected: false }] },
      { ...valid, enemies: [{ id: "enemy-1", x: 0, z: 0, hp: -1, active: true }] },
      { ...valid, enemies: [{ id: "enemy-1", x: 0, z: 0, hp: 1, active: "yes" }] },
      { ...valid, events: ["ok", 7] },
      { ...valid, status: "won", wavesCleared: 0, wave: 1 },
      { ...valid, status: "playing", coreIntegrity: 0 },
      { ...valid, status: "lost", coreIntegrity: 100 }
    ];
    for (const payload of malformed) {
      expect(() => deserializeWindforge(JSON.stringify(payload))).toThrow();
    }
  });
});
