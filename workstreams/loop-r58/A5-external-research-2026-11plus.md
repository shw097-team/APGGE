# R58 Lane A5 — 2026-11-01 以後 AI 遊戲製作外部研究

## Scope and evidence quality

- Window: 2026-11-01 through 2026-12-23.
- Search basis: `web_search` results returned snippets, titles, URLs and source
  links. These are **OPERATOR_FED_NOT_DIRECT_FETCH** / search-surfaced
  summaries, not direct full-text page retrievals.
- Every external result is `SUPPORT`, not Owner authority, product evidence or
  a qualified tool receipt.
- GitHub stars/downloads/retention/issue-resolution were not available in the
  returned snippets, so maturity and "high heat" remain unproven. Candidate
  tools must go through pin/probe/consume/negative/rollback before Active.

## Research findings

### 1. Playfulness as Feedback for Agentic Game Development

- URL: https://arxiv.org/abs/2611.33457
- Period: after 2026-11-01.
- Claim: recursive builder-player loop uses real playtest lessons to revise
  mechanics, visuals and assets; evaluation separates bug discovery,
  playability and player-experience feedback.
- APGGE implication: a structural journey count cannot substitute for a
  playtest-feedback loop. R58 must connect real capture/play events to defects
  and subsequent revisions.

### 2. 3D GameDev Arena

- URL: https://arxiv.org/abs/2611.24073
- Date returned: 2026-11-18.
- Claim: 108 from-scratch 3D browser-game tasks across 14 genres; separates
  functional checks, agent playtesting and human preference.
- APGGE implication: 106/106 verifier, 44/44 unit tests and 31s journey do not
  demonstrate playability or preference. A/B/C need separate axes.

### 3. PlayCompass

- URL: https://arxiv.org/abs/2611.36378
- Date returned: 2026-11-26.
- Claim: training-free iterative game generation using gameplay frames and
  evolving improvement rubrics; compares generated games across iterations.
- APGGE implication: use a fixed Owner baseline plus per-round emergent visual
  defect rubrics; do not allow candidate-created Goldens or a single static
  pixel threshold to stand in for art quality.

### 4. 3AGameFactory-GameBench

- URL: https://arxiv.org/abs/2612.01413
- Date returned: 2026-12-01.
- Claim: full-cycle benchmark covering playable prototype construction,
  standalone asset generation and playtesting refinement across Unity, Godot,
  Three.js and Unreal Engine 5; asset quality is distinct from game quality.
- APGGE implication: 13 GLBs or a 60-PG consumer count cannot prove complete
  game quality. Asset pipeline, runtime integration and playtest must be
  separate acceptance axes.

### 5. GameEvoBench

- URL: https://arxiv.org/abs/2612.28293
- Date returned: 2026-12-17.
- Claim: 360 multi-stage Godot tasks; requirements are added, modified or
  withdrawn, testing whether agents preserve prior valid behavior.
- APGGE implication: R58 requires an active requirement digest and regression
  mapping across revisions; a static README/verifier cannot support evolving
  scope.

### 6. GameAnything

- URL: https://arxiv.org/abs/2611.29238
- Date returned: 2026-11-22.
- Claim: open-source agentic game-extension platform and GameAnything-Bench;
  replay, critic feedback and experience memory drive iterative revision;
  static tests and visual evaluation alone are insufficient.
- APGGE implication: APGGE's LOOP A/B is directionally right, but it needs real
  critic/playtest artifacts and reusable experience, not only evidence tables.

### 7. GameCrafter

- URL: https://arxiv.org/abs/2612.31544
- Period: after 2026-11-01 (search-surfaced).
- Claim: benchmarks multi-game world generation, gameplay correctness, play
  feedback, visual quality and boss combat from screenshots, clips and input
  logs.
- APGGE implication: the same multi-modal evidence bundle is the right R58
  target for Benchmark A/B; per-key/state trace and fixed-view captures must be
  first-class outputs.

### 8. Coding4Games

- URL: https://arxiv.org/abs/2611.31974
- Period: after 2026-11-01 (search-surfaced).
- Claim: agents write standalone programs that play 15 modern games through
  visual observation and keyboard/mouse input; highlights a gap between
  self-testing and diagnosing/fixing play failures.
- APGGE implication: scripted journey success is not enough. R58 must require
  failure localization, retry and recovery evidence, not just a green happy
  path.

### 9. Context source: GameDevBench

- URL: https://proceedings.mlr.press/v306/chi26a.html
- Period: pre-2026-11-01 (ICML 2026 paper); included only as background.
- Claim returned by search: 333 Godot tasks covering code, shaders, sprites,
  animations and scenes; image/video feedback improved performance.
