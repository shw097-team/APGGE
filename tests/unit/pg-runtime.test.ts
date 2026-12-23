import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import * as THREE from "three";
import { describe, expect, it } from "vitest";
import {
  PG_CAPABILITY_NAMES,
  PG_GROUPS,
  PG_IDS,
  PG_RUNTIME_VERSION,
  consumeAllPg,
  consumePg,
  createPgRuntimeWorld,
  validatePgConsumption,
  type PgConsumptionResult
} from "../../src/engine/pg-runtime";

function artifactSignature(result: PgConsumptionResult): string {
  const artifact = result.artifact;
  if (artifact instanceof THREE.BufferGeometry) {
    const position = artifact.getAttribute("position");
    const index = artifact.index;
    return JSON.stringify({
      type: artifact.type,
      userData: artifact.userData,
      position: position ? Array.from(position.array as ArrayLike<number>) : [],
      index: index ? Array.from(index.array as ArrayLike<number>) : []
    });
  }
  if (artifact instanceof THREE.Object3D) {
    return JSON.stringify({
      type: artifact.type,
      name: artifact.name,
      userData: artifact.userData
    });
  }
  return JSON.stringify(artifact);
}

function specOf(result: PgConsumptionResult): Record<string, unknown> {
  expect(result.artifact).toBeTruthy();
  expect(result.artifact instanceof THREE.BufferGeometry).toBe(false);
  expect(result.artifact instanceof THREE.Object3D).toBe(false);
  return result.artifact as Record<string, unknown>;
}

