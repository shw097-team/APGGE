#!/usr/bin/env python3
"""Run the R6 Benchmark B Godot legacy-parity harness for both art profiles."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R6 = ROOT / "evidence/loop/r6"
GODOT = Path(
    os.environ.get(
        "APGGE_GODOT_BIN",
        r"C:\Projects\Agent_Workspace\CNPGP_Workspace\.toolchain\installed\cn-tl-godot-editor\4.8-stable\Godot_v4.8-stable_win64_console.exe",
    )
)


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_summary(stdout: str) -> dict:
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    for line in reversed(lines):
        if line.startswith("{"):
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if obj.get("kind") == "APGGE_R6_BENCHMARK_B_LEGACY_TESTS":
                return obj
    raise ValueError("legacy harness JSON summary not found")


def main() -> int:
    R6.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="apgge-godot-user-") as user_tmp:
        user_dir = Path(user_tmp)
        version_proc = subprocess.run([str(GODOT), "--version"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
        version = (version_proc.stdout or "").strip()
        profile_runs = []
        all_ok = version_proc.returncode == 0 and "4.8" in version
        for profile in ("painted-frontier", "inked-myth"):
            env = dict(os.environ)
            env["APPDATA"] = str(user_dir)
            env["WINDFORGE_ART_PROFILE"] = profile
            cmd = [str(GODOT), "--headless", "--path", "benches/windforge-godot", "--script", "res://tests/run_legacy_headless.gd"]
            proc = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
            try:
                summary = parse_summary(proc.stdout or "")
                parse_error = ""
            except Exception as exc:  # noqa: BLE001
                summary = {}
                parse_error = str(exc)
            boot = next((c for c in summary.get("checks", []) if c.get("id") == "BOOT-LEGACY-SCENE"), {})
            boot_ok = bool(boot.get("passed")) and (boot.get("detail") or {}).get("art_profile") == profile
            run_ok = (
                proc.returncode == 0
                and not parse_error
                and summary.get("all_passed") is True
                and summary.get("legacy_cases_total") == 40
                and summary.get("legacy_cases_passed") == 40
                and summary.get("scene_checks_passed") == 1
                and summary.get("total") == 41
                and boot_ok
            )
            all_ok = all_ok and run_ok
            profile_runs.append({
                "profile": profile,
                "command": " ".join(cmd),
                "exit_code": proc.returncode,
                "stdout_sha256": sha_bytes((proc.stdout or "").encode("utf-8")),
                "stderr_sha256": sha_bytes((proc.stderr or "").encode("utf-8")),
                "stderr_tail": (proc.stderr or "")[-400:],
                "summary": summary,
                "parse_error": parse_error,
                "scene_boot_profile": (boot.get("detail") or {}).get("art_profile"),
                "scene_boot_ok": boot_ok,
                "run_ok": run_ok,
            })
            (R6 / f"benchmark-b-legacy-{profile}.txt").write_text((proc.stdout or "") + "\n" + (proc.stderr or ""), encoding="utf-8")

    first = profile_runs[0]["summary"] if profile_runs else {}
    report = {
        "schema_version": 1,
        "kind": "APGGE_R6_BENCHMARK_B_LEGACY_PARITY",
        "loop_revision": "APGGE-LOOP-R6-FULLSTACK-AUDIT-REMEDIATION",
        "status": "PASS_LOCAL" if all_ok else "FAIL_CLOSED",
        "legacy_parity_established": all_ok,
        "contract": "CNPGP_Workspace/games/windforge-expedition/contracts/gameplay-cases.json",
        "contract_sha256": sha_bytes((ROOT / "benches/windforge-godot/tests/run_legacy_headless.gd").read_bytes().replace(b"\r\n", b"\n")),
        "godot_binary": str(GODOT),
        "tool_version": version,
        "profiles_verified": [p["profile"] for p in profile_runs if p["run_ok"]],
        "legacy_cases_total": first.get("legacy_cases_total"),
        "legacy_cases_passed": first.get("legacy_cases_passed"),
        "scene_checks_passed": first.get("scene_checks_passed"),
        "total": first.get("total"),
        "passed": first.get("passed"),
        "all_passed": all_ok,
        "checks": first.get("checks", []),
        "profile_runs": profile_runs,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_RUNTIME_STRUCTURAL",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "remaining_external": "Owner/visual reviewer still needs old/new paired art acceptance for painted-frontier and inked-myth; no external independent evaluation claimed.",
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
    }
    (R6 / "benchmark-b-legacy.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("status", "legacy_parity_established", "legacy_cases_total", "legacy_cases_passed", "scene_checks_passed", "profiles_verified", "tool_version")}, ensure_ascii=False))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
