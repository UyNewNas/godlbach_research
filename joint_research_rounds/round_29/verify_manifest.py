#!/usr/bin/env python3
"""Verify the R29 package inventory and SHA256 values; no mathematical proof claim."""
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
manifest_path = ROOT / 'manifest_round29.json'
manifest = json.loads(manifest_path.read_text())
expected = manifest['files']
actual = {str(p.relative_to(ROOT)): p for p in ROOT.rglob('*')
          if p.is_file() and p != manifest_path}
assert set(actual) == set(expected), {
    'missing': sorted(set(expected) - set(actual)),
    'unexpected': sorted(set(actual) - set(expected))}
for name, entry in expected.items():
    path = actual[name]
    assert path.stat().st_size == entry['bytes'], ('size', name)
    assert sha256(path.read_bytes()).hexdigest() == entry['sha256'], ('sha256', name)
assert manifest['goldbach_proved'] is False
print(json.dumps({'status': 'PASS', 'files_verified': len(expected), 'goldbach_proved': False}))