describe("60-PG runtime consumption", () => {
  it("exports PG01..PG60 and names matching the acceptance TSV", () => {
    const tsvPath = resolve(process.cwd(), "AMBP/acceptance/pg-capabilities.tsv");
    const rows = readFileSync(tsvPath, "utf8")
      .trim()
      .split(/\r?\n/)
      .slice(1)
      .map((line) => line.split("\t"))
      .filter((columns) => /^PG\d{2}$/.test(columns[0]));

    expect(rows).toHaveLength(60);
    expect(PG_IDS).toHaveLength(60);
    expect([...PG_IDS]).toEqual(rows.map((columns) => columns[0]));
    expect(PG_GROUPS).toHaveLength(6);
    expect(PG_RUNTIME_VERSION).toMatch(/^\d+\.\d+\.\d+$/);

    for (const [id, capability] of rows) {
      expect(PG_CAPABILITY_NAMES[id as keyof typeof PG_CAPABILITY_NAMES]).toBe(capability);
    }
  });

  it("consumes all 60 capabilities with unique stable digests and group mapping", () => {
    const results = consumeAllPg(42);
    expect(results).toHaveLength(60);
    expect(results.map((result) => result.id)).toEqual([...PG_IDS]);

    results.forEach((result, index) => {
      expect(result.consumed).toBe(true);
      expect(result.name).toBe(PG_CAPABILITY_NAMES[result.id]);
      expect(result.group).toBe(PG_GROUPS[Math.floor(index / 10)]);
      expect(result.summary.length).toBeGreaterThan(0);
      expect(result.digest).toMatch(/^[0-9a-f]{16}$/);
    });

    expect(new Set(results.map((result) => result.digest)).size).toBe(60);
    expect(PG_IDS.every((id) => consumePg(id, 42).consumed)).toBe(true);
    expect(() => consumePg("PG99", 42)).toThrow(/Unknown PG capability id/);
  });

  it("returns real geometry artifacts for PG01..PG10", () => {
    const results = consumeAllPg(42).slice(0, 10);
    for (const result of results) {
      const artifact = result.artifact;
      expect(
        artifact instanceof THREE.BufferGeometry || artifact instanceof THREE.Object3D,
        `${result.id} must be a THREE geometry/object`
      ).toBe(true);
      expect(artifact instanceof THREE.BufferGeometry).toBe(true);
      const geometry = artifact as THREE.BufferGeometry;
      const position = geometry.getAttribute("position");
      expect(position).toBeTruthy();
      expect(position.count).toBeGreaterThan(0);
      expect(geometry.getAttribute("normal")).toBeTruthy();
      expect(geometry.userData.capability).toBe(result.id);
      expect(geometry.userData.vertices).toBe(position.count);
      expect(geometry.userData.triangles).toBeGreaterThan(0);
    }
  });

  it("returns concrete structured artifact kinds for the other five groups", () => {
    const results = consumeAllPg(42);
    const materialKeys = [
      "metallic",
      "probes",
      "baseColor",
      "heightfield",
      "packedOrm",
      "mask",
      "wetness",
      "primitives",
      "entries",
      "palette"
    ];
    const environmentKeys = [
      "heights",
      "tiles",
      "modules",
      "families",
      "species",
      "points",
      "samples",
      "rooms",
      "props",
      "navGrid"
    ];
    const lightingKeys = [
      "lights",
      "pmrem",
      "casters",
      "algorithm",
      "sunPosition",
      "lightShafts",
      "waves",
      "lift",
      "passes",
      "composition"
    ];
    const animationKeys = [
      "parts",
      "bones",
      "samples",
      "clips",
      "layers",
      "chains",
      "curves",
      "emitters",
      "states",
      "events"
    ];
    const productionKeys = [
      "instanceMatrices",
      "levels",
      "bvh",
      "levelSizes",
      "cacheKey",
      "lockHash",
      "views",
      "timeline",
      "passed",
      "passes"
    ];

    const keySets: Record<string, string[]> = {
      Material: materialKeys,
      Environment: environmentKeys,
      Lighting: lightingKeys,
      Animation: animationKeys,
      Production: productionKeys
    };

    for (const [group, keys] of Object.entries(keySets)) {
      const groupResults = results.filter((result) => result.group === group);
      expect(groupResults).toHaveLength(10);
      groupResults.forEach((result, index) => {
        const spec = specOf(result);
        expect(typeof spec.kind, `${result.id} kind`).toBe("string");
        expect((spec.kind as string).length).toBeGreaterThan(0);
        expect(spec[keys[index]], `${result.id} expected key ${keys[index]}`).toBeDefined();
        expect(Object.keys(spec).length).toBeGreaterThanOrEqual(5);
      });
    }
  });

  it("is deterministic and seed-sensitive for every PG id", () => {
    for (const id of PG_IDS) {
      const a = consumePg(id, 42);
      const b = consumePg(id, 42);
      const c = consumePg(id, 43);

      expect(b.digest, `${id} replay digest`).toBe(a.digest);
      expect(b.summary, `${id} replay summary`).toBe(a.summary);
      expect(artifactSignature(b), `${id} replay artifact`).toBe(artifactSignature(a));

      expect(c.digest, `${id} seed digest`).not.toBe(a.digest);
      expect(artifactSignature(c), `${id} seed artifact`).not.toBe(artifactSignature(a));
    }
  });

  it("validates consumption, replay determinism, and seed sensitivity", () => {
    const report = validatePgConsumption(42);
    expect(report.failures).toEqual([]);
    expect(report.ok).toBe(true);
    expect(report.version).toBe(PG_RUNTIME_VERSION);
    expect(report.seed).toBe(42);
    expect(report.total).toBe(60);
    expect(report.consumed).toBe(60);
    expect(report.uniqueIds).toBe(60);
    expect(report.uniqueDigests).toBe(60);
    expect(report.deterministic).toBe(true);
    expect(report.seedSensitive).toBe(true);
    expect(report.allArtifactsNonEmpty).toBe(true);
    expect(report.geometryArtifactsValid).toBe(true);
    expect(report.groupCounts).toEqual({
      Geometry: 10,
      Material: 10,
      Environment: 10,
      Lighting: 10,
      Animation: 10,
      Production: 10
    });
  });

  it("validates additional seed values", () => {
    for (const seed of [0, 1, 1337]) {
      const report = validatePgConsumption(seed);
      expect(report.ok, `seed ${seed}: ${report.failures.join("; ")}`).toBe(true);
    }
  });

  it("assembles a runtime world of real THREE objects and descriptors", () => {
    const world = createPgRuntimeWorld(42);
    expect(world).toHaveLength(60);
    expect(world.every((piece) => piece instanceof THREE.Object3D)).toBe(true);

    const consumed = new Map(consumeAllPg(42).map((result) => [result.id, result] as const));
    const meshes: THREE.Mesh[] = [];
    const lights: THREE.Light[] = [];
    const bones: THREE.Bone[] = [];
    const cameras: THREE.PerspectiveCamera[] = [];

    for (const piece of world) {
      expect(typeof piece.userData.pgId).toBe("string");
      expect(String(piece.userData.pgId)).toMatch(/^PG\d{2}$/);
      expect(piece.userData.descriptor).toBeTruthy();
      const consumedResult = consumed.get(piece.userData.pgId as never);
      expect(consumedResult).toBeTruthy();
      expect(piece.userData.pgDigest).toBe(consumedResult?.digest);
      expect(piece.children.length).toBeGreaterThan(0);

      piece.traverse((node) => {
        if (node instanceof THREE.Mesh) meshes.push(node);
        if (node instanceof THREE.Light) lights.push(node);
        if (node instanceof THREE.Bone) bones.push(node);
        if (node instanceof THREE.PerspectiveCamera) cameras.push(node);
      });
    }

    expect(meshes.length).toBeGreaterThanOrEqual(12);
    expect(meshes.some((mesh) => (mesh.geometry.getAttribute("position")?.count ?? 0) > 0)).toBe(true);
    expect(lights.length).toBeGreaterThan(0);
    expect(bones.length).toBeGreaterThan(0);
    expect(cameras.length).toBeGreaterThan(0);
    expect(world.filter((piece) => piece.userData.pgGroup === "Geometry")).toHaveLength(10);
    expect(world.filter((piece) => piece.userData.pgGroup === "Material")).toHaveLength(10);
    expect(world.filter((piece) => piece.userData.pgGroup === "Environment")).toHaveLength(10);
    expect(world.filter((piece) => piece.userData.pgGroup === "Lighting")).toHaveLength(10);
    expect(world.filter((piece) => piece.userData.pgGroup === "Animation")).toHaveLength(10);
    expect(world.filter((piece) => piece.userData.pgGroup === "Production")).toHaveLength(10);

    // Material PGs must be live-consumed as real shaded meshes, not ignored specs.
    const materialPieces = world.filter((piece) => piece.userData.pgGroup === "Material");
    for (const piece of materialPieces) {
      let shaded = false;
      piece.traverse((node) => {
        if (node instanceof THREE.Mesh && node.material instanceof THREE.Material) {
          if (node.material.userData.pgId === piece.userData.pgId) shaded = true;
        }
      });
      expect(shaded, `${piece.userData.pgId} must bind its material spec to a real Mesh`).toBe(true);
    }

    // Production PGs must create real engine objects with their feature payloads.
    const productionPieces = world.filter((piece) => piece.userData.pgGroup === "Production");
    const byId = new Map(productionPieces.map((piece) => [piece.userData.pgId as string, piece]));
    let instanced: THREE.InstancedMesh | null = null;
    const lods: THREE.LOD[] = [];
    const renderTargets: THREE.WebGLRenderTarget[] = [];
    for (const piece of productionPieces) {
      piece.traverse((node) => {
        if (node instanceof THREE.InstancedMesh) instanced = node;
        if (node instanceof THREE.LOD) lods.push(node);
        if (node instanceof THREE.PerspectiveCamera) cameras.push(node);
      });
      const rt = piece.userData.capturePlan?.target;
      if (rt instanceof THREE.WebGLRenderTarget) renderTargets.push(rt);
    }
    expect(instanced).toBeTruthy();
    expect((instanced as THREE.InstancedMesh | null)?.count).toBeGreaterThan(0);
    expect(lods.length).toBeGreaterThan(0);
    expect(lods[0].levels.length).toBeGreaterThanOrEqual(2);
    expect(renderTargets.length).toBe(1);
    expect(byId.get("PG53")?.userData.culling?.matchesSpec).toBe(true);
    expect(byId.get("PG55")?.userData.assetCache?.hits).toBe(1);
    expect(byId.get("PG56")?.userData.deterministicLock?.verified).toBe(true);
    expect(byId.get("PG57")?.userData.multiViewReview?.viewCount).toBeGreaterThanOrEqual(4);
    expect(byId.get("PG59")?.userData.visualRegression?.passed).toBe(true);
    expect(byId.get("PG60")?.userData.gpuProfile?.targetFps).toBe(60);

    // No PG may fall back to an anchor-only placeholder: every capability must
    // produce at least one live Three.js render/behaviour object.
    const anchorOnly = world.filter(
      (piece) =>
        piece.children.length === 1 &&
        String(piece.children[0].name || "").endsWith("descriptor-anchor")
    );
    expect(anchorOnly.map((piece) => piece.userData.pgId)).toEqual([]);
    for (const piece of world) {
      let hasLiveObject = false;
      piece.traverse((node) => {
        if (
          node instanceof THREE.Mesh ||
          node instanceof THREE.Points ||
          node instanceof THREE.Line ||
          node instanceof THREE.LOD ||
          node instanceof THREE.SkinnedMesh ||
          node instanceof THREE.Light ||
          node instanceof THREE.Bone ||
          node instanceof THREE.PerspectiveCamera ||
          node instanceof THREE.OrthographicCamera
        ) {
          hasLiveObject = true;
        }
      });
      expect(hasLiveObject, `${piece.userData.pgId} must have a live THREE consumer`).toBe(true);
    }
  });
});
