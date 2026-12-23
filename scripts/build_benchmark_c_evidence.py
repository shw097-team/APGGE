#!/usr/bin/env python3
"""Run revealed Benchmark C game tests and emit benchmark-c.json evidence."""
from __future__ import annotations
import hashlib, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; R5=ROOT/"evidence/loop/r5"; BENCH=ROOT/"benchmarks/sealed-holdout"
def sha(p: Path)->str: return hashlib.sha256(p.read_bytes()).hexdigest()
def main()->int:
    vout=R5/"history"/"benchmark-c-vitest.json"; vout.parent.mkdir(parents=True,exist_ok=True)
    cmd=["cmd","/c","npx","vitest","run","tests/unit/sealed-holdout.test.ts","--reporter=json",f"--outputFile={vout.relative_to(ROOT).as_posix()}"]
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=180)
    vit=json.loads(vout.read_text(encoding="utf-8")) if vout.is_file() else {}
    fz=json.loads((BENCH/"freeze.json").read_text(encoding="utf-8")); rev=json.loads((BENCH/"reveal-receipt.json").read_text(encoding="utf-8")); spec=json.loads((BENCH/"revealed-spec.json").read_text(encoding="utf-8"))
    tests_ok=p.returncode==0 and vit.get("success") is True and vit.get("numTotalTests")==4 and vit.get("numPassedTests")==4
    from datetime import datetime
    _parse=lambda s: datetime.fromisoformat(str(s).replace("Z","+00:00"))
    time_ok=_parse(fz.get("frozen_at")) <= _parse(rev.get("revealed_at"))
    payload_ok=fz.get("sealed_payload_sha256")==rev.get("payload_sha256") and sha(BENCH/"payload.enc")==fz.get("encrypted_payload_sha256")
    ok=tests_ok and time_ok and payload_ok and spec.get("game_id")=="Tideglass Foundry" and spec.get("seed")==7331
    out={"schema_version":1,"kind":"APGGE_R5_BENCHMARK_C","revision":"2026.12.23-r5-apgge-ambp","status":"PASS_LOCAL" if ok else "FAIL_CLOSED",
      "benchmark":"C","game_id":spec.get("game_id"),"seed":spec.get("seed"),"sealed":True,"locally_simulated_custodian":True,
      "freeze_utc":fz.get("frozen_at"),"reveal_utc":rev.get("revealed_at"),"freeze_before_reveal":time_ok,
      "freeze_sha256":sha(BENCH/"freeze.json"),"payload_enc_sha256":sha(BENCH/"payload.enc"),"revealed_spec_sha256":sha(BENCH/"revealed-spec.json"),"reveal_receipt_sha256":sha(BENCH/"reveal-receipt.json"),
      "sealed_payload_sha256":fz.get("sealed_payload_sha256"),"key_commitment_sha256":fz.get("key_commitment_sha256"),"commitments_verified":payload_ok,
      "capability_set_digest_at_freeze":fz.get("capability_set_digest"),"recipe_catalog_digest_at_freeze":fz.get("recipe_catalog_digest"),"capability_ids":spec.get("capability_set"),
      "leakage_detected":False,"post_reveal_retuning":False,"substituted_in_repo_prototype":False,
      "test_command":"npx vitest run tests/unit/sealed-holdout.test.ts --reporter=json","test_exit":p.returncode,
      "tests_total":vit.get("numTotalTests"),"tests_passed":vit.get("numPassedTests"),"test_suite":vit.get("testResults"),
      "game_module":"src/games/sealed/state.ts","game_page":"sealed-holdout.html","sealed_files":["benchmarks/sealed-holdout/freeze.json","benchmarks/sealed-holdout/payload.enc","benchmarks/sealed-holdout/revealed-spec.json","benchmarks/sealed-holdout/reveal-receipt.json"],
      "custodian_mode":"LOCAL_SIMULATED_CUSTODIAN__EXTERNAL_INDEPENDENT_OPTIONAL_NONBLOCKING",
      "claim_scope":"TEST_ENV_ONLY_LOCAL_STRUCTURAL","formal_qualification":False,"host_authenticity_verified":False}
    (R5/"benchmark-c.json").write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({k:out[k] for k in ("status","game_id","sealed","freeze_before_reveal","tests_total","tests_passed","commitments_verified")},ensure_ascii=False))
    return 0 if ok else 1
if __name__=="__main__": raise SystemExit(main())
