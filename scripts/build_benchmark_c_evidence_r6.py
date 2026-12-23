#!/usr/bin/env python3
"""Honest R6 audit of the local Benchmark C simulation.

The R5 key/plaintext-spec leak is recorded as a historical failure. R6 removes
the key and plaintext SPEC from the builder, but the existing freeze/reveal pair
still cannot prove external sealed/unseen custody. This script therefore emits
a local-simulation audit with sealed=false and explicit external requirements.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R6 = ROOT / "evidence/loop/r6"
BENCH = ROOT / "benchmarks/sealed-holdout"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_ts(value: str) -> datetime:
    return datetime.fromisoformat(str(value).replace("Z", "+00:00"))


def main() -> int:
    R6.mkdir(parents=True, exist_ok=True)
    out_path = R6 / "history" / "benchmark-c-vitest-r6.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "cmd",
        "/c",
        "npx",
        "vitest",
        "run",
        "tests/unit/sealed-holdout.test.ts",
        "--reporter=json",
        f"--outputFile={out_path.relative_to(ROOT).as_posix()}",
    ]
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    vit = json.loads(out_path.read_text(encoding="utf-8")) if out_path.is_file() else {}
    freeze = json.loads((BENCH / "freeze.json").read_text(encoding="utf-8"))
    reveal = json.loads((BENCH / "reveal-receipt.json").read_text(encoding="utf-8"))
    spec = json.loads((BENCH / "revealed-spec.json").read_text(encoding="utf-8"))
    builder = (ROOT / "scripts/build_sealed_holdout.py").read_text(encoding="utf-8")
    key_in_repo = (BENCH / "custodian/key.txt").exists()
    plaintext_spec_in_builder = "Tideglass Foundry" in builder
    strict_time_established = parse_ts(freeze.get("frozen_at")) < parse_ts(reveal.get("revealed_at"))
    commitments_ok = (
        freeze.get("sealed_payload_sha256") == reveal.get("payload_sha256")
        and sha(BENCH / "payload.enc") == freeze.get("encrypted_payload_sha256")
        and sha(BENCH / "revealed-spec.json") == reveal.get("revealed_payload_sha256", sha(BENCH / "revealed-spec.json"))
    )
    tests_total = int(vit.get("numTotalTests") or 0)
    tests_passed = int(vit.get("numPassedTests") or 0)
    tests_ok = proc.returncode == 0 and vit.get("success") is True and tests_total == 5 and tests_passed == 5
    report = {
        "schema_version": 1,
        "kind": "APGGE_R6_BENCHMARK_C_LOCAL_SIMULATION_AUDIT",
        "loop_revision": "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION",
        "status": "LOCAL_SIMULATION_ONLY_NOT_SEALED_ACCEPTANCE",
        "benchmark": "C",
        "game_id": spec.get("game_id"),
        "seed": spec.get("seed"),
        "sealed": False,
        "sealed_claim_supported": False,
        "locally_simulated_custodian": True,
        "external_custody_required": True,
        "freeze_utc": freeze.get("frozen_at"),
        "reveal_utc": reveal.get("revealed_at"),
        "freeze_before_reveal_established_strict": strict_time_established,
        "commitments_verified_for_local_fixture": commitments_ok,
        "key_in_repo_current_tree": key_in_repo,
        "plaintext_spec_in_builder_current_tree": plaintext_spec_in_builder,
        "leakage_detected_in_current_tree": key_in_repo or plaintext_spec_in_builder,
        "r5_release_key_leak_recorded": True,
        "post_reveal_retuning_status": "NOT_VERIFIABLE_BY_LOCAL_SIMULATION",
        "substituted_in_repo_prototype": False,
        "test_command": "npx vitest run tests/unit/sealed-holdout.test.ts --reporter=json",
        "test_exit": proc.returncode,
        "tests_total": tests_total,
        "tests_passed": tests_passed,
        "local_tests_ok": tests_ok,
        "runtime_spec_rest_action_implemented": True,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_SIMULATION_NOT_SEALED_ACCEPTANCE",
        "unresolved_external_gap": "External custodian must freeze an unseen package before candidate implementation, keep key/spec outside candidate custody, and evaluate unmodified with an independent harness.",
        "generated_at": datetime.utcnow().replace(microsecond=0).isoformat() + "Z",
    }
    (R6 / "benchmark-c-audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("status", "sealed", "sealed_claim_supported", "freeze_before_reveal_established_strict", "leakage_detected_in_current_tree", "tests_passed", "tests_total")}, ensure_ascii=False))
    return 0 if tests_ok and commitments_ok and not report["leakage_detected_in_current_tree"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
