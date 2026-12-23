# R5A1 — 60-PG Runtime Library Delivery

- Files: `src/engine/pg-runtime.ts`, `tests/unit/pg-runtime.test.ts`.
- Exports: PG_IDS, PG_RUNTIME_VERSION, PG_CAPABILITY_NAMES, PG_GROUPS, consumePg, consumeAllPg, validatePgConsumption, createPgRuntimeWorld.
- Implementation: 60 deterministic capabilities across Geometry (real THREE.BufferGeometry), Material, Environment, Lighting, Animation, Production; 40 runtime world objects; replay/seed-sensitivity validation.
- Verification: `npx vitest run tests/unit/pg-runtime.test.ts` -> 8 tests passed; tsc noEmit pass.
- Evidence: `evidence/loop/r5/pg-consumption.json` (60/60 CONSUMED); integrated in all 4 web game worlds via `src/engine/pg-kit.ts`.
