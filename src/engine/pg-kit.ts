/**
 * Runtime binding for the 60-PG capability library.
 *
 * Every game calls `attachPgRuntime(scene, seed)` at boot: all 60 capabilities
 * are executed and live-consumed as Three.js objects, including PBR/material
 * sample meshes (PG11-PG20) and instancing/LOD/culling/texture/cache/review/
 * capture/regression/profile objects (PG51-PG60). The returned summary is exposed through
 * `window.__APGGE__.getPgRuntime()` for evidence capture.
 */
import type * as THREE from "three";
import { hashString } from "./core";
import {
  PG_RUNTIME_VERSION,
  consumeAllPg,
  createPgRuntimeWorld,
  type PgGroup,
} from "./pg-runtime";

export interface PgRuntimeBinding {
  consumed: number;
  total: number;
  version: string;
  digest: string;
  groups: Record<PgGroup, number>;
  ids: string[];
  worldObjects: number;
}

export function attachPgRuntime(scene: THREE.Scene, seed: number, offset = [0, 0, 0] as [number, number, number]): PgRuntimeBinding {
  const results = consumeAllPg(seed);
  const groups: Record<PgGroup, number> = {
    Geometry: 0,
    Material: 0,
    Environment: 0,
    Lighting: 0,
    Animation: 0,
    Production: 0,
  };
  for (const result of results) {
    groups[result.group] += 1;
  }
  const pieces = createPgRuntimeWorld(seed);
  for (const piece of pieces) {
    piece.position.x += offset[0];
    piece.position.y += offset[1];
    piece.position.z += offset[2];
    scene.add(piece);
  }
  return {
    consumed: results.filter((r) => r.consumed === true).length,
    total: results.length,
    version: PG_RUNTIME_VERSION,
    digest: hashString(results.map((r) => `${r.id}:${r.digest}`).join("|")),
    groups,
    ids: results.map((r) => r.id),
    worldObjects: pieces.length,
  };
}
