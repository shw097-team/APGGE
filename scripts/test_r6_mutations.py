#!/usr/bin/env python3
"""R6 destructive mutations: prove verify_r6 rejects tampered evidence."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORE = {".git", "node_modules", "dist", "deliverables", "screenshots", "__pycache__", ".vite", ".pytest_cache"}


def copy_repo(dst: Path) -> None:
    shutil.copytree(ROOT, dst, ignore=lambda _d, names: [n for n in names if n in IGNORE])


def jmut(r: Path, rel: str, fn) -> None:
    p = r / rel
    d = json.loads(p.read_text(encoding="utf-8"))
    fn(d)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("evidence/loop/r6/r6-mutations.json"))
    args = ap.parse_args()
    cases = [
        ("R6M01", "claim independent visual acceptance", "evidence/loop/r6/visual-oracle.json", lambda r: jmut(r, "evidence/loop/r6/visual-oracle.json", lambda d: d.__setitem__("independent_visual_acceptance", True)), "r6.visual.no_independent_claim"),
        ("R6M02", "downgrade PG world to 40 objects", "evidence/loop/r6/pg-consumption.json", lambda r: jmut(r, "evidence/loop/r6/pg-consumption.json", lambda d: d.__setitem__("runtime_world_objects", 40)), "r6.pg.counts"),
        ("R6M03", "change candidate capture bytes without rehash", "evidence/loop/r6/candidate-captures/01-menu.png", lambda r: (r / "evidence/loop/r6/candidate-captures/01-menu.png").write_bytes(b"NOT_A_PNG"), "r6.visual.candidate_entries"),
        ("R6M04", "reintroduce benchmark-C custodian key in tree", "benchmarks/sealed-holdout/custodian/key.txt", lambda r: ((r / "benchmarks/sealed-holdout/custodian").mkdir(parents=True, exist_ok=True), (r / "benchmarks/sealed-holdout/custodian/key.txt").write_text("0" * 64 + "\n", encoding="utf-8")), "r6.benchmark_c.key_absent"),
        ("R6M05", "claim Benchmark C sealed=true", "evidence/loop/r6/benchmark-c-audit.json", lambda r: jmut(r, "evidence/loop/r6/benchmark-c-audit.json", lambda d: d.__setitem__("sealed", True)), "r6.benchmark_c.honest"),
        ("R6M06", "reduce product mutations to 7", "evidence/loop/r6/product-mutations.json", lambda r: jmut(r, "evidence/loop/r6/product-mutations.json", lambda d: d.__setitem__("total_mutations", 7)), "r6.mutations.product"),
        ("R6M07", "forge screenshot hash in GPU profile", "evidence/loop/r6/gpu-profile.json", lambda r: jmut(r, "evidence/loop/r6/gpu-profile.json", lambda d: d["screenshots"][0].__setitem__("sha256", "0" * 64)), "r6.gpu.shots_hash"),
        ("R6M08", "reduce Benchmark B legacy cases to 39", "evidence/loop/r6/benchmark-b-legacy.json", lambda r: jmut(r, "evidence/loop/r6/benchmark-b-legacy.json", lambda d: d.__setitem__("legacy_cases_passed", 39)), "r6.benchmark_b.legacy_parity"),
    ]
    records = []
    with tempfile.TemporaryDirectory(prefix="apgge-r6-positive-") as td:
        base = Path(td) / "repo"
        copy_repo(base)
        out = Path(td) / "positive.json"
        proc = subprocess.run([sys.executable, "-B", str(base / "scripts/verify_r6.py"), "--root", str(base), "--out", str(out)], capture_output=True, text=True)
        positive = {"exit": proc.returncode, "passed": proc.returncode == 0}
    for mid, name, target, fn, expected in cases:
        with tempfile.TemporaryDirectory(prefix=f"apgge-r6-{mid}-") as td:
            temp = Path(td) / "repo"
            copy_repo(temp)
            fn(temp)
            out = Path(td) / "verify.json"
            proc = subprocess.run([sys.executable, "-B", str(temp / "scripts/verify_r6.py"), "--root", str(temp), "--out", str(out)], capture_output=True, text=True)
            errs = []
            if out.is_file():
                errs = json.loads(out.read_text(encoding="utf-8")).get("errors", [])
            rejected = proc.returncode != 0
            records.append({
                "mutation_id": mid,
                "name": name,
                "target": target,
                "expected_reason": expected,
                "observed_exit": proc.returncode,
                "rejected": rejected,
                "passed_reason": any(expected in e for e in errs),
                "errors_excerpt": errs[:3],
            })
    passed = sum(1 for r in records if r["passed_reason"])
    summary = {
        "schema_version": 1,
        "verdict": "R6_MUTATIONS_REJECTED_LOCAL" if positive["passed"] and passed == len(records) else "FAIL_CLOSED",
        "positive_baseline": positive,
        "total_mutations": len(records),
        "mutations_rejected_with_expected_reason": passed,
        "mutations": records,
        "claim_scope": "TEST_ENV_ONLY",
    }
    out = args.out if args.out.is_absolute() else ROOT / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("verdict", "total_mutations", "mutations_rejected_with_expected_reason")}, ensure_ascii=False))
    return 0 if summary["verdict"] == "R6_MUTATIONS_REJECTED_LOCAL" else 1


if __name__ == "__main__":
    raise SystemExit(main())
