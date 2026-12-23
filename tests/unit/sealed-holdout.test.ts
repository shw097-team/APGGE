import { describe, expect, it } from "vitest";
import {
  applySealedAction,
  createSealedState,
  deserializeSealedState,
  sealedStateHash,
  serializeSealedState,
} from "../../src/games/sealed/state";

describe("Benchmark C revealed sealed holdout: Tideglass Foundry", () => {
  it("creates deterministic 6x6 layout with 4 shards, 3 relays, 4 hazards", () => {
    const a = createSealedState(7331);
    const b = createSealedState(7331);
    expect(sealedStateHash(a)).toBe(sealedStateHash(b));
    expect(a.shards).toHaveLength(4);
    expect(a.relays).toHaveLength(3);
    expect(a.hazards).toHaveLength(4);
    expect(a.exit).toEqual({ x: 5, y: 5 });
    expect(a.status).toBe("playing");
  });

  it("rejects illegal move, out-of-bounds and action when finished", () => {
    const s = createSealedState(7331);
    expect(applySealedAction(s, { type: "move", dx: 2, dy: 0 })).toEqual(s);
    expect(applySealedAction(s, { type: "move", dx: -1, dy: 0 })).toEqual(s);
    const ended = { ...s, status: "won" as const };
    expect(applySealedAction(ended, { type: "move", dx: 1, dy: 0 })).toEqual(ended);
  });

  it("wins via collect -> channel -> exit over deterministic path and is replay-stable", () => {
    // Use a scripted deterministic bot that navigates to every objective by BFS,
    // proves the rules are completable without mutating the revealed layout.
    const run = () => {
      let s = createSealedState(7331);
      const stepTo = (target: { x: number; y: number }) => {
        // BFS over open grid (all cells passable; hazards cost stability only).
        const key = (p: { x: number; y: number }) => `${p.x},${p.y}`;
        const q: Array<{ x: number; y: number; path: Array<{ dx: number; dy: number }> }> = [
          { x: s.player.x, y: s.player.y, path: [] },
        ];
        const seen = new Set([key(s.player)]);
        while (q.length) {
          const cur = q.shift()!;
          if (cur.x === target.x && cur.y === target.y) return cur.path;
          for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
            const nx = cur.x + dx, ny = cur.y + dy;
            if (nx < 0 || nx >= 6 || ny < 0 || ny >= 6 || seen.has(`${nx},${ny}`)) continue;
            seen.add(`${nx},${ny}`);
            q.push({ x: nx, y: ny, path: [...cur.path, { dx, dy }] });
          }
        }
        return [];
      };
      const go = (target: { x: number; y: number }) => {
        for (const mv of stepTo(target)) {
          if (s.status !== "playing") break;
          if (s.actionPoints <= 0) s = applySealedAction(s, { type: "endTurn" });
          s = applySealedAction(s, { type: "move", dx: mv.dx, dy: mv.dy });
        }
      };
      for (const shard of s.shards) {
        go(shard);
        s = applySealedAction(s, { type: "collect" });
      }
      for (const relay of s.relays) {
        go(relay);
        if (s.actionPoints < 2) s = applySealedAction(s, { type: "endTurn" });
        s = applySealedAction(s, { type: "channel" });
      }
      go(s.exit);
      return s;
    };
    const a = run();
    const b = run();
    expect(a.status).toBe("won");
    expect(sealedStateHash(a)).toBe(sealedStateHash(b));
  });

  it("save/load validates complete semantic invariants and rejects corrupt payloads", () => {
    let s = createSealedState(7331);
    s = applySealedAction(s, { type: "move", dx: 1, dy: 0 });
    const raw = serializeSealedState(s);
    expect(deserializeSealedState(raw)).toEqual(s);
    expect(deserializeSealedState("{not json")).toBeNull();
    expect(deserializeSealedState(JSON.stringify({ version: 1, spec: "wrong", state: s }))).toBeNull();
    const bad = JSON.parse(raw);
    bad.state.player.x = 99;
    expect(deserializeSealedState(JSON.stringify(bad))).toBeNull();
    const bad2 = JSON.parse(raw);
    bad2.state.shardsHeld = 4;
    expect(deserializeSealedState(JSON.stringify(bad2))).toBeNull();
    const bad3 = JSON.parse(raw);
    bad3.state.maxActionPoints = 999;
    bad3.state.cols = 1;
    bad3.state.turnLimit = -5;
    expect(deserializeSealedState(JSON.stringify(bad3))).toBeNull();
    const bad4 = JSON.parse(raw);
    bad4.state.relays[0].x = 999;
    expect(deserializeSealedState(JSON.stringify(bad4))).toBeNull();
    const bad5 = JSON.parse(raw);
    bad5.state.status = "won";
    expect(deserializeSealedState(JSON.stringify(bad5))).toBeNull();
    const bad6 = JSON.parse(raw);
    bad6.state.shards[0].x = (bad6.state.shards[0].x + 1) % 6;
    expect(deserializeSealedState(JSON.stringify(bad6))).toBeNull();
  });

  it("rest action consumes one AP and restores four stability", () => {
    const base = { ...createSealedState(7331), stability: 50 };
    const rested = applySealedAction(base, { type: "rest" });
    expect(rested.stability).toBe(54);
    expect(rested.actionPoints).toBe(2);
    const capped = applySealedAction({ ...base, stability: 98 }, { type: "rest" });
    expect(capped.stability).toBe(100);
    const noAp = { ...base, actionPoints: 0 };
    expect(applySealedAction(noAp, { type: "rest" })).toEqual(noAp);
  });
});