- APGGE implication: visual feedback is useful but still far from complete
  professional quality. It is not counted as a post-cutoff source.

## Tool ecosystem candidates (post-2026-11-01 search results)

| Candidate | URL | Snapshot claim | APGGE treatment |
|---|---|---|---|
| threejs-generator | https://github.com/wearywas/threejs-generator | Text-to-editable Three.js assets, procedural controls, GLB export | Candidate generator; needs TRC |
| three-js-asset-studio | https://github.com/zinkkrysty/three-js-asset-studio | Parameterized low-poly props with GLB/glTF/OBJ/STL export and viewer | Candidate asset studio; needs maturity/license probe |
| ts23d | https://github.com/developerz-ai/ts23d | TypeScript DSL to game-ready glTF; LOD, named parts, textures, renders, QA gates; Godot/Three.js | Closest to APGGE's code-native + export pipeline; P1 candidate |
| Godot-AI-GameDev-Framework | https://github.com/Jenkoshot/Godot-AI-GameDev-Framework | AI writes JavaScript recipes, builds editable models, validates/exports GLB for Godot | Candidate for Benchmark B art layer; needs Godot compatibility probe |
| game-asset-engineering-toolkit | https://github.com/mulosbron/game-asset-engineering-toolkit | Asset construction, rigging, harmonization, optimization, Godot/Three.js integration | Candidate full pipeline; verify actual code and license |
| mcp-game-asset-forge | https://github.com/Rijalmoneyfinder/mcp-game-asset-forge | MCP server for characters, animations, weapons, terrain, VFX and snippets | Candidate; MCP not automatically qualified |
| AssetForge | https://github.com/InFaNsO/AssetForge | Blender-based AI/algorithm pipeline, optimization, baking, Godot/glTF export | Candidate Blender fallback enhancer |
| PCG-AI | https://github.com/DJ-Huang/PCG-AI | Graph-based procedural content generation and agent workflow | Candidate research/tooling reference |
| easy-props | https://github.com/AHS12/easy-props | React/Three.js stylized prop generator with Godot export | Candidate prop generator; scope-limited |

No returned snippet supplied reproducible download counts, active contributor
counts, issue-closure rate, independent benchmarks or license qualification;
these remain `CANDIDATE`, not `ACTIVE`.

## Cross-comparison with APGGE

| External finding | APGGE v0.3.0 status | Required R58 change |
|---|---|---|
| Real playtest feedback changes quality | 31s/25s scripted route; no non-builder playtest | M2 requires 5 external playtesters and feedback-to-fix loop |
| Gameplay, visual and functional axes separate | 106/106 and 74/74 are structural; visual acceptance false | Separate gates and no total-score compensation |
| Asset generation != game quality | 13 GLBs, no external art pipeline consumption | M1 art vertical slice and M3 gameplay; no asset-count closure |
| Evolving requirements / regression | R6 static requirement table and historical R5 conflict | R58 active requirement digest + migration/closure gate |
| Replay/critic/experience memory needed | Local journeys and raw traces exist, no real critic memory | LOOP A/B must feed defects into reusable recipes/capabilities |
| More agent/GitHub tools are candidates only | Many providers reference-only | SBB/TRC pin/probe/consume/negative/rollback before Active |

## Counterevidence / hype check

1. The existence of many new GitHub tools does not show any one is mature.
2. Strong benchmark tasks do not imply agents already solve them; GameAtlas,
   GameDevBench and R6/A1 evidence consistently show remaining visual,
   spatial and playability gaps.
3. Tool adoption cannot close APGGE's external blind review, custodian,
   licensing, authentic AES Mission gate or owner art decision.
4. A high model/tool score cannot compensate for missing human preference or
   target-art validation.

## R58 adoption order

- **P0 (after SBB/TRC):** Blender + Material Maker / LYGIA as mature base;
  evaluate one of `ts23d` / `three-js-asset-studio` / `threejs-generator` in
  an isolated one-scene smoke.
- **P1 (after P0 evidence):** Godot-AI-GameDev-Framework for Benchmark B art
  layer; game-asset-engineering-toolkit / AssetForge only if actual source,
  license and offline rollback are verified.
- **P2:** MCP servers, PCG-AI, easy-props, external asset marketplaces; only
  after explicit license/rights and budget.
- **Deferred/rejected until proved:** any tool that cannot export an editable
  asset recipe + deterministic GLB/PBR and rollback.

## Evidence boundary

No external website was silently treated as full-text direct fetch. No video
was viewed; only search-index metadata/links were available. Dates are the
search result dates where supplied; unsupplied dates are marked
post-2026-11-01 by query window. This lane does not qualify any tool and does
not modify product code.
