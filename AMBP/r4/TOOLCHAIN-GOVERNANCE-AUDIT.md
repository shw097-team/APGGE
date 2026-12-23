# AMBP R4 — Toolchain and Governance Audit

## Current toolchain truth

| Component | R4 truthful state |
|---|---|
| Native Codex | host Goal/Plan/subagent/worktree/resume available; no raw host attestation |
| AES 0.11.0 / AMBP 2026.12.22-r12 | local version/profile/doctor readback; sole control plane; not Mission acceptance |
| Blueprint Compiler | 0.5.0 skill contract mounted; local pa-ases 0.1.0 executable performed compile; no claim of 0.5.0 executable |
| AES-CKRS | 0.6.0 verified only through explicit `--ckrs-root`; 0.7.0 profile-default drift quarantined and HOLD |
| FDE Stack 0.4.0 | skill/manifest declaration only; tree/receipt UNVERIFIED; execution deferred |
| Three.js / TypeScript / Vite / Vitest / Playwright | used locally with pinned package-lock; SwiftShader smoke only, not target GPU |
| External asset/vision/legacy providers | Greenware/Blender/Material Maker/LYGIA/DeepSeek/Godot remain HOLD/CANDIDATE until qualification and consumption |

## Governance checks

- Single Owner and single Main canonical writer remain explicit.
- No second scheduler, daemon, task store, mission state machine or fourth runtime is introduced.
- Every named tool has owner, trigger, disposition, state, qualification evidence/plan, fallback/rollback and anti-degradation rule.
- Selected/Named is never treated as Installed/Qualified/Consumed.
- Rights/OSV/REUSE/legal review and CI ruleset/protection remain explicit HOLD gates; local lints cannot close HG07 or HG14.
- Remote readback and release immutability are explicitly required to bind exact SHA/assets; stale claims are rejected.

## Residual governance holds

Owner license, external legal/OSV/REUSE, target GPU profile, protected GitHub
rulesets and reliable release immutable API state, and authentic AES FSAR/Mission
receipt are not available in this local R4 run and remain open.
