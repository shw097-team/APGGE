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
    return hashlib.sha256(path.read_bytes()).hexdigest()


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
        "state": "NOT_RUN", "owner": "Main (canonical) / independent verifier",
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
]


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


CASES = []
for r in REQS:
    cid = "AC-" + r["id"].replace("REQ-APGGE-", "REQ-")
    CASES.append({
        "case_id": cid, "gate": r["gates"][0], "requirement_ids": r["id"],
        "task_id": r["wps"][0], "capability_ids": ",".join(r["pg_ids"]),
        "oracle": r["oracle"], "expected": r["text"],
        "raw_requirement": r["raw"].replace("<case>", cid),
        "state": "NOT_RUN",
    })

for i in range(1, 16):
    gid = f"HG{i:02d}"
    CASES.append({
        "case_id": f"AC-HG-{i:02d}", "gate": gid,
        "requirement_ids": "REQ-APGGE-015" if i not in (1, 7, 15) else {1:"REQ-APGGE-001",7:"REQ-APGGE-023",15:"REQ-APGGE-024"}[i],
        "task_id": "WP15", "capability_ids": "", "oracle": "multi-oracle",
        "expected": f"{gid} {HG_SHORT[gid]} passes exact raw evidence; any NOT_RUN/MISSING/FAIL/SKIPPED/STALE blocks.",
        "raw_requirement": f"raw/{gid.lower()}/case.json", "state": "NOT_RUN",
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
        "raw_requirement": f"raw/workpackages/{wp}.json", "state": "NOT_RUN",
    })

for group, pgs in PG_GROUPS.items():
    CASES.append({
        "case_id": f"AC-PG-{group}", "gate": "HG05",
        "requirement_ids": "REQ-APGGE-012", "task_id": "WP07",
        "capability_ids": ",".join(pgs), "oracle": "structural+visual",
        "expected": f"Every {group} capability is either required and consumed into actual scene/evidence, or explicitly N/A with frozen approval; vacuous collection fails.",
        "raw_requirement": f"raw/pg/{group.lower()}.json", "state": "NOT_RUN",
    })

for name in ("A", "B", "C"):
    CASES.append({
        "case_id": f"AC-BENCH-{name}", "gate": "HG03",
        "requirement_ids": "REQ-APGGE-022", "task_id": {"A":"WP17","B":"WP18","C":"WP20"}[name],
        "capability_ids": "", "oracle": "end-to-end",
        "expected": f"Benchmark {name} passes all shared Hard Gates and its frozen scope; B/C cannot be substituted by A.",
        "raw_requirement": f"raw/benchmarks/{name.lower()}/acceptance.json", "state": "NOT_RUN",
    })

for i in range(1, 25):
    CASES.append({
        "case_id": f"AC-T{i:02d}", "gate": {1:"HG01",2:"HG02",3:"HG03",4:"HG05",5:"HG05",6:"HG06",7:"HG07",8:"HG08",9:"HG09",10:"HG11",11:"HG12",12:"HG10",13:"HG13",14:"HG14",15:"HG13",16:"HG13",17:"HG06",18:"HG14",19:"HG14",20:"HG10",21:"HG15",22:"HG07",23:"HG14",24:"HG13"}[i],
        "requirement_ids": "REQ-APGGE-032", "task_id": "WP15", "capability_ids": "",
        "oracle": "negative/adversarial",
        "expected": f"Regression negative T{i:02d} fails closed and produces nonzero exit or explicit BLOCKED; no false PASS.",
        "raw_requirement": f"raw/regression/T{i:02d}.json", "state": "NOT_RUN",
    })

