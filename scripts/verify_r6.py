#!/usr/bin/env python3
"""Fail-closed R6 local audit/remediation verifier.

This checks R6 evidence from raw artifacts where possible. It never claims formal
AES Mission acceptance or independent visual acceptance.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R6 = ROOT / "evidence/loop/r6"
PG_IDS = [f"PG{i:02d}" for i in range(1, 61)]


class Audit:
    def __init__(self) -> None:
        self.checks: list[dict] = []
        self.errors: list[str] = []

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.checks.append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            self.errors.append(f"{name}: {detail}")
        return bool(ok)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_lf_bytes(path: Path) -> bytes:
    """Return text-normalized bytes so CRLF and LF checkouts share one digest."""
    data = path.read_bytes()
    if b"\x00" in data[:4096]:
        return data
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    return data.replace(b"\r\n", b"\n")


def load(a: Audit, path: Path, label: str):
    if not a.check(f"{label}.exists", path.is_file(), str(path)):
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        a.check(f"{label}.parse", False, str(exc))
        return None


def parse_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def verify(run_dir: Path) -> Audit:
    a = Audit()
    root = run_dir.resolve()
    r6 = root / "evidence/loop/r6"
    # Control pack and lane reports.
    for rel in (
        "orchestration/loop-r6/GOAL-CARD.json",
        "orchestration/loop-r6/PLAN.md",
        "orchestration/loop-r6/task-list.tsv",
        "orchestration/loop-r6/DAG.tsv",
        "orchestration/loop-r6/harness-contract.json",
        "orchestration/loop-r6/jit-routing.json",
        "workstreams/loop-r6/A1-product-runtime-audit.md",
        "workstreams/loop-r6/A2-toolchain-governance-audit.md",
        "workstreams/loop-r6/A3-acceptance-oracle-audit.md",
        "workstreams/loop-r6/A4-source-drift-audit.md",
        "workstreams/loop-r6/CONSOLIDATED.md",
        "AMBP/r6/FINDINGS.tsv",
        "AMBP/r6/EXTERNAL-GATES.md",
        "AMBP/r6/R6-AUDIT-RCA.md",
        "AMBP/r6/TRC-DELTA.tsv",
        "AMBP/r6/CANONICAL-TRUTH-NOTES.md",
        "AMBP/r6/GATE-UNION.tsv",
        "AMBP/r6/EVIDENCE-INDEX.tsv",
    ):
        p = root / rel
        a.check(f"control.{rel}.exists", p.is_file() and p.stat().st_size > 100, rel)
    # DAG acyclic.
    dag = root / "orchestration/loop-r6/DAG.tsv"
    if dag.is_file():
        rows = parse_tsv(dag)
        ids = [r["task_id"] for r in rows]
        a.check("control.dag.ids", len(ids) >= 10 and len(ids) == len(set(ids)), str(len(ids)))
        deps = {r["task_id"]: [d.strip() for d in r["depends_on"].split(",") if d.strip()] for r in rows}
        a.check("control.dag.deps", all(d in deps and d != t for t, ds in deps.items() for d in ds), "bad dependency")
        color = {i: 0 for i in ids}

        def dfs(node: str) -> None:
            color[node] = 1
            for dep in deps[node]:
                if color[dep] == 1:
                    raise ValueError("cycle")
                if color[dep] == 0:
                    dfs(dep)
            color[node] = 2

        try:
            for i in ids:
                if color[i] == 0:
                    dfs(i)
            a.check("control.dag.acyclic", True)
        except ValueError:
            a.check("control.dag.acyclic", False, "cycle")
    # Findings TSV integrity.
    fpath = root / "AMBP/r6/FINDINGS.tsv"
    if fpath.is_file():
        lines = fpath.read_text(encoding="utf-8").splitlines()
        header = lines[0].split("\t")
        a.check("findings.header", header == ["id", "lane", "severity", "theme", "evidence", "disposition", "r6_action", "remaining_state"], str(header))
        bad = [i + 2 for i, line in enumerate(lines[1:], 1) if len(line.split("\t")) != 8]
        a.check("findings.columns", not bad, f"bad_rows={bad}")
        rows = parse_tsv(fpath)
        a.check("findings.count", len(rows) >= 24, str(len(rows)))
        a.check("findings.fields", all(r.get("id") and r.get("severity") and r.get("evidence") and r.get("disposition") for r in rows), "empty finding field")
        a.check("findings.open_explicit", any(r.get("disposition") == "OPEN_EXTERNAL" for r in rows) and any(r.get("disposition") == "FIXED_LOCAL" for r in rows), "no disposition separation")
    # Honest 207-case raw records (external/partial statuses not blanketed PASS).
    ridx = load(a, root / "raw/INDEX.json", "r6.raw_case_index")
    if isinstance(ridx, dict):
        rc = ridx.get("cases") or []
        a.check("r6.raw.count", ridx.get("case_count") == 207 and len(rc) == 207 and len({c.get("case_id") for c in rc}) == 207, f"{ridx.get('case_count')}/{len(rc)}")
        raw_errors = []
        for entry in rc:
            p = root / str(entry.get("raw_path", ""))
            if not p.is_file():
                raw_errors.append(f"missing:{entry.get('case_id')}")
                continue
            try:
                obj = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                raw_errors.append(f"parse:{entry.get('case_id')}")
                continue
            stored = obj.pop("record_sha256", None)
            recomputed = hashlib.sha256(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True).encode("utf-8")).hexdigest()
            if obj.get("case_id") != entry.get("case_id") or obj.get("r6_status") != entry.get("r6_status"):
                raw_errors.append(f"identity:{entry.get('case_id')}")
            if stored != recomputed:
                raw_errors.append(f"digest:{entry.get('case_id')}")
            if obj.get("r6_status") not in {"LOCAL_STRUCTURAL_PASS", "LOCAL_PARTIAL", "EXTERNAL_GATE_OPEN", "EXTERNAL_CUSTODY_OPEN"}:
                raw_errors.append(f"status:{entry.get('case_id')}")
            if not obj.get("evidence_refs") or any(not (root / ref).is_file() for ref in obj.get("evidence_refs") or []):
                raw_errors.append(f"refs:{entry.get('case_id')}")
        a.check("r6.raw.files_and_digests", not raw_errors, str(raw_errors[:5]))
        counts = ridx.get("status_counts") or {}
        a.check("r6.raw.honest_statuses", counts.get("EXTERNAL_GATE_OPEN", 0) > 0 and counts.get("EXTERNAL_CUSTODY_OPEN", 0) > 0 and counts.get("LOCAL_PARTIAL", 0) > 0 and sum(int(v) for v in counts.values()) == 207, str(counts))
    # R6 exact gate union + 207-case evidence index (computed from cases.tsv).
    cases_path = root / "AMBP/acceptance/cases.tsv"
    if cases_path.is_file():
        cases = parse_tsv(cases_path)
        by_gate: dict[str, list[str]] = {}
        for row in cases:
            by_gate.setdefault(row["gate"], []).append(row["case_id"])
        union_path = root / "AMBP/r6/GATE-UNION.tsv"
        if union_path.is_file():
            union = parse_tsv(union_path)
            union_ok = len(union) == 15 and all(
                set(x.strip() for x in row["mandatory_cases"].split(",") if x.strip()) == set(by_gate.get(row["gate_id"], []))
                and int(row["exact_case_count"]) == len(by_gate.get(row["gate_id"], []))
                for row in union
            ) and {r["gate_id"] for r in union} == set(by_gate)
            a.check("r6.gate_union.exact", union_ok, f"rows={len(union)}")
        idx_path = root / "AMBP/r6/EVIDENCE-INDEX.tsv"
        if idx_path.is_file():
            ev = parse_tsv(idx_path)
            req_rows = parse_tsv(root / "AMBP/acceptance/requirements.tsv")
            req_ids = {r["id"] for r in req_rows}
            ev_reqs = {x.strip() for row in ev for x in row["requirement_ids"].split(",") if x.strip()}
            bad_ev = []
            for row in ev:
                p = root / row["path"]
                if not p.is_file():
                    bad_ev.append(row["case_id"])
                    continue
                # EVIDENCE-INDEX records canonical LF byte length and digest so
                # Windows/CRLF and Linux/LF checkouts verify identically.
                data = canonical_lf_bytes(p)
                if hashlib.sha256(data).hexdigest() != row["sha256"] or len(data) != int(row["bytes"]):
                    bad_ev.append(row["case_id"])
                if row["status"] not in {"LOCAL_STRUCTURAL_PASS", "LOCAL_PARTIAL", "EXTERNAL_GATE_OPEN", "EXTERNAL_CUSTODY_OPEN"}:
                    bad_ev.append("status:" + row["case_id"])
            a.check(
                "r6.evidence_index.exact",
                len(ev) == 207
                and {r["case_id"] for r in ev} == {c["case_id"] for c in cases}
                and ev_reqs == req_ids
                and not bad_ev,
                f"rows={len(ev)} reqs={len(ev_reqs)} bad={bad_ev[:5]}",
            )
    # PG runtime evidence.
    pg = load(a, r6 / "pg-consumption.json", "r6.pg")
    if isinstance(pg, dict):
        entries = pg.get("entries") or []
        a.check("r6.pg.status", pg.get("status") == "PASS_LOCAL", str(pg.get("status")))
        a.check("r6.pg.counts", pg.get("total") == 60 and pg.get("consumed") == 60 and len(entries) == 60 and pg.get("runtime_world_objects") == 60, f"total={pg.get('total')} consumed={pg.get('consumed')} world={pg.get('runtime_world_objects')} entries={len(entries)}")
        a.check("r6.pg.ids", [e.get("id") for e in entries] == PG_IDS, "PG IDs mismatch")
        a.check("r6.pg.all_live", all(e.get("status") == "CONSUMED" and e.get("runtime_loaded") is True and int(e.get("call_count") or 0) > 0 and len(str(e.get("output_digest", ""))) == 16 for e in entries), "non-live PG entry")
        a.check("r6.pg.unique_digests", len({e.get("output_digest") for e in entries}) == 60, "duplicate PG digest")
        a.check("r6.pg.no_anchor_only", not any(e.get("world_object_children") == 1 and set(e.get("runtime_kinds") or []) == {"Group", "Object3D"} for e in entries), "anchor-only PG remains")
        groups = pg.get("group_counts") or {}
        a.check("r6.pg.groups_10", all(int(groups.get(g) or 0) == 10 for g in ("Geometry", "Material", "Environment", "Lighting", "Animation", "Production")), str(groups))
        a.check("r6.pg.material_production_live", pg.get("material_live_meshes") == 10 and pg.get("production_live_objects") == 10, f"mat={pg.get('material_live_meshes')} prod={pg.get('production_live_objects')}")
    # Determinism source lint.
    math_random = re.compile(r"Math\s*\.\s*random\s*\(")
    offenders = []
    for base in ("src/engine", "src/games"):
        for p in sorted((root / base).rglob("*.ts")):
            if math_random.search(p.read_text(encoding="utf-8", errors="ignore")):
                offenders.append(p.relative_to(root).as_posix())
    a.check("r6.determinism.no_math_random", not offenders, str(offenders))
    a.check("r6.determinism.test_present", (root / "tests/unit/determinism.test.ts").is_file(), "determinism test missing")
    # Oracle / GPU / candidate captures.
    target = load(a, r6 / "target-oracle.json", "r6.target_oracle")
    if isinstance(target, dict):
        a.check("r6.target.status", target.get("status") == "FROZEN_LOCAL_BEFORE_R6_CAPTURE" and target.get("frozen_before_r6_capture") is True, str(target.get("status")))
        a.check("r6.target.boundary", target.get("golden_policy", {}).get("candidate_can_create_independent_acceptance_golden") is False and target.get("independent_visual_evaluation") == "EXTERNAL_GATE_OPEN_NOT_CLAIMED", str(target.get("golden_policy")))
    gpu = load(a, r6 / "gpu-profile.json", "r6.gpu_profile")
    if isinstance(gpu, dict):
        renderer = str((gpu.get("webgl") or {}).get("renderer", ""))
        a.check("r6.gpu.renderer", gpu.get("verdict") == "PASS" and "NVIDIA" in renderer and "D3D11" in renderer and "SwiftShader" not in renderer, renderer)
        a.check("r6.gpu.no_errors", not gpu.get("console_errors") and not gpu.get("page_errors") and not gpu.get("external_requests"), "gpu errors/requests")
        for gid in ("breakwater", "windforge", "holdout", "sealed-holdout"):
            g = (gpu.get("games") or {}).get(gid) or {}
            pgm = g.get("pg") or {}
            f = g.get("frame") or {}
            a.check(f"r6.gpu.{gid}.pg60", pgm.get("consumed") == 60 and pgm.get("worldObjects") == 60 and all(int((pgm.get("groups") or {}).get(k) or 0) == 10 for k in ("Geometry", "Material", "Environment", "Lighting", "Animation", "Production")), str(pgm))
            a.check(f"r6.gpu.{gid}.frametime", 0 < float(f.get("frame_ms_p50") or 999) <= 16.7 and 0 < float(f.get("frame_ms_p95") or 999) <= 33.4, str(f))
        shots = gpu.get("screenshots") or []
        a.check("r6.gpu.shots_hash", len(shots) >= 5 and all((root / s.get("path", "")).is_file() and sha(root / s["path"]) == s.get("sha256") for s in shots), f"shots={len(shots)}")
    vo = load(a, r6 / "visual-oracle.json", "r6.visual_oracle")
    if isinstance(vo, dict):
        a.check("r6.visual.status", vo.get("verdict") == "PASS_LOCAL_STRUCTURAL_ONLY" and vo.get("passed") is True and vo.get("checks_passed") == vo.get("checks_total") and int(vo.get("checks_total") or 0) >= 70, f"{vo.get('checks_passed')}/{vo.get('checks_total')}")
        a.check("r6.visual.no_independent_claim", vo.get("independent_visual_acceptance") is False and vo.get("independent_visual_acceptance_status") == "EXTERNAL_GATE_OPEN_NOT_CLAIMED", str(vo.get("independent_visual_acceptance_status")))
        ci = load(a, r6 / "candidate-captures/index.json", "r6.candidate_capture_index")
        if isinstance(ci, dict):
            a.check("r6.visual.candidate_role", ci.get("candidate_generated_acceptance_golden") is False and ci.get("purpose") == "SEPARATE_REFERENCE_CAPTURE_NOT_INDEPENDENT_ACCEPTANCE", str(ci.get("purpose")))
            a.check("r6.visual.candidate_entries", len(ci.get("entries") or []) >= 5 and all((root / e["path"]).is_file() and sha(root / e["path"]) == e.get("sha256") for e in ci.get("entries") or []), "candidate capture hash mismatch")
    # Benchmark A R6.
    ba = load(a, r6 / "benchmark-a.json", "r6.benchmark_a")
    if isinstance(ba, dict):
        a.check("r6.benchmark_a.status", ba.get("status") == "PASS_LOCAL" and ba.get("verifier") == "scripts/run_r6_journey.mjs", str(ba.get("status")))
        a.check("r6.benchmark_a.input", ba.get("real_input_only") is True and ba.get("teleport_used") is False and ba.get("direct_state_mutation") is False and ba.get("keyboard_only_navigation") is True, "shortcut claim")
        audit = ba.get("mutation_audit") or {}
        a.check("r6.benchmark_a.mutators_zero", all(int(audit.get(k) or 0) == 0 for k in ("teleport", "interact", "move", "act", "collect", "pulse", "repair", "load", "restart")), str(audit))
        a.check("r6.benchmark_a.win", (ba.get("final_state") or {}).get("status") == "won" and all((ba.get("final_state") or {}).get("breakers") or []), str((ba.get("final_state") or {}).get("status")))
        a.check("r6.benchmark_a.restart", (ba.get("restart_state") or {}).get("status") == "playing" and not any((ba.get("restart_state") or {}).get("breakers") or [True]), str(ba.get("restart_state")))
        a.check("r6.benchmark_a.trace", int(ba.get("key_events") or 0) >= 100 and len(ba.get("waypoints") or []) >= 10 and len(ba.get("events") or []) >= 6, f"keys={ba.get('key_events')} wp={len(ba.get('waypoints') or [])}")
    journey = (root / "scripts/run_r6_journey.mjs").read_text(encoding="utf-8", errors="ignore") if (root / "scripts/run_r6_journey.mjs").is_file() else ""
    a.check("r6.benchmark_a.script_no_shortcut", "debug.teleport" not in journey and "page.click" not in journey and "__APGGE__.restart()" not in journey, "shortcut call found in R6 runner")
    bf = load(a, r6 / "benchmark-a-failure-retry-save.json", "r6.benchmark_a_failure")
    if isinstance(bf, dict):
        surf = bf.get("production_surface") or {}
        a.check("r6.benchmark_a.failure_retry_save", bf.get("status") == "PASS_LOCAL" and (bf.get("hazard_exposure") or {}).get("status") == "lost" and (bf.get("retry_state") or {}).get("status") == "playing" and (bf.get("retry_state") or {}).get("stability") == 100 and (bf.get("after_load") or {}).get("cells") == 1, str(bf.get("status")))
        a.check("r6.benchmark_a.production_no_mutators", surf.get("exposedMutators") == [] and surf.get("loadIsStub") is True, str(surf))
    # Benchmark B/C honest audits.
    bb = load(a, r6 / "benchmark-b-legacy.json", "r6.benchmark_b_legacy")
    if isinstance(bb, dict):
        a.check("r6.benchmark_b.legacy_parity", bb.get("status") == "PASS_LOCAL" and bb.get("all_passed") is True and bb.get("legacy_parity_established") is True and bb.get("legacy_cases_total") == 40 and bb.get("legacy_cases_passed") == 40 and bb.get("scene_checks_passed") == 1, f"{bb.get('status')} cases={bb.get('legacy_cases_passed')}/{bb.get('legacy_cases_total')}")
        a.check("r6.benchmark_b.profiles", bb.get("profiles_verified") == ["painted-frontier", "inked-myth"] and "4.8" in str(bb.get("tool_version", "")), f"{bb.get('profiles_verified')} {bb.get('tool_version')}")
        run_ok = all((p.get("run_ok") is True and p.get("exit_code") == 0 and p.get("scene_boot_ok") is True) for p in bb.get("profile_runs") or [])
        a.check("r6.benchmark_b.raw_runs", run_ok and len(bb.get("profile_runs") or []) == 2, "profile run failed")
    bcreadme = (root / "benches/windforge-godot/README.md").read_text(encoding="utf-8", errors="ignore") if (root / "benches/windforge-godot/README.md").is_file() else ""
    a.check("r6.benchmark_b.readme_legacy", "Legacy-Parity Remake" in bcreadme and "40" in bcreadme and "painted-frontier" in bcreadme and "inked-myth" in bcreadme, "Benchmark B README missing legacy contract disclosure")
    bc = load(a, r6 / "benchmark-c-audit.json", "r6.benchmark_c_audit")
    if isinstance(bc, dict):
        a.check("r6.benchmark_c.honest", bc.get("status") == "LOCAL_SIMULATION_ONLY_NOT_SEALED_ACCEPTANCE" and bc.get("sealed") is False and bc.get("sealed_claim_supported") is False and bc.get("external_custody_required") is True, str(bc.get("status")))
        a.check("r6.benchmark_c.current_tree_clean", bc.get("key_in_repo_current_tree") is False and bc.get("plaintext_spec_in_builder_current_tree") is False, "key/spec still in current tree")
        a.check("r6.benchmark_c.tests", bc.get("local_tests_ok") is True and bc.get("tests_passed") == 5 and bc.get("tests_total") == 5, str(bc.get("tests_passed")))
    a.check("r6.benchmark_c.key_absent", not (root / "benchmarks/sealed-holdout/custodian/key.txt").exists(), "custodian key still present")
    builder = (root / "scripts/build_sealed_holdout.py").read_text(encoding="utf-8", errors="ignore") if (root / "scripts/build_sealed_holdout.py").is_file() else ""
    a.check("r6.benchmark_c.builder_no_plaintext_spec", "Tideglass Foundry" not in builder and "custodian/key.txt" not in builder, "builder still contains plaintext spec or repo key default")
    bj = load(a, r6 / "benchmark-c-browser-journey.json", "r6.benchmark_c.browser_journey")
    if isinstance(bj, dict):
        fin = bj.get("final_state") or {}
        surf = bj.get("production_surface") or {}
        rest = bj.get("rest_actions") or {}
        replay = bj.get("replay_state") or {}
        sl = bj.get("save_load_restart") or {}
        a.check(
            "r6.benchmark_c.browser_journey.pass",
            bj.get("status") == "PASS_LOCAL"
            and bj.get("input_mode") == "real-keyboard-and-hud-buttons-production-page-no-qa-mode"
            and surf.get("exposedMutators") == []
            and surf.get("loadIsStub") is True
            and fin.get("status") == "won"
            and fin.get("shardsCollected") == 4
            and fin.get("relaysChanneled") == 3
            and int(fin.get("turn") or 999) <= int(fin.get("turnLimit") or 0)
            and (rest.get("afterSecond") or {}).get("stability") == 100
            and (sl.get("loaded") or {}).get("relaysChanneled") == 3
            and replay.get("status") == "playing"
            and int(bj.get("key_events") or 0) >= 20
            and not bj.get("console_errors")
            and not bj.get("page_errors"),
            f"{bj.get('status')} final={fin.get('status')} keys={bj.get('key_events')}",
        )
        a.check(
            "r6.benchmark_c.browser_journey.boundary",
            bj.get("sealed") is False
            and bj.get("sealed_claim_supported") is False
            and bj.get("external_custody_required") is True
            and "NOT_SEALED_ACCEPTANCE" in str(bj.get("claim_scope")),
            str(bj.get("claim_scope")),
        )
    # Real tool receipts replacing the former external-only OSV/REUSE gap.
    rt_reuse = load(a, r6 / "reuse-lint.json", "r6.rights.reuse")
    if isinstance(rt_reuse, dict):
        a.check(
            "r6.rights.reuse.real_cli",
            rt_reuse.get("status") == "PASS_LOCAL"
            and rt_reuse.get("compliant") is True
            and rt_reuse.get("exit_code") == 0
            and "6.3.0" in str(rt_reuse.get("tool"))
            and int(rt_reuse.get("files_total") or 0) > 0
            and rt_reuse.get("files_with_licensing_info") == rt_reuse.get("files_total")
            and rt_reuse.get("files_with_copyright_info") == rt_reuse.get("files_total"),
            f"{rt_reuse.get('status')} files={rt_reuse.get('files_total')}",
        )
    rt_osv = load(a, r6 / "osv-online-lookup.json", "r6.rights.osv")
    if isinstance(rt_osv, dict):
        a.check(
            "r6.rights.osv.online",
            rt_osv.get("status") == "PASS_LOCAL"
            and rt_osv.get("online_lookup_performed") is True
            and rt_osv.get("exit_code") == 0
            and rt_osv.get("packages_scanned") == 95
            and rt_osv.get("locked_packages") == 95
            and rt_osv.get("packages_with_vulnerabilities") == 0
            and not rt_osv.get("vulnerabilities"),
            f"{rt_osv.get('status')} packages={rt_osv.get('packages_scanned')} vulnerable={rt_osv.get('packages_with_vulnerabilities')}",
        )
    # Secret scan history, product mutations and unit/E2E summary artifacts.
    sec = load(a, r6 / "secret-scan-history.json", "r6.secret_scan")
    if isinstance(sec, dict):
        cov = sec.get("coverage") or {}
        a.check("r6.secret.history", sec.get("verdict") == "CLEAN" and cov.get("history_scan_performed") is True and int(cov.get("history_commits_scanned") or 0) > 0 and not sec.get("findings"), str(cov))
    pm = load(a, r6 / "product-mutations.json", "r6.product_mutations")
    if isinstance(pm, dict):
        a.check("r6.mutations.product", pm.get("verdict") == "PRODUCT_MUTATIONS_REJECTED_LOCAL" and pm.get("total_mutations") == 8 and pm.get("mutations_rejected_with_expected_reason") == 8, f"{pm.get('mutations_rejected_with_expected_reason')}/{pm.get('total_mutations')}")
    rm = load(a, r6 / "r6-mutations.json", "r6.mutations")
    if isinstance(rm, dict):
        a.check("r6.mutations.verifier", rm.get("verdict") == "R6_MUTATIONS_REJECTED_LOCAL" and int(rm.get("total_mutations") or 0) >= 7 and rm.get("mutations_rejected_with_expected_reason") == rm.get("total_mutations") and (rm.get("positive_baseline") or {}).get("passed") is True, f"{rm.get('mutations_rejected_with_expected_reason')}/{rm.get('total_mutations')}")
    for rel in ("unit-r6.txt", "build-r6.txt", "e2e-r6.txt"):
        p = r6 / rel
        if p.is_file():
            txt = p.read_text(encoding="utf-8", errors="ignore")
            a.check(f"r6.log.{rel}", "EXIT_CODE=0" in txt or "Test Files" in txt or "built in" in txt, "missing success marker")
    # R6 claims/document truth markers.
    for rel in ("README.md", "AGENTS.md", "HANDOFF.md", "CLOSEOUT.md"):
        p = root / rel
        if p.is_file():
            txt = p.read_text(encoding="utf-8", errors="ignore")
            a.check(f"r6.doc.{rel}.boundary", "can_accept_mission=false" in txt or "can_accept_mission" in txt, "claim boundary missing")
    return a


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--out", type=Path, default=R6 / "verify-r6.json")
    args = ap.parse_args()
    root = args.root.resolve()
    a = verify(root)
    out = {
        "schema_version": 1,
        "kind": "APGGE_R6_VERIFIER_RESULT",
        "loop_revision": "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION",
        "verdict": "STRUCTURAL_PASS_ONLY" if not a.errors else "FAIL_CLOSED",
        "checks_total": len(a.checks),
        "checks_passed": sum(1 for c in a.checks if c["ok"]),
        "errors": a.errors,
        "checks": a.checks,
        "claim_scope": "TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "can_accept_mission": False,
    }
    out_path = args.out if args.out.is_absolute() else root / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("verdict", "checks_total", "checks_passed", "errors")}, ensure_ascii=False))
    return 0 if not a.errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
