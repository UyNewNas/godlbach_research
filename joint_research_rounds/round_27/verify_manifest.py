#!/usr/bin/env python3
"""Check all delivered file hashes. This does not verify mathematical proofs."""
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT / "manifest_round27.json").read_text())
errors = []
for name, entry in manifest["files"].items():
    path = ROOT / name
    if not path.is_file():
        errors.append("missing: " + name)
        continue
    content = path.read_bytes()
    if len(content) != entry["bytes"] or sha256(content).hexdigest() != entry["sha256"]:
        errors.append("changed: " + name)
actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob("*")
          if p.is_file() and p != ROOT / "manifest_round27.json"}
for name in sorted(actual - set(manifest["files"])):
    errors.append("unlisted: " + name)
print(json.dumps({"status": "FAIL" if errors else "PASS", "files": len(manifest["files"]),
                  "errors": errors, "scope": "File integrity only", "goldbach_proved": False}, indent=2))
raise SystemExit(1 if errors else 0)
