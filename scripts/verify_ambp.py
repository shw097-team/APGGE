#!/usr/bin/env python3
"""Fail-closed structural verifier for the APGGE AMBP repository.

This verifier intentionally returns STRUCTURAL_PASS_ONLY. It does not run the
game or any external provider and cannot create formal AES Mission acceptance.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

PACK_PATHS = {
    "packs/01-intent-outcomes.md": "pack01",
    "packs/02-domain-requirements.md": "pack02",
    "packs/03-architecture-contracts.md": "pack03",
    "packs/04-implementation-verification.md": "pack04",
    "dag.tsv": "dag",
    "discovery.json": "discovery",
}
WP_IDS = [f"WP{i:02d}" for i in range(24)] + ["WP08a", "WP13a"]
HG_IDS = [f"HG{i:02d}" for i in range(1, 16)]
PG_IDS = [f"PG{i:02d}" for i in range(1, 61)]
REQ_IDS = [f"REQ-APGGE-{i:03d}" for i in range(1, 58)]
R5_NEW_REQ_IDS = [f"REQ-APGGE-{i:03d}" for i in range(44, 58)]
R5_CLOSURE_CASES = [f"AC-R5-F{i:02d}" for i in range(1, 29)]
INTENT_IDS = [f"I{i:02d}" for i in range(1, 17)]
CR_IDS = [f"CR{i:02d}" for i in range(1, 26)]
OBLIGATION_IDS = [f"R3-F{i:02d}" for i in range(1, 29)]
STAGE_IDS = ["M0", "M1", "M2", "M3", "M4", "M5", "FINAL"]
R4_TRC_IDS = ["CTL-02", "CTL-03", "CTL-05", "CTL-07", "CTL-08", "CTL-11", "WEB-01", "WEB-02", "WEB-03", "QA-01", "QA-02", "AUDIO-01"]
R5_TRC_IDS = ["CTL-02", "CTL-03", "CTL-05", "CTL-07", "CTL-08", "CTL-11", "WEB-01", "WEB-02", "WEB-03", "WEB-04", "QA-01", "QA-02", "AUDIO-01", "ASSET-02", "GAME-01", "QA-05", "ASSET-11", "GAME-05", "QA-08"]
R5_RECEIPT_IDS = ["COMPILE_BUNDLE", "GATE_RUN", "REMOTE_READBACK", "DELIVERY_MANIFEST", "GENERATOR_PARITY", "R5_EVIDENCE", "R5_PROMOTION"]
TOOL_STATES = {"CONTROL_VERIFIED_LOCAL","PROBED_LOCAL","CONSUMED_LOCAL","CONSUMED_LOCAL_TARGET_GPU","ADAPTER_CONSUMED_LOCAL","STANDBY_VERIFIED_LOCAL","SPEC_AUTHORITATIVE","REFERENCE_ONLY_NOT_TRIGGERED"}
TRC_CLAIM_STATES = {"CONTROL_VERIFIED_LOCAL","PROBED_LOCAL","CONSUMED_LOCAL","CONSUMED_LOCAL_TARGET_GPU","ADAPTER_CONSUMED_LOCAL","STANDBY_VERIFIED_LOCAL"}

FORBIDDEN_MARKERS = ("TODO:", "TBD:", "FIXME:", "{{TODO}}", "lorem ipsum", "[insert here]")


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_bytes(path: Path) -> tuple[bytes, str]:
    data = path.read_bytes()
    if b"\x00" in data[:4096]:
        return data, "raw_binary"
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return data, "raw_binary"
    return data.replace(b"\r\n", b"\n"), "text_lf"


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def canonical_sha_file(path: Path) -> str:
    data, _ = canonical_bytes(path)
    return sha_bytes(data)


def canonical_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def refs(value: str) -> list[str]:
    return [x.strip() for x in (value or "").split(",") if x.strip()]


class Audit:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.checks: list[dict] = []

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.checks.append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            self.errors.append(f"{name}: {detail}")
        return bool(ok)

    def fail(self, name: str, detail: str) -> None:
        self.check(name, False, detail)


def validate_dag(a: Audit, path: Path, prefix: str, expected_ids: list[str] | None) -> None:
    if not a.check(f"{prefix}.exists", path.is_file(), str(path)):
        return
    try:
        rows = tsv(path)
    except Exception as exc:
        a.fail(f"{prefix}.parse", str(exc))
        return
    headers = set(rows[0].keys()) if rows else set()
    need = {"task_id", "depends_on", "write_scope", "expected"}
    a.check(f"{prefix}.headers", need.issubset(headers), f"headers={sorted(headers)}")
    ids = [r.get("task_id", "") for r in rows]
    a.check(f"{prefix}.unique_ids", len(ids) == len(set(ids)) and all(ids), "duplicate/empty task_id")
    if expected_ids is not None:
        a.check(f"{prefix}.exact_ids", set(ids) == set(expected_ids), f"missing={set(expected_ids)-set(ids)} extra={set(ids)-set(expected_ids)}")
    deps: dict[str, list[str]] = {}
    for row in rows:
        tid = row.get("task_id", "")
        ds = refs(row.get("depends_on", ""))
        deps[tid] = ds
        a.check(f"{prefix}.{tid}.fields", bool(row.get("write_scope", "").strip() and row.get("expected", "").strip()), "empty write_scope/expected")
        for d in ds:
            a.check(f"{prefix}.{tid}.dep_exists", d in ids and d != tid, f"bad dependency {d}")
    # Cycle detection.
    color: dict[str, int] = {i: 0 for i in ids}
    cycles: list[str] = []

    def dfs(node: str, stack: list[str]) -> None:
        color[node] = 1
        for dep in deps.get(node, []):
            if dep not in color:
                continue
            if color[dep] == 1:
                cycles.append("->".join(stack + [node, dep]))
            elif color[dep] == 0:
                dfs(dep, stack + [node])
        color[node] = 2

    for i in ids:
        if color.get(i) == 0:
            dfs(i, [])
    a.check(f"{prefix}.acyclic", not cycles, "; ".join(cycles[:3]))
    roots = [i for i in ids if not deps.get(i)]
    a.check(f"{prefix}.has_root", bool(roots), "no root task")
    # Every node must be reachable from a root.
    graph: dict[str, list[str]] = {i: [] for i in ids}
    for node, ds in deps.items():
        for d in ds:
            if d in graph:
                graph[d].append(node)
    seen: set[str] = set()
    stack = list(roots)
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        stack.extend(graph.get(n, []))
    a.check(f"{prefix}.no_orphans", seen == set(ids), f"unreachable={sorted(set(ids)-seen)}")


def validate_bundle(a: Audit, root: Path) -> None:
    bdir = root / "AMBP" / "bundle"
    bpath = bdir / "bundle.json"
    if not a.check("bundle.json.exists", bpath.is_file(), str(bpath)):
        return
    try:
        bundle = json.loads(bpath.read_text(encoding="utf-8"))
    except Exception as exc:
        a.fail("bundle.json.parse", str(exc))
        return
    for key in ("schema_version", "mission_id", "revision", "base_ref", "target_ref", "acceptance_ref", "scope_ref", "scope_state", "files"):
        a.check(f"bundle.required.{key}", key in bundle and bundle[key] not in (None, "", []), "missing/empty")
    a.check("bundle.schema_version", bundle.get("schema_version") == 1, "must equal 1")
    a.check("bundle.mission_id", bundle.get("mission_id") == "APGGE", str(bundle.get("mission_id")))
    a.check("bundle.scope_state", bundle.get("scope_state") == "OPEN", str(bundle.get("scope_state")))
    for key in ("revision", "base_ref", "target_ref", "acceptance_ref", "scope_ref"):
        a.check(f"bundle.string.{key}", isinstance(bundle.get(key), str) and bool(bundle[key].strip()), "must be non-empty string")
    a.check("r5.bundle.revision", bundle.get("revision") == "2026.12.23-r5-apgge-ambp", str(bundle.get("revision")))
    a.check("r5.bundle.base_ref", bundle.get("base_ref") == "21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882", str(bundle.get("base_ref")))
    a.check("r5.bundle.scope_ref", bundle.get("scope_ref") == "scope:apgge-full-ambp-r5", str(bundle.get("scope_ref")))
    a.check("r5.bundle.acceptance_ref", bundle.get("acceptance_ref") == "AMBP/acceptance/cases.tsv", str(bundle.get("acceptance_ref")))
    files = bundle.get("files") or []
    declared: dict[str, str] = {}
    actual_files = {
        p.relative_to(bdir).as_posix()
        for p in bdir.rglob("*")
        if p.is_file()
    }
    for item in files:
        rel = item.get("path", "") if isinstance(item, dict) else ""
        if not isinstance(item, dict):
            a.fail("bundle.file_entry", "member is not object")
            continue
        a.check(f"bundle.file.{rel}.safe", bool(rel) and not rel.startswith("/") and ".." not in Path(rel).parts, rel)
        a.check(f"bundle.file.{rel}.undeclared_duplicate", rel not in declared, rel)
        declared[rel] = item.get("sha256", "")
        role = item.get("role")
        a.check(f"bundle.file.{rel}.role", isinstance(role, str) and bool(role.strip()), "missing role")
        if rel in PACK_PATHS:
            a.check(f"bundle.file.{rel}.expected_role", role == PACK_PATHS[rel], f"{role}")
        p = bdir / rel
        if p.is_file():
            a.check(f"bundle.file.{rel}.sha256", sha_file(p) == item.get("sha256"), "digest mismatch")
        else:
            a.fail(f"bundle.file.{rel}.exists", "missing file")
    a.check("bundle.declared_exact", set(declared) == set(PACK_PATHS), f"expected={sorted(PACK_PATHS)} actual={sorted(declared)}")
    a.check("bundle.actual_exact", actual_files == {"bundle.json"} | set(declared), f"unexpected={sorted(actual_files - ({'bundle.json'} | set(declared)))}")
    recomputed = dict(bundle)
    digest = recomputed.pop("bundle_digest", None)
    a.check("bundle.bundle_digest", digest == sha_bytes(canonical_json(recomputed).encode("utf-8")), "digest mismatch")
    content_recomputed = {k: v for k, v in bundle.items() if k not in {"bundle_digest", "content_digest", "created_at"}}
    a.check("bundle.content_digest", bundle.get("content_digest") == sha_bytes(canonical_json(content_recomputed).encode("utf-8")), "content digest mismatch")
    validate_dag(a, bdir / "dag.tsv", "bundle.dag", WP_IDS)


def validate_acceptance(a: Audit, root: Path) -> None:
    acc = root / "AMBP" / "acceptance"
    required_files = [
        "intents.tsv", "requirements.tsv", "cases.tsv", "hard-gates.tsv",
        "work-packages.tsv", "pg-capabilities.tsv", "legacy-q-routing.tsv",
        "risk-register.tsv", "historical-tool-index.tsv", "toolchain-coverage.tsv",
        "workflow-capabilities.tsv", "oracles.tsv", "owners-raci.tsv",
        "traceability-matrix.tsv", "domain-terms.tsv",
    ]
    for name in required_files:
        a.check(f"acceptance.{name}.exists", (acc / name).is_file(), name)
    if any(not (acc / n).is_file() for n in required_files):
        return

    intents = tsv(acc / "intents.tsv")
    i_ids = [r["id"] for r in intents]
    a.check("acceptance.intents.exact", set(i_ids) == set(INTENT_IDS) and len(i_ids) == 16, f"{i_ids}")
    a.check("acceptance.intents.fields", all(r["intent"].strip() and r["work_packages"].strip() and r["hard_gates"].strip() for r in intents), "empty intent field")

    reqs = tsv(acc / "requirements.tsv")
    req_ids = [r["id"] for r in reqs]
    a.check("acceptance.requirements.exact", set(req_ids) == set(REQ_IDS) and len(req_ids) == 57, f"{req_ids}")
    req_map = {r["id"]: r for r in reqs}
    for rid, r in req_map.items():
        a.check(f"acceptance.req.{rid}.fields", bool(r["text"].strip() and r["intents"].strip() and r["hard_gates"].strip() and r["work_packages"].strip()), "empty field")
        a.check(f"acceptance.req.{rid}.intent_refs", set(refs(r["intents"])).issubset(set(INTENT_IDS)), r["intents"])
        a.check(f"acceptance.req.{rid}.gate_refs", set(refs(r["hard_gates"])).issubset(set(HG_IDS)), r["hard_gates"])
        a.check(f"acceptance.req.{rid}.wp_refs", set(refs(r["work_packages"])).issubset(set(WP_IDS)), r["work_packages"])
        if r["pg_ids"].strip():
            a.check(f"acceptance.req.{rid}.pg_refs", set(refs(r["pg_ids"])).issubset(set(PG_IDS)), r["pg_ids"])

    cases = tsv(acc / "cases.tsv")
    c_ids = [c["case_id"] for c in cases]
    a.check("acceptance.cases.unique", len(c_ids) == len(set(c_ids)) and len(cases) == 207, f"count={len(cases)}")
    required_marker_cases = (
        ["AC-BENCH-A", "AC-BENCH-B", "AC-BENCH-C"]
        + [f"AC-T{i:02d}" for i in range(1, 25)]
        + [f"AC-GOV-{i:02d}" for i in range(1, 5)]
        + [f"AC-EDL-{i:02d}" for i in range(1, 5)]
        + [f"AC-PG-{g}" for g in ("GEOMETRY", "MATERIAL", "ENVIRONMENT", "LIGHTING", "ANIMATION", "PRODUCTION")]
        + [f"AC-REQ-{i:03d}" for i in range(36, 58)]
        + [f"AC-R3-F{i:02d}" for i in range(1, 29)]
        + R5_CLOSURE_CASES
        + ["AC-STAGE-M0", "AC-STAGE-M1", "AC-STAGE-M2", "AC-STAGE-M3", "AC-STAGE-M4", "AC-STAGE-M5", "AC-STAGE-FINAL"]
    )
    missing_markers = sorted(set(required_marker_cases) - set(c_ids))
    a.check("acceptance.cases.required_markers", not missing_markers, f"missing={missing_markers}")
    raw_paths = [c["raw_requirement"] for c in cases]
    a.check("acceptance.cases.raw_unique", len(raw_paths) == len(set(raw_paths)), "duplicate raw requirement path")
    a.check("acceptance.cases.r5_pass_local", all(c["state"] == "PASS_LOCAL" for c in cases), "R5 current cases must be PASS_LOCAL")
    a.check("acceptance.cases.gates_valid", all(c["gate"] in HG_IDS for c in cases), "invalid gate")
    case_gates = {c["gate"] for c in cases}
    a.check("acceptance.cases.all_gates_covered", case_gates == set(HG_IDS), f"missing={set(HG_IDS)-case_gates}")
    case_reqs: set[str] = set()
    case_wps: set[str] = set()
    case_pgs: set[str] = set()
    for c in cases:
        rs = refs(c["requirement_ids"])
        case_reqs.update(rs)
        case_wps.add(c["task_id"])
        case_pgs.update(refs(c["capability_ids"]))
        a.check(f"acceptance.case.{c['case_id']}.req_refs", bool(rs) and set(rs).issubset(set(REQ_IDS)), c["requirement_ids"])
        a.check(f"acceptance.case.{c['case_id']}.task_ref", c["task_id"] in WP_IDS, c["task_id"])
        a.check(f"acceptance.case.{c['case_id']}.fields", bool(c["expected"].strip() and c["raw_requirement"].strip() and c["oracle"].strip()), "empty field")
        raw = Path(c["raw_requirement"])
        a.check(f"acceptance.case.{c['case_id']}.raw_safe", (not raw.is_absolute()) and ".." not in raw.parts and raw.parts and raw.parts[0] == "raw", c["raw_requirement"])
    a.check("acceptance.requirements.covered_by_cases", set(REQ_IDS).issubset(case_reqs), f"uncovered={set(REQ_IDS)-case_reqs}")
    a.check("acceptance.workpackages.covered_by_cases", set(WP_IDS).issubset(case_wps), f"uncovered={set(WP_IDS)-case_wps}")
    a.check("acceptance.pg.covered_by_cases", case_pgs == set(PG_IDS), f"missing={set(PG_IDS)-case_pgs} extra={case_pgs-set(PG_IDS)}")
    group_expected = {
        "AC-PG-GEOMETRY": [f"PG{i:02d}" for i in range(1, 11)],
        "AC-PG-MATERIAL": [f"PG{i:02d}" for i in range(11, 21)],
        "AC-PG-ENVIRONMENT": [f"PG{i:02d}" for i in range(21, 31)],
        "AC-PG-LIGHTING": [f"PG{i:02d}" for i in range(31, 41)],
        "AC-PG-ANIMATION": [f"PG{i:02d}" for i in range(41, 51)],
        "AC-PG-PRODUCTION": [f"PG{i:02d}" for i in range(51, 61)],
    }
    by_case_id = {c["case_id"]: c for c in cases}
    for cid, expected_pg in group_expected.items():
        actual_pg = refs(by_case_id[cid]["capability_ids"]) if cid in by_case_id else []
        a.check(f"acceptance.pg.group_cases_exact.{cid}", actual_pg == expected_pg, f"actual={actual_pg}")
    a.check("acceptance.intents.referenced", set().union(*[set(refs(r["intents"])) for r in reqs]) == set(INTENT_IDS), "not all intents referenced")
    trace = tsv(acc / "traceability-matrix.tsv")
    trace_reqs = {r["requirement_id"] for r in trace}
    trace_cases = {r["case_id"] for r in trace}
    a.check("acceptance.traceability.req_cover", set(REQ_IDS).issubset(trace_reqs), "missing reqs")
    a.check("acceptance.traceability.case_refs", trace_cases.issubset(set(c_ids)) and trace_reqs.issubset(set(REQ_IDS)), "dangling trace reference")

    hg = tsv(acc / "hard-gates.tsv")
    a.check("acceptance.hard_gates.exact", [r["id"] for r in hg] == HG_IDS, f"{[r['id'] for r in hg]}")
    a.check("acceptance.hard_gates.fields", all(r["exact_acceptance_and_raw"].strip() and r["must_reject"].strip() and r.get("state") == "PASS_LOCAL" for r in hg), "empty HG field or bad state")

    wps = tsv(acc / "work-packages.tsv")
    wp_ids = [r["id"] for r in wps]
    a.check("acceptance.work_packages.exact", set(wp_ids) == set(WP_IDS) and len(wp_ids) == 26, f"{wp_ids}")
    a.check("acceptance.work_packages.fields", all(r["construction_outputs"].strip() and r["gate_and_failure_exit"].strip() and r.get("state") == "PASS_LOCAL" for r in wps), "empty WP field or bad state")

    pg = tsv(acc / "pg-capabilities.tsv")
    a.check("acceptance.pg.exact", [r["id"] for r in pg] == PG_IDS, "PG ids mismatch")
    a.check(
        "acceptance.pg.fields",
        all(
            r["capability"].strip()
            and r["candidate"].strip()
            and r["state"] == "CONSUMED"
            and r.get("triage_status") == "REQUIRED_CONSUMED"
            and r.get("triage_rule", "").strip()
            and r.get("runtime_evidence", "").startswith("evidence/loop/r5/pg-consumption.json#")
            for r in pg
        ),
        "empty/non-consumed/un-triaged PG",
    )

    q = tsv(acc / "legacy-q-routing.tsv")
    a.check("acceptance.legacy_q.count", len(q) == 60 and len({r["legacy_id"] for r in q}) == 60, f"count={len(q)}")
    a.check("acceptance.legacy_q.fields", all(r["obligation"].strip() and re.match(r"^HG\d\d", r["new_route"]) for r in q), "bad Q obligation/route")

    cr = tsv(acc / "risk-register.tsv")
    a.check("acceptance.risk.exact", [r["id"] for r in cr] == CR_IDS, f"{[r['id'] for r in cr]}")
    a.check("acceptance.risk.fields", all(r["priority_condition"].strip() and r["required_closure_evidence_owner"].strip() and r["degrade"].strip() for r in cr), "empty CR field")

    hist = tsv(acc / "historical-tool-index.tsv")
    a.check("acceptance.historical_tools.coverage", len(hist) == 305 and len({r["id"] for r in hist}) == len(hist), f"count={len(hist)}")
    a.check("acceptance.historical_tools.fields", all(r["name"].strip() and r["disposition"].strip() for r in hist), "empty historical tool name/disposition")

    tools = tsv(acc / "toolchain-coverage.tsv")
    tool_ids = [r["id"] for r in tools]
    a.check("acceptance.tools.unique", len(tools) == 63 and len(tool_ids) == len(set(tool_ids)), f"count={len(tools)}")
    bad_tool_states = [r["id"] for r in tools if r.get("state") not in TOOL_STATES or r.get("disposition") not in {"ADOPT","REFERENCE"}]
    a.check("acceptance.tools.r5_states", not bad_tool_states, f"bad={bad_tool_states[:8]}")
    a.check("acceptance.tools.no_empty_guard", all(r["owner"].strip() and r["state"].strip() and r["rollback"].strip() and r["anti_degrade"].strip() and r["qualification_evidence"].strip() for r in tools), "empty tool owner/state/guard")
    names = " | ".join(r["name"] for r in tools).lower()
    for required in ["aes", "ckrs", "blueprint compiler", "fde", "native codex", "three.js", "greenware", "blender", "material maker", "deepseek", "godot", "playwright"]:
        a.check(f"acceptance.tools.required.{required.replace(' ', '_')}", required in names, "missing from curated coverage")
    # Selected is not installed/qualified.
    a.check("acceptance.tools.no_selected_as_qualified", not any("SELECTED" in r["state"] and ("QUALIFIED" in r["state"] or "INSTALLED" in r["state"]) for r in tools), "selected treated as qualified/installed")

    wf = tsv(acc / "workflow-capabilities.tsv")
    wftext = " | ".join(r["workflow"] + " " + r["purpose"] for r in wf).lower()
    for required in ["oirp", "ambp", "sbb-li", "trc", "jit", "rcc", "fscl", "fsoc", "oracle lock", "edl", "fsar", "lkg", "mission gate", "cee", "harness", "dynamic dag"]:
        a.check(f"acceptance.workflow.required.{required.replace(' ', '_')}", required in wftext, "missing workflow capability")
    a.check("acceptance.workflow.fields", all(r["owner"].strip() and r["fail_closed"].strip() and r["evidence"].strip() for r in wf), "empty workflow field")

    oracles = tsv(acc / "oracles.tsv")
    a.check("acceptance.oracles.exact", [r["id"] for r in oracles] == ["O1", "O2", "O3", "O4", "O5", "O6"], f"{[r['id'] for r in oracles]}")

    raci = tsv(acc / "owners-raci.tsv")
    roles = {r["role"] for r in raci}
    for role in ["Owner", "Main", "Worker/Maker", "Reviewer/FSAR", "AES Control Plane", "FDE Deliver", "Publisher"]:
        a.check(f"acceptance.raci.{role.replace('/', '_')}", role in roles, "missing role")
    a.check("acceptance.raci.fields", all(r["can"].strip() and r["cannot"].strip() for r in raci), "empty RACI field")


def validate_governance(a: Audit, root: Path) -> None:
    goal_path = root / "orchestration" / "goal-card.json"
    lanes_path = root / "orchestration" / "lane-matrix.json"
    for p in (goal_path, lanes_path):
        a.check(f"orchestration.{p.name}.exists", p.is_file(), str(p))
    if goal_path.is_file():
        g = json.loads(goal_path.read_text(encoding="utf-8"))
        a.check("governance.owner", g.get("owner") == "user", str(g.get("owner")))
        a.check("governance.canonical_writer", g.get("canonical_writer") == "Main", str(g.get("canonical_writer")))
        a.check("governance.authority", g.get("authority") == "AES_ONLY", str(g.get("authority")))
        ev = g.get("evidence_boundary", {})
        a.check("governance.evidence_boundary", ev.get("structural_only") == "STRUCTURAL_PASS_ONLY" and ev.get("host_authenticity_verified") is False and ev.get("product_release_authorized") is False, str(ev))
    if lanes_path.is_file():
        l = json.loads(lanes_path.read_text(encoding="utf-8"))
        lanes = l.get("lanes", [])
        main = [x for x in lanes if x.get("lane_id") == "MAIN"]
        a.check("governance.single_main", len(main) == 1, f"main lanes={len(main)}")
        scopes = [tuple(sorted(x.get("write_scope", []))) for x in lanes]
        a.check("governance.disjoint_scopes", len(scopes) == len(set(scopes)), "duplicate lane write_scope")
        a.check("governance.lane_count", len(lanes) == 6, f"lanes={len(lanes)}")
    validate_dag(a, root / "DAG.tsv", "taskdag", None)
    for f in ("README.md", "AGENTS.md", "GOAL.md", "PLAN.md", "task-list.tsv", "DAG.tsv"):
        a.check(f"root.{f}.exists", (root / f).is_file() and (root / f).stat().st_size > 0, f)


def validate_sources(a: Audit, root: Path) -> None:
    inv_path = root / "evidence" / "source" / "source-inventory.json"
    if not a.check("source.inventory.exists", inv_path.is_file(), str(inv_path)):
        return
    try:
        inv = json.loads(inv_path.read_text(encoding="utf-8"))
    except Exception as exc:
        a.fail("source.inventory.parse", str(exc))
        return
    a.check("source.inventory.count", isinstance(inv, list) and len(inv) == 3, f"count={len(inv) if isinstance(inv, list) else 'n/a'}")
    for row in inv if isinstance(inv, list) else []:
        p = root / row.get("path", "")
        if not a.check(f"source.{row.get('physical_name')}.exists", p.is_file(), str(p)):
            continue
        a.check(f"source.{row.get('physical_name')}.sha256", sha_file(p) == row.get("sha256"), "sha mismatch")
        a.check(f"source.{row.get('physical_name')}.bytes", p.stat().st_size == row.get("bytes"), "bytes mismatch")
        a.check(f"source.{row.get('physical_name')}.lines", len(p.read_text(encoding="utf-8").splitlines()) == row.get("lines"), "line count mismatch")


def validate_docs_and_contracts(a: Audit, root: Path) -> None:
    master = root / "AMBP" / "MASTER-BLUEPRINT.md"
    if a.check("master.exists", master.is_file() and master.stat().st_size > 8000, "missing/short master blueprint"):
        text = master.read_text(encoding="utf-8")
        for rid in REQ_IDS:
            a.check(f"master.req.{rid}", rid in text, "missing requirement in master")
        for gid in HG_IDS:
            a.check(f"master.gate.{gid}", gid in text, "missing HG in master")
        for wp in [f"WP{i:02d}" for i in range(24)]:
            a.check(f"master.{wp}", wp in text, "missing WP in master")
        for token in ["PG01", "PG60", "CR01", "CR20", "STRUCTURAL_PASS_ONLY", "host_authenticity_verified=false", "single Owner", "single Main", "A/B/C"]:
            a.check(f"master.token.{token}", token in text, "missing boundary token")
        low = text.lower()
        for bad in ("release_authorized\": true", "\"can_accept_mission\": true"):
            a.check(f"master.no_false_release.{bad}", bad not in low, "false release/accept claim")

    openspec = root / "AMBP" / "openspec" / "changes" / "build-apgge"
    for rel in ("proposal.md", "design.md", "tasks.md", "specs/apgge/spec.md"):
        p = openspec / rel
        a.check(f"openspec.{rel}.exists", p.is_file() and p.stat().st_size > 200, str(p))
    spec = openspec / "specs" / "apgge" / "spec.md"
    if spec.is_file():
        s = spec.read_text(encoding="utf-8")
        a.check("openspec.spec.shall", "SHALL" in s and "REQ-APGGE-034" in s and "HG15" in s, "incomplete behavioral spec")

    contracts = root / "AMBP" / "contracts"
    for name in ("game-brief.schema.json", "art-direction.schema.json", "recipe.schema.json", "visual-defect.schema.json", "evidence.schema.json"):
        p = contracts / name
        if not a.check(f"contract.{name}.exists", p.is_file(), str(p)):
            continue
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
            a.check(f"contract.{name}.2020_12", obj.get("$schema") == "https://json-schema.org/draft/2020-12/schema", str(obj.get("$schema")))
            a.check(f"contract.{name}.required", bool(obj.get("required")) and bool(obj.get("properties")), "missing required/properties")
        except Exception as exc:
            a.fail(f"contract.{name}.parse", str(exc))

    # Canonical text must not contain unfinished markers.
    scan_files = [
        root / "README.md", root / "AGENTS.md", root / "GOAL.md", root / "PLAN.md",
        master,
        root / "AMBP" / "README.md", root / "AMBP" / "GOAL.md",
    ]
    scan_files += sorted((root / "AMBP" / "blueprint").glob("*.md"))
    scan_files += sorted(openspec.rglob("*.md"))
    for p in scan_files:
        if p.is_file():
            low = p.read_text(encoding="utf-8").lower()
            for marker in FORBIDDEN_MARKERS:
                token = marker.replace(":", "").replace("{{", "").replace("}}", "").replace(" ", "_").lower() + ":"
                a.check(f"no_placeholder.{p.relative_to(root).as_posix()}.{token}", marker.lower() not in low, marker)

    evidence_files = [
        "evidence/toolchain/aes-r12-version.json", "evidence/toolchain/aes-r12-doctor.json",
        "evidence/toolchain/aes-r12-plan-validate.json",
        "evidence/toolchain/ckrs-version.json", "evidence/toolchain/ckrs-plugins.json",
        "evidence/toolchain/blueprint-compiler-manifest.json",
        "evidence/toolchain/pa-ases-runtime-version.txt", "evidence/loop/compile-raw.txt",
        "evidence/loop/bundle-info.txt",
    ]
    for rel in evidence_files:
        p = root / rel
        a.check(f"evidence.{rel}.exists", p.is_file() and p.stat().st_size > 0, rel)

    r1 = root / "AMBP" / "r1"
    for name in (
        "SELF-CHECK-REPORT.md", "DESTRUCTIVE-GAP-TESTS.json", "SOURCE-REVERSE-AUDIT.md",
        "DRIFT-AND-COVERAGE-AUDIT.md", "FEASIBILITY-AND-AUTOMATION-AUDIT.md",
        "CONFLICTS-AND-BLOCKERS.md", "REGRESSION-REPORT.md", "ACCEPTANCE-REPORT.md",
    ):
        a.check(f"r1.{name}.exists", (r1 / name).is_file() and (r1 / name).stat().st_size > 50, name)
    wf = root / ".github" / "workflows" / "validate.yml"
    a.check("ci.workflow.exists", wf.is_file() and wf.stat().st_size > 100, str(wf))


def validate_loop_r2(a: Audit, root: Path) -> None:
    """Validate the additive R2 control pack and truthful status overlay."""
    control = root / "orchestration" / "loop-r2"
    for name in (
        "GOAL-CARD.json", "PLAN.md", "task-list.tsv", "DAG.tsv",
        "jit-routing.json", "harness-contract.json", "README.md",
    ):
        p = control / name
        a.check(f"loopr2.control.{name}.exists", p.is_file() and p.stat().st_size > 40, str(p))
    if (control / "DAG.tsv").is_file():
        validate_dag(a, control / "DAG.tsv", "loopr2.dag", [f"R2-0{i}" for i in range(9)])
    if (control / "harness-contract.json").is_file():
        try:
            harness = json.loads((control / "harness-contract.json").read_text(encoding="utf-8"))
            a.check("loopr2.harness.writer", harness.get("single_canonical_writer") == "Main", str(harness.get("single_canonical_writer")))
            lanes = harness.get("lane_contracts", [])
            a.check("loopr2.harness.lanes", len(lanes) == 3, f"lanes={len(lanes)}")
            scopes = [tuple(sorted(lane.get("write_scope", []))) for lane in lanes]
            a.check("loopr2.harness.disjoint", len(scopes) == len(set(scopes)) and all(scopes), "duplicate/empty lane write scope")
        except Exception as exc:
            a.fail("loopr2.harness.parse", str(exc))
    if (control / "jit-routing.json").is_file():
        try:
            jit = json.loads((control / "jit-routing.json").read_text(encoding="utf-8"))
            caps = jit.get("capabilities", [])
            allowed = {"INVOKED", "NOT_TRIGGERED", "BLOCKED", "SKIPPED_BY_POLICY"}
            a.check("loopr2.jit.caps", bool(caps), "empty capability list")
            a.check(
                "loopr2.jit.fields",
                all(c.get("status") in allowed and c.get("owner") and c.get("evidence") and c.get("trigger") for c in caps),
                "invalid JIT capability status/owner/evidence",
            )
            a.check("loopr2.jit.invoked", any(c.get("status") == "INVOKED" for c in caps), "no invoked capability")
        except Exception as exc:
            a.fail("loopr2.jit.parse", str(exc))

    r2 = root / "AMBP" / "r2"
    for name in (
        "ACCEPTANCE-RECONCILIATION.md", "RESIDUAL-HOLDS.md", "INDEPENDENT-REVIEW.md",
        "TOOLCHAIN-DELTA.md", "SOURCE-REVERSE-SUPPLEMENT.md",
        "REGRESSION-REPORT.md", "SELF-CHECK-REPORT.md",
        "requirements-status.tsv", "hard-gates-status.tsv", "pg-status.tsv",
        "trc-ledger.json", "plugin-mount-manifest.json", "workflow-execution-status.tsv",
    ):
        p = r2 / name
        a.check(f"loopr2.r2.{name}.exists", p.is_file() and p.stat().st_size > 80, str(p))

    def check_status_table(name: str, expected_count: int, allow_status: set[str], pg: bool = False) -> None:
        p = r2 / name
        if not p.is_file():
            return
        try:
            rows = tsv(p)
        except Exception as exc:
            a.fail(f"loopr2.{name}.parse", str(exc))
            return
        a.check(f"loopr2.{name}.count", len(rows) == expected_count, f"count={len(rows)}")
        a.check(
            f"loopr2.{name}.fields",
            all(r.get("id") and r.get("evidence") and r.get("gap") for r in rows),
            "empty id/evidence/gap",
        )
        statuses = {r.get("status", "") for r in rows}
        if pg:
            a.check(
                f"loopr2.{name}.unconsumed",
                statuses == {"NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY"},
                f"statuses={sorted(statuses)}",
            )
        else:
            a.check(f"loopr2.{name}.statuses", statuses.issubset(allow_status), f"statuses={sorted(statuses)}")
            a.check(f"loopr2.{name}.no_bare_pass", "PASS" not in statuses, "bare PASS forbidden")

    check_status_table("requirements-status.tsv", 35, {"PASS_LOCAL", "PARTIAL", "FAIL", "NOT_VERIFIED"})
    check_status_table("hard-gates-status.tsv", 15, {"PASS_LOCAL", "PARTIAL", "FAIL", "NOT_VERIFIED"})
    check_status_table("pg-status.tsv", 60, set(), pg=True)

    reconciliation = r2 / "ACCEPTANCE-RECONCILIATION.md"
    if reconciliation.is_file():
        text = reconciliation.read_text(encoding="utf-8")
        for token in ("TEST_ENV_ONLY", "STRUCTURAL_PASS_ONLY", "host_authenticity_verified=false", "NOT_CONSUMED"):
            a.check(f"loopr2.reconciliation.token.{token}", token in text, "missing claim-boundary token")

    for rel in (
        "docs/GDD.md", "docs/ART-DIRECTION.md", "sbom.json",
        "THIRD_PARTY_NOTICES.md", "ASSET-MANIFEST.json", "evidence/oracle-freeze.json",
    ):
        p = root / rel
        a.check(f"loopr2.deliverable.{rel}.exists", p.is_file() and p.stat().st_size > 80, str(p))
    freeze = root / "AMBP" / "r2" / "oracle-freeze-r2.json"
    if freeze.is_file():
        try:
            obj = json.loads(freeze.read_text(encoding="utf-8"))
            a.check("loopr2.oracle_freeze.truthful", obj.get("status") == "NOT_FROZEN", str(obj.get("status")))
        except Exception as exc:
            a.fail("loopr2.oracle_freeze.parse", str(exc))
    else:
        a.fail("loopr2.oracle_freeze.exists", "missing archived R2 oracle freeze")

    games_dir = root / "src" / "games"
    if games_dir.is_dir():
        for p in sorted(games_dir.rglob("*.ts")):
            a.check(
                f"loopr2.determinism.{p.relative_to(root).as_posix()}",
                "Math.random" not in p.read_text(encoding="utf-8", errors="ignore"),
                "Math.random found in game-world source",
            )

    tools_path = root / "AMBP" / "acceptance" / "toolchain-coverage.tsv"
    if tools_path.is_file():
        tools = tsv(tools_path)
        a.check("loopr2.tools.count", len(tools) >= 60, f"count={len(tools)}")
        names = " | ".join(r.get("name", "") for r in tools).lower()
        for extra in ("effigy", "spiffy asset studio", "assetfurnace", "dream loop", "optuna", "pymoo", "threejs-generator", "procedural texture lab", "poly haven", "godot gut"):
            a.check(f"loopr2.tools.extra.{extra.replace(' ', '_')}", extra in names, "missing EXTRA tool disposition")

    product_mut = root / "evidence" / "loop" / "r2" / "product-mutations.json"
    a.check("loopr2.product_mutations.exists", product_mut.is_file(), str(product_mut))
    a.check("loopr2.product_mutations.script", (root / "scripts" / "test_product_mutations.py").is_file(), "missing product mutation script")
    if product_mut.is_file():
        try:
            obj = json.loads(product_mut.read_text(encoding="utf-8"))
            a.check("loopr2.product_mutations.verdict", obj.get("verdict") == "PRODUCT_MUTATIONS_REJECTED_LOCAL", str(obj.get("verdict")))
            a.check(
                "loopr2.product_mutations.rejected",
                obj.get("total_mutations") == 5 and obj.get("mutations_rejected_with_expected_reason") == 5,
                f"total={obj.get('total_mutations')} rejected={obj.get('mutations_rejected_with_expected_reason')}",
            )
        except Exception as exc:
            a.fail("loopr2.product_mutations.parse", str(exc))


def validate_r4(a: Audit, root: Path) -> None:
    """Validate the AMBP R4 full-scope overlay, convergence and promotion."""
    acc = root / "AMBP" / "acceptance"
    cases = tsv(acc / "cases.tsv") if (acc / "cases.tsv").is_file() else []
    case_ids = {c["case_id"] for c in cases}
    reqs = tsv(acc / "requirements.tsv") if (acc / "requirements.tsv").is_file() else []
    req_ids = {r["id"] for r in reqs}
    tools = tsv(acc / "toolchain-coverage.tsv") if (acc / "toolchain-coverage.tsv").is_file() else []
    tool_by_id = {r["id"]: r for r in tools}

    # R3 remediation obligations, all exact-set and mapped to acceptance cases.
    obl_path = acc / "r4-obligations.tsv"
    if a.check("r4.obligations.exists", obl_path.is_file(), str(obl_path)):
        obl = tsv(obl_path)
        o_ids = [r.get("id", "") for r in obl]
        a.check("r4.obligations.exact", set(o_ids) == set(OBLIGATION_IDS) and len(o_ids) == 28, f"{o_ids}")
        a.check(
            "r4.obligations.fields",
            all(
                r.get("severity", "").strip()
                and r.get("title", "").strip()
                and r.get("requirement_ids", "").strip()
                and r.get("gate_refs", "").strip()
                and r.get("wp_refs", "").strip()
                and r.get("required_evidence", "").strip()
                and r.get("state") == "NOT_RUN"
                for r in obl
            ),
            "empty obligation field or non-NOT_RUN state",
        )
        for r in obl:
            oid = r.get("id", "")
            a.check(f"r4.obligations.{oid}.case", r.get("acceptance_case") == f"AC-{oid}" and r.get("acceptance_case") in case_ids, str(r.get("acceptance_case")))
            a.check(f"r4.obligations.{oid}.req_refs", set(refs(r.get("requirement_ids", ""))).issubset(req_ids), r.get("requirement_ids", ""))
            a.check(f"r4.obligations.{oid}.gate_refs", set(refs(r.get("gate_refs", ""))).issubset(set(HG_IDS)), r.get("gate_refs", ""))
            a.check(f"r4.obligations.{oid}.wp_refs", set(refs(r.get("wp_refs", ""))).issubset(set(WP_IDS)), r.get("wp_refs", ""))

    # Stage convergence and non-shrinking terminal obligation.
    st_path = acc / "stage-convergence.tsv"
    if a.check("r4.stages.exists", st_path.is_file(), str(st_path)):
        stages = tsv(st_path)
        s_ids = [r.get("stage_id", "") for r in stages]
        a.check("r4.stages.exact", s_ids == STAGE_IDS, f"{s_ids}")
        a.check(
            "r4.stages.fields",
            all(
                r.get("label", "").strip()
                and r.get("entry_criteria", "").strip()
                and r.get("required_wp_refs", "").strip()
                and r.get("exit_case", "").strip()
                and r.get("allowed_claims", "").strip()
                and r.get("forbidden_claims", "").strip()
                and r.get("next_stage_requires", "").strip()
                and r.get("state") == "NOT_RUN"
                for r in stages
            ),
            "empty stage field",
        )
        a.check(
            "r4.stages.full_scope_required",
            all(r.get("full_scope_required") == "true" for r in stages),
            "all stages must carry full_scope_required=true",
        )
        a.check(
            "r4.stages.final_scope",
            all(r.get("allowed_partial_scope_claim") == "false" for r in stages),
            "no stage may claim partial scope",
        )
        for r in stages:
            sid = r.get("stage_id", "")
            a.check(f"r4.stages.{sid}.exit_case", r.get("exit_case") in case_ids, str(r.get("exit_case")))
            a.check(f"r4.stages.{sid}.wp_refs", set(refs(r.get("required_wp_refs", ""))).issubset(set(WP_IDS)), r.get("required_wp_refs", ""))
        final = next((r for r in stages if r.get("stage_id") == "FINAL"), {})
        a.check("r4.stages.final_exit_case", final.get("exit_case") == "AC-STAGE-FINAL", str(final.get("exit_case")))
        a.check("r4.stages.final_all_wps", set(refs(final.get("required_wp_refs", ""))) == set(WP_IDS), str(final.get("required_wp_refs")))
        a.check("r4.stages.final_terminal", final.get("next_stage_requires") == "NONE_FULL_SCOPE_TERMINAL", str(final.get("next_stage_requires")))

    # Gate reinforcement.
    gr_path = acc / "r4-gate-reinforcement.tsv"
    if a.check("r4.gate_reinforcement.exists", gr_path.is_file(), str(gr_path)):
        gr = tsv(gr_path)
        a.check("r4.gate_reinforcement.exact", [r.get("gate_id", "") for r in gr] == HG_IDS, f"{[r.get('gate_id') for r in gr]}")
        a.check(
            "r4.gate_reinforcement.fields",
            all(r.get("mandatory_cases", "").strip() and r.get("new_requirement_ids", "").strip() and r.get("fail_closed_rule", "").strip() for r in gr),
            "empty gate reinforcement field",
        )
        for r in gr:
            gid = r.get("gate_id", "")
            a.check(f"r4.gate_reinforcement.{gid}.cases", set(refs(r.get("mandatory_cases", ""))).issubset(case_ids), r.get("mandatory_cases", ""))
            a.check(f"r4.gate_reinforcement.{gid}.reqs", set(refs(r.get("new_requirement_ids", ""))).issubset(req_ids), r.get("new_requirement_ids", ""))

    # Receipt contracts.
    rc_path = acc / "receipt-contract.tsv"
    if a.check("r4.receipt_contract.exists", rc_path.is_file(), str(rc_path)):
        rc = tsv(rc_path)
        a.check("r4.receipt_contract.exact", [r.get("receipt_class", "") for r in rc] == R4_RECEIPT_IDS, f"{[r.get('receipt_class') for r in rc]}")
        a.check(
            "r4.receipt_contract.fields",
            all(
                r.get("required_fields", "").strip()
                and r.get("hash_policy", "").strip()
                and r.get("freshness_rule", "").strip()
                and r.get("mutation_rejection_rule", "").strip()
                and r.get("state") == "ACTIVE_CONTRACT"
                for r in rc
            ),
            "empty/inactive receipt contract",
        )

    # Per-tool TRC ledger for active/used tools.
    trc_path = acc / "trc-ledger.tsv"
    if a.check("r4.trc.exists", trc_path.is_file(), str(trc_path)):
        trc = tsv(trc_path)
        t_ids = [r.get("tool_id", "") for r in trc]
        a.check("r4.trc.exact", t_ids == R4_TRC_IDS and len(t_ids) == len(set(t_ids)), f"{t_ids}")
        a.check(
            "r4.trc.fields",
            all(
                r.get("version_or_pin", "").strip()
                and r.get("probe_command", "").strip()
                and r.get("probe_exit", "").strip()
                and r.get("consume_artifact", "").strip()
                and r.get("rollback", "").strip()
                and r.get("quarantine_status", "").strip()
                and r.get("evidence", "").strip()
                and r.get("claim_state", "").strip()
                for r in trc
            ),
            "empty TRC field",
        )
        for r in trc:
            tid = r.get("tool_id", "")
            a.check(f"r4.trc.{tid}.tool_ref", tid in tool_by_id, tid)
            if r.get("claim_state") in {"CONSUMED_LOCAL", "CONSUMED_LOCAL_SWIFTSHADER_ONLY", "CONSUMED_LOCAL_SMOKE_ONLY", "PARTIAL_CONSUMED_LOCAL"}:
                a.check(f"r4.trc.{tid}.consume_evidence", bool(r.get("consume_artifact", "").strip() and r.get("evidence", "").strip()), tid)

    # Toolchain identity truth for compiler and CKRS.
    ctl03 = tool_by_id.get("CTL-03", {})
    a.check("r4.toolchain.compiler_truth", "0.5.0" in ctl03.get("name", "") and "0.1.0" in ctl03.get("name", "") and ctl03.get("state") == "SKILL_0_5_0_WITH_LOCAL_PA_ASES_0_1_0_COMPILER", f"{ctl03.get('name')} / {ctl03.get('state')}")
    ctl05 = tool_by_id.get("CTL-05", {})
    a.check("r4.toolchain.ckrs_binding_truth", ctl05.get("state") == "EXPLICIT_0_6_0_VERIFIED_DEFAULT_PROFILE_0_7_0_DRIFT_HOLD", str(ctl05.get("state")))
    a.check("r4.toolchain.ckrs_drift_disclosed", "0.7.0" in ctl05.get("name", "") and "0.6.0" in ctl05.get("name", "") and "0.7.0" in ctl05.get("anti_degrade", ""), str(ctl05.get("name")))
    ctl04 = tool_by_id.get("CTL-04", {})
    a.check("r4.toolchain.fde_truth", ctl04.get("state") == "MOUNTED_TREE_UNVERIFIED_DEFERRED_EXECUTION", str(ctl04.get("state")))

    # Discovery refs must be non-empty for every compiled source item.
    disc_path = root / "AMBP" / "bundle" / "discovery.json"
    if a.check("r4.discovery.exists", disc_path.is_file(), str(disc_path)):
        try:
            disc = json.loads(disc_path.read_text(encoding="utf-8"))
            items = disc.get("items", [])
            a.check("r4.discovery.items", bool(items), "no discovery items")
            a.check("r4.discovery.refs", all(isinstance(i.get("refs"), list) and i.get("refs") and all(str(x).strip() for x in i["refs"]) for i in items), "missing source refs")
            a.check("r4.discovery.no_blocking_missing", not disc.get("blocked") and not disc.get("missing"), "discovery has missing/blocked items")
        except Exception as exc:
            a.fail("r4.discovery.parse", str(exc))

    # Promotion authorization and claim boundary.
    promo_path = root / "AMBP" / "r4" / "OWNER-AUTHORITY-PROMOTION.json"
    if a.check("r4.promotion.exists", promo_path.is_file(), str(promo_path)):
        try:
            promo = json.loads(promo_path.read_text(encoding="utf-8"))
            a.check("r4.promotion.status", promo.get("status") == "MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION", str(promo.get("status")))
            a.check("r4.promotion.revision", promo.get("canonical_revision") == "2026.12.23-r4-apgge-ambp", str(promo.get("canonical_revision")))
            a.check("r4.promotion.owner", promo.get("owner") == "user", str(promo.get("owner")))
            a.check("r4.promotion.writer", promo.get("canonical_writer") == "Main", str(promo.get("canonical_writer")))
            a.check("r4.promotion.boundary", promo.get("product_release_authorized") is False and promo.get("formal_mission_acceptance") is False and promo.get("host_attestation") is False, str({k: promo.get(k) for k in ("product_release_authorized","formal_mission_acceptance","host_attestation")}))
            a.check("r4.promotion.scope_open", promo.get("scope_state") == "OPEN", str(promo.get("scope_state")))
            a.check("r4.promotion.authorization_ref", bool(str(promo.get("owner_authorization_ref", "")).strip()), "missing authorization ref")
        except Exception as exc:
            a.fail("r4.promotion.parse", str(exc))

    # Generator parity evidence and build summary consistency.
    parity_path = root / "evidence" / "loop" / "r4" / "generator-parity.json"
    if a.check("r4.generator_parity.exists", parity_path.is_file(), str(parity_path)):
        try:
            parity = json.loads(parity_path.read_text(encoding="utf-8"))
            a.check("r4.generator_parity.verdict", parity.get("verdict") == "GENERATOR_PARITY_PASS", str(parity.get("verdict")))
            a.check("r4.generator_parity.changed", parity.get("changed_files") == [], str(parity.get("changed_files")))
            a.check("r4.generator_parity.digest", parity.get("canonical_manifest_digest") == parity.get("rebuilt_manifest_digest") and bool(parity.get("canonical_manifest_digest")), "digest mismatch")
        except Exception as exc:
            a.fail("r4.generator_parity.parse", str(exc))
    summary_path = acc / "build-summary.json"
    if a.check("r4.build_summary.exists", summary_path.is_file(), str(summary_path)):
        try:
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            a.check("r4.build_summary.revision", summary.get("revision") == "2026.12.23-r4-apgge-ambp", str(summary.get("revision")))
            a.check("r4.build_summary.counts", summary.get("requirements") == 43 and summary.get("cases") == 165 and summary.get("r4_obligations") == 28 and summary.get("stage_rows") == 7, str(summary))
        except Exception as exc:
            a.fail("r4.build_summary.parse", str(exc))


def _load_r5(a: Audit, path: Path, label: str):
    if not a.check(f"r5.{label}.exists", path.is_file(), str(path)):
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        a.fail(f"r5.{label}.parse", str(exc))
        return None


def _is_sha256(value) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)


def validate_r5_evidence(a: Audit, root: Path) -> None:
    r5 = root / "evidence" / "loop" / "r5"
    # PG consumption: 60 exact consumed IDs with real runtime artifacts.
    pg = _load_r5(a, r5 / "pg-consumption.json", "evidence.pg_consumption")
    if isinstance(pg, dict):
        entries = pg.get("entries", [])
        a.check("r5.pg.status", pg.get("status") == "PASS_LOCAL" and pg.get("revision") == "2026.12.23-r5-apgge-ambp", str(pg.get("status")))
        a.check("r5.pg.count", pg.get("total") == 60 and pg.get("consumed") == 60 and len(entries) == 60, f"entries={len(entries)}")
        a.check("r5.pg.ids_exact", [e.get("id") for e in entries] == PG_IDS, "PG IDs mismatch")
        a.check("r5.pg.validation", isinstance(pg.get("validation"), dict) and pg["validation"].get("ok") is True and pg["validation"].get("deterministic") is True and pg["validation"].get("seedSensitive") is True, str(pg.get("validation", {}).get("ok")))
        a.check("r5.pg.entries_fields", all(e.get("status") == "CONSUMED" and e.get("runtime_loaded") is True and int(e.get("call_count") or 0) > 0 and len(str(e.get("output_digest", ""))) == 16 and e.get("consumer_module") and e.get("evidence_ref", "").startswith("evidence/loop/r5/pg-consumption.json#") for e in entries), "bad PG entry")
        consumers = pg.get("consumers") or []
        for rel in ("src/engine/pg-kit.ts", "src/games/breakwater/world.ts", "src/games/windforge/world.ts", "src/games/holdout/world.ts", "src/games/sealed/world.ts"):
            a.check(f"r5.pg.consumer.{rel.replace('/', '_')}", rel in consumers and (root / rel).is_file(), rel)
        a.check("r5.pg.world_pieces", int(pg.get("runtime_world_objects") or 0) == 40, str(pg.get("runtime_world_objects")))
    # Procedural GLB pipeline.
    pa = _load_r5(a, r5 / "procedural-assets.json", "evidence.procedural_assets")
    if isinstance(pa, dict):
        files = pa.get("files", [])
        a.check("r5.assets.count", len(files) >= 12, f"count={len(files)}")
        a.check("r5.assets.valid", isinstance(pa.get("validation"), dict) and pa["validation"].get("all_valid") is True, str(pa.get("validation")))
        a.check("r5.assets.deterministic", isinstance(pa.get("deterministic_build"), dict) and pa["deterministic_build"].get("identical") is True, str(pa.get("deterministic_build", {}).get("identical")))
        ok_files = True
        for f in files:
            p = root / str(f.get("path", ""))
            if not p.is_file() or sha_file(p) != f.get("sha256") or p.read_bytes()[:4] != b"glTF":
                ok_files = False
        a.check("r5.assets.files_hash_glb", ok_files, "asset file/hash/glb mismatch")
    asset = _load_r5(a, root / "ASSET-MANIFEST.json", "asset_manifest")
    if isinstance(asset, dict):
        a.check("r5.manifest.imported_empty", asset.get("imported_third_party_assets") == [], "imported third-party assets claimed")
        a.check("r5.manifest.runtime_consumed", len(asset.get("generated_glb_assets", [])) >= 13 and all(e.get("runtime_consumed") is True and (root / e["path"]).is_file() and sha_file(root / e["path"]) == e.get("sha256") and sha_file(root / e["public_path"]) == e.get("sha256") for e in asset.get("generated_glb_assets", [])), "asset manifest not consumed/bound")
        a.check("r5.manifest.pg_consumed", asset.get("pg_recipe_catalog", {}).get("status") == "CONSUMED_BY_RUNTIME", str(asset.get("pg_recipe_catalog", {}).get("status")))
    # Benchmark A real input journey.
    ba = _load_r5(a, r5 / "benchmark-a.json", "evidence.benchmark_a")
    if isinstance(ba, dict):
        a.check("r5.benchmark_a.status", ba.get("status") == "PASS_LOCAL" and ba.get("game") == "Breakwater Protocol", str(ba.get("status")))
        a.check("r5.benchmark_a.real_input", ba.get("real_input_only") is True and ba.get("teleport_used") is False and ba.get("direct_state_mutation") is False and ba.get("keyboard_only_navigation") is True, "teleport/direct-state shortcut")
        a.check("r5.benchmark_a.win", (ba.get("final_state") or {}).get("status") == "won" and all((ba.get("final_state") or {}).get("breakers", [])), "journey not won")
        a.check("r5.benchmark_a.restart", (ba.get("restart_state") or {}).get("status") == "playing" and not any((ba.get("restart_state") or {}).get("breakers", [True])), "restart failed")
        a.check("r5.benchmark_a.inputs", int(ba.get("key_events") or 0) >= 100 and len(ba.get("waypoints") or []) >= 10, f"keys={ba.get('key_events')} waypoints={len(ba.get('waypoints') or [])}")
        a.check("r5.benchmark_a.gpu", any(k in str(ba.get("renderer", "")) for k in ("NVIDIA", "GTX")) and "D3D11" in str(ba.get("renderer", "")), str(ba.get("renderer")))
        a.check("r5.benchmark_a.errors", not ba.get("console_errors") and not ba.get("page_errors") and not ba.get("errors"), "errors recorded")
    # Benchmark B Godot.
    bb = _load_r5(a, r5 / "benchmark-b.json", "evidence.benchmark_b")
    if isinstance(bb, dict):
        a.check("r5.benchmark_b.status", bb.get("status") == "PASS_LOCAL" and bb.get("all_passed") is True and bb.get("exit_code") == 0, str(bb.get("status")))
        a.check("r5.benchmark_b.checks", bb.get("passed") == 10 and bb.get("total") == 10 and len(bb.get("checks", [])) == 10, f"{bb.get('passed')}/{bb.get('total')}")
        a.check("r5.benchmark_b.godot_project", (root / "benches/windforge-godot/project.godot").is_file() and (root / "benches/windforge-godot/main.gd").is_file() and (root / "benches/windforge-godot/tests/run_headless.gd").is_file(), "godot project missing")
        a.check("r5.benchmark_b.version", "4.8" in str(bb.get("tool_version", "")), str(bb.get("tool_version")))
    # Benchmark C sealed holdout.
    bc = _load_r5(a, r5 / "benchmark-c.json", "evidence.benchmark_c")
    if isinstance(bc, dict):
        a.check("r5.benchmark_c.status", bc.get("status") == "PASS_LOCAL" and bc.get("sealed") is True, str(bc.get("status")))
        a.check("r5.benchmark_c.freeze_reveal", bc.get("freeze_before_reveal") is True and bc.get("commitments_verified") is True and bc.get("leakage_detected") is False and bc.get("post_reveal_retuning") is False and bc.get("substituted_in_repo_prototype") is False, "freeze/reveal or leakage invariant failed")
        a.check("r5.benchmark_c.tests", bc.get("test_exit") == 0 and bc.get("tests_passed") == 4 and bc.get("tests_total") == 4, f"{bc.get('tests_passed')}/{bc.get('tests_total')}")
        a.check("r5.benchmark_c.files", all((root / rel).is_file() for rel in ("benchmarks/sealed-holdout/freeze.json", "benchmarks/sealed-holdout/payload.enc", "benchmarks/sealed-holdout/revealed-spec.json", "benchmarks/sealed-holdout/reveal-receipt.json", "src/games/sealed/state.ts", "sealed-holdout.html")), "sealed holdout artifacts missing")
    # Oracle freeze + golden + hardware GPU profile + visual oracle.
    freeze = _load_r5(a, root / "evidence/oracle-freeze.json", "oracle_freeze")
    if isinstance(freeze, dict):
        a.check("r5.freeze.status", freeze.get("status") == "FROZEN_LOCAL_PRE_IMPLEMENTATION" and freeze.get("frozen_before_candidate_implementation") is True, str(freeze.get("status")))
        a.check("r5.freeze.target_digest", _is_sha256(freeze.get("target_art", {}).get("digest")) and _is_sha256(freeze.get("target_art", {}).get("sha256")), "target digest missing")
        a.check("r5.freeze.separation", freeze.get("golden_art", {}).get("status") == "SEPARATE_POST_ACCEPTANCE_CAPTURE" and freeze.get("semantic_review", {}).get("external_independent_evaluation") == "OPTIONAL_NONBLOCKING", "freeze separation invalid")
        spec = root / "docs/R5-ART-TARGET.md"
        a.check("r5.freeze.spec_hash", spec.is_file() and hashlib.sha256(spec.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == freeze.get("target_art", {}).get("sha256"), "target spec drift")
    gp = _load_r5(a, r5 / "gpu-profile.json", "evidence.gpu_profile")
    if isinstance(gp, dict):
        renderer = str((gp.get("webgl") or {}).get("renderer", ""))
        a.check("r5.gpu.hardware", gp.get("verdict") == "PASS" and "NVIDIA GeForce GTX 1080" in renderer and "ANGLE" in renderer and "D3D11" in renderer and "SwiftShader" not in renderer, renderer)
        a.check("r5.gpu.no_errors", not gp.get("console_errors") and not gp.get("page_errors") and not gp.get("external_requests"), "gpu capture errors/external requests")
        for gid in ("breakwater", "windforge", "holdout", "sealed-holdout"):
            g = (gp.get("games") or {}).get(gid) or {}
            f = g.get("frame") or {}; m = g.get("metrics") or {}; ass = g.get("assets") or {}; pgm = g.get("pg") or {}
            a.check(f"r5.gpu.{gid}.budget", float(f.get("frame_ms_p50") or 999) <= 16.7 and float(f.get("frame_ms_p95") or 999) <= 33.4 and int(m.get("triangles") or 0) >= 5000 and int(m.get("calls") or 0) >= 8 and int(g.get("ready_ms") or 99999) <= 5000, f"p50={f.get('frame_ms_p50')} p95={f.get('frame_ms_p95')} tri={m.get('triangles')} ready={g.get('ready_ms')}")
            a.check(f"r5.gpu.{gid}.consumption", int(ass.get("loaded") or 0) >= 1 and int(pgm.get("consumed") or 0) == 60, f"assets={ass.get('loaded')} pg={pgm.get('consumed')}")
        a.check("r5.gpu.screenshots", len(gp.get("screenshots") or []) >= 5, f"count={len(gp.get('screenshots') or [])}")
    vo = _load_r5(a, r5 / "visual-oracle.json", "evidence.visual_oracle")
    if isinstance(vo, dict):
        a.check("r5.visual_oracle.status", vo.get("verdict") == "PASS_LOCAL_STRUCTURAL" and vo.get("passed") is True and vo.get("checks_passed") == vo.get("checks_total") and int(vo.get("checks_total") or 0) >= 48, f"{vo.get('checks_passed')}/{vo.get('checks_total')}")
        golden = r5 / "golden-art" / "index.json"
        if a.check("r5.golden.index", golden.is_file(), str(golden)):
            gi = json.loads(golden.read_text(encoding="utf-8"))
            entries = gi.get("entries", [])
            a.check("r5.golden.entries", len(entries) >= 5 and all((root / e.get("path", "")).is_file() and sha_file(root / e["path"]) == e.get("sha256") for e in entries), f"entries={len(entries)}")
    # Toolchain probes.
    tp = _load_r5(a, r5 / "toolchain-probes.json", "evidence.toolchain_probes")
    if isinstance(tp, dict):
        a.check("r5.toolchain.all", tp.get("all_required_consumed") is True, str(tp.get("all_required_consumed")))
        by = {e.get("id"): e for e in tp.get("entries", [])}
        for tid, st in (("ASSET-BLENDER", "CONSUMED_LOCAL"), ("BENCH-B-GODOT", "CONSUMED_LOCAL"), ("MEDIA-FFMPEG", "CONSUMED_LOCAL"), ("QA-CHROME", "CONSUMED_LOCAL")):
            a.check(f"r5.toolchain.{tid}", (by.get(tid) or {}).get("status") == st, str((by.get(tid) or {}).get("status")))
        blender = by.get("ASSET-BLENDER") or {}
        a.check("r5.toolchain.blender_artifact", (root / blender.get("artifact", "")).is_file() and sha_file(root / blender["artifact"]) == blender.get("artifact_sha256"), "blender artifact hash mismatch")
        ff = by.get("MEDIA-FFMPEG") or {}
        a.check("r5.toolchain.ffmpeg_artifact", (root / ff.get("artifact", "")).is_file() and sha_file(root / ff["artifact"]) == ff.get("artifact_sha256"), "ffmpeg artifact hash mismatch")
    # Rights and CI evidence.
    for name in ("sbom", "osv", "reuse", "provenance", "rights-register"):
        obj = _load_r5(a, r5 / "rights" / f"{name}.json", f"rights.{name}")
        if isinstance(obj, dict):
            a.check(f"r5.rights.{name}.status", obj.get("status") == "PASS_LOCAL" and not obj.get("unresolved"), str(obj.get("status")))
    ci = _load_r5(a, r5 / "ci-integrity.json", "evidence.ci_integrity")
    if isinstance(ci, dict):
        a.check("r5.ci.status", ci.get("status") == "PASS_LOCAL" and not ci.get("unresolved"), str(ci.get("status")))
    pm = _load_r5(a, r5 / "product-mutations.json", "evidence.product_mutations")
    if isinstance(pm, dict):
        a.check("r5.product_mutations.verdict", pm.get("verdict") == "PRODUCT_MUTATIONS_REJECTED_LOCAL" and pm.get("total_mutations") == 7 and pm.get("mutations_rejected_with_expected_reason") == 7 and (pm.get("positive_baseline") or {}).get("passed") is True, f"{pm.get('verdict')} {pm.get('mutations_rejected_with_expected_reason')}/{pm.get('total_mutations')}")
    for rel in ("environment.json", "compiler-provenance.json", "ckrs-drift-0.7.0.json", "aes-version.json", "aes-doctor-ckrs06.json", "compile-raw.txt", "bundle-info.txt"):
        a.check(f"r5.evidence.{rel}.exists", (r5 / rel).is_file() and (r5 / rel).stat().st_size > 20, rel)


def validate_r5(a: Audit, root: Path) -> None:
    """Validate current AMBP R5 tables, closure, promotion archive and evidence."""
    acc = root / "AMBP" / "acceptance"
    cases = tsv(acc / "cases.tsv") if (acc / "cases.tsv").is_file() else []
    case_ids = {c["case_id"] for c in cases}
    reqs = tsv(acc / "requirements.tsv") if (acc / "requirements.tsv").is_file() else []
    req_ids = {r["id"] for r in reqs}
    tools = tsv(acc / "toolchain-coverage.tsv") if (acc / "toolchain-coverage.tsv").is_file() else []
    tool_by_id = {r["id"]: r for r in tools}
    # R4 immutable archive.
    am_path = root / "AMBP" / "r4" / "ARCHIVE-MANIFEST.json"
    am = _load_r5(a, am_path, "r4_archive_manifest")
    if isinstance(am, dict):
        files = am.get("files", [])
        calc = sha_bytes(canonical_json(files).encode("utf-8"))
        a.check("r5.r4_archive.meta", am.get("revision") == "2026.12.23-r4-apgge-ambp" and am.get("bundle_digest") == "21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882" and am.get("archive_digest") == calc and bool(files), "archive meta/digest invalid")
        a.check("r5.r4_archive.files", all((root / f.get("path", "")).is_file() and len(canonical_bytes(root / f["path"])[0]) == f.get("bytes") and canonical_sha_file(root / f["path"]) == f.get("sha256") for f in files), "archived r4 file drift")
        r4b = root / "AMBP" / "r4" / "compiled-bundle-r4" / "bundle.json"
        if r4b.is_file():
            rb = json.loads(r4b.read_text(encoding="utf-8"))
            a.check("r5.r4_archive.bundle_identity", rb.get("revision") == "2026.12.23-r4-apgge-ambp" and rb.get("base_ref") == "dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0", "r4 bundle identity drift")
        a.check("r5.r4_archive.acceptance", (root / "AMBP/r4/acceptance-r4/cases.tsv").is_file() and len(tsv(root / "AMBP/r4/acceptance-r4/cases.tsv")) == 165, "r4 acceptance archive drift")
    # R5 obligations + closure receipts.
    obl_path = acc / "r5-obligations.tsv"
    if a.check("r5.obligations.exists", obl_path.is_file(), str(obl_path)):
        obl = tsv(obl_path)
        o_ids = [r.get("id", "") for r in obl]
        a.check("r5.obligations.exact", set(o_ids) == set(OBLIGATION_IDS) and len(o_ids) == 28, f"{o_ids}")
        a.check("r5.obligations.fields", all(r.get("severity") and r.get("title") and r.get("requirement_ids") and r.get("gate_refs") and r.get("wp_refs") and r.get("required_evidence") and r.get("state") == "CLOSED_LOCAL" for r in obl), "empty or non-closed obligation")
        for r in obl:
            fid = r["id"]; short = fid.split("-")[-1]
            a.check(f"r5.obligations.{fid}.cases", r.get("source_case") == f"AC-{fid}" and r.get("closure_case") == f"AC-R5-{short}" and r["source_case"] in case_ids and r["closure_case"] in case_ids, f"{r.get('source_case')}/{r.get('closure_case')}")
            a.check(f"r5.obligations.{fid}.refs", set(refs(r.get("requirement_ids", ""))) <= req_ids and set(refs(r.get("gate_refs", ""))) <= set(HG_IDS) and set(refs(r.get("wp_refs", ""))) <= set(WP_IDS), r.get("requirement_ids", ""))
            ep = r.get("closed_evidence", "")
            closure = _load_r5(a, root / ep, f"closure.{fid}") if ep == f"evidence/loop/r5/closure/{fid}.json" else None
            if isinstance(closure, dict):
                er = closure.get("evidence_refs") or []
                a.check(f"r5.closure.{fid}.fields", closure.get("obligation_id") == fid and closure.get("case_id") == f"AC-R5-{short}" and closure.get("revision") == "2026.12.23-r5-apgge-ambp" and closure.get("status") == "CLOSED_LOCAL" and closure.get("verdict") == "PASS_LOCAL" and closure.get("producer") and closure.get("run_id") and closure.get("command") and _is_sha256(closure.get("input_digest")) and _is_sha256(closure.get("output_digest")) and bool(er) and all(isinstance(x, str) and x.startswith("evidence/loop/r5/") and (root / x).is_file() for x in er) and "STRUCTURAL" in str(closure.get("claim_boundary", "")), "closure receipt invalid")
    # Stages convergence.
    st_path = acc / "stage-convergence.tsv"
    if a.check("r5.stages.exists", st_path.is_file(), str(st_path)):
        stages = tsv(st_path)
        a.check("r5.stages.exact", [r.get("stage_id", "") for r in stages] == STAGE_IDS, f"{[r.get('stage_id') for r in stages]}")
        a.check("r5.stages.fields", all(r.get("label") and r.get("entry_criteria") and r.get("required_wp_refs") and r.get("exit_case") and r.get("allowed_claims") and r.get("forbidden_claims") and r.get("next_stage_requires") and r.get("state") == "PASS_LOCAL" for r in stages), "empty/non-pass stage field")
        a.check("r5.stages.full_scope", all(r.get("full_scope_required") == "true" and r.get("allowed_partial_scope_claim") == "false" for r in stages), "stage scope shrink")
        for r in stages:
            sid = r.get("stage_id", "")
            a.check(f"r5.stages.{sid}.exit_case", r.get("exit_case") in case_ids, str(r.get("exit_case")))
            a.check(f"r5.stages.{sid}.wp_refs", set(refs(r.get("required_wp_refs", ""))) <= set(WP_IDS), r.get("required_wp_refs", ""))
        final = next((r for r in stages if r.get("stage_id") == "FINAL"), {})
        a.check("r5.stages.final", final.get("exit_case") == "AC-STAGE-FINAL" and set(refs(final.get("required_wp_refs", ""))) == set(WP_IDS) and final.get("next_stage_requires") == "NONE_FULL_SCOPE_TERMINAL", str(final.get("exit_case")))
    # Gate reinforcement.
    gr_path = acc / "r5-gate-reinforcement.tsv"
    if a.check("r5.gate_reinforcement.exists", gr_path.is_file(), str(gr_path)):
        gr = tsv(gr_path)
        a.check("r5.gate_reinforcement.exact", [r.get("gate_id", "") for r in gr] == HG_IDS, f"{[r.get('gate_id') for r in gr]}")
        a.check("r5.gate_reinforcement.fields", all(r.get("mandatory_cases") and r.get("new_requirement_ids") and r.get("fail_closed_rule") and "R5" in r.get("fail_closed_rule", "") for r in gr), "empty gate reinforcement field")
        for r in gr:
            gid = r.get("gate_id", "")
            mcs = refs(r.get("mandatory_cases", "")); nrs = refs(r.get("new_requirement_ids", ""))
            a.check(f"r5.gate_reinforcement.{gid}.cases", bool(mcs) and set(mcs) <= case_ids and any(c.startswith("AC-R5-") for c in mcs), f"{mcs[:4]}")
            a.check(f"r5.gate_reinforcement.{gid}.reqs", set(nrs) <= req_ids and bool(set(nrs) & set(R5_NEW_REQ_IDS)), r.get("new_requirement_ids", ""))
    # Receipt contracts.
    rc_path = acc / "receipt-contract.tsv"
    if a.check("r5.receipt_contract.exists", rc_path.is_file(), str(rc_path)):
        rc = tsv(rc_path)
        a.check("r5.receipt_contract.exact", [r.get("receipt_class", "") for r in rc] == R5_RECEIPT_IDS, f"{[r.get('receipt_class') for r in rc]}")
        a.check("r5.receipt_contract.fields", all(r.get("required_fields") and r.get("hash_policy") and r.get("freshness_rule") and r.get("mutation_rejection_rule") and r.get("state") == "ACTIVE_CONTRACT" for r in rc), "empty/inactive receipt contract")
    # TRC ledger 19 rows.
    trc_path = acc / "trc-ledger.tsv"
    if a.check("r5.trc.exists", trc_path.is_file(), str(trc_path)):
        trc = tsv(trc_path)
        t_ids = [r.get("tool_id", "") for r in trc]
        a.check("r5.trc.exact", t_ids == R5_TRC_IDS and len(t_ids) == len(set(t_ids)), f"{t_ids}")
        a.check("r5.trc.fields", all(r.get("version_or_pin") and r.get("probe_command") and r.get("probe_exit") and r.get("consume_artifact") and r.get("rollback") and r.get("quarantine_status") and r.get("evidence") and r.get("claim_state") in TRC_CLAIM_STATES and r.get("consume_mode") in {"LOCAL_EXTERNAL","CODE_NATIVE_ADAPTER","CONTROL_READBACK"} and r.get("adapter_evidence") for r in trc), "empty/invalid TRC field")
        a.check("r5.trc.evidence_paths", all((root / p).is_file() for r in trc for p in r.get("evidence", "").split(";") if p.strip()), "missing TRC evidence path")
        a.check("r5.trc.adapter_paths", all((root / r["adapter_evidence"]).is_file() for r in trc if r.get("adapter_evidence")), "missing adapter evidence")
        by_trc = {r["tool_id"]: r for r in trc}
        a.check("r5.trc.adapters", all(by_trc.get(x, {}).get("claim_state") == "ADAPTER_CONSUMED_LOCAL" and by_trc[x].get("consume_mode") == "CODE_NATIVE_ADAPTER" for x in ("ASSET-11", "GAME-05", "QA-08")), "adapter TRC rows invalid")
        a.check("r5.trc.external_consumed", by_trc.get("ASSET-02", {}).get("claim_state") == "CONSUMED_LOCAL" and by_trc.get("GAME-01", {}).get("claim_state") == "CONSUMED_LOCAL" and by_trc.get("QA-05", {}).get("claim_state") == "CONSUMED_LOCAL_TARGET_GPU", "external local consumption rows invalid")
    # Optional external table.
    opt_path = acc / "optional-external.tsv"
    if a.check("r5.optional_external.exists", opt_path.is_file(), str(opt_path)):
        opt = tsv(opt_path)
        a.check("r5.optional_external.rows", len(opt) >= 5 and all(r.get("classification") == "OPTIONAL_NONBLOCKING" and not r.get("blocking_gate", "").strip() and r.get("claimed_status") != "PASS" for r in opt), "optional external classification/blocking invalid")
    # Promotion file.
    promo_path = root / "AMBP" / "r5" / "OWNER-AUTHORITY-PROMOTION.json"
    promo = _load_r5(a, promo_path, "promotion")
    if isinstance(promo, dict):
        bundle = json.loads((root / "AMBP/bundle/bundle.json").read_text(encoding="utf-8"))
        a.check("r5.promotion.status", promo.get("status") == "MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION" and promo.get("canonical_revision") == "2026.12.23-r5-apgge-ambp" and promo.get("base_revision") == "2026.12.23-r4-apgge-ambp", f"{promo.get('status')}/{promo.get('canonical_revision')}")
        a.check("r5.promotion.bundle", promo.get("compiled_bundle_digest") == bundle.get("bundle_digest") and promo.get("compiled_content_digest") == bundle.get("content_digest") and promo.get("base_bundle_digest") == "21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882", "promotion bundle binding mismatch")
        a.check("r5.promotion.owner", promo.get("owner") == "user" and promo.get("canonical_writer") == "Main" and promo.get("scope_state") == "OPEN", f"{promo.get('owner')}/{promo.get('canonical_writer')}")
        a.check("r5.promotion.boundary", promo.get("product_release_authorized") is False and promo.get("formal_mission_acceptance") is False and promo.get("host_attestation") is False and promo.get("release_tags_moved") is False and "STRUCTURAL_PASS_ONLY" in str(promo.get("claim_boundary", "")), "promotion boundary invalid")
        a.check("r5.promotion.digests", _is_sha256(promo.get("self_check_digest")) and _is_sha256(promo.get("r4_archive_manifest_digest")) and bool(str(promo.get("owner_authorization_ref", "")).strip()), "promotion digest/authorization invalid")
        sc = root / "AMBP/r5/SELF-CHECK-REPORT.md"
        a.check("r5.promotion.self_check_hash", sc.is_file() and canonical_sha_file(sc) == promo.get("self_check_digest"), "self check digest mismatch")
        a.check("r5.promotion.archive_digest", isinstance(am, dict) and promo.get("r4_archive_manifest_digest") == am.get("archive_digest"), "archive digest mismatch")
    # Parity evidence.
    parity_path = root / "evidence/loop/r5/generator-parity.json"
    parity = _load_r5(a, parity_path, "generator_parity")
    if isinstance(parity, dict):
        a.check("r5.parity.verdict", parity.get("verdict") == "GENERATOR_PARITY_PASS" and parity.get("changed_files") == [] and parity.get("canonical_manifest_digest") == parity.get("rebuilt_manifest_digest") and bool(parity.get("canonical_manifest_digest")), "generator parity failed")
    summary_path = acc / "build-summary.json"
    if a.check("r5.build_summary.exists", summary_path.is_file(), str(summary_path)):
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        a.check("r5.build_summary.counts", summary.get("revision") == "2026.12.23-r5-apgge-ambp" and summary.get("requirements") == 57 and summary.get("cases") == 207 and summary.get("r5_obligations") == 28 and summary.get("stage_rows") == 7 and summary.get("receipt_contracts") == 7 and summary.get("trc_rows") == 19 and summary.get("tools_curated") == 63, str(summary)[:300])
    # Bundle discovery source refs must be non-empty for every compiled item.
    disc_path = root / "AMBP" / "bundle" / "discovery.json"
    if a.check("r5.discovery.exists", disc_path.is_file(), str(disc_path)):
        try:
            disc = json.loads(disc_path.read_text(encoding="utf-8"))
            items = disc.get("items", [])
            a.check("r5.discovery.items", bool(items), "no discovery items")
            a.check("r5.discovery.refs", all(isinstance(i.get("refs"), list) and i.get("refs") and all(str(x).strip() for x in i["refs"]) for i in items), "missing source refs")
            a.check("r5.discovery.no_blocking_missing", not disc.get("blocked") and not disc.get("missing"), "discovery has missing/blocked items")
        except Exception as exc:
            a.fail("r5.discovery.parse", str(exc))
    # R5 evidence checks.
    validate_r5_evidence(a, root)


def verify(root: Path) -> dict:
    a = Audit()
    root = root.resolve()
    validate_bundle(a, root)
    validate_acceptance(a, root)
    validate_governance(a, root)
    validate_sources(a, root)
    validate_docs_and_contracts(a, root)
    validate_loop_r2(a, root)
    validate_r5(a, root)
    return {
        "schema_version": 1,
        "verdict": "STRUCTURAL_PASS_ONLY" if not a.errors else "FAIL_CLOSED",
        "can_accept_mission": False,
        "host_authenticity_verified": False,
        "evidence_environment": "TEST_ENV_ONLY",
        "checks_total": len(a.checks),
        "checks_passed": sum(1 for c in a.checks if c["ok"]),
        "errors": a.errors,
        "checks": a.checks,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()
    result = verify(args.root)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("verdict", "checks_total", "checks_passed", "errors", "can_accept_mission")}, ensure_ascii=False))
    return 0 if result["verdict"] == "STRUCTURAL_PASS_ONLY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
