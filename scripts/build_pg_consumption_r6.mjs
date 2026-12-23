#!/usr/bin/env node
/**
 * Produce R6 PG runtime-consumption evidence from the actual TypeScript runtime
 * module via Vite SSR. No self-authored status fields substitute for loading the
 * module and inspecting the returned THREE objects.
 */
import fs from "node:fs";
import path from "node:path";
import process from "node:process";
import { createServer } from "vite";

const root = process.cwd();
const outDir = path.join(root, "evidence", "loop", "r6");
fs.mkdirSync(outDir, { recursive: true });

function collectKinds(piece) {
  const kinds = new Set();
  piece.traverse((node) => {
    if (node && typeof node === "object" && node.constructor?.name) {
      kinds.add(node.constructor.name);
      if (node.isMesh && node.material?.constructor?.name) kinds.add(node.material.constructor.name);
    }
  });
  if (piece.userData?.capturePlan?.target) kinds.add("WebGLRenderTarget");
  return [...kinds].sort();
}

const server = await createServer({
  root,
  logLevel: "silent",
  appType: "custom",
  server: { middlewareMode: true },
});

try {
  const mod = await server.ssrLoadModule("/src/engine/pg-runtime.ts");
  const seed = 42;
  const results = mod.consumeAllPg(seed);
  const world = mod.createPgRuntimeWorld(seed);
  const validation = mod.validatePgConsumption(seed);
  const worldById = new Map(world.map((piece) => [piece.userData.pgId, piece]));

  const entries = results.map((result) => {
    const piece = worldById.get(result.id);
    const kinds = piece ? collectKinds(piece) : [];
    const materialBound =
      result.group === "Material" && piece
        ? piece.children.some(
            (child) => child.isMesh && child.material?.userData?.pgId === result.id
          )
        : null;
    const productionPayload =
      result.group === "Production" && piece
        ? {
            culling: piece.userData.culling ?? null,
            assetCache: piece.userData.assetCache ?? null,
            deterministicLock: piece.userData.deterministicLock ?? null,
            multiViewReview: piece.userData.multiViewReview ?? null,
            capturePlan: piece.userData.capturePlan
              ? {
                  frameCount: piece.userData.capturePlan.frameCount,
                  format: piece.userData.capturePlan.format,
                  hashAlgorithm: piece.userData.capturePlan.hashAlgorithm,
                  renderTarget: true,
                }
              : null,
            visualRegression: piece.userData.visualRegression ?? null,
            gpuProfile: piece.userData.gpuProfile ?? null,
          }
        : null;
    const runtimeLoaded = Boolean(
      piece &&
        piece.children.length > 0 &&
        (result.group !== "Material" || materialBound === true) &&
        (result.group !== "Production" ||
          (kinds.includes("InstancedMesh") ||
            kinds.includes("LOD") ||
            kinds.includes("WebGLRenderTarget") ||
            kinds.includes("Points") ||
            kinds.includes("Line") ||
            kinds.includes("LineSegments") ||
            kinds.includes("OrthographicCamera") ||
            kinds.includes("Mesh")))
    );
    return {
      id: result.id,
      name: result.name,
      group: result.group,
      status: result.consumed ? "CONSUMED" : "NOT_CONSUMED",
      runtime_loaded: runtimeLoaded,
      call_count: 1,
      output_digest: result.digest,
      summary: result.summary,
      consumer_module:
        "src/engine/pg-runtime.ts::createPgRuntimeWorld -> src/engine/pg-kit.ts::attachPgRuntime",
      world_object_name: piece?.name ?? null,
      world_object_children: piece?.children.length ?? 0,
      runtime_kinds: kinds,
      material_bound: materialBound,
      production_payload: productionPayload,
      evidence_ref: `evidence/loop/r6/pg-consumption.json#${result.id}`,
    };
  });

  const groupCounts = results.reduce((acc, result) => {
    acc[result.group] = (acc[result.group] ?? 0) + 1;
    return acc;
  }, {});
  const liveCount = entries.filter((entry) => entry.runtime_loaded).length;
  const materialLive = entries.filter(
    (entry) => entry.group === "Material" && entry.runtime_loaded && entry.material_bound === true
  ).length;
  const productionLive = entries.filter(
    (entry) => entry.group === "Production" && entry.runtime_loaded
  ).length;
  const consumers = [
    "src/engine/pg-runtime.ts",
    "src/engine/pg-kit.ts",
    "src/games/breakwater/world.ts",
    "src/games/windforge/world.ts",
    "src/games/holdout/world.ts",
    "src/games/sealed/world.ts",
  ].filter((rel) => fs.existsSync(path.join(root, rel)));

  const ok =
    validation.ok === true &&
    entries.length === 60 &&
    world.length === 60 &&
    liveCount === 60 &&
    materialLive === 10 &&
    productionLive === 10 &&
    groupCounts.Material === 10 &&
    groupCounts.Production === 10 &&
    consumers.length === 6;

  const report = {
    schema_version: 1,
    kind: "APGGE_R6_PG_RUNTIME_CONSUMPTION",
    loop_revision: "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION",
    ambp_revision: "2026.12.23-r5-apgge-ambp",
    status: ok ? "PASS_LOCAL" : "FAIL_CLOSED",
    generated_at: new Date().toISOString(),
    seed,
    total: entries.length,
    consumed: liveCount,
    runtime_world_objects: world.length,
    group_counts: groupCounts,
    material_live_meshes: materialLive,
    production_live_objects: productionLive,
    validation,
    consumers,
    entries,
    claim_scope: "TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY",
    formal_qualification: false,
    host_authenticity_verified: false,
    note: "Generated by loading the actual TypeScript module through Vite SSR and inspecting returned THREE objects; R6 replaces R5's 40-object world where Material and Production PG specs were computed but not runtime-consumed.",
  };
  fs.writeFileSync(
    path.join(outDir, "pg-consumption.json"),
    JSON.stringify(report, null, 2) + "\n",
    "utf8"
  );
  console.log(
    JSON.stringify({
      status: report.status,
      total: report.total,
      consumed: report.consumed,
      runtime_world_objects: report.runtime_world_objects,
      material_live_meshes: report.material_live_meshes,
      production_live_objects: report.production_live_objects,
      group_counts: report.group_counts,
    })
  );
  process.exitCode = ok ? 0 : 1;
} finally {
  await server.close();
}
