#!/usr/bin/env python3
"""Write a portable POSIX-path SHA-256 inventory for the three read-only sources."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "source"
NAMES = [
    "APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md",
    "APGGE × AES_討論.md",
    "CNPGP_PGF & AVD_重構升級_討論-1.md",
]


def main() -> int:
    rows = []
    for name in NAMES:
        path = SRC / name
        data = path.read_bytes()
        rows.append({
            "path": path.relative_to(ROOT).as_posix(),
            "physical_name": name,
            "bytes": len(data),
            "lines": len(path.read_text(encoding="utf-8").splitlines()),
            "sha256": hashlib.sha256(data).hexdigest(),
            "utf8_bom": data.startswith(b"\xef\xbb\xbf"),
        })
    out = ROOT / "evidence" / "source" / "source-inventory.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"rows": len(rows), "paths": [r["path"] for r in rows]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