for i in range(1, 6):
    CASES.append({
        "case_id": f"AC-TOOL-{i:02d}", "gate": "HG07", "requirement_ids": "REQ-APGGE-007",
        "task_id": "WP03", "capability_ids": "", "oracle": "toolchain",
        "expected": ["pin/probe/version/hash match", "actual consumer receipt and input digest", "license/rights evidence", "rollback/fallback qualification", "unqualified/selected-only defect rejected"][i-1],
        "raw_requirement": f"raw/tools/check-{i:02d}.json", "state": "NOT_RUN",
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
        "expected": exp, "raw_requirement": f"raw/governance/{name.lower()}.json", "state": "NOT_RUN",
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
        "expected": exp, "raw_requirement": f"raw/edl/step-{i:02d}.json", "state": "NOT_RUN",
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
    # id, name, category, role, disposition, state, owner, trigger, evidence, rollback, anti_degrade, source
    ("CTL-01","Native Codex Goal/Plan/subagent/worktree/resume","control-plane","宿主原生編排","ADOPT","ACTIVE_MOUNTED","AES Main","always","host tools + orchestration receipts","native resume; no custom daemon","不得以自家 scheduler 取代","U; N0 §6; AES 0.11.0/r12 AGENTS"),
    ("CTL-02","AES 0.11.0 / AMBP 2026.12.22-r12","control-plane","唯一工程控制面（Owner 指定）","ADOPT","ACTIVE_OWNER_SELECTED","AES Main","always","aes-r12 version 0.11.0/r12 + doctor ok","pin r12 source baseline","不得建立第二個 canonical runtime","evidence/toolchain/aes-r12-*.json; Owner directive"),
    ("CTL-03","PA-ASES Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 compiler runtime","control-plane","AMBP/DISCOVERY/COMPILE/REVISE","ADOPT","SKILL_CONTRACT_WITH_RUNTIME_VERSION_DRIFT","AES Main","AMBP compile/revise","0.5.0 manifest/skill + pa-ases 0.1.0 compile/bundle-info evidence","retain prior bundle digest","不得冒充 0.5.0 executable runtime；不得手改 digest 或繞過 compiler contract","evidence/toolchain/blueprint-compiler-manifest.json; pa-ases-runtime-version.txt"),
    ("CTL-04","PA-ASES FDE Stack 0.4.0","control-plane","SBB/RCA/Execute/Assure/Deliver roles","ADOPT","MOUNTED_DEFERRED_EXECUTION","AES Main","WP03/WP15/WP21/WP22","FDE receipts in evidence","rollback grant/lease","不得把 FDE 角色變成新 scheduler","AES r12 AGENTS; mounted plugin"),
    ("CTL-05","AES-CKRS 0.7.0","research","授權研究/來源/challenge/RCA","ADOPT","ACTIVE_MOUNTED_VERSION_DRIFT_RECORDED","CKRS lane","research/RCA","version/plugins + query ledgers; AES r12 live doctor reports BINDING_MISMATCH vs product pin 0.6.0","operator-fed/fallback labeled; WP00 Owner decision required for live binding","不得以 lexical fallback 假冒 hybrid PASS；不得隱藏 0.7.0/0.6.0 差異","evidence/toolchain/ckrs-*.json; aes-r12-doctor-ckrs.json"),
    ("CTL-06","OpenSpec 2.4.1","workflow","唯一行為規格變更形式","ADOPT","QUALIFIED_IN_AES_R12_NOT_REPROBED","Main","WP02+","spec delta + tasks","git revert; prior digest retained","不得另立第二份行為規格","AES r12 AGENTS; N0 §14"),
    ("CTL-07","Python 3.11.9","language","驗證器/自動化/離線工具","ADOPT","ACTIVE_PROBED","Main","always","python --version + scripts exit","pin and venv","不得以未鎖依賴執行生產","evidence/environment.txt"),
    ("CTL-08","Git 2.53.0","vcs","版本/隔離/回滾","ADOPT","ACTIVE_PROBED","Main","always","git --version + commit SHA","revert/LKG","不得改寫歷史 release/tag","evidence/environment.txt"),
    ("CTL-09","Node.js 24.19.0 (observed)","runtime","Web build/playwright host candidate","ADOPT","OBSERVED_DRIFT_FROM_AES_R12_PIN","Main","WP04+","actual version + lockfile + probe","mise-approved pin","不得把 observed 當 qualified；WP00 對齊","evidence/environment.txt"),
    ("CTL-10","GitHub CLI","workflow","repo/API helper","DEFER","NOT_AVAILABLE","Main","if needed","REST fallback used","token never logged","不得因 CLI 缺失繞過 secret policy","evidence/environment.txt"),
    ("CTL-11","GitHub Actions","ci","PR/merge_group regression","ADOPT","PIN_AND_RULESET_NOT_VERIFIED","Owner/Main","WP21","pinned action SHA + ruleset readback","disable release; local regression","不得把 skipped/neutral 當 PASS","N0 §7.4; W12-W14"),
    ("WEB-01","Three.js","graphics-runtime","主 Web 3D runtime","ADOPT","CANDIDATE_NEEDS_TRC","WP04","WP04+","pin + build + real GPU render","Godot legacy profile only for B","不得自動換 renderer 或降畫質","N0 §8.1; W1"),
    ("WEB-02","TypeScript","language","主遊戲型別與狀態","ADOPT","CANDIDATE_NEEDS_TRC","WP04","WP04+","tsc/vite build + lock","pin/revert","不得用 JS 無型別繞過契約","N0 §8.1"),
    ("WEB-03","Vite","build","dev/build pipeline","ADOPT","CANDIDATE_NEEDS_TRC","WP04","WP04+","frozen lock + clean build","pin/revert","不得 runtime 下載任意依賴","N0 §8.1"),
    ("WEB-04","WebGL2","graphics-api","Saltline 技術對照基線","ADOPT","CANDIDATE_NEEDS_TRC","WP04","WP04+","browser/GPU capability probe","WebGPU conditional only","不得把 WebGPU 自動換成必選","N0 §8.1; W1"),
    ("WEB-05","WebGPU/TSL","graphics-api","條件式新世代 GPU 能力","DEFER","CONDITIONAL_NOT_SELECTED","WP04","only if qualified need","separate TRC profile","fallback WebGL2","不得雙 runtime 同時常駐","N0 §8.1"),
    ("WEB-06","ThreeNative","framework","模板/資產/Playtest 供體","CANDIDATE","EVALUATE_IN_ISOLATION","WP04","WP04/WP03","license + scaffold + same mini-game compare","stock Three fallback","不得直接替換主 renderer","N0 §8.1; W8"),
    ("ASSET-01","Greenware 0.1.5","asset-factory","Agentic procedural asset 優先候選","CANDIDATE","TRC_SMOKE_NOT_RUN","WP05","WP05","pin/probe/consume/GLB/negative","Blender bake+GLB same oracle","不得理論入選而無實際消費","N0 §4.3/§7; W7"),
    ("ASSET-02","Blender + Geometry Nodes + Python","asset-factory","離線程序化建模/烘焙/rig","ADOPT","CANDIDATE_NEEDS_TRC","WP05","WP05/WP10/WP18","headless bake+GLB+rebuild hash","version pin and archive","不得以 preview 取代 runtime 資產","N0 §8.2; N7 L9517+"),
    ("ASSET-03","Material Maker","material","PBR/材質圖生成","ADOPT","CANDIDATE_NEEDS_TRC","WP06","WP06","pin + recipe bake + PBR maps","Blender shader nodes fallback","不得全場景單一 flat shader","N0 §8.2; N7 L9685+"),
    ("ASSET-04","LYGIA Shader Library","shader","成熟 shader 函數重用","ADOPT","CANDIDATE_NEEDS_TRC","WP06","WP06","license + selected functions + integration","engine-native shader fallback","不得未授權整套拷貝","N0 §8.2; N7 L7290+"),
    ("ASSET-05","FastNoiseLite","shader","Noise/Fractal","CANDIDATE","DEFER_UNTIL_TRIGGER","WP06","if PG12 triggered","pin + deterministic seed test","engine-native noise","不得自造 noise library","N0 §8.2"),
    ("ASSET-06","Manifold / three-bvh-csg","geometry","Boolean/CSG","CANDIDATE","DEFER_UNTIL_TRIGGER","WP05","if PG06 triggered","pin + geometry regression","Blender Boolean fallback","不得未驗證切換 kernel","N0 §8.2"),
    ("ASSET-07","three-mesh-bvh","geometry","空間查詢/culling","CANDIDATE","DEFER_UNTIL_TRIGGER","WP05","if PG53 triggered","pin + perf check","native Three raycast","不得用逼近破壞碰撞正確性","N0 §8.2"),
    ("ASSET-08","glTF Transform / meshoptimizer","asset-pipeline","mesh 壓縮/轉換/LOD","CANDIDATE","DEFER_UNTIL_TRIGGER","WP05","WP05/WP21","pin + roundtrip validation","unoptimized valid GLB","不得以壓縮後視覺破損換效能","N0 §8.2"),
    ("ASSET-09","Khronos glTF Validator","validator","GLB 標準驗證","ADOPT","CANDIDATE_NEEDS_TRC","WP05","WP05+","pin + valid/invalid fixtures","manual schema + Blender check","不得只檢查檔案存在","N0 §8.2; W9"),
    ("ASSET-10","Trimesh","validator","幾何/拓撲分析","CANDIDATE","DEFER_UNTIL_TRIGGER","WP15","WP15","pin + fixture tests","Blender geometry checks","不得以三角數代替品質","N7 L9744+"),
    ("GAME-01","Godot","legacy-runtime","B 的既有玩法保留 profile","CONDITIONAL","AUTHORIZED_B_ONLY","WP18","WP18","separate legacy profile probe","Three main profile","不得同時作為第二主 runtime","N0 §8.1/§13"),
    ("GAME-02","Rapier","physics","固定時步物理","CANDIDATE","DEFER_UNTIL_TRIGGER","WP10","WP09/WP10","pin + deterministic fixed-step tests","simple deterministic collider","不得以視覺動畫冒充物理","N0 §8.3; W10"),
    ("GAME-03","recast-navigation-js","navigation","導航網格/尋路","CANDIDATE","DEFER_UNTIL_TRIGGER","WP10","if navigation required","pin + path regression","waypoint graph","不得省略碰撞/導航證據","N0 §8.3"),
    ("GAME-04","Yuka / FSM / Behavior Tree","ai","NPC/遊戲 AI","CANDIDATE","DEFER_UNTIL_TRIGGER","WP10","if AI required","deterministic behavior tests","minimal state machine","不得以 scripted cutscene 冒充玩法","N0 §8.3"),
    ("AUDIO-01","Web Audio API + ZzFX + Tone.js","audio","程序化音效/音樂/同步","ADOPT","CANDIDATE_NEEDS_TRC","WP11","WP11+","pin + event/audio sync evidence","procedural minimal beep with same sync gate","不得只檢查音檔存在","N0 §8.3"),
    ("UI-01","HTML/CSS + optional React","ui-hud","可讀 UI/HUD/settings","ADOPT","CANDIDATE_NEEDS_TRC","WP11","WP11+","accessibility/readability + journey","vanilla DOM UI","不得用 React 與否當品質證明","N0 §8.3"),
    ("FX-01","AnimationMixer / GSAP / three.quarks","motion-vfx","動畫/時間/粒子","CANDIDATE","DEFER_UNTIL_TRIGGER","WP10/WP11","PG44-PG50 triggered","pin + frame/event trace","engine-native animation/particles","不得以靜態截圖取代動態證據","N0 §8.3"),
    ("QA-01","Vitest","test","單元/整合測試","ADOPT","CANDIDATE_NEEDS_TRC","WP12","WP09+","pin + exit + raw results","pytest/Python tests only where appropriate","不得把未執行測試寫 PASS","N0 §8.3"),
    ("QA-02","Playwright + Trace Viewer","e2e","真瀏覽器輸入/旅程/截圖","ADOPT","CANDIDATE_NEEDS_TRC","WP12","WP12+","pinned browser + trace/video/screenshot","manual seeded run with video evidence","不得 screenshot-only 冒稱可玩","N0 §8.3; W6"),
    ("QA-03","fast-check / Hypothesis","property-test","屬性/突變/邊界測試","CANDIDATE","DEFER_UNTIL_TRIGGER","WP15","WP15","pin + failing fixtures","explicit table tests","不得只做 happy path","N0 §8.3"),
    ("QA-04","Chrome DevTools Protocol / Spector.js","perf-observe","GPU/runtime profiling","ADOPT","CANDIDATE_NEEDS_TRC","WP13a/WP21","WP13a+","pin + target profile metrics","manual browser profiler with same profile","不得用 software capture 冒稱 GPU","N0 §8.2; PG60"),
    ("QA-05","FFmpeg","media-evidence","video/audio evidence processing","ADOPT","CANDIDATE_NEEDS_TRC","WP12","WP12+","pin + frame/timestamp verification","raw trace + timestamped frames","不得用剪接掩蓋缺陷","N0 §8.2"),
    ("QA-06","OpenCV / Pillow / scikit-image","image-observe","影像比較/缺陷輔助","CANDIDATE","DEFER_UNTIL_TRIGGER","WP15","WP15","pin + positive/negative fixtures","human/independent review","不得以像素相似取代美感","N7 L9744+"),
    ("QA-07","NVlabs FLIP","visual-metric","同場景 perceptual difference","CANDIDATE","DEFER_UNTIL_TRIGGER","WP15","when same-scene regression","pin + calibration fixture","SSIM/visual diff auxiliary","不得跨場景 pixel matching","N0 §3 W6; PG59"),
    ("AI-01","DeepSeek V4.1 Flash","vision-model","AVD-Design/Review 候選","CANDIDATE","QUALIFICATION_NOT_RUN","WP14","WP14/visual gate","actual endpoint/model/vision/tool/quote + calibration","independent qualified reviewer","不得同 context 自評或未校準即放行","N0 §8/§3; N7 L9812+"),
    ("AI-02","MiMo-Pro","vision-model","非必要外部評審候選","DEFER","NON_ESSENTIAL","Owner","only explicit budget/need","separate qualification","DeepSeek candidate/other approved","不得升格為必要依賴","N7 L9810+; N0 conflicts"),
    ("STD-01","glTF 2.0 / GLB + Metallic-Roughness PBR","standard","資產交換/PBR 標準","ADOPT","SPEC_AUTHORITATIVE","WP05","WP05+","validator + material checks","none accepted without equivalent","不得另創專有 mesh/material 格式","N0 §8.4; W9"),
    ("STD-02","sRGB / Linear color + KTX2/Basis + Meshopt","standard","色彩/壓縮/交換","ADOPT","SPEC_AUTHORITATIVE","WP05/WP06","WP05+","color/compression tests","uncompressed valid asset","不得破壞色準或暗降畫質","N0 §8.4"),
    ("STD-03","JSON Schema 2020-12","standard","領域契約驗證","ADOPT","ACTIVE_FOR_APGGE","Main","always","schema tests","reject malformed payload","不得另立第二權威 schema","N0 §8.4"),
    ("STD-04","SPDX / CycloneDX / Syft / OSV / REUSE","supply-chain","license/SBOM/vuln 合規","ADOPT","CANDIDATE_NEEDS_TRC","WP03/WP21","WP03+","actual manifest + scan evidence","quarantine unresolved dependency","不得 unknown rights 進 release","N0 §8.4; W12"),
    ("STD-05","SLSA provenance + OpenSSF Scorecard + actionlint + zizmor","supply-chain","CI/供應鏈完整性","CANDIDATE","TRIGGER_ON_WP21","WP21","WP21+","pinned actions + scan + provenance","local regression + manual review","不得將 Scorecard 當認證","N0 §7.4; W12/W14"),
    ("STD-06","Audio formats WAV/Opus + Web Audio timing","standard","音訊交換","ADOPT","SPEC_AUTHORITATIVE","WP11","WP11+","decode + event timestamp test","lossless source WAV","不得只有音檔存在無同步證據","N0 §8.4"),
    ("WORK-01","OpenSpec + OIRP + AIKD + AMBP + CEE + SBB + TRC + JIT + RCC + FSCL/FSOC + Oracle Lock + EDL + FSAR + LKG + Mission Gate","workflow","AES 全棧能力實際消費","ADOPT","REUSE_MANDATORY","AES Main","per trigger","receipts mapped in workflow-capabilities.tsv","degrade to explicit HOLD only","不得孤兒能力、重造或降為口號","N0 §6.2; AES 0.11.0/r12 AGENTS"),
]


WORKFLOWS = [
    ("WF-01","OIRP","Owner intent atoms -> requirements -> reverse closure","WP02,WP08a","Main/AES","intent map + no missing atoms","HOLD on missing intent; never infer Owner mandate"),
    ("WF-02","AIKD / knowledge reuse","authorized source distillation and capability lookup","WP03,WP19","CKRS/Main","source locators + reuse decision","UNVERIFIED/CANDIDATE only; no untraceable reuse"),
    ("WF-03","AMBP Blueprint Compiler","DISCOVERY/COMPILE/REVISE four PACK digest bundle","WP02","Main","bundle digest + scope_state OPEN/HOLD","do not hand-edit digest or shrink scope"),
    ("WF-04","SBB-LI","Search-Before-Build / Reuse-First / Build-Minimum / Reuse-with-Exit","WP03","Main/researcher","candidate comparison + actual qualification","no self-built wheel without gap evidence"),
    ("WF-05","TRC","named -> selected -> probe -> consumed -> evidenced -> rollback","WP03+","Main","per-tool registry with exact raw receipts","unqualified is never active/fallback silently"),
    ("WF-06","JIT orchestration","triggered capabilities only with explicit non-trigger justification","all WPs","Main","jit-routing.json + per-task decisions","no preinstalled dumping or orphan capability"),
    ("WF-07","RCC closure","requirement -> capability -> task -> acceptance closure","all WPs","Main","closure projection + exact-case set","dangling/cycle/uncovered blocks"),
    ("WF-08","FSCL / FSOC","full committed universe of obligations and oracle mapping","WP21,WP22","Main","scope/oracle lock + coverage ledger","removed/added scope without CR fails"),
    ("WF-09","Oracle Lock","freeze target, active requirements, cases, seeds, judge and runner before run","WP08a/WP13-WP15","Owner/Main/Reviewer","signed/frozen digest","self-updated golden/oracle rejected"),
    ("WF-10","EDL / dual LOOP","LOOP A deliver current game; LOOP B evolve reusable capabilities through same-oracle RCA","WP15,WP16,WP19","Main/FDE","red -> patch -> green -> regression -> LKG","no blind UNKNOWN retry; max 2 strategies/root cause"),
    ("WF-11","FSAR","fresh independent full-scope review of immutable candidate","WP21,WP22","Independent Reviewer","reviewer receipt + exact evidence refs","reviewer cannot self-sign or edit candidate"),
    ("WF-12","LKG / rollback","retain last-known-good artifact and reproducible rollback","WP16,WP23","Main/Deliver","tested restore + digest match","missing rollback blocks delivery"),
    ("WF-13","Mission Gate","AES trusted runner + same-digest acceptance binding writes final acceptance","WP22","AES/Main","authentic Mission receipt","structural audit alone cannot accept"),
    ("WF-14","CEE","descriptive-only comparison; no relative-advantage claim/threshold","all","Main","descriptive comparison log","never invent superiority claim"),
    ("WF-15","HARNESS","single canonical writer; disjoint lane scopes; immutable effect ledger","all","Main","orchestration receipts + leases","no second scheduler/state machine"),
    ("WF-16","Dynamic DAG","append/revise plan; fail on cycles/orphans/dangling; milestone stop-loss","all","Main","validated DAG + topo order","no silent scope shrink or stale task acceptance"),
    ("WF-17","E0-E12 transaction","permission/revision -> patch -> red/green -> regression -> heldout -> approval -> atomic switch/resume","WP16","Main/FDE","same-oracle test and rollback receipts","mismatch/stale/unknown -> HOLD or rollback"),
    ("WF-18","CI / protected check","PR minimal regression; protected full-scope/Mission/release checks","WP21,WP22,WP23","Owner/Main/CI","same SHA + no skip/neutral + expected app","skipped/cancelled cannot pass; ruleset unset = HOLD"),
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
for idx, (fname, role) in enumerate([
    ("APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md", "blueprint"),
    ("APGGE × AES_討論.md", "discussion"),
    ("CNPGP_PGF & AVD_重構升級_討論-1.md", "pgf_avd_rca"),
], 1):
    p = SRC / fname
    ATTACHMENTS.append({
        "id": f"ATT-{idx:02d}", "name": fname, "role": role,
        "path": f"source/{fname}", "bytes": p.stat().st_size, "sha256": sha(p),
    })


TURNS = [
    {"id":"U-01","role":"explicit","speaker":"Owner","text":"以 APGGE × AES 藍圖為主軸，整合討論文件，完成全量可執行且可施工的新版 AMBP；依 AES 全棧規範進行多子代理並行、JIT/HARNESS/LOOP/動態 DAG 的編寫、檢測、RCA、修補、回歸、驗收，並將過程證據與交付物發佈至 GitHub 公開倉庫 shw097-team/APGGE。"},
    {"id":"U-02","role":"explicit","speaker":"Owner","text":"AMBP 不可直接縮小施工範圍或切片；可在施工 LOOP 內分施工階段，但最終必須完整全量落地實作施工。"},
    {"id":"U-03","role":"explicit","speaker":"Owner","text":"經檢測、檢查、修補後產出的新版 AMBP 直接升格/授權為「主用 + 可執行施工」。"},
    {"id":"U-04","role":"explicit","speaker":"Owner","text":"設置可用的 Goal、PLAN、任務清單，使用新版 AES、AES-CKRS、AES-PA-ASES Blueprint Compiler 對應工具鏈，並完成破壞性缺漏、反向來源、漂移、覆蓋、可行性、治理與閉環檢查。"},
    {"id":"R-01","role":"inferred","speaker":"Blueprint","text":"來源藍圖自述為候選 v1.0.0、未真編譯、無正式施工資格；其 24 WP、15 HG、60 PG、CR01-CR20 與證據邊界是本 AMBP 的工程骨架。"},
    {"id":"R-02","role":"inferred","speaker":"Discussion","text":"最新全域方案裁決 Greenfield + External-First + stock Three.js/TS/Vite/WebGL2 主線、Greenware 優先候選、Blender/Material Maker 備援、Codex+AES 控制面、DeepSeek V4.1 Flash 視覺監督候選，並拒絕自研渲染器、強制 MiMo-Pro、以單一遊戲冒稱泛化。"},
    {"id":"R-03","role":"inferred","speaker":"PGF_AVD","text":"Oracle 語義錯配與 Golden 自循環必須以盲辨識、負測、Reference/Target/Golden 分離、獨立審查、同 Oracle EDL 與三個 benchmark 修補。"},
    {"id":"C-01","role":"conflict","speaker":"Owner","conflict_id":"model-role-and-multi-runtime","supersedes":["R-02"],"text":"歷史討論曾把 MiMo-Pro 或雙 Runtime 並列為必要；本 AMBP 裁決：MiMo-Pro 非必要候選、Godot 僅 B legacy profile，主線只保留一個 Three.js Web profile。"},
    {"id":"J-01","role":"rejected","speaker":"Discussion","text":"拒絕自研底層渲染器、自訓視覺模型、全裝 267 工具、以 85.20 PDQS 或 Golden 存在直接通關、複製 Saltline 受保護內容。"},
    {"id":"D-01","role":"delegation","speaker":"Owner","text":"Owner 授權 Main 以公開 repo shw097-team/APGGE 發佈本次 AMBP 過程產物與證據；秘密不得進 repo。"},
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
        for i,n,c,r,d,s,o,t,e,rb,ad,sr in TOOLS
    ])
    write_tsv("domain-terms.tsv", ["term","meaning"], [
        {"term": t, "meaning": m} for t, m in DOMAIN_TERMS
    ])

    # Domain contracts listing (schema files are added separately).
    write_tsv("contracts.tsv", ["name","rule"], [
        {"name": n, "rule": r} for n, r in CONTRACTS
    ])

    # Sources for the real Blueprint Compiler.
    sources = {
        "schema_version": 1,
        "mission_id": "APGGE",
        "revision": "2026.12.23-r1-apgge-ambp",
        "base_ref": "none",
        "target_ref": "refs/heads/main",
        "acceptance_ref": "AMBP/acceptance/cases.tsv",
        "scope_ref": "scope:apgge-full-ambp-r1",
        "turns": TURNS,
        "attachments": ATTACHMENTS,
        "requirements": [{"id": r["id"], "text": r["text"]} for r in REQS],
        "non_goals": [
            "Self-built renderer/graphics kernel, self-trained visual judge, or exhaustive 267-tool dump",
            "Copying Saltline protected content or claiming Saltline quality without A/B/C evidence",
            "Treating structural audit as product release or formal Mission acceptance",
            "Mandatory MiMo-Pro or concurrent dual main runtimes",
        ],
        "domain_terms": [{"term": t, "meaning": m} for t, m in DOMAIN_TERMS],
        "components": [{"name": n, "role": r} for n, r in COMPONENTS],
        "contracts": [{"name": n, "rule": r} for n, r in CONTRACTS],
        "hosts": [{"host": h, "role": r, "state": s} for h, r, s in HOSTS],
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
        "intents": len(INTENTS), "requirements": len(REQS), "cases": len(CASES),
        "dag_rows": len(DAG_ROWS), "oracles": len(ORACLES),
        "tools_curated": len(TOOLS), "workflows": len(WORKFLOWS),
        "raci_roles": len(RACI), "sources_sha256": sha(AMBP / "sources.json"),
    }
    (ACC / "build-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
