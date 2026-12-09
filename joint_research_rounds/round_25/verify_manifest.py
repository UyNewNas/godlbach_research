#!/usr/bin/env python3
"""Check the Round 25 release snapshot; this is not a mathematical proof."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest_round25.json').read_text())
bad = []
for row in manifest['files']:
    path = root / row['path']
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
        bad.append(row['path'])
print(json.dumps({'status': 'PASS' if not bad else 'FAIL', 'checked_files': len(manifest['files']), 'mismatches': bad}, indent=2))
raise SystemExit(bool(bad))
