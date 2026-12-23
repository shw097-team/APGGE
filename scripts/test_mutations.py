#!/usr/bin/env python3
"""Destructive-gap mutation suite for scripts/verify_ambp.py.

Each mutation runs against an isolated temporary copy. The original repository
is never modified. The suite requires the positive baseline to pass and every
mutation to fail closed with a matching structural error.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "MISSING"


def rs(path: Path, old: str, new: str, count: int = 1) -> None:
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise RuntimeError(f"mutation anchor not found in {path}: {old!r}")
    path.write_text(text.replace(old, new, count), encoding="utf-8")


def lines_filter(path: Path, predicate) -> None:
    lines = path.read_text(encoding="utf-8").splitlines(True)
    out = [ln for ln in lines if predicate(ln)]
    path.write_text("".join(out), encoding="utf-8")


def canonical_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def reseal_bundle(root: Path) -> None:
    bdir = root / "AMBP" / "bundle"
    bp = bdir / "bundle.json"
    bundle = json.loads(bp.read_text(encoding="utf-8"))
    for item in bundle.get("files", []):
        p = bdir / item["path"]
        if p.is_file():
            item["sha256"] = sha(p)
    bundle.pop("bundle_digest", None)
    no_content = {k: v for k, v in bundle.items() if k not in {"bundle_digest", "content_digest", "created_at"}}
    bundle["content_digest"] = hashlib.sha256(canonical_json(no_content).encode("utf-8")).hexdigest()
    bundle["bundle_digest"] = hashlib.sha256(canonical_json(bundle).encode("utf-8")).hexdigest()
    bp.write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def mutations() -> list[tuple[str, str, str, str, callable]]:
    def m01(r):
        (r / "AMBP/bundle/packs/01-intent-outcomes.md").unlink()

    def m02(r):
        p = r / "AMBP/bundle/packs/01-intent-outcomes.md"
        p.write_text(p.read_text(encoding="utf-8") + "\ntamper\n", encoding="utf-8")

    def m03(r):
        p = r / "AMBP/bundle/bundle.json"
        b = json.loads(p.read_text(encoding="utf-8"))
        b["bundle_digest"] = "0" * 64
        p.write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m04(r):
        (r / "AMBP/bundle/extra.txt").write_text("unexpected\n", encoding="utf-8")

    def m05(r):
        (r / "AMBP/bundle/discovery.json").unlink()

    def m06(r):
        p = r / "AMBP/bundle/bundle.json"
        b = json.loads(p.read_text(encoding="utf-8"))
        b["scope_state"] = "HOLD"
        p.write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        reseal_bundle(r)

    def m07(r):
        p = r / "AMBP/bundle/dag.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        lines = [ln.replace("WP00\t\t", "WP00\tWP23\t", 1) if ln.startswith("WP00\t") else ln for ln in lines]
        p.write_text("".join(lines), encoding="utf-8")
        reseal_bundle(r)

    def m08(r):
        p = r / "AMBP/bundle/dag.tsv"
        rs(p, "WP01\tWP00\t", "WP01\tWP99\t")
        reseal_bundle(r)

    def m09(r):
        p = r / "AMBP/bundle/dag.tsv"
        lines_filter(p, lambda ln: not ln.startswith("WP23\t"))
        reseal_bundle(r)

    def m10(r):
        p = r / "AMBP/acceptance/cases.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        lines.append(lines[1])
        p.write_text("".join(lines), encoding="utf-8")

    def m11(r):
        lines_filter(r / "AMBP/acceptance/hard-gates.tsv", lambda ln: not ln.startswith("HG15\t"))

    def m12(r):
        lines_filter(r / "AMBP/acceptance/pg-capabilities.tsv", lambda ln: not ln.startswith("PG60\t"))

    def m13(r):
        lines_filter(r / "AMBP/acceptance/cases.tsv", lambda ln: "REQ-APGGE-001" not in ln)

    def m14(r):
        lines_filter(r / "AMBP/acceptance/cases.tsv", lambda ln: not ln.startswith("AC-BENCH-B\t"))

    def m15(r):
        lines_filter(r / "AMBP/acceptance/cases.tsv", lambda ln: not ln.startswith("AC-T24\t"))

    def m16(r):
        lines_filter(r / "AMBP/acceptance/cases.tsv", lambda ln: "\tWP23\t" not in ln)

    def m17(r):
        lines_filter(r / "AMBP/acceptance/cases.tsv", lambda ln: not ln.startswith("AC-PG-ANIMATION\t"))

    def m18(r):
        lines_filter(r / "AMBP/acceptance/historical-tool-index.tsv", lambda ln: not ln.startswith("HIST-305\t"))

    def m19(r):
        p = r / "AMBP/acceptance/toolchain-coverage.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        c = lines[1].rstrip("\n").split("\t")
        c[-2] = ""
        lines[1] = "\t".join(c) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def m20(r):
        rs(r / "AMBP/acceptance/toolchain-coverage.tsv", "Greenware 0.1.5", "Unknown Asset Tool")

    def m21(r):
        lines_filter(r / "AMBP/acceptance/workflow-capabilities.tsv", lambda ln: "\tEDL / dual LOOP\t" not in ln)

    def m22(r):
        lines_filter(r / "AMBP/acceptance/risk-register.tsv", lambda ln: not ln.startswith("CR20\t"))

    def m23(r):
        lines_filter(r / "AMBP/acceptance/oracles.tsv", lambda ln: not ln.startswith("O6\t"))

    def m24(r):
        lines_filter(r / "AMBP/acceptance/owners-raci.tsv", lambda ln: not ln.startswith("Reviewer/FSAR\t"))

    def m25(r):
        p = r / "evidence/source/source-inventory.json"
        inv = json.loads(p.read_text(encoding="utf-8"))
        inv[0]["sha256"] = "0" * 64
        p.write_text(json.dumps(inv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m26(r):
        (r / "AMBP/contracts/evidence.schema.json").unlink()

    def m27(r):
        (r / "AMBP/contracts/game-brief.schema.json").write_text("{broken json", encoding="utf-8")

    def m28(r):
        (r / "AMBP/openspec/changes/build-apgge/specs/apgge/spec.md").unlink()

    def m29(r):
        p = r / "orchestration/goal-card.json"
        g = json.loads(p.read_text(encoding="utf-8"))
        g["canonical_writer"] = "SecondWriter"
        p.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m30(r):
        p = r / "orchestration/lane-matrix.json"
        l = json.loads(p.read_text(encoding="utf-8"))
        l["lanes"].append(dict(l["lanes"][0], lane_id="MAIN"))
        p.write_text(json.dumps(l, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m31(r):
        p = r / "AMBP/MASTER-BLUEPRINT.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nTODO: unresolved scope\n", encoding="utf-8")

    def m32(r):
        p = r / "AMBP/MASTER-BLUEPRINT.md"
        text = p.read_text(encoding="utf-8")
        text = text.replace("STRUCTURAL_PASS_ONLY", "FORMAL_ACCEPTED")
        text = text.replace("host_authenticity_verified=false", "host_authenticity_verified=true")
        p.write_text(text, encoding="utf-8")

    def m33(r):
        (r / "AMBP/r1/SELF-CHECK-REPORT.md").unlink()

    def m34(r):
        (r / ".github/workflows/validate.yml").unlink()

    def m35(r):
        p = r / "AMBP/acceptance/requirements.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        lines.append(lines[1])
        p.write_text("".join(lines), encoding="utf-8")

    def m36(r):
        p = r / "AMBP/acceptance/requirements.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        cols = lines[1].rstrip("\n").split("\t")
        cols[2] += ",I99"
        lines[1] = "\t".join(cols) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def m37(r):
        p = r / "AMBP/acceptance/traceability-matrix.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        lines[1] = lines[1].replace("AC-REQ-001", "AC-DOES-NOT-EXIST")
        p.write_text("".join(lines), encoding="utf-8")

    def m39(r):
        p = r / "AMBP/acceptance/toolchain-coverage.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        cols = lines[1].rstrip("\n").split("\t")
        cols[5] = "SELECTED_QUALIFIED"
        lines[1] = "\t".join(cols) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def m40(r):
        p = r / "AMBP/MASTER-BLUEPRINT.md"
        rs(p, "REQ-APGGE-034", "REQ-APGGE-REMOVED")

    def m42(r):
        p = r / "AMBP/acceptance/toolchain-coverage.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        dup = lines[1].replace("CTL-01", "CTL-01", 1)
        lines.append(dup)
        p.write_text("".join(lines), encoding="utf-8")

    def m43(r):
        p = r / "AMBP/acceptance/requirements.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        cols = lines[1].rstrip("\n").split("\t")
        cols[1] = ""
        lines[1] = "\t".join(cols) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def m38(r):
        rs(r / "DAG.tsv", "R5-01\tR5-00\t", "R5-01\tR5-01\t")

    def m44(r):
        (r / "AMBP/r2/ACCEPTANCE-RECONCILIATION.md").unlink()

    def m45(r):
        rs(r / "orchestration/loop-r2/DAG.tsv", "R2-00\t\t", "R2-00\tR2-08\t")

    def m46(r):
        p = r / "orchestration/loop-r2/harness-contract.json"
        h = json.loads(p.read_text(encoding="utf-8"))
        h["lane_contracts"][1]["write_scope"] = list(h["lane_contracts"][0]["write_scope"])
        p.write_text(json.dumps(h, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m47(r):
        rs(r / "AMBP/r2/pg-status.tsv", "NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY", "CONSUMED", 1)

    def m48(r):
        (r / "sbom.json").unlink()

    def m49(r):
        p = r / "src/games/breakwater/world.ts"
        p.write_text(p.read_text(encoding="utf-8") + "\n// Math.random()\n", encoding="utf-8")

    def m50(r):
        (r / "evidence/loop/r2/product-mutations.json").unlink()

    def m51(r):
        lines_filter(r / "AMBP/acceptance/r5-obligations.tsv", lambda ln: not ln.startswith("R3-F28\t"))

    def m52(r):
        lines_filter(r / "AMBP/acceptance/cases.tsv", lambda ln: not ln.startswith("AC-R3-F28\t"))

    def m53(r):
        lines_filter(r / "AMBP/acceptance/cases.tsv", lambda ln: not ln.startswith("AC-STAGE-FINAL\t"))

    def m54(r):
        p = r / "AMBP/acceptance/stage-convergence.tsv"
        out = []
        for ln in p.read_text(encoding="utf-8").splitlines(True):
            if ln.startswith("M3\t"):
                c = ln.rstrip("\n").split("\t"); c[8] = "false"; ln = "\t".join(c) + "\n"
            out.append(ln)
        p.write_text("".join(out), encoding="utf-8")

    def m55(r):
        p = r / "AMBP/acceptance/stage-convergence.tsv"
        out = []
        for ln in p.read_text(encoding="utf-8").splitlines(True):
            if ln.startswith("FINAL\t"):
                c = ln.rstrip("\n").split("\t"); c[9] = "true"; ln = "\t".join(c) + "\n"
            out.append(ln)
        p.write_text("".join(out), encoding="utf-8")

    def m56(r):
        lines_filter(r / "AMBP/acceptance/stage-convergence.tsv", lambda ln: not ln.startswith("M2\t"))

    def m57(r):
        p = r / "AMBP/acceptance/r5-obligations.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        c = lines[1].rstrip("\n").split("\t"); c[8] = ""; lines[1] = "\t".join(c) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def m58(r):
        p = r / "AMBP/acceptance/toolchain-coverage.tsv"
        out = []
        for ln in p.read_text(encoding="utf-8").splitlines(True):
            if ln.startswith("CTL-05\t"):
                c = ln.rstrip("\n").split("\t"); c[5] = "ACTIVE_CONSUMED"; ln = "\t".join(c) + "\n"
            out.append(ln)
        p.write_text("".join(out), encoding="utf-8")

    def m59(r):
        lines_filter(r / "AMBP/acceptance/trc-ledger.tsv", lambda ln: not ln.startswith("QA-02\t"))

    def m60(r):
        p = r / "AMBP/acceptance/trc-ledger.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        c = lines[1].rstrip("\n").split("\t"); c[5] = ""; lines[1] = "\t".join(c) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def m61(r):
        lines_filter(r / "AMBP/acceptance/r5-gate-reinforcement.tsv", lambda ln: not ln.startswith("HG15\t"))

    def m62(r):
        p = r / "AMBP/acceptance/receipt-contract.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        c = lines[1].rstrip("\n").split("\t"); c[1] = ""; lines[1] = "\t".join(c) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def m63(r):
        p = r / "AMBP/bundle/discovery.json"
        d = json.loads(p.read_text(encoding="utf-8")); d["items"][0]["refs"] = []
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m64(r):
        p = r / "AMBP/bundle/bundle.json"
        b = json.loads(p.read_text(encoding="utf-8")); b["revision"] = "2026.12.23-r1-apgge-ambp"
        p.write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m65(r):
        p = r / "AMBP/bundle/bundle.json"
        b = json.loads(p.read_text(encoding="utf-8")); b["base_ref"] = "none"
        p.write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m66(r):
        (r / "AMBP/r5/OWNER-AUTHORITY-PROMOTION.json").unlink()

    def m67(r):
        p = r / "AMBP/r5/OWNER-AUTHORITY-PROMOTION.json"
        d = json.loads(p.read_text(encoding="utf-8")); d["product_release_authorized"] = True
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m68(r):
        (r / "evidence/loop/r5/generator-parity.json").unlink()

    def m69(r):
        p = r / "evidence/loop/r5/generator-parity.json"
        d = json.loads(p.read_text(encoding="utf-8")); d["verdict"] = "FAIL_CLOSED"
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def m70(r):
        p = r / "AMBP/MASTER-BLUEPRINT.md"
        rs(p, "REQ-APGGE-043", "REQ-APGGE-REMOVED")

    def m71(r):
        p = r / "AMBP/acceptance/r5-gate-reinforcement.tsv"
        lines = p.read_text(encoding="utf-8").splitlines(True)
        c = lines[1].rstrip("\n").split("\t"); c[3] = ""; lines[1] = "\t".join(c) + "\n"
        p.write_text("".join(lines), encoding="utf-8")

    def _jmut(rel, fn):
        def inner(r):
            p = r / rel
            d = json.loads(p.read_text(encoding="utf-8"))
            fn(d)
            p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return inner

    def _unlink(rel):
        def inner(r):
            (r / rel).unlink()
        return inner

    m72 = _unlink("evidence/loop/r5/pg-consumption.json")
    def m73(r):
        p = r / "evidence/loop/r5/pg-consumption.json"
        d = json.loads(p.read_text(encoding="utf-8")); d["entries"][0]["status"] = "NOT_RUN"; d["entries"][0]["runtime_loaded"] = False
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    m74 = _jmut("evidence/loop/r5/benchmark-a.json", lambda d: d.__setitem__("teleport_used", True))
    m75 = _jmut("evidence/loop/r5/benchmark-c.json", lambda d: d.__setitem__("sealed", False))
    def m76(r):
        p = r / "evidence/loop/r5/gpu-profile.json"; d = json.loads(p.read_text(encoding="utf-8")); d["webgl"]["renderer"] = "ANGLE SwiftShader"; p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    m77 = _jmut("evidence/loop/r5/visual-oracle.json", lambda d: d.__setitem__("passed", False))
    m78 = _jmut("evidence/oracle-freeze.json", lambda d: d.__setitem__("status", "NOT_FROZEN"))
    m79 = _jmut("ASSET-MANIFEST.json", lambda d: d.__setitem__("imported_third_party_assets", ["stolen.glb"]))
    def m80(r):
        p = r / "AMBP/acceptance/r5-obligations.tsv"; lines = p.read_text(encoding="utf-8").splitlines(True); c = lines[1].rstrip("\n").split("\t"); c[10] = "OPEN"; lines[1] = "\t".join(c) + "\n"; p.write_text("".join(lines), encoding="utf-8")
    def m81(r):
        p = r / "AMBP/acceptance/optional-external.tsv"; lines = p.read_text(encoding="utf-8").splitlines(True); c = lines[1].rstrip("\n").split("\t"); c[2] = "HOLD"; lines[1] = "\t".join(c) + "\n"; p.write_text("".join(lines), encoding="utf-8")
    m82 = _jmut("evidence/loop/r5/closure/R3-F01.json", lambda d: d.__setitem__("verdict", "FAIL_CLOSED"))
    m83 = _jmut("AMBP/r5/OWNER-AUTHORITY-PROMOTION.json", lambda d: d.__setitem__("host_attestation", True))
    m84 = _jmut("evidence/loop/r5/toolchain-probes.json", lambda d: [e.__setitem__("status", "FAILED") for e in d["entries"] if e.get("id") == "ASSET-BLENDER"])
    m85 = _unlink("evidence/loop/r5/benchmark-b.json")
    m86 = _jmut("evidence/loop/r5/benchmark-a.json", lambda d: d["final_state"].__setitem__("status", "lost"))

    return [
        ("M01", "delete PACK01", "AMBP/bundle/packs/01-intent-outcomes.md", "bundle.file.packs/01-intent-outcomes.md.exists", m01),
        ("M02", "tamper PACK01 bytes without manifest update", "AMBP/bundle/packs/01-intent-outcomes.md", "bundle.file.packs/01-intent-outcomes.md.sha256", m02),
        ("M03", "tamper bundle_digest", "AMBP/bundle/bundle.json", "bundle.bundle_digest", m03),
        ("M04", "add undeclared bundle file", "AMBP/bundle/extra.txt", "bundle.actual_exact", m04),
        ("M05", "delete declared discovery member", "AMBP/bundle/discovery.json", "bundle.file.discovery.json.exists", m05),
        ("M06", "set bundle scope_state HOLD", "AMBP/bundle/bundle.json", "bundle.scope_state", m06),
        ("M07", "introduce bundle DAG cycle", "AMBP/bundle/dag.tsv", "bundle.dag.acyclic", m07),
        ("M08", "introduce dangling bundle DAG dependency", "AMBP/bundle/dag.tsv", "bundle.dag.WP01.dep_exists", m08),
        ("M09", "drop WP23 from bundle DAG", "AMBP/bundle/dag.tsv", "bundle.dag.exact_ids", m09),
        ("M10", "duplicate acceptance case id", "AMBP/acceptance/cases.tsv", "acceptance.cases.unique", m10),
        ("M11", "drop HG15 hard gate", "AMBP/acceptance/hard-gates.tsv", "acceptance.hard_gates.exact", m11),
        ("M12", "drop PG60 capability", "AMBP/acceptance/pg-capabilities.tsv", "acceptance.pg.exact", m12),
        ("M13", "remove requirement coverage cases", "AMBP/acceptance/cases.tsv", "acceptance.requirements.covered_by_cases", m13),
        ("M14", "remove benchmark B case", "AMBP/acceptance/cases.tsv", "acceptance.cases.required_markers", m14),
        ("M15", "remove regression T24 case", "AMBP/acceptance/cases.tsv", "acceptance.cases.required_markers", m15),
        ("M16", "remove WP23 acceptance coverage", "AMBP/acceptance/cases.tsv", "acceptance.workpackages.covered_by_cases", m16),
        ("M17", "remove PG animation exact group case", "AMBP/acceptance/cases.tsv", "acceptance.pg.group_cases_exact.AC-PG-ANIMATION", m17),
        ("M18", "drop historical tool index row", "AMBP/acceptance/historical-tool-index.tsv", "acceptance.historical_tools.coverage", m18),
        ("M19", "blank tool anti-degradation rule", "AMBP/acceptance/toolchain-coverage.tsv", "acceptance.tools.no_empty_guard", m19),
        ("M20", "remove Greenware from named tool coverage", "AMBP/acceptance/toolchain-coverage.tsv", "acceptance.tools.required.greenware", m20),
        ("M21", "remove EDL workflow", "AMBP/acceptance/workflow-capabilities.tsv", "acceptance.workflow.required.edl", m21),
        ("M22", "drop CR20 risk", "AMBP/acceptance/risk-register.tsv", "acceptance.risk.exact", m22),
        ("M23", "drop performance oracle O6", "AMBP/acceptance/oracles.tsv", "acceptance.oracles.exact", m23),
        ("M24", "remove independent reviewer RACI", "AMBP/acceptance/owners-raci.tsv", "acceptance.raci.Reviewer_FSAR", m24),
        ("M25", "tamper source inventory hash", "evidence/source/source-inventory.json", "source.", m25),
        ("M26", "delete evidence contract schema", "AMBP/contracts/evidence.schema.json", "contract.evidence.schema.json.exists", m26),
        ("M27", "corrupt contract JSON", "AMBP/contracts/game-brief.schema.json", "contract.game-brief.schema.json.parse", m27),
        ("M28", "delete OpenSpec spec", "AMBP/openspec/changes/build-apgge/specs/apgge/spec.md", "openspec.specs/apgge/spec.md.exists", m28),
        ("M29", "assign second canonical writer", "orchestration/goal-card.json", "governance.canonical_writer", m29),
        ("M30", "duplicate MAIN writer lane id", "orchestration/lane-matrix.json", "governance.single_main", m30),
        ("M31", "insert TODO placeholder in master", "AMBP/MASTER-BLUEPRINT.md", "no_placeholder.AMBP/MASTER-BLUEPRINT.md.todo:", m31),
        ("M32", "upgrade structural claim to formal acceptance", "AMBP/MASTER-BLUEPRINT.md", "master.token.STRUCTURAL_PASS_ONLY", m32),
        ("M33", "delete r1 self-check report", "AMBP/r1/SELF-CHECK-REPORT.md", "r1.SELF-CHECK-REPORT.md.exists", m33),
        ("M34", "delete CI workflow", ".github/workflows/validate.yml", "ci.workflow.exists", m34),
        ("M35", "duplicate requirement id", "AMBP/acceptance/requirements.tsv", "acceptance.requirements.exact", m35),
        ("M36", "dangling requirement intent reference", "AMBP/acceptance/requirements.tsv", "acceptance.req.REQ-APGGE-001.intent_refs", m36),
        ("M37", "dangling traceability case reference", "AMBP/acceptance/traceability-matrix.tsv", "acceptance.traceability.case_refs", m37),
        ("M38", "self dependency in task DAG", "DAG.tsv", "taskdag.R5-01.dep_exists", m38),
        ("M39", "treat SELECTED as QUALIFIED", "AMBP/acceptance/toolchain-coverage.tsv", "acceptance.tools.no_selected_as_qualified", m39),
        ("M40", "remove REQ-APGGE-034 from master", "AMBP/MASTER-BLUEPRINT.md", "master.req.REQ-APGGE-034", m40),
        ("M42", "duplicate curated tool id", "AMBP/acceptance/toolchain-coverage.tsv", "acceptance.tools.unique", m42),
        ("M43", "blank requirement text", "AMBP/acceptance/requirements.tsv", "acceptance.req.REQ-APGGE-001.fields", m43),
        ("M44", "delete R2 acceptance reconciliation", "AMBP/r2/ACCEPTANCE-RECONCILIATION.md", "loopr2.r2.ACCEPTANCE-RECONCILIATION.md.exists", m44),
        ("M45", "introduce loop-r2 DAG cycle", "orchestration/loop-r2/DAG.tsv", "loopr2.dag.acyclic", m45),
        ("M46", "duplicate loop-r2 lane write scope", "orchestration/loop-r2/harness-contract.json", "loopr2.harness.disjoint", m46),
        ("M47", "claim PG consumption without evidence", "AMBP/r2/pg-status.tsv", "loopr2.pg-status.tsv.unconsumed", m47),
        ("M48", "delete SBOM artifact", "sbom.json", "loopr2.deliverable.sbom.json.exists", m48),
        ("M49", "inject Math.random into deterministic game world", "src/games/breakwater/world.ts", "loopr2.determinism.src/games/breakwater/world.ts", m49),
        ("M50", "delete product mutation evidence", "evidence/loop/r2/product-mutations.json", "loopr2.product_mutations.exists", m50),
        ("M51", "delete final R5 closure obligation", "AMBP/acceptance/r5-obligations.tsv", "r5.obligations.exact", m51),
        ("M52", "delete final R3 finding acceptance case", "AMBP/acceptance/cases.tsv", "acceptance.cases.required_markers", m52),
        ("M53", "delete final full-scope case", "AMBP/acceptance/cases.tsv", "acceptance.cases.required_markers", m53),
        ("M54", "weaken stage full_scope_required", "AMBP/acceptance/stage-convergence.tsv", "r5.stages.full_scope", m54),
        ("M55", "allow partial scope in final stage", "AMBP/acceptance/stage-convergence.tsv", "r5.stages.full_scope", m55),
        ("M56", "drop middle stage M2", "AMBP/acceptance/stage-convergence.tsv", "r5.stages.exact", m56),
        ("M57", "blank R5 closure obligation evidence", "AMBP/acceptance/r5-obligations.tsv", "r5.obligations.fields", m57),
        ("M58", "inject forbidden tool state", "AMBP/acceptance/toolchain-coverage.tsv", "acceptance.tools.r5_states", m58),
        ("M59", "delete per-tool TRC row", "AMBP/acceptance/trc-ledger.tsv", "r5.trc.exact", m59),
        ("M60", "blank TRC rollback", "AMBP/acceptance/trc-ledger.tsv", "r5.trc.fields", m60),
        ("M61", "drop HG15 reinforcement", "AMBP/acceptance/r5-gate-reinforcement.tsv", "r5.gate_reinforcement.exact", m61),
        ("M62", "blank receipt required fields", "AMBP/acceptance/receipt-contract.tsv", "r5.receipt_contract.fields", m62),
        ("M63", "empty discovery source refs", "AMBP/bundle/discovery.json", "r5.discovery.refs", m63),
        ("M64", "revert bundle revision to r1", "AMBP/bundle/bundle.json", "r5.bundle.revision", m64),
        ("M65", "change bundle base_ref", "AMBP/bundle/bundle.json", "r5.bundle.base_ref", m65),
        ("M66", "delete R5 promotion authorization", "AMBP/r5/OWNER-AUTHORITY-PROMOTION.json", "r5.promotion.exists", m66),
        ("M67", "promote without product release boundary", "AMBP/r5/OWNER-AUTHORITY-PROMOTION.json", "r5.promotion.boundary", m67),
        ("M68", "delete generator parity evidence", "evidence/loop/r5/generator-parity.json", "r5.generator_parity.exists", m68),
        ("M69", "set generator parity verdict fail", "evidence/loop/r5/generator-parity.json", "r5.parity.verdict", m69),
        ("M70", "remove REQ-APGGE-043 from master", "AMBP/MASTER-BLUEPRINT.md", "master.req.REQ-APGGE-043", m70),
        ("M71", "blank HG reinforcement fail-closed rule", "AMBP/acceptance/r5-gate-reinforcement.tsv", "r5.gate_reinforcement.fields", m71),
        ("M72", "delete PG consumption evidence", "evidence/loop/r5/pg-consumption.json", "r5.evidence.pg_consumption.exists", m72),
        ("M73", "mark consumed PG entry as NOT_RUN", "evidence/loop/r5/pg-consumption.json", "r5.pg.entries_fields", m73),
        ("M74", "claim teleport used in benchmark A", "evidence/loop/r5/benchmark-a.json", "r5.benchmark_a.real_input", m74),
        ("M75", "mark benchmark C unsealed", "evidence/loop/r5/benchmark-c.json", "r5.benchmark_c.status", m75),
        ("M76", "forge GPU renderer as SwiftShader", "evidence/loop/r5/gpu-profile.json", "r5.gpu.hardware", m76),
        ("M77", "mark visual oracle failed", "evidence/loop/r5/visual-oracle.json", "r5.visual_oracle.status", m77),
        ("M78", "revert R5 oracle freeze status", "evidence/oracle-freeze.json", "r5.freeze.status", m78),
        ("M79", "claim imported third-party asset", "ASSET-MANIFEST.json", "r5.manifest.imported_empty", m79),
        ("M80", "reopen R5 closure obligation", "AMBP/acceptance/r5-obligations.tsv", "r5.obligations.fields", m80),
        ("M81", "classify optional external as HOLD", "AMBP/acceptance/optional-external.tsv", "r5.optional_external.rows", m81),
        ("M82", "mark R5 closure receipt failed", "evidence/loop/r5/closure/R3-F01.json", "r5.closure.R3-F01.fields", m82),
        ("M83", "claim host attestation in R5 promotion", "AMBP/r5/OWNER-AUTHORITY-PROMOTION.json", "r5.promotion.boundary", m83),
        ("M84", "fail Blender toolchain probe", "evidence/loop/r5/toolchain-probes.json", "r5.toolchain.ASSET-BLENDER", m84),
        ("M85", "delete Benchmark B evidence", "evidence/loop/r5/benchmark-b.json", "r5.evidence.benchmark_b.exists", m85),
        ("M86", "lose Benchmark A journey win", "evidence/loop/r5/benchmark-a.json", "r5.benchmark_a.win", m86),
    ]


def copy_repo(root: Path, dst: Path) -> None:
    def ignore(dirpath, names):
        ignored = {".git", "__pycache__", ".pytest_cache", "node_modules", ".vite", "dist", "deliverables", "screenshots"}
        return [n for n in names if n in ignored or n.startswith(".product-mut-") or n.startswith("apgge-")]

    shutil.copytree(root, dst, ignore=ignore)


def run_validator(root: Path) -> tuple[int, dict, str]:
    out = root / "evidence" / "loop" / "mutation-check.json"
    if out.exists():
        out.unlink()
    proc = subprocess.run(
        [sys.executable, "-B", str(root / "scripts" / "verify_ambp.py"), "--root", str(root), "--out", str(out)],
        cwd=str(root), text=True, capture_output=True, timeout=60,
    )
    data = {}
    if out.is_file():
        try:
            data = json.loads(out.read_text(encoding="utf-8"))
        except Exception:
            data = {}
    log = (proc.stdout or "") + "\n" + (proc.stderr or "")
    return proc.returncode, data, log


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, default=Path("evidence/loop/mutations.json"))
    args = ap.parse_args()
    root = args.root.resolve()

    # Positive baseline in an isolated copy.
    with tempfile.TemporaryDirectory(prefix="apgge-positive-") as td:
        base = Path(td) / "repo"
        copy_repo(root, base)
        rc, data, log = run_validator(base)
        positive = {
            "exit": rc,
            "verdict": data.get("verdict"),
            "errors": data.get("errors", []),
            "passed": rc == 0 and data.get("verdict") == "STRUCTURAL_PASS_ONLY",
        }

    records = []
    for mid, name, target_rel, expected, fn in mutations():
        with tempfile.TemporaryDirectory(prefix=f"apgge-{mid}-") as td:
            temp = Path(td) / "repo"
            copy_repo(root, temp)
            target = temp / target_rel
            before = sha(target)
            mutation_error = None
            try:
                fn(temp)
            except Exception as exc:
                mutation_error = repr(exc)
            after = sha(target)
            if mutation_error:
                records.append({
                    "mutation_id": mid, "name": name, "target": target_rel,
                    "before_sha256": before, "after_sha256": after,
                    "expected_reason": expected, "observed_exit": None,
                    "observed_errors": [mutation_error], "rejected": False,
                    "passed_reason": False,
                })
                continue
            rc, data, log = run_validator(temp)
            errors = data.get("errors", [])
            joined = " | ".join(errors)
            reason_match = expected in joined
            rejected = rc != 0 and data.get("verdict") == "FAIL_CLOSED"
            records.append({
                "mutation_id": mid, "name": name, "target": target_rel,
                "before_sha256": before, "after_sha256": after,
                "expected_reason": expected, "observed_exit": rc,
                "observed_errors": errors[:8],
                "observed_reason_match": reason_match,
                "rejected": rejected,
                "passed_reason": rejected and reason_match,
            })

    passed = sum(1 for r in records if r["passed_reason"])
    summary = {
        "schema_version": 1,
        "verdict": "STRUCTURAL_PASS_ONLY" if positive["passed"] and passed == len(records) else "FAIL_CLOSED",
        "can_accept_mission": False,
        "host_authenticity_verified": False,
        "evidence_environment": "TEST_ENV_ONLY",
        "positive_baseline": positive,
        "total_mutations": len(records),
        "mutations_rejected_with_expected_reason": passed,
        "unexpected_pass": [r["mutation_id"] for r in records if not r["rejected"]],
        "reason_mismatch": [r["mutation_id"] for r in records if r["rejected"] and not r["passed_reason"]],
        "mutations": records,
    }
    out = args.out if args.out.is_absolute() else root / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("verdict", "total_mutations", "mutations_rejected_with_expected_reason", "unexpected_pass", "reason_mismatch")}, ensure_ascii=False))
    return 0 if summary["verdict"] == "STRUCTURAL_PASS_ONLY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
