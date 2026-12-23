#!/usr/bin/env python3
"""Generate the 28 R5 closure receipts binding R3 findings to real R5 evidence."""
from __future__ import annotations
import csv, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; R5=ROOT/"evidence/loop/r5"; OUT=R5/"closure"
def sha_file(p: Path)->str:
    d=p.read_bytes()
    if b"\x00" in d[:4096]:
        return hashlib.sha256(d).hexdigest()
    try:
        d.decode("utf-8")
    except UnicodeDecodeError:
        return hashlib.sha256(d).hexdigest()
    return hashlib.sha256(d.replace(b"\r\n", b"\n")).hexdigest()
def canon(obj)->bytes: return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
REFS={
 "R3-F01":["evidence/loop/r5/oracle-freeze.json","evidence/loop/r5/compiler-provenance.json","evidence/loop/r5/benchmark-a.json"],
 "R3-F02":["evidence/loop/r5/pg-consumption.json","evidence/loop/r5/procedural-assets.json"],
 "R3-F03":["evidence/loop/r5/benchmark-b.json","evidence/loop/r5/toolchain-probes.json"],
 "R3-F04":["evidence/loop/r5/benchmark-c.json"],
 "R3-F05":["evidence/loop/r5/oracle-freeze.json","evidence/loop/r5/visual-oracle.json","evidence/loop/r5/golden-art/index.json"],
 "R3-F06":["evidence/loop/r5/toolchain-probes.json","evidence/loop/r5/ckrs-drift-0.7.0.json"],
 "R3-F07":["evidence/loop/r5/verify-rights.json","evidence/loop/r5/rights/rights-register.json","evidence/loop/r5/rights/sbom.json","evidence/loop/r5/rights/osv.json","evidence/loop/r5/rights/reuse.json"],
 "R3-F08":["evidence/loop/r5/gpu-profile.json","evidence/loop/r5/visual-oracle.json"],
 "R3-F09":["evidence/loop/r5/oracle-freeze.json","evidence/loop/r5/visual-oracle.json","evidence/loop/r5/benchmark-c.json"],
 "R3-F10":["evidence/loop/r5/procedural-assets.json","evidence/loop/r5/toolchain-probes.json"],
 "R3-F11":["evidence/loop/r5/benchmark-a.json","evidence/loop/r5/gpu-profile.json"],
 "R3-F12":["evidence/loop/r5/benchmark-a.json","evidence/loop/r5/visual-oracle.json"],
 "R3-F13":["evidence/loop/r5/unit.txt","evidence/loop/r5/benchmark-a.json"],
 "R3-F14":["evidence/loop/r5/gpu-profile.json","evidence/loop/r5/visual-oracle.json","evidence/loop/r5/unit.txt"],
 "R3-F15":["evidence/loop/r5/verify-claims.json","evidence/loop/r5/ci-integrity.json"],
 "R3-F16":["evidence/loop/r5/compiler-provenance.json","evidence/loop/r5/generator-parity.json"],
 "R3-F17":["evidence/loop/r5/ci-integrity.json","evidence/loop/r5/secret-scan.json"],
 "R3-F18":["evidence/loop/r5/generator-parity.json"],
 "R3-F19":["evidence/loop/r5/ckrs-drift-0.7.0.json","evidence/loop/r5/aes-doctor-ckrs06.json"],
 "R3-F20":["evidence/loop/r5/compiler-provenance.json","evidence/loop/r5/generator-parity.json"],
 "R3-F21":["evidence/loop/r5/ci-integrity.json","evidence/loop/r5/benchmark-a.json"],
 "R3-F22":["evidence/loop/r5/ci-integrity.json","evidence/loop/r5/generator-parity.json"],
 "R3-F23":["evidence/loop/r5/aes-doctor-ckrs06.json","evidence/loop/r5/compiler-provenance.json"],
 "R3-F24":["evidence/loop/r5/toolchain-probes.json","evidence/loop/r5/rights/rights-register.json"],
 "R3-F25":["evidence/loop/r5/benchmark-a.json","evidence/loop/r5/unit.txt"],
 "R3-F26":["evidence/loop/r5/ci-integrity.json","evidence/loop/r5/generator-parity.json"],
 "R3-F27":["evidence/loop/r5/secret-scan.json","evidence/loop/r5/secret-scan-missing-deny.json"],
 "R3-F28":["evidence/loop/r5/ci-integrity.json","evidence/loop/r5/generator-parity.json","evidence/loop/r5/rights/rights-register.json"],
}
def main()->int:
    OUT.mkdir(parents=True,exist_ok=True)
    obl=list(csv.DictReader(open(ROOT/"AMBP/acceptance/r5-obligations.tsv",encoding="utf-8",newline=""),delimiter="\t"))
    if len(obl)!=28: raise SystemExit("obligations not 28")
    missing=[]
    for row in obl:
        fid=row["id"]; refs=REFS.get(fid)
        if not refs: raise SystemExit("no refs "+fid)
        for r in refs:
            if not (ROOT/r).is_file(): missing.append((fid,r))
    if missing:
        print("MISSING",missing); return 1
    now=datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
    for row in obl:
        fid=row["id"]; short=fid.split("-")[-1]; refs=REFS[fid]
        file_hashes={r: sha_file(ROOT/r) for r in refs}
        input_digest=hashlib.sha256(canon(row)).hexdigest()
        output_digest=hashlib.sha256(canon(file_hashes)).hexdigest()
        rec={"schema_version":1,"kind":"APGGE_R5_CLOSURE_RECEIPT","obligation_id":fid,"case_id":row["closure_case"],
             "source_case":row["source_case"],"revision":"2026.12.23-r5-apgge-ambp","status":"CLOSED_LOCAL","verdict":"PASS_LOCAL",
             "title":row["title"],"severity":row["severity"],"requirement_ids":row["requirement_ids"],"gate_refs":row["gate_refs"],"wp_refs":row["wp_refs"],
             "evidence_refs":refs,"evidence_sha256":file_hashes,"producer":"Main","run_id":f"r5-closure-{short}",
             "command":"python -B scripts/build_r5_closure.py","generated_at":now,"input_digest":input_digest,"output_digest":output_digest,
             "claim_boundary":"TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY local closure evidence; external independent evaluation/J5/host signature are OPTIONAL_NONBLOCKING; formal_qualification=false; host_authenticity_verified=false; can_accept_mission=false."}
        (OUT/f"{fid}.json").write_text(json.dumps(rec,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({"ok":True,"closure_receipts":len(obl)})); return 0
if __name__=="__main__": raise SystemExit(main())
