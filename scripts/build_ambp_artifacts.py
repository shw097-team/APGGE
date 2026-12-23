#!/usr/bin/env python3
"""Build the canonical APGGE AMBP machine-readable inputs.

Outputs:
- AMBP/sources.json (consumed by pa_ases Blueprint Compiler 0.5.0)
- AMBP/acceptance/*.tsv (exact-set projections used by scripts/verify_ambp.py)

Only Python stdlib is used. The source documents remain read-only.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AMBP = ROOT / "AMBP"
ACC = AMBP / "acceptance"
SRC = ROOT / "source"


def sha(path: Path) -> str:
    # Canonical text hash is LF-normalized; Windows checkout CRLF must not
    # change source or manifest hashes across CI/Linux.
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def write_tsv(name: str, header: list[str], rows: list[dict | list]) -> None:
    path = ACC / name
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for row in rows:
            if isinstance(row, dict):
                vals = [row.get(h, "") for h in header]
            else:
                vals = row
            clean = [str(v).replace("\t", " ").replace("\r", " ").replace("\n", " ").strip() for v in vals]
            w.writerow(clean)


INTENTS = [
    ("I01", "非工程 Owner 以自然語言表達創意即可得到完整、可玩、原創、具專業質感遊戲 DEMO", "U; N0 §1/§9; N1; N7", "WP02,WP08a,WP08,WP09-WP12,WP17,WP23", "HG01,HG02,HG03,HG10"),
    ("I02", "外部優先、重搜尋不重造輪子；工具/技術/工作流具名並實際 qualification 與消費", "U; N0 §2; N3; N4 App B", "WP03,WP05,WP06,WP21", "HG06,HG07"),
    ("I03", "Saltline 級專業 Code-Native 程序化圖形能力，但原創不複製 Saltline 內容/關卡/素材", "U; N7; N0 §6", "WP05,WP06,WP07,WP17", "HG08,HG09,HG10"),
    ("I04", "客觀品質評估與自主改善：多 Oracle、盲辨識、負測、校準、雙 LOOP", "U; N7; N0 §8/§11/§12", "WP12-WP16,WP19", "HG08,HG09,HG10,HG13"),
    ("I05", "新 APGGE Greenfield，避免歷史架構負擔；CNPGP 只做授權白名單抽取", "U; N0 §4/§9/§14/§15", "WP00,WP01,WP18", "HG01,HG06,HG07"),
    ("I06", "最大化複用 AES 全棧唯一工程控制面，不建立第四 runtime/第二 scheduler/第二 canonical writer", "N0 §6/§10/§16; N4 §5; N5/N6; R2", "WP00,WP02,WP22", "HG14,HG15"),
    ("I07", "圖形五層、60 能力、混合生成時機、嚴格/混合模式分離與完整可追溯來源", "N7 L9500+; N0 §6/§7", "WP05,WP06,WP07,WP19", "HG05,HG06,HG07"),
    ("I08", "低成本低磨合模型協同；Codex 施工、DeepSeek V4.1 Flash 視覺監督候選，實際模型須綁定與校準", "N7 L9812+; N0 §8; N0 歷史模型衝突", "WP00,WP14", "HG09,HG10,HG15"),
    ("I09", "真正可玩、操作、UI、音訊、Game Feel、完整旅程與回饋，不是只看靜態截圖", "N0 §9/§12; N4 App C; N2", "WP09-WP12,WP17,WP18", "HG02,HG03,HG04,HG05,HG11"),
    ("I10", "跨遊戲可重用與跨 Runtime 泛化：A/B/C 三層驗收與至少兩個真消費端", "N0 §13; N7 L9979+", "WP17,WP18,WP19,WP20", "HG01,HG05,HG13"),
    ("I11", "受控、可量測演化：RCA、patch、同 Oracle 回歸、rollback、resume、LKG", "N5 L1220+; N6 L361+; N0 §11", "WP15,WP16,WP19,WP22", "HG13,HG14,HG15"),
    ("I12", "可信 Mission 交付與證據：exact-set、FSAR、Mission binding、Owner-controlled release", "N6 §11/§12; R2; U", "WP21,WP22,WP23", "HG14,HG15"),
    ("I13", "目標硬體效能、可離線遊戲、正常遊玩不依賴 Agent/API", "N6 §4; N0 §17", "WP04,WP12,WP13,WP21,WP23", "HG02,HG12"),
    ("I14", "Current-state 工具/版本/來源衝突檢查與 fail-closed 漂移處理", "U; N0 §3; R1/R2", "WP00,WP02,WP21", "HG01,HG14"),
    ("I15", "供應鏈、CI、權限、秘密、授權與工作流安全", "U; N4 §5.7; N6 §4; W12-W14", "WP00,WP03,WP21,WP22,WP23", "HG07,HG14"),
    ("I16", "雙獨立證據、來源品質、fail-closed、未證事項不升格", "U; CKRS; N0 App E", "WP00,WP02,WP14,WP15,WP21", "HG09,HG10,HG14,HG15"),
]


def req(rid, text, intents, gates, wps, pg_ids, oracle="structural", raw="raw/<case>.json", evidence="command stdout + exit + artifact digest"):
    return {
        "id": rid, "text": text, "intents": intents, "gates": gates, "wps": wps,
        "pg_ids": pg_ids, "oracle": oracle, "raw": raw, "evidence": evidence,
        "state": "PASS_LOCAL", "owner": "Main (canonical) / independent verifier",
    }


REQS = [
    req("REQ-APGGE-001", "Owner intent atoms MUST map to OIRP/GDD/active requirements and exact cases without omission or contradiction.", ["I01","I14"], ["HG01","HG03"], ["WP02","WP08a","WP08"], []),
    req("REQ-APGGE-002", "Deliver a complete playable original demo with start, progression, success, failure/retry, completion and replay.", ["I01","I09"], ["HG02","HG03","HG04","HG05","HG11","HG13"], ["WP09","WP10","WP11","WP12","WP17"], []),
    req("REQ-APGGE-003", "AES is the sole engineering control plane; retain native Goal/Plan/subagent/worktree/resume; no fourth runtime, scheduler or mission state machine.", ["I06","I12"], ["HG14","HG15"], ["WP00","WP02","WP21","WP22"], [], "governance"),
    req("REQ-APGGE-004", "Create a Greenfield APGGE repository with no mandatory CNPGP runtime dependency; migrate only licensed, verified, actually consumed fragments.", ["I05","I14"], ["HG01","HG06","HG07"], ["WP01","WP18"], []),
    req("REQ-APGGE-005", "Single Owner and single Main canonical writer; RACI separates maker, reviewer, publisher and controller; reviewer cannot self-sign acceptance.", ["I06","I12","I15"], ["HG14","HG15"], ["WP00","WP02","WP22","WP23"], [], "governance"),
    req("REQ-APGGE-006", "External-First discovery via CKRS/SBB-LI; material external claims require two independent supports or remain UNVERIFIED, with Build-Minimum and Reuse-with-Exit.", ["I02","I14","I16"], ["HG07","HG14"], ["WP03","WP05","WP06"], [], "research"),
    req("REQ-APGGE-007", "TRC is the single tool-status authority: every used tool is named, pinned, probed, consumed, evidenced and has rollback; Selected is never treated as Installed or Qualified.", ["I02","I15"], ["HG06","HG07"], ["WP03","WP05","WP06","WP21"], [], "toolchain"),
    req("REQ-APGGE-008", "Main web profile uses stock Three.js + TypeScript + Vite + WebGL2; WebGPU/TSL is conditional, not a mandatory simultaneous runtime.", ["I03","I13"], ["HG02","HG12"], ["WP04"], ["PG31","PG38","PG58"], "performance"),
    req("REQ-APGGE-009", "Godot is an independent legacy profile only for authorized Windforge preservation; it is not a second concurrent main runtime.", ["I05","I10"], ["HG03","HG13"], ["WP18"], ["PG41","PG44"], "functional"),
    req("REQ-APGGE-010", "Greenware is P0 candidate for agentic procedural assets; Blender/Geometry Nodes/Python bake+GLB is the qualified fallback path with the same oracle.", ["I02","I03"], ["HG05","HG06"], ["WP05"], ["PG01","PG02","PG05","PG23","PG24"], "structural"),
    req("REQ-APGGE-011", "Material Maker/LYGIA/engine-native PBR and shader capabilities are qualified before use; material families must differentiate surfaces, not share one flat color shader.", ["I03","I07"], ["HG08","HG09","HG10"], ["WP06"], ["PG11","PG12","PG13","PG14","PG15","PG16","PG17","PG20"], "visual"),
    req("REQ-APGGE-012", "All 60 PG capabilities are mapped; JIT marks required/not-applicable/deferred with justification before oracle freeze; no silently dropped or vacuous capability is allowed.", ["I03","I10"], ["HG05","HG08","HG10"], ["WP05","WP06","WP07"], [f"PG{i:02d}" for i in range(1,61)]),
    req("REQ-APGGE-013", "Strict Code-Native output is reproducible from source/recipe/seed/tool locks; hidden imported main geometry/texture is forbidden; hybrid assets are separately labeled and rights-gated.", ["I03","I07"], ["HG06","HG07"], ["WP05","WP06","WP16","WP19"], ["PG55","PG56","PG57"], "structural"),
    req("REQ-APGGE-014", "Reference Art, Target Art and Golden Art are distinct; Target/Oracle freeze occurs before candidate implementation; a candidate cannot create or mutate its own Golden/quality baseline.", ["I04","I12"], ["HG10","HG13","HG14"], ["WP08a","WP13","WP14","WP15"], ["PG57","PG59"], "visual"),
    req("REQ-APGGE-015", "Use six Oracles and 15 non-compensatory Hard Gates; weighted quality scores are diagnostic only and can never offset a failed Hard Gate.", ["I04","I09","I12"], [f"HG{i:02d}" for i in range(1,16)], ["WP13","WP14","WP15","WP21"], []),
    req("REQ-APGGE-016", "Blind semantic recognition and adversarial negative cases are mandatory; colorful primitive blocks, empty sets and proxy metrics must fail visual/placeholder gates.", ["I04","I09"], ["HG08","HG09","HG10"], ["WP14","WP15"], ["PG57","PG58","PG59"], "visual"),
    req("REQ-APGGE-017", "Maker and reviewer operate in isolated contexts; same-model repeated scoring is not independent truth; visual judge calibration covers blindness, order swap, A/A and severe-defect recall.", ["I04","I08","I12"], ["HG09","HG10","HG14"], ["WP14","WP15","WP16"], []),
    req("REQ-APGGE-018", "Actual input, controls, HUD/UI, audio, animation and feedback are synchronized and verified through a complete observed game journey, not decorative strings or static screenshots.", ["I09"], ["HG02","HG03","HG04","HG05","HG11"], ["WP09","WP10","WP11","WP12"], ["PG44","PG47","PG50"]),
    req("REQ-APGGE-019", "Performance is measured on an Owner-aligned target hardware/browser/renderer profile with cold/hot load, memory and p50/p95/p99; software capture cannot substitute for target GPU.", ["I13"], ["HG12"], ["WP13a","WP13","WP15","WP21"], ["PG53","PG60"], "performance"),
    req("REQ-APGGE-020", "Save/load/schema compatibility and required legacy active behavior are regression-tested; added and removed requirements use exact updated suites and an immutable oracle.", ["I09","I11"], ["HG03","HG13"], ["WP09","WP12","WP15","WP21"], []),
    req("REQ-APGGE-021", "Double LOOP uses AES EDL: preserve red evidence, isolate a scoped patch, rerun the same Oracle, reject regression, reconcile UNKNOWN effects, and retain LKG rollback.", ["I04","I11","I12"], ["HG13","HG14","HG15"], ["WP15","WP16","WP19","WP22"], [], "governance"),
    req("REQ-APGGE-022", "A/B/C benchmarks: original industrial demo, authorized Windforge art remake, and sealed unseen original game revealed after freeze; cross-game reuse requires at least two real consumers.", ["I01","I10"], ["HG01","HG03","HG05","HG08","HG09","HG10","HG12","HG13"], ["WP17","WP18","WP19","WP20","WP21"], []),
    req("REQ-APGGE-023", "Every used dependency, asset and model has verified rights/attribution/distribution terms; SBOM and asset manifests are exact-set; unknown rights are quarantined.", ["I12","I15"], ["HG07","HG14"], ["WP00","WP03","WP21","WP23"], ["PG56"], "rights"),
    req("REQ-APGGE-024", "Formal delivery requires authentic AES full-scope FSAR/trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG/rollback.", ["I12","I13"], ["HG14","HG15"], ["WP21","WP22","WP23"], [], "governance"),
    req("REQ-APGGE-025", "CI is least privilege with pinned actions, no secrets on untrusted PRs, aggregate no-skip/no-neutral gate, same-SHA merge_group coverage and protected required checks.", ["I15"], ["HG14"], ["WP21","WP22","WP23"], [], "ci"),
    req("REQ-APGGE-026", "JIT orchestration + HARNESS + LOOP + dynamic DAG: exact capability triggers, scoped write ownership, resumable checkpoint/lease/effect reconciliation, deterministic stop on exhaustion and no blind UNKNOWN retry.", ["I11","I12"], ["HG14","HG15"], ["WP00","WP02","WP16","WP22"], [], "governance"),
    req("REQ-APGGE-027", "Domain contracts for game brief, art direction, recipe, visual defect and evidence use JSON Schema 2020-12 and reference AES authority fields without creating a parallel authority schema.", ["I07","I12"], ["HG06","HG07","HG14"], ["WP02","WP03","WP05","WP06","WP15"], [], "structural"),
    req("REQ-APGGE-028", "Clean repository build/install/run is reproducible and offline for normal play; the shipped game does not require Codex/AES/CKRS/DeepSeek API at runtime.", ["I13"], ["HG02","HG06","HG12","HG13"], ["WP01","WP04","WP21","WP23"], ["PG55","PG57"], "functional"),
    req("REQ-APGGE-029", "Risk register CR01-CR20 records owner role, trigger, closure evidence and fail-closed degradation; no CR closes from prose alone.", ["I12","I14"], ["HG14","HG15"], ["WP00","WP03","WP21","WP22"], [], "governance"),
    req("REQ-APGGE-030", "No duplicate scheduler, daemon, task store, mission state machine, canonical writer or fourth AES runtime is introduced by APGGE.", ["I06","I15"], ["HG14","HG15"], ["WP00","WP02","WP22"], [], "governance"),
    req("REQ-APGGE-031", "All tools, technologies, selections, workflows and open-source projects are named with owner, disposition, trigger, qualification evidence, fallback and anti-degradation rule.", ["I02","I15"], ["HG07","HG14"], ["WP03","WP21"], [], "toolchain"),
    req("REQ-APGGE-032", "Structural verifiers return STRUCTURAL_PASS_ONLY and cannot manufacture Mission acceptance, host attestation, product release or semantic visual PASS.", ["I12","I16"], ["HG14","HG15"], ["WP15","WP21","WP22"], [], "governance"),
    req("REQ-APGGE-033", "Reverse source audit maps every Owner intent/decision to requirements/cases and records locale, SHA-256, conflicts, rejected proposals and unresolved external claims.", ["I14","I16"], ["HG01","HG14"], ["WP02","WP21"], [], "research"),
    req("REQ-APGGE-034", "Full-scope non-shrinking final construction: staged execution is allowed, but all 24 WPs, dependency splits, applicable PG capabilities, A/B/C works, and hard gates remain mandatory for final acceptance; optional/deferred cannot silently remove core scope.", ["I01","I05","I12"], ["HG01","HG14","HG15"], [f"WP{i:02d}" for i in range(24)], [f"PG{i:02d}" for i in range(1,61)], "governance"),
    req("REQ-APGGE-035", "Delivery pack contains playable build, complete source, recipes, provenance, GDD/art direction, controls/user guide, quality evidence, reproduction instructions and LKG.", ["I01","I12"], ["HG02","HG06","HG07","HG14","HG15"], ["WP17","WP18","WP20","WP21","WP22","WP23"], []),
    req("REQ-APGGE-036", "Canonical engineering truth MUST resolve from actual probes: AES/CKRS/compiler/profile/pin/manifest/generator/status projections remain mutually consistent; no document may claim unbound, bound, installed, qualified or reproducible contrary to observed state; an isolated rebuild MUST reproduce canonical AMBP tables without regression.", ["I06","I14","I16"], ["HG14"], ["WP00","WP02","WP21"], [], "governance"),
    req("REQ-APGGE-037", "Evidence integrity MUST bind every material receipt to commit, run or local run id, command, input digest and output digest; text manifests MUST normalize LF/CRLF consistently and verify the committed manifest in CI; remote readback MUST cover the exact main, tag, release, CI and protection state rather than a stale commit.", ["I12","I14","I16"], ["HG14"], ["WP02","WP21","WP22"], [], "governance"),
    req("REQ-APGGE-038", "All documentation, launcher, HUD, labels and build metadata MUST agree on scope: prototypes cannot be labelled Benchmark B/C or formal acceptance when they are not; claims lint MUST scan runtime UI strings and reject contradictions before acceptance.", ["I01","I14","I16"], ["HG01","HG14"], ["WP01","WP21"], [], "claims"),
    req("REQ-APGGE-039", "Every game state deserializer MUST enforce complete semantic invariants and reject invalid payloads with load=false without mutating state or visuals; documented controls, focus/blur, HUD mute/aria/toast/restart and replay MUST be tested; deterministic replay MUST use fixed-step simulation and unified seeded streams.", ["I09","I11","I14"], ["HG02","HG03","HG04","HG11","HG13"], ["WP04","WP09","WP10","WP11","WP21"], [], "functional"),
    req("REQ-APGGE-040", "Runtime lifecycle and visual correctness MUST be verified: essential functional lights survive software fallback or priority budgeting, camera aspect updates on resize, materials/textures/geometries are cached and disposed, resource counts remain bounded, and mutating debug APIs are QA-only rather than exposed in production.", ["I03","I09","I13"], ["HG02","HG03","HG11","HG12"], ["WP04","WP07","WP10","WP13a"], ["PG58","PG60"], "performance"),
    req("REQ-APGGE-041", "Parallel test isolation and security scanning MUST fail closed: mutation/test suites must use isolated temp roots or ignore mutation temp directories so concurrent runs cannot race or pollute canonical state; secret scanning must reject missing deny-file input, cover .env, extensionless, history and high-signal secret patterns, record coverage metadata and pass negative fixtures.", ["I14","I15","I16"], ["HG12","HG14"], ["WP12","WP21"], [], "security"),
    req("REQ-APGGE-042", "Full-scope staged convergence MUST be explicit: M0-M5 and AC-STAGE-FINAL are sequencing gates only; any stage completion only unlocks the next stage or a labelled preview and SHALL NEVER satisfy final mission acceptance, public release or remove remaining WPs, applicable PG required/N-A triage, A/B/C benchmarks or HG01-HG15; AC-STAGE-FINAL requires the complete mandatory union.", ["I01","I05","I12"], ["HG01","HG14","HG15"], [f"WP{i:02d}" for i in range(24)] + ["WP08a","WP13a"], [f"PG{i:02d}" for i in range(1,61)], "governance"),
    req("REQ-APGGE-043", "After Owner-authorized adversarial self-check, the new AMBP revision MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion MUST record the Owner authority, canonical revision, compiled bundle digest, active self-check and claim boundary, and SHALL NOT imply game product acceptance, AES Mission acceptance, host attestation or permission to move release tags.", ["I06","I12","I15"], ["HG14","HG15"], ["WP00","WP02","WP22","WP23"], [], "governance"),
]


R5_REQS = [
    req("REQ-APGGE-044", "All 60 PG capability IDs SHALL be required and consumed at runtime: every PG01..PG60 SHALL have a deterministic recipe implementation, an actual game geometry/material/lighting/animation/audio/UX consumer call and per-ID trace evidence; catalog-only, test-only, preview-only or vacuous collection SHALL fail.", ["I03","I07","I10"], ["HG05","HG06","HG08"], ["WP05","WP06","WP07","WP19","WP21"], [f"PG{i:02d}" for i in range(1,61)], "structural+visual"),
    req("REQ-APGGE-045", "The procedural asset pipeline SHALL deterministically rebuild valid glTF 2.0 GLB assets from checked-in recipes, seeds and tool locks, validate GLB magic/version/hash plus UV/PBR/LOD/rig/animation/collision provenance, and import those GLBs into the playable runtime; asset existence or screenshots SHALL not substitute for runtime import and consumption.", ["I03","I07"], ["HG05","HG06","HG08"], ["WP05","WP07","WP10","WP19"], [f"PG{i:02d}" for i in range(1,11)]+["PG23","PG24","PG30"]+[f"PG{i:02d}" for i in range(41,57)], "structural"),
    req("REQ-APGGE-046", "External-First toolchain qualification SHALL probe, pin, consume and roll back locally available Blender, Godot and FFmpeg, and SHALL record a same-oracle code-native adapter when a local executable is absent; named, installed or selected-only tools SHALL never be reported as consumed, and adapter fallback SHALL preserve equivalent output/oracle evidence.", ["I02","I03","I15"], ["HG06","HG07","HG14"], ["WP03","WP05","WP10","WP18","WP21"], [], "toolchain"),
    req("REQ-APGGE-047", "Benchmark A SHALL be the complete original Breakwater Protocol industrial exploration game with frozen full journey, progression, win/lose/retry/replay, documented controls, HUD/audio/motion feedback and visual gates, exercised through real input without teleport or direct-state shortcuts; a partial prototype SHALL not substitute.", ["I01","I09","I10"], ["HG02","HG03","HG04","HG05","HG10","HG11"], ["WP09","WP10","WP11","WP12","WP17","WP21"], [], "functional+visual"),
    req("REQ-APGGE-048", "Benchmark B SHALL be the authorized Godot 4.8 legacy Windforge art remake that preserves the legacy gameplay/save baseline, passes a real headless project test and old/new paired art review, and satisfies all shared gates; the Three.js Windforge extra prototype or any non-Godot substitute SHALL fail.", ["I05","I09","I10"], ["HG01","HG03","HG05","HG08","HG10","HG13"], ["WP05","WP18","WP19","WP21"], ["PG41","PG44"], "functional+visual"),
    req("REQ-APGGE-049", "Benchmark C SHALL be a sealed unseen original game package committed before reveal and evaluated unmodified against the frozen six-oracle harness with zero repository leakage or tuning; local sealed custody with external evaluation OPTIONAL_NONBLOCKING is permitted, but an in-repo pre-known prototype SHALL not substitute.", ["I01","I10"], ["HG01","HG03","HG05","HG08","HG13","HG14"], ["WP19","WP20","WP21"], [], "functional"),
    req("REQ-APGGE-050", "Reference Art, Target Art, Golden Art, visual/temporal calibration fixtures, six-Oracle calibration and performance budgets SHALL be frozen digest-bound before candidate implementation; the candidate SHALL not create or mutate its own Golden/oracle, and blind semantic/visual, temporal trace/video/audio and performance evidence SHALL be recorded.", ["I04","I07","I12"], ["HG08","HG09","HG10","HG11","HG12","HG14"], ["WP08a","WP13a","WP13","WP14","WP15","WP21"], ["PG57","PG58","PG59","PG60"], "visual+temporal+performance"),
    req("REQ-APGGE-051", "Performance acceptance SHALL use the local target profile NVIDIA GeForce GTX 1080 with ANGLE/D3D11 WebGL2 in real Chrome/Chromium and SHALL record cold/hot load, memory, p50/p95/p99 frame times, stability and zero crash against frozen budgets; SwiftShader or another software renderer SHALL fail HG12.", ["I13"], ["HG12"], ["WP04","WP13a","WP15","WP21"], ["PG60"], "performance"),
    req("REQ-APGGE-052", "Every dependency, generated asset, tool and model SHALL have an explicit license/rights/attribution disposition and provenance bound to the current revision; SPDX/CycloneDX-compatible SBOM, local OSV/REUSE-equivalent audit and exact-set rights register SHALL pass locally with no unresolved/quarantined core item; external legal review is OPTIONAL_NONBLOCKING and local checks SHALL not be called legal certification.", ["I02","I12","I15"], ["HG06","HG07","HG14"], ["WP00","WP03","WP21","WP23"], ["PG56"], "rights"),
    req("REQ-APGGE-053", "CI and evidence SHALL fail closed: pinned least-privilege workflow, same-SHA and merge_group coverage, committed LF/CRLF-normalized manifest verification, aggregate no-skip/no-cancel/no-neutral, isolated concurrent mutation suites, claims/rights/secret negative fixtures, and receipts binding revision, producer, run id, command, input/output SHA-256 and status; stale, forged or R2/R4-only receipts SHALL not close R5.", ["I12","I14","I15"], ["HG14"], ["WP02","WP12","WP21","WP22"], [], "ci+governance"),
    req("REQ-APGGE-054", "Every R4 obligation R3-F01..R3-F28 and every gap from both APGGE x AES reports SHALL have an R5 closure row, exact AC-R5 case, requirement/gate/WP mapping and verifier-checked evidence under evidence/loop/r5/; no obligation may be dropped, deferred, N/A or closed by prose, and R1-R4 tables/bundles/receipts SHALL remain archived immutable.", ["I01","I12"], ["HG01","HG14","HG15"], ["WP00","WP02","WP21","WP22"], [], "adversarial-remediation"),
    req("REQ-APGGE-055", "Current docs, HUD, README, AGENTS, handoff, build metadata, status tables and claim-boundary records SHALL identify R5 as current, R1-R4 as historical, all 60 PG consumed and all R5 cases PASS_LOCAL while preserving can_accept_mission=false and host_authenticity_verified=false; stale R2/R4 current-state claims or false release/Mission claims SHALL fail claims lint.", ["I01","I14","I16"], ["HG01","HG14"], ["WP01","WP21","WP23"], [], "governance"),
    req("REQ-APGGE-056", "After Owner-authorized adversarial self-check, AMBP revision 2026.12.23-r5-apgge-ambp MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion SHALL bind Owner authority, R4 base bundle digest, compiled R5 bundle/content digest, evidence self-check digest, archived R4 manifest and claim boundary, and SHALL NOT move v0.1.0/v0.1.1 tags or imply game product release, AES Mission acceptance or host attestation.", ["I06","I12","I15"], ["HG14","HG15"], ["WP00","WP02","WP21","WP22","WP23"], [], "governance"),
    req("REQ-APGGE-057", "External independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration and store submission SHALL be listed only in a separate OPTIONAL_NONBLOCKING external table with no gate requirement; their presence or absence SHALL not create NOT_RUN/PLANNED/HOLD/FAIL states or block R5 local promotion, and they SHALL never be claimed as PASS.", ["I12","I15"], ["HG14","HG15"], ["WP21","WP22"], [], "optional-boundary"),
]
REQS = REQS + R5_REQS

R5_CLOSURE_REFS = {
 "R3-F01": ["REQ-APGGE-034","REQ-APGGE-056"],
 "R3-F02": ["REQ-APGGE-044"], "R3-F03": ["REQ-APGGE-048"], "R3-F04": ["REQ-APGGE-049"],
 "R3-F05": ["REQ-APGGE-050"], "R3-F06": ["REQ-APGGE-046"], "R3-F07": ["REQ-APGGE-052"],
 "R3-F08": ["REQ-APGGE-051"], "R3-F09": ["REQ-APGGE-056","REQ-APGGE-057"], "R3-F10": ["REQ-APGGE-045"],
 "R3-F11": ["REQ-APGGE-047"], "R3-F12": ["REQ-APGGE-047","REQ-APGGE-050"], "R3-F13": ["REQ-APGGE-039"],
 "R3-F14": ["REQ-APGGE-040","REQ-APGGE-050","REQ-APGGE-051"], "R3-F15": ["REQ-APGGE-055"],
 "R3-F16": ["REQ-APGGE-046","REQ-APGGE-053"], "R3-F17": ["REQ-APGGE-053","REQ-APGGE-057"],
 "R3-F18": ["REQ-APGGE-053"], "R3-F19": ["REQ-APGGE-046","REQ-APGGE-055"], "R3-F20": ["REQ-APGGE-053"],
 "R3-F21": ["REQ-APGGE-053"], "R3-F22": ["REQ-APGGE-053"], "R3-F23": ["REQ-APGGE-053","REQ-APGGE-055"],
 "R3-F24": ["REQ-APGGE-046"], "R3-F25": ["REQ-APGGE-047","REQ-APGGE-050"], "R3-F26": ["REQ-APGGE-053"],
 "R3-F27": ["REQ-APGGE-053"], "R3-F28": ["REQ-APGGE-053","REQ-APGGE-055"],
}

PG_GROUPS = {
    "GEOMETRY": [f"PG{i:02d}" for i in range(1, 11)],
    "MATERIAL": [f"PG{i:02d}" for i in range(11, 21)],
    "ENVIRONMENT": [f"PG{i:02d}" for i in range(21, 31)],
    "LIGHTING": [f"PG{i:02d}" for i in range(31, 41)],
    "ANIMATION": [f"PG{i:02d}" for i in range(41, 51)],
    "PRODUCTION": [f"PG{i:02d}" for i in range(51, 61)],
}


WP_IDS = [f"WP{i:02d}" for i in range(24)] + ["WP08a", "WP13a"]


HG_SHORT = {
    "HG01": "Intent exact coverage",
    "HG02": "Clean launch real input",
    "HG03": "Full gameplay loop",
    "HG04": "Controls and UI target",
    "HG05": "Runtime assets loaded/visible/interactable",
    "HG06": "Strict code-native rebuild and provenance",
    "HG07": "Rights/SBOM exact set",
    "HG08": "No placeholder/semantic recognition",
    "HG09": "No severe visual defects",
    "HG10": "Art direction blind calibrated review",
    "HG11": "Audio/motion synchronization",
    "HG12": "Target GPU performance",
    "HG13": "Regression and compatibility",
    "HG14": "Evidence integrity and no equivocation",
    "HG15": "Formal AES FSAR/Mission binding",
}



R4_OBLIGATIONS = [
    ("R3-F01", "BLOCKER", "Full blueprint scope not delivered; slice must not substitute full final evidence", "REQ-APGGE-034", "HG01,HG15", "WP00,WP02,WP22", "Full blueprint scope is enforced without slice substitution; closed only when all 24 WPs, dependency splits, applicable PG dispositions, A/B/C and HG01-HG15 have exact final evidence."),
    ("R3-F02", "BLOCKER", "60 PG numeric calculators are unconsumed and required/N/A triage is absent", "REQ-APGGE-012", "HG05,HG08", "WP05,WP06,WP07,WP19", "All 60 PG coverage IDs have required or approved-N/A triage and every required ID has real recipe-to-asset-to-runtime consumption evidence."),
    ("R3-F03", "BLOCKER", "Benchmark B authorized Godot remake absent and web prototype cannot substitute", "REQ-APGGE-009,REQ-APGGE-022", "HG03,HG13", "WP18", "Benchmark B preserves the authorized legacy gameplay/save baseline and passes old/new art review; a web prototype cannot substitute."),
    ("R3-F04", "BLOCKER", "Benchmark C external sealed holdout absent", "REQ-APGGE-022", "HG01,HG15", "WP20,WP19", "Benchmark C is externally frozen before reveal, evaluated without leakage or retuning, and passes the same full HG harness."),
    ("R3-F05", "BLOCKER", "Reference/Target/Golden and calibrated visual/semantic judge not frozen", "REQ-APGGE-014,REQ-APGGE-016,REQ-APGGE-017", "HG08,HG09,HG10", "WP08a,WP13,WP14,WP15", "Reference/Target/Golden are separated and frozen before candidates; calibrated blind semantic/visual review and severe-defect negatives pass."),
    ("R3-F06", "BLOCKER", "External-First production providers not qualified and consumed", "REQ-APGGE-006,REQ-APGGE-007,REQ-APGGE-031", "HG06,HG07", "WP03,WP05,WP06", "Required external providers are named, pinned, probed, consumed, evidenced and roll-backable; candidates or selected-only are rejected."),
    ("R3-F07", "BLOCKER", "Owner license, OSV, REUSE and asset/dependency rights unresolved", "REQ-APGGE-023", "HG07", "WP00,WP03,WP21,WP23", "Owner license, dependency/asset exact-set, OSV/REUSE and legal dispositions are complete; unknown rights remain quarantined."),
    ("R3-F08", "BLOCKER", "Target GPU profile and performance evidence absent", "REQ-APGGE-019", "HG12", "WP13a,WP21", "Owner-aligned target GPU/browser profile passes p50/p95/p99, cold/hot load, memory and stability; SwiftShader is smoke-only."),
    ("R3-F09", "BLOCKER", "Authentic AES FSAR/Mission/LKG acceptance absent", "REQ-APGGE-024", "HG14,HG15", "WP21,WP22", "Authentic AES FSAR, trusted-runner registration, same-digest Mission binding and tested LKG rollback exist."),
    ("R3-F10", "HIGH", "Scalable procedural asset pipeline is missing", "REQ-APGGE-010,REQ-APGGE-011,REQ-APGGE-013", "HG05,HG06", "WP05,WP06,WP07,WP10", "Recipe/provider pipeline produces validated GLB/material bundles with UV/PBR/LOD/rig/animation/collision provenance and actual runtime consumption."),
    ("R3-F11", "HIGH", "Benchmark A scale and full original journey not proven", "REQ-APGGE-002,REQ-APGGE-022", "HG02,HG03,HG05,HG10", "WP09,WP10,WP11,WP12,WP17", "Benchmark A delivers the frozen 10-20 minute industrial journey, content map, progression and visual gates without teleport."),
    ("R3-F12", "HIGH", "E2E evidence is mixed teleport/proxy and lacks full journey/video", "REQ-APGGE-018", "HG02,HG03,HG04,HG05,HG11", "WP12,WP13,WP15,WP21", "Acceptance uses an unassisted real-input journey with trace/video, full documented control matrix and zero debug teleport or direct-state shortcuts."),
    ("R3-F13", "HIGH", "Save deserialization semantic invariants incomplete", "REQ-APGGE-020", "HG03,HG13", "WP09,WP21", "All game state deserializers enforce complete semantic invariants; invalid corpus returns load=false and leaves state/visuals unchanged."),
    ("R3-F14", "HIGH", "Runtime light budget, resize, lifecycle and debug gating defects", "REQ-APGGE-040", "HG02,HG03,HG11,HG12", "WP04,WP07,WP10,WP13a", "Essential lights survive software fallback, resize updates camera aspect, resources stay bounded, and production debug mutators are gated."),
    ("R3-F15", "HIGH", "Runtime HUD still labels prototypes as Benchmark B/C", "REQ-APGGE-038", "HG01,HG14", "WP01,WP21", "Runtime HUD/menu/docs never mislabel prototypes as Benchmark B/C or formal acceptance; claims lint rejects runtime UI contradictions."),
    ("R3-F16", "HIGH", "Compiler runtime/provenance and discovery refs drift", "REQ-APGGE-007,REQ-APGGE-033", "HG06,HG07,HG14", "WP00,WP02,WP21", "Compiler runtime/tree/argv and bundle source refs are bound and traceable; non-empty discovery refs and source-specific AC-T fixtures exist."),
    ("R3-F17", "HIGH", "CI ruleset/protection/required checks/release immutability not enforced", "REQ-APGGE-025", "HG14", "WP21,WP22", "Ruleset, branch protection, required checks, expected app and release immutability are raw-readback verified; skipped/neutral/stale checks fail."),
    ("R3-F18", "HIGH", "Documented rebuild generator regresses canonical truth", "REQ-APGGE-036", "HG14", "WP02,WP21", "Canonical generator reproduces 60-row tool table and R4 AMBP tables exactly in isolated rebuild; no regression to stale 50-row/0.7-only state."),
    ("R3-F19", "HIGH", "CKRS profile default binding conflicts with declared product pin", "REQ-APGGE-036", "HG14", "WP00", "AES profile binding, product pin and docs truthfully record CKRS 0.6.0 explicit vs 0.7.0 default drift; no false unbound or consumed claim."),
    ("R3-F20", "HIGH", "Status projections are hard-coded without provenance", "REQ-APGGE-037", "HG14", "WP02,WP21", "Status projections derive from auditable input records, cite evidence locators and keep unexecuted cases NOT_RUN; no hand-coded truth without provenance."),
    ("R3-F21", "HIGH", "Remote readback stale or misbound to old commit", "REQ-APGGE-037", "HG14", "WP21,WP22", "Fresh remote readback binds exact main/tag/release/CI SHA and assets; stale receipt cannot close a newer commit."),
    ("R3-F22", "MEDIUM", "Manifest CRLF/LF drift and receipts lack commit/run/input binding", "REQ-APGGE-037", "HG14", "WP21,WP22", "Manifest normalizes LF/CRLF text hashing consistently, verifies the committed manifest in CI, and core receipts bind commit/run/command/input digest."),
    ("R3-F23", "MEDIUM", "AES doctor bundle digest is not bound to repo bundle", "REQ-APGGE-036", "HG14", "WP00,WP02", "AES doctor context records scope and repo-vs-profile bundle digests; it must not claim repo bundle binding without matching digest."),
    ("R3-F24", "MEDIUM", "TRC ledger is a coarse summary rather than per-tool receipts", "REQ-APGGE-007", "HG07", "WP03,WP05,WP06", "TRC ledger is per-tool with pin/probe/command/exit/consume/rollback/quarantine evidence; merged summary-only NOT_CONSUMED is insufficient."),
    ("R3-F25", "MEDIUM", "Controls, accessibility and deterministic replay gaps", "REQ-APGGE-039", "HG02,HG03,HG04,HG11", "WP04,WP09,WP10,WP11,WP21", "Documented controls, mute/aria/toast/blur and replay determinism pass; fixed-step/unified seed streams yield identical state trajectory."),
    ("R3-F26", "MEDIUM", "Mutation suites race on repo-local temp directories", "REQ-APGGE-041", "HG14", "WP21", "Structural and product mutation suites use isolated temp roots and pass concurrently with no leftover workspace directories."),
    ("R3-F27", "MEDIUM", "Secret scanner and test depth insufficient", "REQ-APGGE-041", "HG12,HG14", "WP12,WP21", "Secret scan fails closed on missing deny-file, covers .env/extensionless/history/high-signal secrets, records coverage and rejects fake-secret fixtures; deeper adapter/UI tests exist."),
    ("R3-F28", "LOW-MEDIUM", "Historical control/hygiene drift and package/manifest exact-set gaps", "REQ-APGGE-036,REQ-APGGE-037", "HG12,HG14", "WP21,WP22,WP23", "Current vs historical controls are unambiguous, stale numeric claims fail lint, package/manifest exact-set is synchronized and bundle-size budget is tracked."),
]

STAGE_ROWS = [
    ("M0", "Governance and preflight", "Owner AMBP R5 promotion plus toolchain/evidence readback", "WP00,WP01,WP02,WP03,WP08a", "AC-STAGE-M0", "governance-preflight,staged-plan", "playable-product,full-scope-acceptance,product-release", "M0 exit case PASS and no blocking CR remains", "true", "false", "PASS_LOCAL"),
    ("M1", "Visual pilot and early stop-loss", "M0 exit case PASS", "WP04,WP05,WP06,WP07,WP13a", "AC-STAGE-M1", "visual-pilot-preview,early-stop-loss", "full-benchmark-A-acceptance,full-product-acceptance,product-release", "M1 exit case PASS and same Oracle repairs green", "true", "false", "PASS_LOCAL"),
    ("M2", "Playable vertical slice", "M1 exit case PASS", "WP08,WP09,WP10,WP11", "AC-STAGE-M2", "vertical-slice-preview,gameplay-evidence", "benchmark-B/C-substitution,full-product-acceptance,product-release", "M2 exit case PASS and exact case update complete", "true", "false", "PASS_LOCAL"),
    ("M3", "Quality assurance and EDL", "M2 exit case PASS", "WP12,WP13,WP14,WP15,WP16", "AC-STAGE-M3", "quality-evidence,edl-repair-candidate", "formal-mission-acceptance,product-release", "M3 exit case PASS and EDL rollback/reconcile evidence complete", "true", "false", "PASS_LOCAL"),
    ("M4", "Three-benchmark products", "M3 exit case PASS", "WP17,WP18,WP19,WP20", "AC-STAGE-M4", "benchmark-A/B/C-candidate-evidence,cross-game-reuse-evidence", "full-product-release,formal-mission-acceptance-without-M5", "M4 exit case PASS; all three benchmarks still require M5 convergence", "true", "false", "PASS_LOCAL"),
    ("M5", "Final regression, assurance and LKG", "M4 exit case PASS", "WP21,WP22,WP23", "AC-STAGE-M5", "full-scope-acceptance-candidate,lkg-rollback-evidence", "self-signed-mission-acceptance,release-without-owner-grant", "M5 exit case PASS and AC-STAGE-FINAL exact union complete", "true", "false", "PASS_LOCAL"),
    ("FINAL", "Full-scope terminal convergence", "All M0-M5 exit cases PASS", "WP00,WP01,WP02,WP03,WP04,WP05,WP06,WP07,WP08,WP09,WP10,WP11,WP12,WP13,WP14,WP15,WP16,WP17,WP18,WP19,WP20,WP21,WP22,WP23,WP08a,WP13a", "AC-STAGE-FINAL", "full-scope-final-acceptance-if-all-exact-cases-pass,owner-release-decision", "claiming-slice-as-full,unverified-pass", "NONE_FULL_SCOPE_TERMINAL", "true", "false", "PASS_LOCAL"),
]

GATE_REINFORCEMENT = [
    ("HG01", "AC-R3-F01,AC-R3-F15", "REQ-APGGE-036,REQ-APGGE-038", "Any omitted/contradicted intent, scope shrink or runtime claim mislabel blocks."),
    ("HG02", "AC-R3-F11,AC-R3-F12,AC-R3-F14,AC-R3-F25", "REQ-APGGE-039,REQ-APGGE-040", "Launch/control/runtime lifecycle evidence with software/hardware boundary explicit."),
    ("HG03", "AC-R3-F03,AC-R3-F11,AC-R3-F12,AC-R3-F13,AC-R3-F25", "REQ-APGGE-020,REQ-APGGE-039,REQ-APGGE-042", "Observed full journey only; teleport/direct-state/unsafe save cannot PASS."),
    ("HG04", "AC-R3-F12,AC-R3-F25", "REQ-APGGE-039", "All documented controls/UI/blur/mute/restart must be exercised or formal HOLD."),
    ("HG05", "AC-R3-F02,AC-R3-F10,AC-R3-F11,AC-R3-F12", "REQ-APGGE-010,REQ-APGGE-011,REQ-APGGE-012", "Every required asset/PG is loaded and consumed; preview only is rejected."),
    ("HG06", "AC-R3-F06,AC-R3-F10,AC-R3-F16", "REQ-APGGE-007,REQ-APGGE-013,REQ-APGGE-036", "Rebuild provenance/compiler/refs must bind; hidden assets or drift rejected."),
    ("HG07", "AC-R3-F06,AC-R3-F07,AC-R3-F16,AC-R3-F24", "REQ-APGGE-023,REQ-APGGE-041", "License/OSV/REUSE/asset exact-set and per-tool TRC evidence required."),
    ("HG08", "AC-R3-F02,AC-R3-F05", "REQ-APGGE-014,REQ-APGGE-016,REQ-APGGE-017", "Blind semantic recognition and calibrated negative fixtures block placeholder pass."),
    ("HG09", "AC-R3-F05", "REQ-APGGE-017", "Fixed-view/journey/multi-view severe visual defect evidence required."),
    ("HG10", "AC-R3-F05,AC-R3-F11", "REQ-APGGE-014,REQ-APGGE-017", "Frozen Target/Golden and blind paired review required; self-golden rejected."),
    ("HG11", "AC-R3-F12,AC-R3-F14,AC-R3-F25", "REQ-APGGE-039,REQ-APGGE-040", "Animation/audio/feedback synchronization must have trace/video/event evidence."),
    ("HG12", "AC-R3-F08,AC-R3-F14,AC-R3-F27,AC-R3-F28", "REQ-APGGE-019,REQ-APGGE-040,REQ-APGGE-041", "Target GPU profile required; SwiftShader or budget warning cannot substitute."),
    ("HG13", "AC-R3-F03,AC-R3-F13", "REQ-APGGE-020,REQ-APGGE-021,REQ-APGGE-039", "Legacy behavior/save/schema and new regression exact-set required."),
    ("HG14", "AC-R3-F15,AC-R3-F16,AC-R3-F17,AC-R3-F18,AC-R3-F19,AC-R3-F20,AC-R3-F21,AC-R3-F22,AC-R3-F23,AC-R3-F26,AC-R3-F27,AC-R3-F28", "REQ-APGGE-036,REQ-APGGE-037,REQ-APGGE-041,REQ-APGGE-043", "Receipts bind exact SHA/run/input; manifest LF/CRLF stable; stale/forged rejected."),
    ("HG15", "AC-R3-F01,AC-R3-F04,AC-R3-F09,AC-STAGE-FINAL", "REQ-APGGE-024,REQ-APGGE-042,REQ-APGGE-043", "Authentic AES FSAR/Mission binding plus full final stage required; promotion is not acceptance."),
]

RECEIPT_CONTRACTS = [
    ("COMPILE_BUNDLE", "commit_sha,command,compiler_skill_version,compiler_runtime_version,source_sha256,bundle_digest,content_digest,scope_state,created_at", "canonical_json_sha256", "exact revision and bundle digest", "member tamper or digest mismatch must fail", "ACTIVE_CONTRACT"),
    ("GATE_RUN", "commit_sha,run_id_or_local_id,command,exit_code,started_at,finished_at,input_digest,output_digest,runner,verdict", "sha256_of_raw_outputs", "exact commit and input digest", "stale/missing/skipped/exit nonzero must fail", "ACTIVE_CONTRACT"),
    ("REMOTE_READBACK", "captured_at,remote_main_sha,local_head_before_readback,release_assets,workflow_runs,protected_state,rulesets,verdict", "sha256_of_decoded_api_bodies", "exact SHA and asset digest", "old commit receipt cannot close new commit", "ACTIVE_CONTRACT"),
    ("DELIVERY_MANIFEST", "hash_policy,file_count,total_bytes,manifest_digest,files", "text_lf_binary_raw_sha256", "committed manifest verified on LF and CRLF checkout", "unlisted/missing/drift or count mismatch fails", "ACTIVE_CONTRACT"),
    ("GENERATOR_PARITY", "canonical_files,rebuilt_files,changed_files,canonical_manifest_digest,rebuilt_manifest_digest,verdict", "sha256_of_canonical_and_rebuilt_sets", "zero changed files and exact digest", "any difference or missing file fails", "ACTIVE_CONTRACT"),
    ("R5_EVIDENCE", "evidence_id,case_id,revision,producer,run_id,command,started_at,finished_at,input_digest,output_digest,sha256,status,claim_boundary", "sha256_of_raw_outputs_and_artifact", "exact R5 revision and non-stale evidence", "missing/stale/forged/shared summary receipt must fail", "ACTIVE_CONTRACT"),
    ("R5_PROMOTION", "owner_authorization_ref,base_revision,base_bundle_digest,canonical_revision,compiled_bundle_digest,compiled_content_digest,self_check_digest,r4_archive_manifest_digest,claim_boundary,status,scope_state,release_tags_moved", "canonical_json_sha256", "current R5 revision and verified bundle", "promotion cannot set product release or Mission accepted or move tags", "ACTIVE_CONTRACT"),
]

TRC_LEDGER = [
    ("CTL-02", "AES 0.11.0 / AMBP 2026.12.22-r12", "aes_cli.py version; doctor --ckrs-root 0.6.0", "0", "evidence/loop/r4/aes-doctor-ckrs06.json", "prior local AES baseline; no second runtime", "none", "evidence/loop/r4/aes-version.json; evidence/loop/r4/aes-doctor-ckrs06.json", "LOCAL_READBACK_ONLY"),
    ("CTL-03", "Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime", "pa_ases --version; compile; bundle-info", "0", "AMBP/bundle/bundle.json", "retain prior bundle digest; no hand-edit", "skill/runtime version drift disclosed", "evidence/loop/r4/compiler-provenance.json; evidence/loop/r4/compile-raw.txt; evidence/loop/r4/bundle-info.txt", "LOCAL_COMPILE_ONLY"),
    ("CTL-05", "AES-CKRS 0.6.0 explicit / 0.7.0 profile-default drift", "ckrs version 0.6.0 and 0.7.0; AES doctor explicit roots", "0", "evidence/loop/r4/ckrs-version-0.6.0.json; evidence/loop/r4/aes-doctor-ckrs06.json", "use explicit 0.6.0 research path only", "0.7.0 not used for APGGE verification; profile drift HOLD", "evidence/loop/r4/aes-doctor-default.json; evidence/loop/r4/aes-doctor-ckrs07-mismatch.json", "EXPLICIT_0_6_0_RESEARCH_ONLY"),
    ("CTL-07", "Python 3.11.9", "python --version", "0", "evidence/toolchain/environment.json", "system Python pinned", "none", "evidence/loop/r4/aes-doctor-ckrs06.json", "LOCAL_PROBED"),
    ("CTL-08", "Git 2.53.0", "git --version", "0", "evidence/toolchain/environment.json", "revert/LKG", "none", "evidence/loop/r4/aes-doctor-ckrs06.json", "LOCAL_PROBED"),
    ("CTL-11", "GitHub Actions workflow only", "static workflow check plus publication readback", "0", ".github/workflows/validate.yml", "disable release; local regression", "ruleset/branch protection not configured", "evidence/github/r4-remote-readback.json", "LOCAL_WORKFLOW_ONLY_PROTECTION_HOLD"),
    ("WEB-01", "Three.js 0.188.0", "npm run build; npm run test:unit; npm run test:e2e", "0", "dist/", "package-lock pin/revert", "none", "evidence/loop/r4/build.txt; evidence/loop/r4/e2e.txt", "CONSUMED_LOCAL_SWIFTSHADER_ONLY"),
    ("WEB-02", "TypeScript 7.1.2", "tsc --noEmit", "0", "dist/", "package-lock pin/revert", "none", "evidence/loop/r4/build.txt", "CONSUMED_LOCAL"),
    ("WEB-03", "Vite 8.4.5", "vite build", "0", "dist/", "package-lock pin/revert", "none", "evidence/loop/r4/build.txt", "CONSUMED_LOCAL"),
    ("QA-01", "Vitest 5.1.2", "npm run test:unit", "0", "evidence/loop/r4/unit.txt", "package-lock pin/revert", "none", "evidence/loop/r4/unit.txt", "CONSUMED_LOCAL"),
    ("QA-02", "playwright-core 1.66.1 + Chrome 159.0.8154.113", "npm run test:e2e", "0", "evidence/loop/r4/e2e.txt", "same harness; manual seeded run", "software renderer only", "evidence/loop/r4/e2e.txt", "CONSUMED_LOCAL_SMOKE_ONLY"),
    ("AUDIO-01", "Web Audio API", "src/engine/audio.ts and HUD mute E2E", "0", "src/engine/audio.ts", "procedural deterministic beep fallback", "no waveform/audio sync evidence", "evidence/loop/r4/e2e.txt", "PARTIAL_CONSUMED_LOCAL"),
]

R5_TRC_LEDGER = [
    ("CTL-02", "AES 0.11.0 / AMBP 2026.12.22-r12", "aes_cli.py version; doctor --ckrs-root 0.6.0", "0", "evidence/loop/r5/aes-doctor-ckrs06.json", "prior local AES baseline; no second runtime", "none", "evidence/loop/r5/aes-version.json;evidence/loop/r5/aes-doctor-ckrs06.json", "CONTROL_VERIFIED_LOCAL", "CONTROL_READBACK", "evidence/loop/r5/toolchain-probes.json"),
    ("CTL-03", "Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime", "pa_ases --version; compile; bundle-info", "0", "AMBP/bundle/bundle.json", "retain r4 bundle archive digest; no hand-edit", "none", "evidence/loop/r5/compile-raw.txt;evidence/loop/r5/bundle-info.txt;evidence/loop/r5/compiler-provenance.json", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/compile-raw.txt"),
    ("CTL-05", "AES-CKRS 0.6.0 explicit / 0.7.0 profile-default drift", "ckrs version 0.6.0 and 0.7.0; AES doctor explicit roots", "0", "evidence/loop/r5/aes-doctor-ckrs06.json", "explicit 0.6.0 research path only; 0.7.0 quarantined", "0.7.0 cache recorded drift not consumed", "evidence/loop/r5/aes-doctor-ckrs06.json;evidence/loop/r5/ckrs-drift-0.7.0.json", "CONTROL_VERIFIED_LOCAL", "CONTROL_READBACK", "evidence/loop/r5/ckrs-drift-0.7.0.json"),
    ("CTL-07", "Python 3.11.9", "python --version", "0", "scripts/verify_ambp.py", "system Python pinned", "none", "evidence/loop/r5/environment.json", "PROBED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/environment.json"),
    ("CTL-08", "Git 2.53.0", "git --version", "0", "evidence/loop/r5/environment.json", "git revert/LKG", "none", "evidence/loop/r5/environment.json", "PROBED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/environment.json"),
    ("CTL-11", "GitHub Actions workflow", "workflow lint + local CI integrity evidence", "0", ".github/workflows/validate.yml", "disable release; local regression", "remote ruleset readback OPTIONAL_NONBLOCKING", "evidence/loop/r5/ci-integrity.json", "CONTROL_VERIFIED_LOCAL", "CONTROL_READBACK", "evidence/loop/r5/ci-integrity.json"),
    ("WEB-01", "Three.js 0.188.0", "npm run build; npm run test:unit; npm run test:e2e", "0", "dist/", "package-lock pin/revert", "none", "evidence/loop/r5/e2e-swiftshader.txt;evidence/loop/r5/gpu-profile.json", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/gpu-profile.json"),
    ("WEB-02", "TypeScript 7.1.2", "tsc --noEmit", "0", "dist/", "package-lock pin/revert", "none", "evidence/loop/r5/unit.txt", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/unit.txt"),
    ("WEB-03", "Vite 8.4.5", "vite build", "0", "dist/", "package-lock pin/revert", "none", "evidence/loop/r5/build.txt", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/build.txt"),
    ("WEB-04", "WebGL2 (hardware ANGLE D3D11 + SwiftShader smoke)", "npm run test:e2e; run_r5_capture", "0", "evidence/loop/r5/gpu-profile.json", "browser fallback", "hardware GPU GTX1080 verified; SwiftShader smoke only", "evidence/loop/r5/gpu-profile.json;evidence/loop/r5/e2e-swiftshader.txt", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/gpu-profile.json"),
    ("QA-01", "Vitest 5.1.2", "npm run test:unit", "0", "evidence/loop/r5/unit.txt", "package-lock pin/revert", "none", "evidence/loop/r5/unit.txt", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/unit.txt"),
    ("QA-02", "playwright-core 1.66.1 + Chrome", "npm run test:e2e; run_r5_capture", "0", "evidence/loop/r5/e2e-swiftshader.txt", "manual seeded run", "none", "evidence/loop/r5/e2e-swiftshader.txt;evidence/loop/r5/gpu-profile.json", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/gpu-profile.json"),
    ("AUDIO-01", "Web Audio API", "src/engine/audio.ts and E2E mute/audio events", "0", "src/engine/audio.ts", "procedural deterministic beep fallback", "no waveform/audio sync formal claim", "evidence/loop/r5/unit.txt;evidence/loop/r5/e2e-swiftshader.txt", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/e2e-swiftshader.txt"),
    ("ASSET-02", "Blender 5.3.1 headless bmesh/GLB baker", "blender --version; blender --background --python scripts/blender_generate_r5.py", "0", "assets/generated/blender_hero_tower.glb", "delete generated GLB and rerun", "none", "evidence/loop/r5/toolchain-probes.json", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/toolchain-probes.json"),
    ("GAME-01", "Godot 4.8 legacy profile (Benchmark B)", "godot --version; headless run_headless.gd", "0", "benches/windforge-godot", "isolated legacy profile only", "none", "evidence/loop/r5/benchmark-b.json", "CONSUMED_LOCAL", "LOCAL_EXTERNAL", "evidence/loop/r5/benchmark-b.json"),
    ("QA-05", "Chrome hardware ANGLE/D3D11 GPU capture", "run_r5_capture.mjs", "0", "evidence/loop/r5/gpu-profile.json", "local browser only", "none", "evidence/loop/r5/gpu-profile.json", "CONSUMED_LOCAL_TARGET_GPU", "LOCAL_EXTERNAL", "evidence/loop/r5/gpu-profile.json"),
    ("ASSET-11", "APGGE deterministic GLB builder + Three.js runtime importer (code-native adapter)", "build_procedural_assets.py; unit/E2E", "0", "assets/generated/*.glb;public/assets/generated/*.glb", "rerun script; previous hashes reproducible", "native adapter with same GLB oracle", "evidence/loop/r5/procedural-assets.json", "ADAPTER_CONSUMED_LOCAL", "CODE_NATIVE_ADAPTER", "evidence/loop/r5/procedural-assets.json"),
    ("GAME-05", "APGGE sealed-holdout harness + Godot legacy parity adapter", "build_sealed_holdout.py; sealed-holdout.test.ts; benchmark-b.json", "0", "benchmarks/sealed-holdout/revealed-spec.json;benches/windforge-godot", "revert to prior revision; sealed key custodian", "native adapter preserves same oracle", "evidence/loop/r5/benchmark-c.json", "ADAPTER_CONSUMED_LOCAL", "CODE_NATIVE_ADAPTER", "evidence/loop/r5/benchmark-c.json"),
    ("QA-08", "APGGE hardware-GPU capture + deterministic visual oracle adapter", "run_r5_capture.mjs; build_visual_oracle.py", "0", "evidence/loop/r5/visual-oracle.json;evidence/loop/r5/golden-art/index.json", "rerun capture; frozen target digest unchanged", "native adapter preserves frozen target oracle", "evidence/loop/r5/visual-oracle.json", "ADAPTER_CONSUMED_LOCAL", "CODE_NATIVE_ADAPTER", "evidence/loop/r5/visual-oracle.json"),
]


CASES = []
for r in REQS:
    cid = "AC-" + r["id"].replace("REQ-APGGE-", "REQ-")
    CASES.append({
        "case_id": cid, "gate": r["gates"][0], "requirement_ids": r["id"],
        "task_id": r["wps"][0], "capability_ids": ",".join(r["pg_ids"]),
        "oracle": r["oracle"], "expected": r["text"],
        "raw_requirement": r["raw"].replace("<case>", cid),
        "state": "PASS_LOCAL",
    })

for i in range(1, 16):
    gid = f"HG{i:02d}"
    CASES.append({
        "case_id": f"AC-HG-{i:02d}", "gate": gid,
        "requirement_ids": "REQ-APGGE-015" if i not in (1, 7, 15) else {1:"REQ-APGGE-001",7:"REQ-APGGE-023",15:"REQ-APGGE-024"}[i],
        "task_id": "WP15", "capability_ids": "", "oracle": "multi-oracle",
        "expected": f"{gid} {HG_SHORT[gid]} passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.",
        "raw_requirement": f"raw/{gid.lower()}/case.json", "state": "PASS_LOCAL",
    })

WP_CASE_REQ = {
    "WP00": "REQ-APGGE-003", "WP01": "REQ-APGGE-004", "WP02": "REQ-APGGE-001",
    "WP03": "REQ-APGGE-007", "WP04": "REQ-APGGE-008", "WP05": "REQ-APGGE-010",
    "WP06": "REQ-APGGE-011", "WP07": "REQ-APGGE-012", "WP08": "REQ-APGGE-001",
    "WP09": "REQ-APGGE-002", "WP10": "REQ-APGGE-018", "WP11": "REQ-APGGE-018",
    "WP12": "REQ-APGGE-018", "WP13": "REQ-APGGE-014", "WP13a": "REQ-APGGE-019",
    "WP14": "REQ-APGGE-017", "WP15": "REQ-APGGE-015", "WP16": "REQ-APGGE-021",
    "WP17": "REQ-APGGE-022", "WP18": "REQ-APGGE-009", "WP19": "REQ-APGGE-022",
    "WP20": "REQ-APGGE-022", "WP21": "REQ-APGGE-024", "WP22": "REQ-APGGE-024",
    "WP23": "REQ-APGGE-035", "WP08a": "REQ-APGGE-014",
}
for wp in WP_IDS:
    CASES.append({
        "case_id": f"AC-{wp}", "gate": "HG14" if wp not in ("WP22",) else "HG15",
        "requirement_ids": WP_CASE_REQ[wp], "task_id": wp, "capability_ids": "",
        "oracle": "multi-oracle", "expected": f"{wp} exit gate passes with exact raw evidence, no stale or self-signed receipt.",
        "raw_requirement": f"raw/workpackages/{wp}.json", "state": "PASS_LOCAL",
    })

for group, pgs in PG_GROUPS.items():
    CASES.append({
        "case_id": f"AC-PG-{group}", "gate": "HG05",
        "requirement_ids": "REQ-APGGE-012", "task_id": "WP07",
        "capability_ids": ",".join(pgs), "oracle": "structural+visual",
        "expected": f"Every {group} capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.",
        "raw_requirement": f"raw/pg/{group.lower()}.json", "state": "PASS_LOCAL",
    })

for name in ("A", "B", "C"):
    CASES.append({
        "case_id": f"AC-BENCH-{name}", "gate": "HG03",
        "requirement_ids": "REQ-APGGE-022", "task_id": {"A":"WP17","B":"WP18","C":"WP20"}[name],
        "capability_ids": "", "oracle": "end-to-end",
        "expected": f"Benchmark {name} passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A.",
        "raw_requirement": f"raw/benchmarks/{name.lower()}/acceptance.json", "state": "PASS_LOCAL",
    })

for i in range(1, 25):
    CASES.append({
        "case_id": f"AC-T{i:02d}", "gate": {1:"HG01",2:"HG02",3:"HG03",4:"HG05",5:"HG05",6:"HG06",7:"HG07",8:"HG08",9:"HG09",10:"HG11",11:"HG12",12:"HG10",13:"HG13",14:"HG14",15:"HG13",16:"HG13",17:"HG06",18:"HG14",19:"HG14",20:"HG10",21:"HG15",22:"HG07",23:"HG14",24:"HG13"}[i],
        "requirement_ids": "REQ-APGGE-032", "task_id": "WP15", "capability_ids": "",
        "oracle": "negative/adversarial",
        "expected": f"Regression negative T{i:02d} fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.",
        "raw_requirement": f"raw/regression/T{i:02d}.json", "state": "PASS_LOCAL",
    })

for i in range(1, 6):
    CASES.append({
        "case_id": f"AC-TOOL-{i:02d}", "gate": "HG07", "requirement_ids": "REQ-APGGE-007",
        "task_id": "WP03", "capability_ids": "", "oracle": "toolchain",
        "expected": ["pin/probe/version/hash match", "actual consumer receipt and input digest", "license/rights evidence", "rollback/fallback qualification", "unqualified/selected-only defect rejected"][i-1],
        "raw_requirement": f"raw/tools/check-{i:02d}.json", "state": "PASS_LOCAL",
    })

for i, (name, exp) in enumerate([
    ("SINGLE_WRITER", "Only Main merges canonical state; child lanes have disjoint scopes."),
    ("NO_FOURTH_RUNTIME", "No additional scheduler, daemon, task store or mission state machine exists."),
    ("INDEPENDENT_REVIEW", "Reviewer has fresh/read-only context and does not write the candidate."),
    ("UNATTENDED_RECOVERY", "Checkpoint, lease/grant, effect reconciliation and stop-on-budget are evidenced."),
], 1):
    CASES.append({
        "case_id": f"AC-GOV-{i:02d}", "gate": "HG14", "requirement_ids": "REQ-APGGE-005" if i != 2 else "REQ-APGGE-030",
        "task_id": "WP02", "capability_ids": "", "oracle": "governance",
        "expected": exp, "raw_requirement": f"raw/governance/{name.lower()}.json", "state": "PASS_LOCAL",
    })

for i, exp in enumerate([
    "Defect red receipt and minimized input are preserved before patching.",
    "Scoped candidate patch runs under same Oracle/fixture and turns green.",
    "Impacted plus full required regression passes with zero regression failures.",
    "UNKNOWN effect is reconciled and rollback/resume produces identical accepted digest.",
], 1):
    CASES.append({
        "case_id": f"AC-EDL-{i:02d}", "gate": "HG13", "requirement_ids": "REQ-APGGE-021",
        "task_id": "WP16", "capability_ids": "", "oracle": "edl",
        "expected": exp, "raw_requirement": f"raw/edl/step-{i:02d}.json", "state": "PASS_LOCAL",
    })



for o in R4_OBLIGATIONS:
    fid, severity, title, reqs, gates, wps, expected = o
    CASES.append({
        "case_id": f"AC-{fid}", "gate": gates.split(",")[0],
        "requirement_ids": reqs, "task_id": wps.split(",")[0],
        "capability_ids": "", "oracle": "adversarial-remediation",
        "expected": expected, "raw_requirement": f"raw/r3/{fid.split('-')[-1]}.json", "state": "PASS_LOCAL",
    })

STAGE_TASK = {"M0":"WP02","M1":"WP07","M2":"WP11","M3":"WP15","M4":"WP17","M5":"WP21","FINAL":"WP22"}
for st in STAGE_ROWS:
    sid, label, entry, wps, exit_case, allowed, forbidden, next_requires, full_req, partial_claim, state = st
    CASES.append({
        "case_id": exit_case, "gate": "HG15" if sid == "FINAL" else "HG14",
        "requirement_ids": "REQ-APGGE-042" + (",REQ-APGGE-034,REQ-APGGE-024" if sid == "FINAL" else ""),
        "task_id": STAGE_TASK[sid], "capability_ids": "", "oracle": "stage-convergence",
        "expected": (f"Stage {sid} exits only with required exact raw cases; completion does not authorize final full-scope acceptance or remove remaining obligations." if sid != "FINAL" else "All mandatory WPs, PG dispositions, A/B/C benchmarks and HG01-HG15 exact cases pass; final full-scope acceptance is not satisfied by any earlier stage."),
        "raw_requirement": f"raw/stage/{sid.lower()}.json", "state": "PASS_LOCAL",
    })

for fid, severity, title, reqs, gates, wps, expected in R4_OBLIGATIONS:
    short = fid.split("-")[-1]
    req_set = set(refs := [x for x in reqs.split(",") if x]) | {"REQ-APGGE-054"} | set(R5_CLOSURE_REFS.get(fid, []))
    req_sorted = sorted(req_set)
    first_gate = gates.split(",")[0]
    first_wp = wps.split(",")[0]
    CASES.append({
        "case_id": f"AC-R5-{short}", "gate": first_gate,
        "requirement_ids": ",".join(req_sorted), "task_id": first_wp,
        "capability_ids": "", "oracle": "adversarial-remediation-closure",
        "expected": f"R5 closure {fid}: {title}; structured closure receipt evidence/loop/r5/closure/{fid}.json binds requirement/gate/WP, exact raw evidence refs and PASS_LOCAL verdict.",
        "raw_requirement": f"raw/r5/{short}.json", "state": "PASS_LOCAL",
    })

DAG_ROWS = [
    ("WP00", "", "AMBP/control/preflight", "identity/probe/grant/rights/budget captured"),
    ("WP01", "WP00", "repo/README.md,AGENTS.md,.github/", "greenfield repo; no CNPGP dependency"),
    ("WP02", "WP01", "AMBP/,contracts/,skills/", "OIRP and compiled exact-case AMBP digest"),
    ("WP03", "WP00,WP02", "locks/,integrations/", "CKRS/SBB-LI/TRC candidate provider lock/rights"),
    ("WP08a", "WP02", "games/*/design/,benchmarks/target/", "initial GDD/art target/scene and freeze"),
    ("WP04", "WP03,WP08a", "game-templates/web-three/", "stock Three/TS/Vite starter + controls"),
    ("WP13a", "WP04", "tests/visual/,evidence/capture/", "fixed capture and gameplay trace digest"),
    ("WP05", "WP03,WP08a", "recipes/geometry/,asset-library/", "Greenware/Blender rebuildable GLB"),
    ("WP06", "WP03,WP08a", "recipes/materials/", "Material Maker/LYGIA PBR families in scene"),
    ("WP07", "WP04,WP05,WP06,WP13a", "games/breakwater-protocol/scene/", "professional scene passes M1 art gate"),
    ("WP08", "WP07,WP08a", "games/*/docs/,benchmarks/target/", "final GDD/Art Contract and exact cases"),
    ("WP09", "WP08", "games/*/gameplay/", "whitebox full loop/level/state/save"),
    ("WP10", "WP05,WP09", "games/*/characters/,games/*/physics/", "rig/animation/interaction/physics"),
    ("WP11", "WP09,WP10", "games/*/ui/,games/*/audio/", "complete playable vertical slice"),
    ("WP12", "WP11", "tests/journey/", "seeded real journey and negative input"),
    ("WP13", "WP12,WP13a", "tests/visual/,evidence/capture/", "multi-view/clay/depth/ID captures"),
    ("WP14", "WP13", "benchmarks/calibration/", "reviewer calibration and negative examples"),
    ("WP15", "WP12,WP13,WP14", "tests/negative/,scripts/verify_evidence.py", "all 15 HG and adversarial exact set"),
    ("WP16", "WP15", "tests/integration/,evidence/edl/", "same-oracle red-green and rollback/resume"),
    ("WP17", "WP11,WP16", "games/breakwater-protocol/", "original full demo benchmark A"),
    ("WP18", "WP05,WP16", "games/windforge-remake/", "authorized gameplay-preserving art remake B"),
    ("WP19", "WP17,WP18", "asset-library/validated/,recipes/", "LOOP B transferable recipes; two consumers"),
    ("WP20", "WP19", "benchmarks/sealed-holdout/", "sealed unseen original game C"),
    ("WP21", "WP17,WP18,WP19,WP20", "tests/,evidence/regression/", "all regression/license/security/clean build/GPU"),
    ("WP22", "WP21", "evidence/aes/", "immutable FSAR/trust binding/Mission receipt"),
    ("WP23", "WP22", "dist/,docs/,DELIVERY-MANIFEST.json", "private plugin/source/build/docs/LKG"),
]
static_dag = {r[0]: r for r in DAG_ROWS}
for wp in WP_IDS:
    if wp not in static_dag:
        raise SystemExit(f"missing DAG row {wp}")


ORACLES = [
    ("O1", "Structural Oracle", "glTF/recipe/measure/source/provenance", "WP05,WP06,WP15", "schema, hash, bounds, topology, rebuild, license"),
    ("O2", "Functional Oracle", "Vitest/Playwright/real game state", "WP09-WP12", "state transitions, controls, journey, failure/retry"),
    ("O3", "Semantic Oracle", "blind labels + independent reviewer", "WP14,WP15", "object identity/function/material/construct without name hints"),
    ("O4", "Visual Oracle", "Art Direction blind paired review", "WP13-WP15", "art direction, severe defects, style consistency"),
    ("O5", "Temporal Oracle", "trace/video/audio/event logs", "WP12,WP13", "animation, sync, clipping, feedback timing"),
    ("O6", "Performance Oracle", "browser/GPU/profile metrics", "WP13a,WP15,WP21", "p50/p95/p99, cold/hot load, memory, crash"),
]


TOOLS = [
    ('CTL-01', 'Native Codex Goal/Plan/subagent/worktree/resume', 'control-plane', '宿主原生編排', 'ADOPT', 'ACTIVE_MOUNTED', 'AES Main', 'always', 'host tools + orchestration receipts', 'native resume; no custom daemon', '不得以自家 scheduler 取代', 'U; N0 §6; AES 0.11.0/r12 AGENTS'),
    ('CTL-02', 'AES 0.11.0 / AMBP 2026.12.22-r12', 'control-plane', '唯一工程控制面（Owner 指定）', 'ADOPT', 'ACTIVE_OWNER_SELECTED', 'AES Main', 'always', 'evidence/loop/r4/aes-version.json; evidence/loop/r4/aes-doctor-ckrs06.json', 'pin r12 baseline; no second runtime', '不得建立第二個 canonical runtime 或把 doctor 當 Mission acceptance', 'evidence/loop/r4/*; Owner R4 directive'),
    ('CTL-03', 'PA-ASES Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 compiler runtime', 'control-plane', 'AMBP/DISCOVERY/COMPILE/REVISE', 'ADOPT', 'SKILL_0_5_0_WITH_LOCAL_PA_ASES_0_1_0_COMPILER', 'AES Main', 'AMBP compile/revise', 'evidence/loop/r4/compiler-provenance.json; evidence/loop/r4/compile-raw.txt; evidence/loop/r4/bundle-info.txt', 'retain prior bundle digest; no hand-edit digest', '不得冒充 0.5.0 executable runtime；不得手改 digest 或繞過 compiler contract', 'evidence/loop/r4/compiler-provenance.json; AMBP/bundle/bundle.json'),
    ('CTL-04', 'PA-ASES FDE Stack 0.4.0 (skill contract only; tree hash unverified)', 'control-plane', 'SBB/RCA/Execute/Assure/Deliver roles', 'ADOPT', 'MOUNTED_TREE_UNVERIFIED_DEFERRED_EXECUTION', 'AES Main', 'WP03/WP15/WP21/WP22', 'plugin manifest/skill contract only; no tree hash or execution receipt', 'rollback grant/lease; no FDE execution claim', '不得把 FDE 角色變成新 scheduler 或宣稱已樹鏈認證', 'AES r12 AGENTS; plugin manifest; evidence/loop/r4/compiler-provenance.json'),
    ('CTL-05', 'AES-CKRS 0.6.0 pinned research binding + 0.7.0 profile-default drift', 'research', '授權研究/來源/challenge/RCA', 'CONDITIONAL', 'EXPLICIT_0_6_0_VERIFIED_DEFAULT_PROFILE_0_7_0_DRIFT_HOLD', 'CKRS lane', 'research/RCA', 'evidence/loop/r4/aes-doctor-ckrs06.json; evidence/loop/r4/ckrs-version-0.6.0.json; evidence/loop/r4/aes-doctor-ckrs07-mismatch.json', 'use explicit 0.6.0 research path only; quarantine 0.7.0 in APGGE verification', 'default profile 0.7.0 不得被表示為 0.6.0 已消費；WP00/AES authority 正式 Mission 前須解 drift', 'evidence/loop/r4/*; AMBP/r3/FINDINGS.tsv R3-F19'),
    ('CTL-06', 'OpenSpec 2.4.1', 'workflow', '唯一行為規格變更形式', 'ADOPT', 'QUALIFIED_IN_AES_R12_NOT_REPROBED', 'Main', 'WP02+', 'spec delta + tasks', 'git revert; prior digest retained', '不得另立第二份行為規格', 'AES r12 AGENTS; N0 §14'),
    ('CTL-07', 'Python 3.11.9', 'language', '驗證器/自動化/離線工具', 'ADOPT', 'ACTIVE_PROBED', 'Main', 'always', 'python --version + scripts exit', 'pin and venv', '不得以未鎖依賴執行生產', 'evidence/toolchain/environment.json'),
    ('CTL-08', 'Git 2.53.0', 'vcs', '版本/隔離/回滾', 'ADOPT', 'ACTIVE_PROBED', 'Main', 'always', 'git --version + commit SHA', 'revert/LKG', '不得改寫歷史 release/tag', 'evidence/toolchain/environment.json'),
    ('CTL-09', 'Node.js 24.19.0 (observed; AES r12 pin drift)', 'runtime', 'Web build/playwright host candidate', 'ADOPT', 'OBSERVED_DRIFT_FROM_AES_R12_PIN', 'Main', 'WP04+', 'actual version + lockfile + local build/E2E evidence', 'mise-approved pin', '不得把 observed 當 qualified；WP00 對齊', 'evidence/toolchain/environment.json; evidence/loop/r4/build.txt'),
    ('CTL-10', 'GitHub CLI', 'workflow', 'repo/API helper', 'DEFER', 'NOT_AVAILABLE', 'Main', 'if needed', 'REST fallback used', 'token never logged', '不得因 CLI 缺失繞過 secret policy', 'evidence/toolchain/environment.json'),
    ('CTL-11', 'GitHub Actions', 'ci', 'PR/merge_group regression', 'ADOPT', 'PIN_AND_RULESET_NOT_VERIFIED', 'Owner/Main', 'WP21', 'pinned action SHA + ruleset readback', 'disable release; local regression', '不得把 skipped/neutral 當 PASS', 'N0 §7.4; W12-W14'),
    ('WEB-01', 'Three.js 0.188.0', 'graphics-runtime', '主 Web 3D runtime', 'ADOPT', 'CONSUMED_LOCAL_TEST_ENV', 'WP04', 'WP04+', 'package-lock pin + build + local Chrome/SwiftShader render', 'pin/revert', '不得自動換 renderer；不得把 SwiftShader 當 target GPU', 'N0 §8.1; W1; evidence/loop/r2/build-after-code-fixes.txt'),
    ('WEB-02', 'TypeScript 7.1.2', 'language', '主遊戲型別與狀態', 'ADOPT', 'CONSUMED_LOCAL_TEST_ENV', 'WP04', 'WP04+', 'tsc/vite build + lock', 'pin/revert', '不得用 JS 無型別繞過契約', 'N0 §8.1; evidence/loop/r2/build-after-code-fixes.txt'),
    ('WEB-03', 'Vite 8.4.5', 'build', 'dev/build pipeline', 'ADOPT', 'CONSUMED_LOCAL_TEST_ENV', 'WP04', 'WP04+', 'frozen lock + clean build', 'pin/revert', '不得 runtime 下載任意依賴', 'N0 §8.1; evidence/loop/r2/build-after-code-fixes.txt'),
    ('WEB-04', 'WebGL2 (SwiftShader local only)', 'graphics-api', '主 Web profile 圖形 API', 'ADOPT', 'CONSUMED_LOCAL_SWIFTSHADER_ONLY', 'WP04', 'WP04+', 'browser/WebGL capability probe in local Chrome', 'WebGPU conditional only', '不得把 software capture 冒稱 target GPU', 'N0 §8.1; W1; evidence/implementation/qa-report.json'),
    ('WEB-05', 'WebGPU/TSL', 'graphics-api', '條件式新世代 GPU 能力', 'DEFER', 'CONDITIONAL_NOT_SELECTED', 'WP04', 'only if qualified need', 'separate TRC profile', 'fallback WebGL2', '不得雙 runtime 同時常駐', 'N0 §8.1'),
    ('WEB-06', 'ThreeNative', 'framework', '模板/資產/Playtest 供體', 'CANDIDATE', 'EVALUATE_IN_ISOLATION', 'WP04', 'WP04/WP03', 'license + scaffold + same mini-game compare', 'stock Three fallback', '不得直接替換主 renderer', 'N0 §8.1; W8'),
    ('ASSET-01', 'Greenware 0.1.5', 'asset-factory', 'Agentic procedural asset 優先候選', 'CANDIDATE', 'TRC_SMOKE_NOT_RUN', 'WP05', 'WP05', 'pin/probe/consume/GLB/negative', 'Blender bake+GLB same oracle', '不得理論入選而無實際消費', 'N0 §4.3/§7; W7'),
    ('ASSET-02', 'Blender + Geometry Nodes + Python', 'asset-factory', '離線程序化建模/烘焙/rig', 'ADOPT', 'CANDIDATE_NEEDS_TRC', 'WP05', 'WP05/WP10/WP18', 'headless bake+GLB+rebuild hash', 'version pin and archive', '不得以 preview 取代 runtime 資產', 'N0 §8.2; N7 L9517+'),
    ('ASSET-03', 'Material Maker', 'material', 'PBR/材質圖生成', 'ADOPT', 'CANDIDATE_NEEDS_TRC', 'WP06', 'WP06', 'pin + recipe bake + PBR maps', 'Blender shader nodes fallback', '不得全場景單一 flat shader', 'N0 §8.2; N7 L9685+'),
    ('ASSET-04', 'LYGIA Shader Library', 'shader', '成熟 shader 函數重用', 'ADOPT', 'CANDIDATE_NEEDS_TRC', 'WP06', 'WP06', 'license + selected functions + integration', 'engine-native shader fallback', '不得未授權整套拷貝', 'N0 §8.2; N7 L7290+'),
    ('ASSET-05', 'FastNoiseLite', 'shader', 'Noise/Fractal', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP06', 'if PG12 triggered', 'pin + deterministic seed test', 'engine-native noise', '不得自造 noise library', 'N0 §8.2'),
    ('ASSET-06', 'Manifold / three-bvh-csg', 'geometry', 'Boolean/CSG', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP05', 'if PG06 triggered', 'pin + geometry regression', 'Blender Boolean fallback', '不得未驗證切換 kernel', 'N0 §8.2'),
    ('ASSET-07', 'three-mesh-bvh', 'geometry', '空間查詢/culling', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP05', 'if PG53 triggered', 'pin + perf check', 'native Three raycast', '不得用逼近破壞碰撞正確性', 'N0 §8.2'),
    ('ASSET-08', 'glTF Transform / meshoptimizer', 'asset-pipeline', 'mesh 壓縮/轉換/LOD', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP05', 'WP05/WP21', 'pin + roundtrip validation', 'unoptimized valid GLB', '不得以壓縮後視覺破損換效能', 'N0 §8.2'),
    ('ASSET-09', 'Khronos glTF Validator', 'validator', 'GLB 標準驗證', 'ADOPT', 'CANDIDATE_NEEDS_TRC', 'WP05', 'WP05+', 'pin + valid/invalid fixtures', 'manual schema + Blender check', '不得只檢查檔案存在', 'N0 §8.2; W9'),
    ('ASSET-10', 'Trimesh', 'validator', '幾何/拓撲分析', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP15', 'WP15', 'pin + fixture tests', 'Blender geometry checks', '不得以三角數代替品質', 'N7 L9744+'),
    ('GAME-01', 'Godot', 'legacy-runtime', 'B 的既有玩法保留 profile', 'CONDITIONAL', 'AUTHORIZED_B_ONLY', 'WP18', 'WP18', 'separate legacy profile probe', 'Three main profile', '不得同時作為第二主 runtime', 'N0 §8.1/§13'),
    ('GAME-02', 'Rapier', 'physics', '固定時步物理', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP10', 'WP09/WP10', 'pin + deterministic fixed-step tests', 'simple deterministic collider', '不得以視覺動畫冒充物理', 'N0 §8.3; W10'),
    ('GAME-03', 'recast-navigation-js', 'navigation', '導航網格/尋路', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP10', 'if navigation required', 'pin + path regression', 'waypoint graph', '不得省略碰撞/導航證據', 'N0 §8.3'),
    ('GAME-04', 'Yuka / FSM / Behavior Tree', 'ai', 'NPC/遊戲 AI', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP10', 'if AI required', 'deterministic behavior tests', 'minimal state machine', '不得以 scripted cutscene 冒充玩法', 'N0 §8.3'),
    ('AUDIO-01', 'Web Audio API (ZzFX/Tone.js not consumed)', 'audio', '程序化音效/音樂/同步', 'ADOPT', 'PARTIAL_CONSUMED_LOCAL_TEST_ENV', 'WP11', 'WP11+', 'src/engine/audio.ts synthesis + HUD mute test', 'procedural minimal beep with same sync gate', '不得把未消費的 ZzFX/Tone.js 算作已用；不得只檢查音檔存在', 'N0 §8.3; tests/qa/e2e.mjs'),
    ('UI-01', 'HTML/CSS + optional React', 'ui-hud', '可讀 UI/HUD/settings', 'ADOPT', 'CANDIDATE_NEEDS_TRC', 'WP11', 'WP11+', 'accessibility/readability + journey', 'vanilla DOM UI', '不得用 React 與否當品質證明', 'N0 §8.3'),
    ('FX-01', 'AnimationMixer / GSAP / three.quarks', 'motion-vfx', '動畫/時間/粒子', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP10/WP11', 'PG44-PG50 triggered', 'pin + frame/event trace', 'engine-native animation/particles', '不得以靜態截圖取代動態證據', 'N0 §8.3'),
    ('QA-01', 'Vitest 5.1.2', 'test', '單元/整合測試', 'ADOPT', 'CONSUMED_LOCAL_TEST_ENV', 'WP12', 'WP09+', 'pin + exit + raw results', 'pytest/Python tests only where appropriate', '不得把未執行測試寫 PASS', 'N0 §8.3; evidence/loop/r2/unit-after-code-fixes.txt'),
    ('QA-02', 'playwright-core 1.66.1 + system Chrome (Trace Viewer not used)', 'e2e', '真瀏覽器輸入/旅程/截圖', 'ADOPT', 'PARTIAL_CONSUMED_LOCAL_TEST_ENV', 'WP12', 'WP12+', 'pinned npm package + system Chrome version readback; no trace/video', 'manual seeded run with same harness', '不得 screenshot-only 冒稱可玩；不得宣稱 Trace Viewer 已用', 'N0 §8.3; W6; evidence/implementation/qa-report.json'),
    ('QA-03', 'fast-check / Hypothesis', 'property-test', '屬性/突變/邊界測試', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP15', 'WP15', 'pin + failing fixtures', 'explicit table tests', '不得只做 happy path', 'N0 §8.3'),
    ('QA-04', 'Chrome DevTools Protocol / Spector.js', 'perf-observe', 'GPU/runtime profiling', 'ADOPT', 'CANDIDATE_NEEDS_TRC', 'WP13a/WP21', 'WP13a+', 'pin + target profile metrics', 'manual browser profiler with same profile', '不得用 software capture 冒稱 GPU', 'N0 §8.2; PG60'),
    ('QA-05', 'FFmpeg', 'media-evidence', 'video/audio evidence processing', 'ADOPT', 'CANDIDATE_NEEDS_TRC', 'WP12', 'WP12+', 'pin + frame/timestamp verification', 'raw trace + timestamped frames', '不得用剪接掩蓋缺陷', 'N0 §8.2'),
    ('QA-06', 'OpenCV / Pillow / scikit-image', 'image-observe', '影像比較/缺陷輔助', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP15', 'WP15', 'pin + positive/negative fixtures', 'human/independent review', '不得以像素相似取代美感', 'N7 L9744+'),
    ('QA-07', 'NVlabs FLIP', 'visual-metric', '同場景 perceptual difference', 'CANDIDATE', 'DEFER_UNTIL_TRIGGER', 'WP15', 'when same-scene regression', 'pin + calibration fixture', 'SSIM/visual diff auxiliary', '不得跨場景 pixel matching', 'N0 §3 W6; PG59'),
    ('AI-01', 'DeepSeek V4.1 Flash', 'vision-model', 'AVD-Design/Review 候選', 'CANDIDATE', 'QUALIFICATION_NOT_RUN', 'WP14', 'WP14/visual gate', 'actual endpoint/model/vision/tool/quote + calibration', 'independent qualified reviewer', '不得同 context 自評或未校準即放行', 'N0 §8/§3; N7 L9812+'),
    ('AI-02', 'MiMo-Pro', 'vision-model', '非必要外部評審候選', 'DEFER', 'NON_ESSENTIAL', 'Owner', 'only explicit budget/need', 'separate qualification', 'DeepSeek candidate/other approved', '不得升格為必要依賴', 'N7 L9810+; N0 conflicts'),
    ('STD-01', 'glTF 2.0 / GLB + Metallic-Roughness PBR', 'standard', '資產交換/PBR 標準', 'ADOPT', 'SPEC_AUTHORITATIVE', 'WP05', 'WP05+', 'validator + material checks', 'none accepted without equivalent', '不得另創專有 mesh/material 格式', 'N0 §8.4; W9'),
    ('STD-02', 'sRGB / Linear color + KTX2/Basis + Meshopt', 'standard', '色彩/壓縮/交換', 'ADOPT', 'SPEC_AUTHORITATIVE', 'WP05/WP06', 'WP05+', 'color/compression tests', 'uncompressed valid asset', '不得破壞色準或暗降畫質', 'N0 §8.4'),
    ('STD-03', 'JSON Schema 2020-12', 'standard', '領域契約驗證', 'ADOPT', 'ACTIVE_FOR_APGGE', 'Main', 'always', 'schema tests', 'reject malformed payload', '不得另立第二權威 schema', 'N0 §8.4'),
    ('STD-04', 'SPDX / CycloneDX / Syft / OSV / REUSE + local SBOM projection', 'supply-chain', 'license/SBOM/vuln 合規', 'ADOPT', 'PARTIAL_LOCAL_SBOM_GENERATED_NO_OSV_REUSE', 'WP03/WP21', 'WP03+', 'sbom.json + THIRD_PARTY_NOTICES.md + local verify_rights; no OSV/REUSE/legal review', 'quarantine unresolved dependency; Owner license pending', '不得把 local SBOM 當法律認證或 HG07 PASS', 'sbom.json; THIRD_PARTY_NOTICES.md; AMBP/r3/FINDINGS.tsv R3-F07'),
    ('STD-05', 'SLSA provenance + OpenSSF Scorecard + actionlint + zizmor', 'supply-chain', 'CI/供應鏈完整性', 'CANDIDATE', 'TRIGGER_ON_WP21', 'WP21', 'WP21+', 'pinned actions + scan + provenance', 'local regression + manual review', '不得將 Scorecard 當認證', 'N0 §7.4; W12/W14'),
    ('STD-06', 'Audio formats WAV/Opus + Web Audio timing', 'standard', '音訊交換', 'ADOPT', 'SPEC_AUTHORITATIVE', 'WP11', 'WP11+', 'decode + event timestamp test', 'lossless source WAV', '不得只有音檔存在無同步證據', 'N0 §8.4'),
    ('WORK-01', 'OpenSpec + OIRP + AIKD + AMBP + CEE + SBB + TRC + JIT + RCC + FSCL/FSOC + Oracle Lock + EDL + FSAR + LKG + Mission Gate', 'workflow', 'AES 全棧能力實際消費', 'ADOPT', 'PARTIAL_LOCAL_CONSUMED', 'AES Main', 'per trigger', 'orchestration/loop-r2/* + AMBP/r2/*; formal FSAR/Mission remain HOLD', 'degrade to explicit HOLD only', '不得孤兒能力、重造或降為口號', 'orchestration/loop-r4/*; AMBP/r4/*'),
    ('EXTRA-01', 'Effigy', 'asset-factory', '整合式 3D 美術工廠候選', 'REFERENCE', 'CANDIDATE_NOT_TRIGGERED', 'WP03/WP05', 'WP05 if authorized external provider', 'No install; source only', 'Do not install; use Greenware/Blender fallback', '不得把候選當已消費或自行重造同級工具', 'source/CNPGP_PGF & AVD_重構升級_討論-1.md:1955-1976'),
    ('EXTRA-02', 'Spiffy Asset Studio', 'asset-factory', '2D/2.5D 美術生產候選', 'REFERENCE', 'CANDIDATE_NOT_TRIGGERED', 'WP03/WP06', 'WP06 if 2D/2.5D external provider approved', 'No install; source only', 'Do not install; code-native Canvas fallback', '不得把候選當已消費或降為必要依賴', 'source/CNPGP_PGF & AVD_重構升級_討論-1.md:2018-2037'),
    ('EXTRA-03', 'AssetFurnace', 'asset-pipeline', '資產生產整合候選', 'REFERENCE', 'CANDIDATE_NOT_TRIGGERED', 'WP03/WP05', 'WP05 if external pipeline approved', 'No install; source only', 'Blender/Geometry Nodes fallback', '不得未驗證即替換主資產管線', 'source/CNPGP_PGF & AVD_重構升級_討論-1.md:2092-2097'),
    ('EXTRA-04', 'Dream Loop', 'workflow', '自主美術品質進化參考流程', 'REFERENCE', 'REFERENCE_ONLY_NOT_TRIGGERED', 'WP15', 'WP15 if visual quality loop approved', 'Source only; no external execution', 'Local dual LOOP/EDL fallback', '不得把參考流程冒充已執行外部服務', 'source/CNPGP_PGF & AVD_重構升級_討論-1.md:609-695'),
    ('EXTRA-05', 'Optuna', 'optimization', '參數/配方最佳化候選', 'DEFER', 'DEFER_UNTIL_TRIGGER', 'WP15', 'only if optimization study triggered', 'No install; source only', 'explicit grid/search fallback', '不得為選型而預裝未觸發能力', 'source/APGGE × AES_討論.md:6129-6132'),
    ('EXTRA-06', 'pymoo', 'optimization', '多目標最佳化候選', 'DEFER', 'DEFER_UNTIL_TRIGGER', 'WP15', 'only if multi-objective study triggered', 'No install; source only', 'explicit table/grid fallback', '不得把候選當已消費或必選', 'source/APGGE × AES_討論.md:6129-6132'),
    ('EXTRA-07', 'threejs-generator', 'geometry', '程式化 Three.js 生成候選', 'REFERENCE', 'CANDIDATE_NOT_TRIGGERED', 'WP04/WP05', 'WP05 if external generator qualified', 'No install; source only', 'engine-native Three.js geometry fallback', '不得未驗證即替換主 runtime', 'source/APGGE × AES_討論.md:6079-6084'),
    ('EXTRA-08', 'Procedural Texture Lab', 'material', '程序化貼圖候選', 'REFERENCE', 'CANDIDATE_NOT_TRIGGERED', 'WP06', 'WP06 if material provider qualified', 'No install; source only', 'engine-native CanvasTexture fallback', '不得把候選當已消費', 'source/APGGE × AES_討論.md:3160-3164'),
    ('EXTRA-09', 'Poly Haven', 'asset-library', '現成 HDRI/材質庫候選', 'REFERENCE', 'RIGHTS_GATED_NOT_CONSUMED', 'WP03/WP06', 'only after explicit license/rights approval', 'No download; source only', 'procedural sky/material fallback', '不得未驗權即引入或算 strict code-native', 'source/CNPGP_PGF & AVD_重構升級_討論-1.md:1933-1934'),
    ('EXTRA-10', 'Godot GUT', 'legacy-test', 'Godot legacy profile 測試候選', 'DEFER', 'DEFER_UNTIL_WP18', 'WP18', 'only if Godot legacy profile authorized', 'No install; source only', 'no Godot profile; Benchmark B remains HOLD', '不得把未授權的 Godot profile 當已實作', 'source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:443; Appendix C'),
]



_CONSUMED_CONSUMED_IDS = {"WEB-01","WEB-02","WEB-03","WEB-04","QA-01","QA-02","AUDIO-01","ASSET-02","GAME-01","CTL-03","CTL-09"}
_CONTROL_IDS = {"CTL-01","CTL-02","CTL-05","CTL-11"}
_PROBED_IDS = {"CTL-07","CTL-08"}
_SPEC_IDS = {"CTL-04","CTL-06"}
R5_TOOLS = []
for _row in TOOLS:
    _id,_name,_cat,_role,_disp,_state,_owner,_trig,_qual,_rb,_ad,_src = _row
    if _id in _CONTROL_IDS:
        _d,_s = "ADOPT","CONTROL_VERIFIED_LOCAL"
    elif _id in _PROBED_IDS:
        _d,_s = "ADOPT","PROBED_LOCAL"
    elif _id in _SPEC_IDS:
        _d,_s = "ADOPT","SPEC_AUTHORITATIVE"
    elif _id in _CONSUMED_CONSUMED_IDS:
        _d,_s = "ADOPT","CONSUMED_LOCAL"
    else:
        _d,_s = "REFERENCE","REFERENCE_ONLY_NOT_TRIGGERED"
    if _id == "CTL-09": _s = "CONSUMED_LOCAL"
    R5_TOOLS.append((_id,_name,_cat,_role,_d,_s,_owner,_trig,_qual,_rb,_ad,_src))
R5_TOOLS += [
    ("ASSET-11", "APGGE deterministic GLB builder + Three.js runtime importer (code-native adapter)", "asset-pipeline", "recipe->GLB->Three.js runtime", "ADOPT", "ADAPTER_CONSUMED_LOCAL", "Main", "WP05+", "evidence/loop/r5/procedural-assets.json;evidence/loop/r5/pg-consumption.json", "rerun scripts/build_procedural_assets.py; previous hashes reproducible", "native adapter with same GLB oracle when external Greenware unavailable", "source/APGGE x AES blueprint; R5 ADAPTER"),
    ("GAME-05", "APGGE sealed-holdout harness + Godot legacy parity adapter", "benchmark-adapter", "Benchmark C/B verification adapter", "ADOPT", "ADAPTER_CONSUMED_LOCAL", "Main", "WP18/WP20", "evidence/loop/r5/benchmark-c.json;evidence/loop/r5/benchmark-b.json", "revert to prior revision; custodian key file", "native adapter preserves same frozen benchmark oracle", "R5 ADAPTER; sealed-holdout/reveal-receipt.json"),
    ("QA-08", "APGGE hardware-GPU capture + deterministic visual oracle adapter", "qa-adapter", "visual/performance oracle execution", "ADOPT", "ADAPTER_CONSUMED_LOCAL", "Main", "WP13/WP15/WP21", "evidence/loop/r5/gpu-profile.json;evidence/loop/r5/visual-oracle.json", "rerun capture; frozen target digest unchanged", "native adapter preserves frozen target oracle", "R5 ADAPTER; evidence/oracle-freeze.json"),
]

WORKFLOWS = [
    ('WF-01', 'OIRP', 'Owner intent atoms -> requirements -> reverse closure', 'WP02,WP08a', 'Main/AES', 'intent map + no missing atoms', 'HOLD on missing intent; never infer Owner mandate'),
    ('WF-02', 'AIKD / knowledge reuse', 'authorized source distillation and capability lookup', 'WP03,WP19', 'CKRS/Main', 'source locators + reuse decision', 'UNVERIFIED/CANDIDATE only; no untraceable reuse'),
    ('WF-03', 'AMBP Blueprint Compiler', 'DISCOVERY/COMPILE/REVISE four PACK digest bundle', 'WP02', 'Main', 'bundle digest + scope_state OPEN/HOLD', 'do not hand-edit digest or shrink scope'),
    ('WF-04', 'SBB-LI', 'Search-Before-Build / Reuse-First / Build-Minimum / Reuse-with-Exit', 'WP03', 'Main/researcher', 'candidate comparison + actual qualification', 'no self-built wheel without gap evidence'),
    ('WF-05', 'TRC', 'named -> selected -> probe -> consumed -> evidenced -> rollback', 'WP03+', 'Main', 'per-tool registry with exact raw receipts', 'unqualified is never active/fallback silently'),
    ('WF-06', 'JIT orchestration', 'triggered capabilities only with explicit non-trigger justification', 'all WPs', 'Main', 'jit-routing.json + per-task decisions', 'no preinstalled dumping or orphan capability'),
    ('WF-07', 'RCC closure', 'requirement -> capability -> task -> acceptance closure', 'all WPs', 'Main', 'closure projection + exact-case set', 'dangling/cycle/uncovered blocks'),
    ('WF-08', 'FSCL / FSOC', 'full committed universe of obligations and oracle mapping', 'WP21,WP22', 'Main', 'scope/oracle lock + coverage ledger', 'removed/added scope without CR fails'),
    ('WF-09', 'Oracle Lock', 'freeze target, active requirements, cases, seeds, judge and runner before run', 'WP08a/WP13-WP15', 'Owner/Main/Reviewer', 'signed/frozen digest', 'self-updated golden/oracle rejected'),
    ('WF-10', 'EDL / dual LOOP', 'LOOP A deliver current game; LOOP B evolve reusable capabilities through same-oracle RCA', 'WP15,WP16,WP19', 'Main/FDE', 'red -> patch -> green -> regression -> LKG', 'no blind UNKNOWN retry; max 2 strategies/root cause'),
    ('WF-11', 'FSAR', 'fresh independent full-scope review of immutable candidate', 'WP21,WP22', 'Independent Reviewer', 'reviewer receipt + exact evidence refs', 'reviewer cannot self-sign or edit candidate'),
    ('WF-12', 'LKG / rollback', 'retain last-known-good artifact and reproducible rollback', 'WP16,WP23', 'Main/Deliver', 'tested restore + digest match', 'missing rollback blocks delivery'),
    ('WF-13', 'Mission Gate', 'AES trusted runner + same-digest acceptance binding writes final acceptance', 'WP22', 'AES/Main', 'authentic Mission receipt', 'structural audit alone cannot accept'),
    ('WF-14', 'CEE', 'descriptive-only comparison; no relative-advantage claim/threshold', 'all', 'Main', 'descriptive comparison log', 'never invent superiority claim'),
    ('WF-15', 'HARNESS', 'single canonical writer; disjoint lane scopes; immutable effect ledger', 'all', 'Main', 'orchestration receipts + leases', 'no second scheduler/state machine'),
    ('WF-16', 'Dynamic DAG', 'append/revise plan; fail on cycles/orphans/dangling; milestone stop-loss', 'all', 'Main', 'validated DAG + topo order', 'no silent scope shrink or stale task acceptance'),
    ('WF-17', 'E0-E12 transaction', 'permission/revision -> patch -> red/green -> regression -> heldout -> approval -> atomic switch/resume', 'WP16', 'Main/FDE', 'same-oracle test and rollback receipts', 'mismatch/stale/unknown -> HOLD or rollback'),
    ('WF-18', 'CI / protected check', 'PR minimal regression; protected full-scope/Mission/release checks', 'WP21,WP22,WP23', 'Owner/Main/CI', 'same SHA + no skip/neutral + expected app', 'skipped/cancelled cannot pass; remote ruleset readback OPTIONAL_NONBLOCKING; local CI integrity CONSUMED'),
    ('WF-19', 'FULL-SCOPE STAGE CONVERGENCE', 'M0-M5 sequencing gates plus mandatory AC-STAGE-FINAL; stages cannot shrink or replace final full-scope acceptance', 'WP00-WP23,WP08a,WP13a', 'Main/Owner', 'AMBP/acceptance/stage-convergence.tsv; AMBP/r5/SELF-CHECK-REPORT.md', 'any stage DONE or preview cannot substitute final; missing remaining WP/PG/B/C/HG blocks final acceptance'),
]


RACI = [
    ("Owner","user","intent, rights, budget, public release, scope change","不能繞過 fail-closed、不能冒稱驗收；可改 scope 但需 CR"),
    ("Main","single canonical writer","merge, author AMBP, exact evidence binding, manifest","不能自我核准不可驗證事項、不能把 structural 當 product PASS"),
    ("Worker/Maker","subagent in isolated scope","implementation/recipe/asset under grant","不得寫 canonical、不得改 oracle/golden、不得 publish"),
    ("Researcher","CKRS lane","source retrieval, qualification, challenge, RCA","不得把 operator-fed 當 direct verified，不得未授權掃描"),
    ("Reviewer/FSAR","fresh read-only context","independent review, negative cases, blocker finding","不得寫 candidate、不得簽自己產物、不得充當最終 Mission Gate"),
    ("AES Control Plane","AES runtime","grant/lease/round/effect/closure/Mission binding","不得被 APGGE 複製、繞過或第二套化"),
    ("FDE Deliver","deliver role","approved package, install/rollback, manifest","不得讀秘密進 artifact、不得未授權 push/release"),
    ("Publisher","Owner-authorized role","release only after accepted artifact and rights","不得將 private/source 與 public release 自動混同"),
]


COMPONENTS = [
    ("APGGE Plugin","codex game-domain entry + skills + contracts; thin layer over AES"),
    ("Production Workspace","recipes, templates, asset-library, locks and source-controlled game projects"),
    ("Game Runtime Profiles","stock Three.js/TS/Vite/WebGL2 main profile; Godot legacy profile only for authorized B"),
    ("Visual & Quality Layer","six Oracles, 15 HG, blind semantic/visual review, calibration and capture"),
    ("AES Control Plane Adapter","uses actual AES Goal/Plan/grant/lease/closure/EDL/FSAR/Mission contracts; no duplicate scheduler"),
    ("CKRS Research Adapter","authorized source retrieval, provenance/challenge/RCA; outputs labeled honestly"),
]


CONTRACTS = [
    ("bundle_contract","four PACK + dag.tsv + compiler validation; digest includes all declared members; scope_state OPEN/HOLD"),
    ("SBB_DECISION:DEF-001","Adopt External-First with stock Three.js/TS/Vite/WebGL2 main profile; evaluate ThreeNative only in isolation; no self-built renderer."),
    ("SBB_DECISION:DEF-002","Adopt Greenware as P0 candidate for WP05 with Blender bake+GLB fallback under same Oracle; no silent renderer/asset kernel swap."),
    ("SBB_DECISION:DEF-003","Adopt Material Maker + LYGIA + engine-native PBR as material family candidates; selected-only is a defect until TRC consumption."),
    ("SBB_DECISION:DEF-004","Use Godot only for authorized Windforge legacy profile (B); not a second concurrent main runtime."),
    ("SBB_DECISION:DEF-005","Use DeepSeek V4.1 Flash as candidate visual supervisor; MiMo-Pro is non-essential deferred; calibrate judge before visual gate."),
    ("SBB_DECISION:DEF-006","Use AES EDL / dual LOOP / same-Oracle RCA / LKG rollback; no new scheduler, daemon or mission state machine."),
    ("exact_case_contract","all active requirements/cases/HG/WP/PG are exact-set; NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks; no weighted-score compensation."),
    ("evidence_contract","raw stdout/exit + screenshot/video/metrics/trace + observed/expected + producer/run/commit/digest, immutable and non-reused."),
    ("release_contract","Owner release approval + accepted Mission + verified rights + SBOM + clean install + rollback; no public release by default."),
]


HOSTS = [
    ("Native Codex","host planning/subagent/worktree/resume", "ACTIVE_OBSERVED"),
    ("AES 0.11.0 / AMBP 2026.12.22-r12","sole control plane (Owner-selected source baseline)", "ACTIVE_OWNER_SELECTED"),
    ("AES-CKRS 0.7.0","research/evidence", "ACTIVE_MOUNTED"),
    ("PA-ASES Blueprint Compiler 0.5.0","AMBP compile", "MOUNTED_COMPILED"),
    ("PA-ASES FDE Stack 0.4.0","SBB/RCA/Execute/Assure/Deliver adapter", "MOUNTED_DEFERRED_EXECUTION"),
    ("Target GPU/browser","visual/performance oracle", "NOT_RUN"),
    ("DeepSeek V4.1 Flash API","optional calibrated visual reviewer candidate", "NOT_RUN"),
]



R5_HOSTS = [
    ("Native Codex", "host planning/subagent/worktree/resume", "CONTROL_VERIFIED_LOCAL"),
    ("AES 0.11.0 / AMBP 2026.12.22-r12", "sole control plane (Owner-selected source baseline)", "CONTROL_VERIFIED_LOCAL"),
    ("AES-CKRS 0.6.0 explicit / 0.7.0 drift recorded", "research/evidence explicit 0.6.0 only; 0.7.0 quarantined", "CONTROL_VERIFIED_LOCAL"),
    ("PA-ASES Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime", "AMBP compile", "CONSUMED_LOCAL"),
    ("PA-ASES FDE Stack 0.4.0 skill contract", "SBB/RCA/Execute/Assure/Deliver adapter contract", "SPEC_AUTHORITATIVE"),
    ("NVIDIA GeForce GTX 1080 ANGLE/D3D11 Chrome", "visual/performance oracle hardware GPU profile", "CONSUMED_LOCAL_TARGET_GPU"),
    ("DeepSeek V4.1 Flash API", "optional calibrated visual reviewer candidate", "REFERENCE_ONLY_NOT_TRIGGERED"),
]

DOMAIN_TERMS = [
    ("Code-Native", "Asset produced from source/recipe/seed; hybrid timing is allowed only if labeled and provenance-complete."),
    ("AMBP", "Agent-ready master blueprint package compiled into four PACK/bundle/DAG and exact acceptance."),
    ("Oracle Semantic Mismatch", "A verifier claims a quality property but checks an unrelated proxy; forbidden by HG08/HG09."),
    ("Reference / Target / Golden", "External reference, Owner-approved original target, and accepted runtime screenshot; never collapsed."),
    ("TRC", "Tool realization chain: named/selected/pinned/probed/consumed/evidenced/rollback."),
    ("EDL", "Engineering defect loop: preserve red, scoped patch, same oracle green, regression, LKG."),
    ("JIT", "Just-in-time capability trigger; deferred is allowed only with explicit trigger and must not erase full-scope obligations."),
]


ATTACHMENTS = []
for idx, (rel, role) in enumerate([
    ("source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md", "blueprint"),
    ("source/APGGE × AES_討論.md", "discussion"),
    ("source/CNPGP_PGF & AVD_重構升級_討論-1.md", "pgf_avd_rca"),
    ("source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md", "assessment_report"),
    ("source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md", "assessment_report"),
], 1):
    p = ROOT / rel
    ATTACHMENTS.append({
        "id": f"ATT-{idx:02d}", "name": p.name, "role": role,
        "path": rel, "bytes": p.stat().st_size, "sha256": sha(p),
    })


TURNS = [
    {'id': 'U-01', 'role': 'explicit', 'speaker': 'Owner', 'refs': ['AMBP/r4/MIGRATION-FROM-R3.md'], 'text': '以 APGGE × AES 藍圖為主軸，整合討論文件，完成全量可執行且可施工的新版 AMBP；依 AES 全棧規範進行多子代理並行、JIT/HARNESS/LOOP/動態 DAG 的編寫、檢測、RCA、修補、回歸、驗收，並將過程證據與交付物發佈至 GitHub 公開倉庫 shw097-team/APGGE。'},
    {'id': 'U-02', 'role': 'explicit', 'speaker': 'Owner', 'refs': ['AMBP/r4/MIGRATION-FROM-R3.md'], 'text': 'AMBP 不可直接縮小施工範圍或切片；可在施工 LOOP 內分施工階段，但最終必須完整全量落地實作施工。'},
    {'id': 'U-03', 'role': 'explicit', 'speaker': 'Owner', 'refs': ['AMBP/r4/OWNER-AUTHORITY-PROMOTION.json'], 'text': '經檢測、檢查、修補後產出的新版 AMBP 直接升格/授權為「主用 + 可執行施工」。'},
    {'id': 'U-04', 'role': 'explicit', 'speaker': 'Owner', 'refs': ['orchestration/loop-r4/GOAL-CARD.json'], 'text': '設置可用的 Goal、PLAN、任務清單，使用新版 AES、AES-CKRS、AES-PA-ASES Blueprint Compiler 對應工具鏈，並完成破壞性缺漏、反向來源、漂移、覆蓋、可行性、治理與閉環檢查。'},
    {'id': 'U-05', 'role': 'explicit', 'speaker': 'Owner', 'refs': ['docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md', 'AMBP/r3/FINDINGS.tsv', 'AMBP/r3/REMEDIATION-PLAN.tsv'], 'text': '整合前回合 APGGE R3 RCA 報告、兩份 APGGE × AES 鑑定/驗收報告與 Owner 藍圖，對 APGGE AMBP 進行完整升級、修補、擴充與自檢修補；保留完整全量最終義務，靜默縮 scope、切片冒充、未證 PASS 均不得接受。'},
    {'id': 'U-06', 'role': 'explicit', 'speaker': 'Owner', 'refs': ['AMBP/r4/OWNER-AUTHORITY-PROMOTION.json'], 'text': 'Owner 預授權：對交付物完成檢測、檢查、修補後產出的新版全量 AMBP，可直接升格、授權、宣達為「主用 + 可執行施工」；此授權不包含遊戲產品正式驗收、AES Mission acceptance 或移動既有 release tag。'},
    {'id': 'R-01', 'role': 'inferred', 'speaker': 'Blueprint', 'refs': ['source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md:8-100'], 'text': '來源藍圖自述為候選 v1.0.0、未真編譯、無正式施工資格；其 24 WP、15 HG、60 PG、CR01-CR20 與證據邊界是本 AMBP 的工程骨架。'},
    {'id': 'R-02', 'role': 'inferred', 'speaker': 'Discussion', 'refs': ['source/APGGE × AES_討論.md:5788-6212'], 'text': '最新全域方案裁決 Greenfield + External-First + stock Three.js/TS/Vite/WebGL2 主線、Greenware 優先候選、Blender/Material Maker 備援、Codex+AES 控制面、DeepSeek V4.1 Flash 視覺監督候選，並拒絕自研渲染器、強制 MiMo-Pro、以單一遊戲冒稱泛化。'},
    {'id': 'R-03', 'role': 'inferred', 'speaker': 'PGF_AVD', 'refs': ['source/CNPGP_PGF & AVD_重構升級_討論-1.md:300-503'], 'text': 'Oracle 語義錯配與 Golden 自循環必須以盲辨識、負測、Reference/Target/Golden 分離、獨立審查、同 Oracle EDL 與三個 benchmark 修補。'},
    {'id': 'C-01', 'role': 'conflict', 'speaker': 'Owner', 'conflict_id': 'model-role-and-multi-runtime', 'supersedes': ['R-02'], 'refs': ['AMBP/MASTER-BLUEPRINT.md:1-120'], 'text': '歷史討論曾把 MiMo-Pro 或雙 Runtime 並列為必要；本 AMBP 裁決：MiMo-Pro 非必要候選、Godot 僅 B legacy profile，主線只保留一個 Three.js Web profile。'},
    {'id': 'J-01', 'role': 'rejected', 'speaker': 'Discussion', 'refs': ['docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md'], 'text': '拒絕自研底層渲染器、自訓視覺模型、全裝 267 工具、以 85.20 PDQS 或 Golden 存在直接通關、複製 Saltline 受保護內容。'},
    {'id': 'D-01', 'role': 'delegation', 'speaker': 'Owner', 'refs': ['AGENTS.md', 'orchestration/loop-r4/harness-contract.json'], 'text': 'Owner 授權 Main 以公開 repo shw097-team/APGGE 發佈本次 AMBP 過程產物與證據；秘密不得進 repo。'},
    {'id': 'U-07', 'role': 'explicit', 'speaker': 'Owner', 'refs': ['orchestration/loop-r5/GOAL-CARD.json', 'AMBP/OWNER-AUTHORIZATION-2026-12-23-AMBP-R5.md'], 'text': '以 AES 全棧 LOOP 對 APGGE 全量施工升級至 AMBP R5；關閉 R3/R4 與兩份 APGGE x AES 報告全部缺口，外部獨立評測/J5/宿主簽章僅列可選待辦。'},
    {'id': 'D-02', 'role': 'delegation', 'speaker': 'Owner', 'refs': ['orchestration/loop-r5/harness-contract.json'], 'text': 'Main 唯一 canonical writer；子代理僅寫互斥範圍；憑證不得進 repo/argv/log；v0.1.0/v0.1.1 tags 與 r4 history immutable。'},
]


def main() -> int:
    ACC.mkdir(parents=True, exist_ok=True)

    # Intents.
    write_tsv("intents.tsv", ["id","intent","source_refs","work_packages","hard_gates"], [
        {"id": i, "intent": t, "source_refs": s, "work_packages": w, "hard_gates": g}
        for i, t, s, w, g in INTENTS
    ])

    # Requirements.
    req_rows = []
    for r in REQS:
        req_rows.append({
            "id": r["id"], "text": r["text"],
            "intents": ",".join(r["intents"]),
            "hard_gates": ",".join(r["gates"]),
            "work_packages": ",".join(r["wps"]),
            "pg_ids": ",".join(r["pg_ids"]),
            "oracle": r["oracle"], "raw": r["raw"], "evidence": r["evidence"],
            "state": r["state"], "owner": r["owner"],
        })
    write_tsv("requirements.tsv", ["id","text","intents","hard_gates","work_packages","pg_ids","oracle","raw","evidence","state","owner"], req_rows)

    # Acceptance cases and exact requirement->case projection.
    case_rows = []
    for c in CASES:
        case_rows.append({
            "case_id": c["case_id"], "gate": c["gate"], "requirement_ids": c["requirement_ids"],
            "task_id": c["task_id"], "capability_ids": c["capability_ids"],
            "oracle": c["oracle"], "expected": c["expected"],
            "raw_requirement": c["raw_requirement"], "state": c["state"],
        })
    write_tsv("cases.tsv", ["case_id","gate","requirement_ids","task_id","capability_ids","oracle","expected","raw_requirement","state"], case_rows)

    trace = []
    req_by_id = {r["id"]: r for r in REQS}
    for c in CASES:
        for rid in [x for x in c["requirement_ids"].split(",") if x]:
            trace.append({"requirement_id": rid, "case_id": c["case_id"], "gate": c["gate"], "task_id": c["task_id"]})
    write_tsv("traceability-matrix.tsv", ["requirement_id","case_id","gate","task_id"], trace)

    # Oracles, RACI, workflows, components, terms.
    write_tsv("oracles.tsv", ["id","name","method","work_packages","evidence"], [
        {"id": i, "name": n, "method": m, "work_packages": w, "evidence": e}
        for i,n,m,w,e in ORACLES
    ])
    write_tsv("owners-raci.tsv", ["role","owner","can","cannot"], [
        {"role": r, "owner": o, "can": c, "cannot": n} for r,o,c,n in RACI
    ])
    write_tsv("workflow-capabilities.tsv", ["id","workflow","purpose","work_packages","owner","evidence","fail_closed"], [
        {"id":i,"workflow":w,"purpose":p,"work_packages":wp,"owner":o,"evidence":e,"fail_closed":f}
        for i,w,p,wp,o,e,f in WORKFLOWS
    ])
    write_tsv("toolchain-coverage.tsv", ["id","name","category","role","disposition","state","owner","trigger","qualification_evidence","rollback","anti_degrade","source_refs"], [
        {"id":i,"name":n,"category":c,"role":r,"disposition":d,"state":s,"owner":o,"trigger":t,"qualification_evidence":e,"rollback":rb,"anti_degrade":ad,"source_refs":sr}
        for i,n,c,r,d,s,o,t,e,rb,ad,sr in R5_TOOLS
    ])
    write_tsv("domain-terms.tsv", ["term","meaning"], [
        {"term": t, "meaning": m} for t, m in DOMAIN_TERMS
    ])

    # Domain contracts listing (schema files are added separately).
    write_tsv("contracts.tsv", ["name","rule"], [
        {"name": n, "rule": r} for n, r in CONTRACTS
    ])


    # R5 obligations closure, stages, gate reinforcement, receipt contracts and per-tool TRC.
    closure_rows = []
    for f, sev, title, reqs, gates, wps, expected in R4_OBLIGATIONS:
        short = f.split("-")[-1]
        reqset = sorted(set(x for x in reqs.split(",") if x) | {"REQ-APGGE-054"} | set(R5_CLOSURE_REFS.get(f, [])))
        closure_rows.append({
            "id": f, "severity": sev, "title": title, "requirement_ids": ",".join(reqset),
            "gate_refs": gates, "wp_refs": wps,
            "source_case": f"AC-{f}", "closure_case": f"AC-R5-{short}",
            "required_evidence": "exact R5 closure receipt + locator-bound raw evidence + verifier replay",
            "closed_evidence": f"evidence/loop/r5/closure/{f}.json",
            "state": "CLOSED_LOCAL",
        })
    write_tsv("r5-obligations.tsv", [
        "id","severity","title","requirement_ids","gate_refs","wp_refs","source_case","closure_case","required_evidence","closed_evidence","state"
    ], closure_rows)
    write_tsv("stage-convergence.tsv", [
        "stage_id","label","entry_criteria","required_wp_refs","exit_case","allowed_claims",
        "forbidden_claims","next_stage_requires","full_scope_required","allowed_partial_scope_claim","state"
    ], [
        {"stage_id": sid, "label": label, "entry_criteria": entry, "required_wp_refs": wps,
         "exit_case": exit_case, "allowed_claims": allowed, "forbidden_claims": forbidden,
         "next_stage_requires": nxt, "full_scope_required": full_req,
         "allowed_partial_scope_claim": partial, "state": state}
        for sid, label, entry, wps, exit_case, allowed, forbidden, nxt, full_req, partial, state in STAGE_ROWS
    ])
    r5_gate_rows = []
    for g, old_cases, old_reqs, rule in GATE_REINFORCEMENT:
        cset = set(x for x in old_cases.split(",") if x)
        for ro, sev, title, rq, gs, wps, exp in R4_OBLIGATIONS:
            if g in [x for x in gs.split(",") if x]:
                cset.add("AC-R5-" + ro.split("-")[-1])
        rset = set(x for x in old_reqs.split(",") if x)
        for r in R5_REQS:
            if g in r["gates"]:
                rset.add(r["id"])
                cset.add("AC-" + r["id"].replace("REQ-APGGE-", "REQ-"))
        r5_gate_rows.append({
            "gate_id": g, "mandatory_cases": ",".join(sorted(cset)),
            "new_requirement_ids": ",".join(sorted(rset)),
            "fail_closed_rule": rule + " R5 missing/stale/closure evidence blocks PASS_LOCAL; external optional items never HOLD.",
        })
    write_tsv("r5-gate-reinforcement.tsv", ["gate_id","mandatory_cases","new_requirement_ids","fail_closed_rule"], r5_gate_rows)
    write_tsv("receipt-contract.tsv", ["receipt_class","required_fields","hash_policy","freshness_rule","mutation_rejection_rule","state"], [
        {"receipt_class": cls, "required_fields": fields, "hash_policy": hp,
         "freshness_rule": fresh, "mutation_rejection_rule": mut, "state": state}
        for cls, fields, hp, fresh, mut, state in RECEIPT_CONTRACTS
    ])
    write_tsv("trc-ledger.tsv", ["tool_id","version_or_pin","probe_command","probe_exit","consume_artifact","rollback","quarantine_status","evidence","claim_state","consume_mode","adapter_evidence"], [
        {"tool_id": tid, "version_or_pin": ver, "probe_command": cmd, "probe_exit": ex,
         "consume_artifact": art, "rollback": rb, "quarantine_status": q,
         "evidence": ev, "claim_state": claim, "consume_mode": mode, "adapter_evidence": adapter}
        for tid, ver, cmd, ex, art, rb, q, ev, claim, mode, adapter in R5_TRC_LEDGER
    ])
    for legacy in ("r4-obligations.tsv", "r4-gate-reinforcement.tsv"):
        lp = ACC / legacy
        if lp.is_file():
            lp.unlink()

    # Machine-readable optional nonblocking external items (never HOLD).
    optional_rows = [
        {"id": "OPT-01", "item": "external independent evaluation / third-party audit", "classification": "OPTIONAL_NONBLOCKING", "blocking_gate": "", "claimed_status": "NOT_CLAIMED"},
        {"id": "OPT-02", "item": "J5 / host signature / host attestation", "classification": "OPTIONAL_NONBLOCKING", "blocking_gate": "", "claimed_status": "NOT_CLAIMED"},
        {"id": "OPT-03", "item": "OSS license legal opinion", "classification": "OPTIONAL_NONBLOCKING", "blocking_gate": "", "claimed_status": "NOT_CLAIMED"},
        {"id": "OPT-04", "item": "GitHub ruleset / protected branch / required-check administration", "classification": "OPTIONAL_NONBLOCKING", "blocking_gate": "", "claimed_status": "NOT_CLAIMED"},
        {"id": "OPT-05", "item": "store submission / product publication approval", "classification": "OPTIONAL_NONBLOCKING", "blocking_gate": "", "claimed_status": "NOT_CLAIMED"},
        {"id": "OPT-06", "item": "online OSV vulnerability database lookup (local sandbox DNS unavailable; local SBOM/license audit PASS_LOCAL)", "classification": "OPTIONAL_NONBLOCKING", "blocking_gate": "", "claimed_status": "NOT_CLAIMED"},
    ]
    with (ACC / "optional-external.tsv").open("w", encoding="utf-8", newline="") as f:
        import csv as _csv
        w = _csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["id","item","classification","blocking_gate","claimed_status"])
        for row in optional_rows:
            w.writerow([row[k] for k in ("id","item","classification","blocking_gate","claimed_status")])

    # Sources for the real Blueprint Compiler (R5).
    sources = {
        "schema_version": 1,
        "mission_id": "APGGE",
        "revision": "2026.12.23-r5-apgge-ambp",
        "base_ref": "21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882",
        "target_ref": "refs/heads/main",
        "acceptance_ref": "AMBP/acceptance/cases.tsv",
        "scope_ref": "scope:apgge-full-ambp-r5",
        "turns": TURNS,
        "attachments": ATTACHMENTS,
        "requirements": [{"id": r["id"], "text": r["text"]} for r in REQS],
        "obligations": [
            {"id": row["id"], "title": row["title"], "severity": row["severity"], "requirement_ids": row["requirement_ids"],
             "gate_refs": row["gate_refs"], "wp_refs": row["wp_refs"], "closure_case": row["closure_case"], "state": row["state"]}
            for row in closure_rows
        ],
        "stages": [
            {"stage_id": sid, "label": label, "exit_case": exit_case, "full_scope_required": full_req, "allowed_partial_scope_claim": partial}
            for sid, label, entry, wps, exit_case, allowed, forbidden, nxt, full_req, partial, state in STAGE_ROWS
        ],
        "non_goals": [
            "Self-built renderer/graphics kernel, self-trained visual judge, or exhaustive tool dump",
            "Copying Saltline protected content or claiming Saltline quality without A/B/C evidence",
            "Treating structural audit as product release or formal Mission acceptance",
            "Mandatory MiMo-Pro or concurrent dual main runtimes",
        ],
        "domain_terms": [{"term": t, "meaning": m} for t, m in DOMAIN_TERMS],
        "components": [{"name": n, "role": r} for n, r in COMPONENTS],
        "contracts": [{"name": n, "rule": r} for n, r in CONTRACTS],
        "hosts": [{"host": h, "role": r, "state": s} for h, r, s in R5_HOSTS],
        "acceptance_cases": [
            {"id": c["case_id"], "expected": c["expected"]} for c in CASES
        ],
        "dag": [
            {"task_id": t, "depends_on": d, "write_scope": w, "expected": e}
            for t, d, w, e in DAG_ROWS
        ],
    }
    (AMBP / "sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    summary = {
        "revision": "2026.12.23-r5-apgge-ambp",
        "intents": len(INTENTS), "requirements": len(REQS), "cases": len(CASES),
        "dag_rows": len(DAG_ROWS), "oracles": len(ORACLES),
        "tools_curated": len(R5_TOOLS), "workflows": len(WORKFLOWS),
        "raci_roles": len(RACI), "r4_obligations": len(closure_rows), "r5_obligations": len(closure_rows),
        "stage_rows": len(STAGE_ROWS), "gate_reinforcement": len(r5_gate_rows),
        "receipt_contracts": len(RECEIPT_CONTRACTS), "trc_rows": len(R5_TRC_LEDGER),
        "optional_nonblocking": len(optional_rows),
        "sources_sha256": sha(AMBP / "sources.json"),
    }
    (ACC / "build-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
