#!/usr/bin/env python3
"""Verify the delivered file bytes; this is not a mathematical proof checker."""
from hashlib import sha256
from pathlib import Path
import json

root = Path(__file__).resolve().parent
manifest = json.loads((root / "manifest_round26.json").read_text())
errors = []
for name, entry in manifest["files"].items():
    path = root / name
    if not path.is_file():
        errors.append("missing: " + name)
        continue
    content = path.read_bytes()
    if len(content) != entry["bytes"] or sha256(content).hexdigest() != entry["sha256"]:
        errors.append("changed: " + name)
actual = {str(p.relative_to(root)) for p in root.rglob("*")
          if p.is_file() and p.name != "manifest_round26.json"}
for name in sorted(actual - set(manifest["files"])):
    errors.append("unlisted: " + name)
print(json.dumps({"status": "FAIL" if errors else "PASS",
                  "files": len(manifest["files"]), "errors": errors,
                  "scope": "File integrity only", "goldbach_proved": False}, indent=2))
raise SystemExit(1 if errors else 0)
