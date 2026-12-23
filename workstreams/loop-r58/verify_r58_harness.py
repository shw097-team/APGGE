#!/usr/bin/env python3
"""Read-only verifier for the APGGE R58 audit/remedy harness.

It does not create a scheduler or mutate canonical evidence. It checks that the
declared DAG/tasks, toolchain identity, CKRS research closure and delivery
artifacts agree with one another.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path


VALID_STATES = {"READY", "ACTIVE", "DONE", "BLOCKED"}
REQUIRED_ARTIFACTS = [
    "orchestration/loop-r58/GOAL-CARD.json",
    "orchestration/loop-r58/PLAN.md",
    "orchestration/loop-r58/task-list.tsv",
    "orchestration/loop-r58/DAG.tsv",
    "orchestration/loop-r58/harness-contract.json",
    "evidence/loop/r58/baseline/SUBJECT-SNAPSHOT.json",
    "evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json",
    "evidence/loop/r58/toolchain/aes-1.0.0-version.json",
    "evidence/loop/r58/toolchain/aes-1.0.0-doctor.json",
    "evidence/loop/r58/toolchain/aes-goal-card-validation.json",
    "evidence/loop/r58/toolchain/ckrs-0.7.0-version.json",
    "evidence/loop/r58/toolchain/ckrs-0.7.0-plugins.json",
    "evidence/loop/r58/ckrs-run/brief.json",
    "evidence/loop/r58/ckrs-run/jit-state.json",
    "evidence/loop/r58/ckrs-run/report-audit.json",
    "evidence/loop/r58/ckrs-run/query-summary.json",
    "evidence/loop/r58/ckrs-run/delivery-manifest.json",
    "workstreams/loop-r58/INPUT-prior-rca.md",
    "workstreams/loop-r58/A1-product-art-gameplay-audit.md",
    "workstreams/loop-r58/A2-intent-requirements-reconstruction.md",
    "workstreams/loop-r58/A3-control-plane-toolchain-audit.md",
    "workstreams/loop-r58/A4-acceptance-evidence-audit.md",
    "workstreams/loop-r58/A5-external-research-2026-11plus.md",
    "workstreams/loop-r58/R1-red-team-review.md",
    "workstreams/loop-r58/R58-REVIEW-DISPOSITION.md",
    "workstreams/loop-r58/R58-CURRENT-STATE.md",
    "workstreams/loop-r58/R58-GAP-LEDGER.tsv",
    "workstreams/loop-r58/R58-ACCEPTANCE-CONTRACT.json",
    "workstreams/loop-r58/R58-OWNER-DECISIONS.md",
    "workstreams/loop-r58/R58-EXTERNAL-DEPENDENCY-REGISTER.tsv",
    "workstreams/loop-r58/R58-WORK-PACKAGES.tsv",
    "workstreams/loop-r58/CONSOLIDATED.md",
    "deliverables/APGGE-R58-FULLSTACK-REMEDY.md",
    "deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md",
]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path.cwd())
    ap.add_argument("--out", type=Path)
    ap.add_argument("--require-complete", action="store_true")
    ns = ap.parse_args()
    root = ns.root.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    for rel in REQUIRED_ARTIFACTS:
        if not (root / rel).is_file():
            errors.append(f"MISSING:{rel}")

    goal = read_json(root / "orchestration/loop-r58/GOAL-CARD.json")
    for key in ("goal_id", "mission_id", "objective", "acceptance_ref", "scope_ref", "source"):
        if not isinstance(goal.get(key), str) or not goal[key].strip():
            errors.append(f"GOAL_FIELD_MISSING:{key}")
    if goal.get("source") not in {"HOST_NATIVE_GOAL", "PORTABLE_GOAL"}:
        errors.append("GOAL_SOURCE_INVALID")
    if goal.get("aes_activation") != "NOT_ACTIVATED_PORTABLE_GOAL_ONLY":
        errors.append("GOAL_AES_ACTIVATION_BOUNDARY_MISSING")

    validation = read_json(root / "evidence/loop/r58/toolchain/aes-goal-card-validation.json")
    if validation.get("ok") is not True:
        errors.append("AES_GOAL_CARD_VALIDATION_FAILED")
    if validation.get("goal_sha256") != sha256_file(root / "orchestration/loop-r58/GOAL-CARD.json"):
        errors.append("AES_GOAL_CARD_VALIDATION_STALE")

    auth = read_json(root / "evidence/loop/r58/toolchain/aes-1.0.0-doctor.json")
    if auth.get("ok") is not True or (auth.get("checks", {}).get("ckrs_live_binding", {}).get("ok") is not True):
        errors.append("AES_CKRS_LIVE_BINDING_NOT_VERIFIED")

    tasks = read_tsv(root / "orchestration/loop-r58/task-list.tsv")
    dag = read_tsv(root / "orchestration/loop-r58/DAG.tsv")
    task_by_id = {r["task_id"]: r for r in tasks}
    if len(task_by_id) != len(tasks):
        errors.append("TASK_ID_DUPLICATE")
    if set(task_by_id) != {r["task_id"] for r in dag}:
        errors.append("TASK_DAG_ID_MISMATCH")
    for row in tasks:
        if row.get("state") not in VALID_STATES:
            errors.append(f"TASK_STATE_INVALID:{row.get('task_id')}")
        if ns.require_complete and row.get("state") != "DONE":
            errors.append(f"TASK_NOT_DONE:{row.get('task_id')}")
    graph: dict[str, list[str]] = {}
    for row in dag:
        deps = [d for d in re.split(r"[;,]", row.get("depends_on", "")) if d.strip()]
        deps = [d.strip() for d in deps]
        graph[row["task_id"]] = deps
        for dep in deps:
            if dep not in task_by_id:
                errors.append(f"DAG_DEP_MISSING:{row['task_id']}:{dep}")
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            errors.append(f"DAG_CYCLE:{node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in graph.get(node, []):
            visit(dep)
        visiting.remove(node)
        visited.add(node)

    for node in graph:
        visit(node)
    if ns.require_complete:
        for tid, row in task_by_id.items():
            deps = graph.get(tid, [])
            for dep in deps:
                if task_by_id.get(dep, {}).get("state") != "DONE":
                    errors.append(f"TASK_DEP_NOT_DONE:{tid}:{dep}")

    lock = read_json(root / "evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json")
    if lock.get("aes", {}).get("release_state") != "LOCAL_CANDIDATE_SOURCE_TREE_NOT_TAGGED_NOT_ACTIVATED":
        errors.append("AES_RELEASE_STATE_OVERCLAIM")
    if lock.get("ckrs", {}).get("release_state") != "LOCAL_CANDIDATE_PLUGIN_TREE_NOT_COMMITTED_AS_0.7.0":
        errors.append("CKRS_RELEASE_STATE_OVERCLAIM")

    jit = read_json(root / "evidence/loop/r58/ckrs-run/jit-state.json")
    if ns.require_complete and jit.get("status") != "COMPLETE":
        errors.append(f"CKRS_JIT_NOT_COMPLETE:{jit.get('status')}")
    pending = [nid for nid, node in (jit.get("nodes") or {}).items()
               if node.get("status") not in {"DONE", "SKIPPED", "NOT_TRIGGERED"}]
    if ns.require_complete and pending:
        errors.append("CKRS_JIT_NODES_PENDING:" + ",".join(sorted(pending)))

    audit = read_json(root / "evidence/loop/r58/ckrs-run/report-audit.json")
    if audit.get("ok") is not True:
        errors.append("REPORT_AUDIT_NOT_OK")
    if audit.get("report_sha256") != sha256_file(root / "evidence/loop/r58/ckrs-run/research-report.md"):
        errors.append("REPORT_AUDIT_STALE")

    if ns.require_complete:
        if not tasks or any(r.get("state") != "DONE" for r in tasks):
            errors.append("TASKS_NOT_ALL_DONE")
        if audit.get("errors"):
            errors.append("REPORT_AUDIT_HAS_ERRORS")

    result = {
        "schema_version": 1,
        "kind": "APGGE_R58_HARNESS_VERIFICATION",
        "root": str(root),
        "require_complete": bool(ns.require_complete),
        "ok": not errors,
        "task_count": len(tasks),
        "task_states": {r["task_id"]: r.get("state") for r in tasks},
        "ckrs_jit_status": jit.get("status"),
        "ckrs_pending_nodes": sorted(pending),
        "errors": errors,
        "warnings": warnings,
        "claim_ceiling": "TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY",
    }
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if ns.out:
        ns.out.parent.mkdir(parents=True, exist_ok=True)
        ns.out.write_text(text, encoding="utf-8")
    print(text)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
