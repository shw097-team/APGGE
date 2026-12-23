#!/usr/bin/env python3
"""Product-layer mutation suite: mutate source in temp copies and require unit-test failure.

This is separate from test_mutations.py (AMBP structural verifier mutations).
It never modifies the source worktree.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def copy_project(dst: Path) -> None:
    for folder in ("src", "tests"):
        shutil.copytree(ROOT / folder, dst / folder)
    for name in ("package.json", "vitest.config.ts", "tsconfig.json"):
        shutil.copy2(ROOT / name, dst / name)
    # The PG runtime test reads the canonical 60-row capability table.
    (dst / "AMBP" / "acceptance").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "AMBP" / "acceptance" / "pg-capabilities.tsv", dst / "AMBP" / "acceptance" / "pg-capabilities.tsv")


def run_unit(dst: Path) -> tuple[int, str]:
    node = shutil.which("node")
    if not node:
        raise RuntimeError("node executable not found")
    vitest = ROOT / "node_modules" / "vitest" / "vitest.mjs"
    if not vitest.is_file():
        raise RuntimeError("node_modules/vitest missing; run npm ci before product mutations")
    proc = subprocess.run(
        [node, str(vitest), "run", "--config", str(dst / "vitest.config.ts")],
        cwd=str(dst), text=True, capture_output=True, timeout=120,
        env={**os.environ, "CI": "1"},
    )
    return proc.returncode, (proc.stdout or "") + "\n" + (proc.stderr or "")


def mutations() -> list[tuple[str, str, str, str, str, str]]:
    return [
        (
            "P01",
            "remove Breakwater cell guard",
            "src/games/breakwater/state.ts",
            "        state.cells <= 0 ||\n",
            "        false ||\n",
            "does not repair without a cell",
        ),
        (
            "P02",
            "weaken Windforge energy integer validation",
            "src/games/windforge/state.ts",
            "    !Number.isInteger(candidate.energy) ||\n",
            "    false ||\n",
            "rejects semantically invalid save payloads fail-closed",
        ),
        (
            "P03",
            "duplicate PG59 instead of PG60",
            "src/engine/recipes.ts",
            '    "PG60",\n',
            '    "PG59",\n',
            "contains exactly PG01..PG60",
        ),
        (
            "P04",
            "remove Breakwater collected-cell event provenance check",
            "src/games/breakwater/state.ts",
            "    !eventProvenanceConsistent ||\n",
            "    false ||\n",
            "tracks exact collected-cell provenance",
        ),
        (
            "P05",
            "remove Holdout adjacent-move guard",
            "src/games/holdout/state.ts",
            "  if (manhattan(state.player, destination) !== 1) return state;\n",
            "  if (false) return state;\n",
            "rejects non-adjacent move and allows adjacent move",
        ),
        (
            "P06",
            "duplicate PG60 instead of PG59 in runtime library",
            "src/engine/pg-runtime.ts",
            '  "PG59",\n  "PG60"\n',
            '  "PG60",\n  "PG60"\n',
            "PG01..PG60",
        ),
        (
            "P07",
            "remove sealed holdout non-adjacent move guard",
            "src/games/sealed/state.ts",
            "    if (Math.abs(action.dx) + Math.abs(action.dy) !== 1) return state;\n",
            "    if (false) return state;\n",
            "rejects illegal move",
        ),
        (
            "P08",
            "inject nondeterministic Math.random into engine audio",
            "src/engine/audio.ts",
            "export type AmbientMode = \"harbor\" | \"desert\" | \"vault\";\n",
            "export type AmbientMode = \"harbor\" | \"desert\" | \"vault\";\nconst _nondeterministic = Math.random();\n",
            "runtime code must be seeded/deterministic",
        ),
    ]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, default=Path("evidence/loop/r5/product-mutations.json"))
    args = ap.parse_args()
    root = args.root.resolve()

    with tempfile.TemporaryDirectory(prefix="apgge-product-mut-positive-", dir=str(ROOT)) as td:
        base = Path(td)
        copy_project(base)
        rc, log = run_unit(base)
        positive = {"exit": rc, "passed": rc == 0}

    records = []
    for mid, name, rel, anchor, replacement, expected_hint in mutations():
        with tempfile.TemporaryDirectory(prefix=f"apgge-product-mut-{mid}-", dir=str(ROOT)) as td:
            temp = Path(td)
            copy_project(temp)
            target = temp / rel
            before = target.read_text(encoding="utf-8")
            mutation_error = None
            try:
                if anchor not in before:
                    raise RuntimeError(f"mutation anchor not found in {rel}")
                target.write_text(before.replace(anchor, replacement, 1), encoding="utf-8")
            except Exception as exc:
                mutation_error = repr(exc)
            if mutation_error:
                records.append({
                    "mutation_id": mid, "name": name, "target": rel,
                    "expected_failure_hint": expected_hint, "observed_exit": None,
                    "rejected": False, "passed_reason": False, "error": mutation_error,
                })
                continue
            rc, log = run_unit(temp)
            rejected = rc != 0
            reason_match = expected_hint in log
            records.append({
                "mutation_id": mid, "name": name, "target": rel,
                "expected_failure_hint": expected_hint, "observed_exit": rc,
                "rejected": rejected, "passed_reason": rejected and reason_match,
            })

    passed = sum(1 for r in records if r["passed_reason"])
    summary = {
        "schema_version": 1,
        "verdict": "PRODUCT_MUTATIONS_REJECTED_LOCAL" if positive["passed"] and passed == len(records) else "FAIL_CLOSED",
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
    return 0 if summary["verdict"] == "PRODUCT_MUTATIONS_REJECTED_LOCAL" else 1


if __name__ == "__main__":
    raise SystemExit(main())
