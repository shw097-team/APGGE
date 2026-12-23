#!/usr/bin/env python3
"""Custodian helper for Benchmark C local fixture (no secrets in repo).

The custodian key and plaintext task spec MUST live outside the candidate
repository and be supplied via --key-file/--spec-file or the environment
variables APGGE_CUSTODIAN_KEY_FILE / APGGE_CUSTODIAN_SPEC_FILE. This removes
the R5 tracked-key and hardcoded-spec leak.

The revealed fixture in benchmarks/sealed-holdout/ is historical local-simulation
evidence only; it is not an externally sealed/unseen acceptance claim.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import secrets
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "benchmarks/sealed-holdout"
R6 = ROOT / "evidence/loop/r6"


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes().replace(b"\r\n", b"\n"))


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def external_path(value: str | None, env_name: str, label: str) -> Path:
    raw = value or os.environ.get(env_name)
    if not raw:
        raise SystemExit(f"{label} required outside repo: pass --{label} or set {env_name}")
    path = Path(raw).resolve()
    try:
        path.relative_to(ROOT.resolve())
    except ValueError:
        return path
    raise SystemExit(f"{label} must be outside the candidate repository: {path}")


def load_external_spec(path: Path) -> dict:
    if not path.is_file():
        raise SystemExit("custodian spec file not found")
    spec = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(spec, dict) or not spec.get("game_id") or "seed" not in spec:
        raise SystemExit("custodian spec file is malformed")
    return spec


def keystream(key: bytes, length: int) -> bytes:
    out = bytearray()
    ctr = 0
    while len(out) < length:
        out.extend(hashlib.sha256(key + ctr.to_bytes(4, "big")).digest())
        ctr += 1
    return bytes(out[:length])


def xor(data: bytes, key: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, keystream(key, len(data))))


def freeze(spec_path: Path, key_path: Path) -> int:
    BENCH.mkdir(parents=True, exist_ok=True)
    spec = load_external_spec(spec_path)
    payload = json.dumps(spec, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    key = secrets.token_bytes(32)
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.write_text(key.hex() + "\n", encoding="utf-8")
    try:
        key_path.chmod(0o600)
    except OSError:
        pass
    enc = xor(payload, key)
    (BENCH / "payload.enc").write_bytes(enc)
    freeze_obj = {
        "schema_version": 1,
        "kind": "APGGE_R6_BENCHMARK_C_FREEZE",
        "frozen_at": now(),
        "frozen_before_reveal": True,
        "frozen_before_candidate_game_implementation": False,
        "sealed_payload_sha256": sha_bytes(payload),
        "encrypted_payload_sha256": sha_bytes(enc),
        "key_commitment_sha256": sha_bytes(key),
        "capability_set_digest": sha_file(ROOT / "AMBP/acceptance/pg-capabilities.tsv"),
        "recipe_catalog_digest": sha_file(ROOT / "src/engine/recipes.ts"),
        "rubric_thresholds_digest": sha_bytes(json.dumps(spec["rubric_thresholds"], sort_keys=True, separators=(",", ":")).encode()),
        "oracle_freeze_digest": sha_file(R6 / "target-oracle.json"),
        "custodian_mode": "EXTERNAL_CUSTODIAN_LOCAL_SIMULATION_ONLY",
        "revealed": False,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_SIMULATION_NOT_SEALED_ACCEPTANCE",
    }
    (BENCH / "freeze.json").write_text(json.dumps(freeze_obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "mode": "freeze", "sealed_payload_sha256": freeze_obj["sealed_payload_sha256"], "key_outside_repo": True}, ensure_ascii=False))
    return 0


def reveal(key_path: Path) -> int:
    fz = json.loads((BENCH / "freeze.json").read_text(encoding="utf-8"))
    key_text = key_path.read_text(encoding="utf-8").strip()
    key = bytes.fromhex(key_text)
    if sha_bytes(key) != fz["key_commitment_sha256"]:
        raise SystemExit("custodian key commitment mismatch")
    enc = (BENCH / "payload.enc").read_bytes()
    if sha_bytes(enc) != fz["encrypted_payload_sha256"]:
        raise SystemExit("sealed payload tampered")
    payload = xor(enc, key)
    if sha_bytes(payload) != fz["sealed_payload_sha256"]:
        raise SystemExit("revealed payload commitment mismatch")
    spec = json.loads(payload.decode("utf-8"))
    if sha_file(ROOT / "AMBP/acceptance/pg-capabilities.tsv") != fz["capability_set_digest"]:
        raise SystemExit("capability set drifted since freeze")
    if sha_file(ROOT / "src/engine/recipes.ts") != fz["recipe_catalog_digest"]:
        raise SystemExit("recipe catalog drifted since freeze")
    (BENCH / "revealed-spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    receipt = {
        "schema_version": 1,
        "kind": "APGGE_R6_BENCHMARK_C_REVEAL_RECEIPT",
        "revealed_at": now(),
        "freeze_sha256": sha_file(BENCH / "freeze.json"),
        "payload_sha256": fz["sealed_payload_sha256"],
        "verified_commitments": [
            "sealed_payload_sha256",
            "encrypted_payload_sha256",
            "key_commitment_sha256",
            "capability_set_digest",
            "recipe_catalog_digest",
        ],
        "game_id": spec["game_id"],
        "seed": spec["seed"],
        "status": "REVEALED_AFTER_COMMITMENT_VERIFIED_LOCAL_SIMULATION",
        "claim_scope": "TEST_ENV_ONLY_LOCAL_SIMULATION_NOT_SEALED_ACCEPTANCE",
    }
    (BENCH / "reveal-receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "mode": "reveal", "game_id": spec["game_id"], "seed": spec["seed"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["freeze", "reveal"])
    ap.add_argument("--spec-file", default=None)
    ap.add_argument("--key-file", default=None)
    args = ap.parse_args()
    key_file = external_path(args.key_file, "APGGE_CUSTODIAN_KEY_FILE", "key-file")
    if args.mode == "freeze":
        spec_file = external_path(args.spec_file, "APGGE_CUSTODIAN_SPEC_FILE", "spec-file")
        raise SystemExit(freeze(spec_file, key_file))
    raise SystemExit(reveal(key_file))
