#!/usr/bin/env python3
"""Archive byte-frozen round files with one git commit per new round.

This script preserves provenance. It does not verify mathematical claims.
The frozen root is supplied explicitly. Existing archives cannot be changed.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

REPO = Path(__file__).resolve().parents[1]
INDEX = REPO / 'joint_research_rounds/ARCHIVE_INDEX.json'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def git(*arguments):
    return subprocess.run(['git', *arguments], cwd=REPO, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True).stdout.strip()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('frozen_root', type=Path)
    parser.add_argument('--round', type=int, required=True)
    args = parser.parse_args()
    groups = defaultdict(list)
    for source in sorted(args.frozen_root.rglob('*')):
        if not source.is_file():
            continue
        pieces = list(source.relative_to(args.frozen_root).parts)
        number = args.round
        while pieces and number > 24:
            parent_name = 'round24' if number == 25 else f'prior_round{number-1}'
            if pieces[0] != parent_name:
                break
            pieces.pop(0)
            number -= 1
        assert number >= 24 and pieces
        groups[number].append((source, Path(*pieces)))
    if INDEX.exists():
        index = json.loads(INDEX.read_text())
    else:
        index = {'schema_version': 1, 'status': 'NOT_PROVED',
            'counter': 'joint research rounds; separate from historical route branch counters',
            'mathematical_verification': 'Hash checks certify file identity only.',
            'base_round': 24, 'rounds': []}
    existing = {r['round']: r for r in index['rounds']}
    commits = []
    for number, sources in sorted(groups.items()):
        entries = []
        for source, relative in sources:
            archive_path = Path('joint_research_rounds') / f'round_{number:02d}' / relative
            entries.append({'within_round_path': relative.as_posix(),
                'archive_path': archive_path.as_posix(), 'bytes': source.stat().st_size,
                'sha256': digest(source)})
        if number in existing:
            assert entries == existing[number]['files'], f'Frozen round {number} changed'
            for entry in entries:
                assert digest(REPO / entry['archive_path']) == entry['sha256']
            continue
        assert number == 24 or number-1 in {r['round'] for r in index['rounds']}
        for (source, _), entry in zip(sources, entries):
            target = REPO / entry['archive_path']
            assert not target.exists(), target
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            assert digest(target) == entry['sha256']
        index['rounds'].append({'round': number, 'status': 'NOT_PROVED',
            'parent_round': number-1 if number > 24 else None,
            'parent_directory': ('round24' if number == 25 else f'prior_round{number-1}') if number > 24 else None,
            'new_file_count': len(entries), 'files': entries})
        INDEX.parent.mkdir(parents=True, exist_ok=True)
        INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2)+'\n')
        git('add', '--', 'joint_research_rounds')
        git('commit', '-m', f'archive joint research round {number} (NOT_PROVED)')
        commit = git('rev-parse', 'HEAD')
        commits.append({'round': number, 'commit': commit, 'new_files': len(entries)})
    print(json.dumps({'archived': commits, 'status': 'NOT_PROVED'}, ensure_ascii=False))

if __name__ == '__main__':
    main()
