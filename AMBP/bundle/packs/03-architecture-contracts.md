# PACK03 · 架構、契約與宿主（APGGE）

## 組件

- **APGGE Plugin**：codex game-domain entry + skills + contracts; thin layer over AES
- **Production Workspace**：recipes, templates, asset-library, locks and source-controlled game projects
- **Game Runtime Profiles**：stock Three.js/TS/Vite/WebGL2 main profile; Godot legacy profile only for authorized B
- **Visual & Quality Layer**：six Oracles, 15 HG, blind semantic/visual review, calibration and capture
- **AES Control Plane Adapter**：uses actual AES Goal/Plan/grant/lease/closure/EDL/FSAR/Mission contracts; no duplicate scheduler
- **CKRS Research Adapter**：authorized source retrieval, provenance/challenge/RCA; outputs labeled honestly

## 契約

- `bundle_contract`：four PACK + dag.tsv + compiler validation; digest includes all declared members; scope_state OPEN/HOLD
- `SBB_DECISION:DEF-001`：Adopt External-First with stock Three.js/TS/Vite/WebGL2 main profile; evaluate ThreeNative only in isolation; no self-built renderer.
- `SBB_DECISION:DEF-002`：Adopt Greenware as P0 candidate for WP05 with Blender bake+GLB fallback under same Oracle; no silent renderer/asset kernel swap.
- `SBB_DECISION:DEF-003`：Adopt Material Maker + LYGIA + engine-native PBR as material family candidates; selected-only is a defect until TRC consumption.
- `SBB_DECISION:DEF-004`：Use Godot only for authorized Windforge legacy profile (B); not a second concurrent main runtime.
- `SBB_DECISION:DEF-005`：Use DeepSeek V4.1 Flash as candidate visual supervisor; MiMo-Pro is non-essential deferred; calibrate judge before visual gate.
- `SBB_DECISION:DEF-006`：Use AES EDL / dual LOOP / same-Oracle RCA / LKG rollback; no new scheduler, daemon or mission state machine.
- `exact_case_contract`：all active requirements/cases/HG/WP/PG are exact-set; NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks; no weighted-score compensation.
- `evidence_contract`：raw stdout/exit + screenshot/video/metrics/trace + observed/expected + producer/run/commit/digest, immutable and non-reused.
- `release_contract`：Owner release approval + accepted Mission + verified rights + SBOM + clean install + rollback; no public release by default.

## 宿主角色

- Native Codex：host planning/subagent/worktree/resume（CONTROL_VERIFIED_LOCAL）
- AES 0.11.0 / AMBP 2026.12.22-r12：sole control plane (Owner-selected source baseline)（CONTROL_VERIFIED_LOCAL）
- AES-CKRS 0.6.0 explicit / 0.7.0 drift recorded：research/evidence explicit 0.6.0 only; 0.7.0 quarantined（CONTROL_VERIFIED_LOCAL）
- PA-ASES Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime：AMBP compile（CONSUMED_LOCAL）
- PA-ASES FDE Stack 0.4.0 skill contract：SBB/RCA/Execute/Assure/Deliver adapter contract（SPEC_AUTHORITATIVE）
- NVIDIA GeForce GTX 1080 ANGLE/D3D11 Chrome：visual/performance oracle hardware GPU profile（CONSUMED_LOCAL_TARGET_GPU）
- DeepSeek V4.1 Flash API：optional calibrated visual reviewer candidate（REFERENCE_ONLY_NOT_TRIGGERED）
