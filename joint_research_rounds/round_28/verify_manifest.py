#!/usr/bin/env python3
"""Verify delivered bytes only; this is not a mathematical proof checker."""
from hashlib import sha256
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/"manifest_round28.json").read_text())
errors=[]
for name,record in manifest["files"].items():
    p=ROOT/name
    if not p.is_file():errors.append("missing: "+name);continue
    data=p.read_bytes()
    if len(data)!=record["bytes"] or sha256(data).hexdigest()!=record["sha256"]:
        errors.append("changed: "+name)
actual={str(p.relative_to(ROOT)) for p in ROOT.rglob("*")
        if p.is_file() and p!=ROOT/"manifest_round28.json"}
errors += ["unlisted: "+name for name in sorted(actual-set(manifest["files"]))]
print(json.dumps({"status":"FAIL" if errors else "PASS","files":len(manifest["files"]),
                  "errors":errors,"scope":"File integrity only","goldbach_proved":False},indent=2))
raise SystemExit(1 if errors else 0)

