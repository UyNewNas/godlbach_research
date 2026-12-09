#!/usr/bin/env python3
"""Verify all R33 bundle bytes, excluding this bundle's manifest itself."""
from hashlib import sha256
from pathlib import Path
import json

root=Path(__file__).resolve().parent
manifest=json.loads((root/"manifest_round33.json").read_text())
expected=manifest["files"]
actual={str(p.relative_to(root)):{"bytes":p.stat().st_size,
        "sha256":sha256(p.read_bytes()).hexdigest()}
        for p in sorted(root.rglob("*"))
        if p.is_file() and p != root/"manifest_round33.json"}
assert actual==expected,{
    "missing":sorted(set(expected)-set(actual)),
    "extra":sorted(set(actual)-set(expected)),
    "different":sorted(k for k in set(actual)&set(expected) if actual[k]!=expected[k])}
assert manifest["goldbach_proved"] is False
assert manifest["file_count_excluding_manifest"]==len(actual)
print(json.dumps(dict(status="PASS",files=len(actual),goldbach_proved=False)))

