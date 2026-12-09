#!/usr/bin/env python3
"""Restore an archived frozen research bundle; check bytes, not mathematics."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

REPO = Path(__file__).resolve().parents[1]

def restore(round_number, destination):
    index = json.loads((REPO / 'joint_research_rounds/ARCHIVE_INDEX.json').read_text())
    rounds = {r['round']: r for r in index['rounds']}
    if round_number not in rounds:
        raise ValueError('Requested round is not in this archive')
    if destination.exists() and any(destination.iterdir()):
        raise ValueError('Destination must be absent or empty; no files are overwritten')
    destination.mkdir(parents=True, exist_ok=True)
    prefix = Path()
    current = round_number
    count = 0
    while True:
        metadata = rounds[current]
        for entry in metadata['files']:
            source = REPO / entry['archive_path']
            data = source.read_bytes()
            assert len(data) == entry['bytes']
            assert hashlib.sha256(data).hexdigest() == entry['sha256'], source
            target = destination / prefix / entry['within_round_path']
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            count += 1
        if metadata['parent_round'] is None:
            break
        prefix /= metadata['parent_directory']
        current = metadata['parent_round']
    print(json.dumps({'round': round_number, 'restored_files': count,
        'byte_identity': 'PASS', 'mathematical_status': 'NOT_PROVED'}))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('round', type=int)
    parser.add_argument('destination', type=Path)
    arguments = parser.parse_args()
    restore(arguments.round, arguments.destination)
