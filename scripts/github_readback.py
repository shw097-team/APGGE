#!/usr/bin/env python3
"""Read-only GitHub API verification of published APGGE content."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import urllib.request
from pathlib import Path


def request(url: str, token: str) -> tuple[dict, bytes]:
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "APGGE-AMBP-Readback",
        },
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
    return json.loads(raw.decode("utf-8")), raw


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("utf-8") + data).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--credential-file", type=Path, required=True)
    ap.add_argument("--repo", default="shw097-team/APGGE")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    root = args.root.resolve()
    token = args.credential_file.read_text(encoding="utf-8").strip()
    api = "https://api.github.com"
    repo_meta, _ = request(f"{api}/repos/{args.repo}", token)
    ref = repo_meta.get("default_branch", "main")
    commit_meta, _ = request(f"{api}/repos/{args.repo}/commits/{ref}", token)
    tree_meta, _ = request(f"{api}/repos/{args.repo}/git/trees/{ref}?recursive=1", token)
    tree = tree_meta.get("tree", [])
    blobs = [x for x in tree if x.get("type") == "blob"]
    blob_paths = {x["path"] for x in blobs}

    local_bundle = root / "AMBP" / "bundle" / "bundle.json"
    local_bundle_bytes = local_bundle.read_bytes()
    local_bundle_obj = json.loads(local_bundle_bytes.decode("utf-8"))
    remote_bundle_meta, _ = request(f"{api}/repos/{args.repo}/contents/AMBP/bundle/bundle.json?ref={ref}", token)
    remote_bundle_bytes = base64.b64decode(remote_bundle_meta["content"])
    remote_bundle_obj = json.loads(remote_bundle_bytes.decode("utf-8"))

    local_master = root / "AMBP" / "MASTER-BLUEPRINT.md"
    remote_master_meta, _ = request(f"{api}/repos/{args.repo}/contents/AMBP/MASTER-BLUEPRINT.md?ref={ref}", token)
    remote_master_bytes = base64.b64decode(remote_master_meta["content"])

    required = [
        "AMBP/MASTER-BLUEPRINT.md",
        "AMBP/bundle/bundle.json",
        "AMBP/r1/DESTRUCTIVE-GAP-TESTS.json",
        "AMBP/acceptance/cases.tsv",
        "evidence/loop/verify-raw.json",
        "scripts/verify_ambp.py",
        "index.html",
        "breakwater.html",
        "windforge.html",
        "holdout.html",
        "dist/index.html",
        "evidence/implementation/qa-report.json",
        "deliverables/apgge-0.1.0-web.zip",
        "package-lock.json",
        "src/engine/recipes.ts",
    ]
    local_tracked = []
    git_index = root / ".git" / "index"
    # Avoid depending on git CLI: compare tracked blob set using tree/blob count and key files.
    report = {
        "schema_version": 1,
        "repository": args.repo,
        "html_url": repo_meta.get("html_url"),
        "private": repo_meta.get("private"),
        "default_branch": ref,
        "verified_commit_sha": commit_meta.get("sha"),
        "remote_tree_sha": tree_meta.get("sha"),
        "remote_blob_count": len(blobs),
        "required_paths_present": {p: (p in blob_paths) for p in required},
        "local_bundle_sha256": sha256(local_bundle_bytes),
        "remote_bundle_sha256": sha256(remote_bundle_bytes),
        "bundle_byte_match": local_bundle_bytes == remote_bundle_bytes,
        "local_bundle_digest": local_bundle_obj.get("bundle_digest"),
        "remote_bundle_digest": remote_bundle_obj.get("bundle_digest"),
        "bundle_digest_match": local_bundle_obj.get("bundle_digest") == remote_bundle_obj.get("bundle_digest"),
        "local_master_sha256": sha256(local_master.read_bytes()),
        "remote_master_sha256": sha256(remote_master_bytes),
        "master_byte_match": local_master.read_bytes() == remote_master_bytes,
        "key_git_blob_matches": {},
        "note": "Readback performed after push; this evidence file may be committed in a later commit than verified_commit_sha.",
    }
    key_files = [
        "index.html", "breakwater.html", "windforge.html", "holdout.html",
        "dist/index.html", "evidence/implementation/qa-report.json",
        "deliverables/apgge-0.1.0-web.zip", "deliverables/apgge-0.1.0-source.zip",
        "package-lock.json", "src/engine/recipes.ts", "docs/IMPLEMENTATION-REPORT.md",
    ]
    tree_sha = {x["path"]: x["sha"] for x in blobs}
    for rel in key_files:
        p = root / rel
        report["key_git_blob_matches"][rel] = bool(
            p.is_file() and tree_sha.get(rel) == git_blob_sha(p.read_bytes())
        )
    all_ok = (
        report["private"] is False
        and all(report["required_paths_present"].values())
        and report["bundle_byte_match"]
        and report["bundle_digest_match"]
        and report["master_byte_match"]
        and all(report["key_git_blob_matches"].values())
    )
    report["verdict"] = "REMOTE_MATCH" if all_ok else "REMOTE_MISMATCH"
    out = args.out if args.out.is_absolute() else root / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("verdict", "default_branch", "verified_commit_sha", "remote_blob_count", "bundle_digest_match", "bundle_byte_match", "master_byte_match")}, ensure_ascii=False))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
