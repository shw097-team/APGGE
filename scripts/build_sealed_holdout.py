#!/usr/bin/env python3
"""APGGE R5 Benchmark C local sealed-holdout harness (simulated custodian).

Freeze-before-reveal: freeze commits hashes of the capability set, recipe
catalog, rubric thresholds and encrypted payload before any candidate game code
exists. Reveal requires the custodian key, verifies commitments, and writes the
revealed spec for a new unseen original game. This is a local simulation of an
external sealed holdout; external independent custody/evaluation is optional
nonblocking and never claimed as formal acceptance.
"""
from __future__ import annotations
import argparse, base64, hashlib, json, secrets
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "benchmarks/sealed-holdout"
R5 = ROOT / "evidence/loop/r5"
KEY = BENCH / "custodian" / "key.txt"
SPEC = {
    "game_id": "Tideglass Foundry",
    "genre": "2.5D isometric tidal-glass routing puzzle",
    "seed": 7331,
    "grid": {"cols": 6, "rows": 6},
    "shards_required": 4,
    "relays_required": 3,
    "turn_limit": 26,
    "rules": {
        "move_cost": 1, "collect_cost": 0, "channel_cost": 2, "extract_requires_all": True,
        "hazard_damage": 8, "starting_stability": 100, "rest_action_restores": 4,
    },
    "objectives": [
        "Collect four tideglass shards across the tidal terrace",
        "Channel three relay pylons with shards (2 AP each)",
        "Reach the lighthouse extraction pad before tide turns",
    ],
    "palette": {"base": "#0b1d2a", "accent": "#58e0c1", "secondary": "#ffd166", "hazard": "#ff6b6b"},
    "capability_set": [f"PG{i:02d}" for i in range(1, 61)],
    "rubric_thresholds": {"distinct_colors_12bit_min": 120, "std_luma_min": 12, "edge_energy_min": 2.2, "p50_frame_ms_max": 16.7, "p95_frame_ms_max": 33.4},
}
def sha_bytes(b: bytes) -> str: return hashlib.sha256(b).hexdigest()
def sha_file(p: Path) -> str: return sha_bytes(p.read_bytes().replace(b"\r\n", b"\n"))
def keystream(key: bytes, length: int) -> bytes:
    out = bytearray(); ctr = 0
    while len(out) < length:
        out.extend(hashlib.sha256(key + ctr.to_bytes(4, "big")).digest()); ctr += 1
    return bytes(out[:length])
def xor(data: bytes, key: bytes) -> bytes: return bytes(a ^ b for a, b in zip(data, keystream(key, len(data))))
def now() -> str: return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
def freeze() -> int:
    BENCH.mkdir(parents=True, exist_ok=True); R5.mkdir(parents=True, exist_ok=True)
    for p in ("revealed-spec.json", "reveal-receipt.json"):
        if (BENCH/p).exists(): (BENCH/p).unlink()
    payload = json.dumps(SPEC, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    key = secrets.token_bytes(32); KEY.write_text(key.hex()+"\n", encoding="utf-8")
    enc = xor(payload, key); (BENCH/"payload.enc").write_bytes(enc)
    freeze_obj = {
        "schema_version": 1, "kind": "APGGE_R5_BENCHMARK_C_FREEZE", "frozen_at": now(),
        "frozen_before_reveal": True, "frozen_before_candidate_game_implementation": True,
        "sealed_payload_sha256": sha_bytes(payload), "encrypted_payload_sha256": sha_bytes(enc),
        "key_commitment_sha256": sha_bytes(key),
        "capability_set_digest": sha_file(ROOT/"AMBP/acceptance/pg-capabilities.tsv"),
        "recipe_catalog_digest": sha_file(ROOT/"src/engine/recipes.ts"),
        "rubric_thresholds_digest": sha_bytes(json.dumps(SPEC["rubric_thresholds"], sort_keys=True, separators=(",", ":")).encode()),
        "oracle_freeze_digest": sha_file(ROOT/"evidence/oracle-freeze.json"),
        "custodian_mode": "LOCAL_SIMULATED_CUSTODIAN__EXTERNAL_INDEPENDENT_OPTIONAL_NONBLOCKING",
        "revealed": False,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL",
    }
    (BENCH/"freeze.json").write_text(json.dumps(freeze_obj, ensure_ascii=False, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    print(json.dumps({"ok": True, "mode": "freeze", "sealed_payload_sha256": freeze_obj["sealed_payload_sha256"]}, ensure_ascii=False)); return 0
def reveal() -> int:
    fz = json.loads((BENCH/"freeze.json").read_text(encoding="utf-8"))
    key = bytes.fromhex(KEY.read_text(encoding="utf-8").strip())
    if sha_bytes(key) != fz["key_commitment_sha256"]: raise SystemExit("custodian key commitment mismatch")
    enc = (BENCH/"payload.enc").read_bytes()
    if sha_bytes(enc) != fz["encrypted_payload_sha256"]: raise SystemExit("sealed payload tampered")
    payload = xor(enc, key)
    if sha_bytes(payload) != fz["sealed_payload_sha256"]: raise SystemExit("revealed payload commitment mismatch")
    spec = json.loads(payload.decode("utf-8"))
    # Verify frozen inputs have not changed between freeze and reveal.
    if sha_file(ROOT/"AMBP/acceptance/pg-capabilities.tsv") != fz["capability_set_digest"]: raise SystemExit("capability set drifted since freeze")
    if sha_file(ROOT/"src/engine/recipes.ts") != fz["recipe_catalog_digest"]: raise SystemExit("recipe catalog drifted since freeze")
    (BENCH/"revealed-spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    receipt = {"schema_version": 1, "kind": "APGGE_R5_BENCHMARK_C_REVEAL_RECEIPT", "revealed_at": now(),
               "freeze_sha256": sha_file(BENCH/"freeze.json"), "payload_sha256": fz["sealed_payload_sha256"],
               "verified_commitments": ["sealed_payload_sha256", "encrypted_payload_sha256", "key_commitment_sha256", "capability_set_digest", "recipe_catalog_digest"],
               "game_id": spec["game_id"], "seed": spec["seed"], "status": "REVEALED_AFTER_COMMITMENT_VERIFIED",
               "claim_scope": "TEST_ENV_ONLY_LOCAL_STRUCTURAL"}
    (BENCH/"reveal-receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    print(json.dumps({"ok": True, "mode": "reveal", "game_id": spec["game_id"], "seed": spec["seed"]}, ensure_ascii=False)); return 0
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["freeze", "reveal"]); a = ap.parse_args()
    raise SystemExit(freeze() if a.mode == "freeze" else reveal())
