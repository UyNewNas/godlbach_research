#!/usr/bin/env python3
"""Reproduce R29 finite diagnostics in isolation. This is not a Goldbach proof checker."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo
import json
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inventory(folder):
    return {str(p.relative_to(folder)): digest(p) for p in sorted(folder.rglob('*')) if p.is_file()}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    ledger = json.loads((ROOT / 'ledger_round29.json').read_text())
    expected = ledger['proof_hashes']
    assert ledger['goldbach_proved'] is False and ledger['lean_kernel_run'] is False
    assert ledger['budget']['R25_charge_count'] == 1
    assert ledger['budget']['round29_new_admitted_conductor_source_count'] == 0
    assert all(digest(ROOT / name) == h for name, h in expected.items()), 'Reviewed manuscript changed'
    frozen = inventory(ROOT / 'prior_round28')
    assert len(frozen) == 248, 'Incomplete frozen R28'
    original = ROOT.parent / 'round28'
    original_matches = inventory(original) == frozen if original.is_dir() else None
    assert original_matches is not False, 'Available R28 does not match frozen input'
    jobs = ledger['reproducible_checks']
    results = []
    with TemporaryDirectory(prefix='goldbach_round29_') as scratch:
        isolated = Path(scratch) / 'round29'
        shutil.copytree(ROOT, isolated)

        def run(job):
            script, certificate = job['script'], job['certificate']
            process = subprocess.run([sys.executable, str(isolated / script)], cwd=isolated,
                                     capture_output=True, text=True, timeout=180)
            if process.returncode:
                raise RuntimeError(script + '\n' + process.stderr[-3500:] + process.stdout[-2500:])
            record = json.loads((isolated / certificate).read_text())
            assert record.get('status') == 'PASS', script
            assert record.get('goldbach_proved') is not True, script
            for key, source in job['bindings'].items():
                assert record.get(key) == expected[source], (script, key, source)
            assert (isolated / certificate).read_bytes() == (ROOT / certificate).read_bytes(), \
                script + ': stored and regenerated certificates differ'
            return {'script': script, 'script_sha256': digest(ROOT / script),
                    'certificate': certificate, 'certificate_sha256': digest(isolated / certificate),
                    'status': 'PASS', 'generated_equals_stored': True,
                    'all_bindings_verified': True, 'bindings': job['bindings']}

        with ThreadPoolExecutor(max_workers=3) as pool:
            for future in as_completed([pool.submit(run, job) for job in jobs]):
                result = future.result()
                results.append(result)
                print('PASS ' + result['script'], flush=True)
        assert inventory(isolated / 'prior_round28') == frozen, 'A diagnostic modified frozen R28'

    assert inventory(ROOT / 'prior_round28') == frozen
    if original.is_dir():
        assert inventory(original) == frozen

    pole = json.loads((ROOT / 'source_pole_diagnostic.json').read_text())
    p = pole['field']
    a = [pow(s, -1, p) for s in pole['positive_labels']]
    b = [pow(s, -1, p) for s in pole['negative_labels']]
    assert a == pole['positive_inverses'] and b == pole['negative_inverses']
    assert sum(a) % p == sum(b) % p == pole['residue'] == 9
    assert sorted(pole['positive_labels']) != sorted(pole['negative_labels'])
    assert pole['status'] == 'PASS'

    report = {
        'round': 29, 'status': 'PASS',
        'timestamp': datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(),
        'python': sys.version,
        'finite_scripts_passed': len(results),
        'checks': sorted(results, key=lambda r: r['script']),
        'repeated_pole_diagnostic': {'status': 'PASS', 'field': p, 'residue': 9},
        'reviewed_source_hashes': expected,
        'frozen_round28_file_count': len(frozen), 'frozen_round28_unchanged': True,
        'available_original_round28_matches': original_matches,
        'goldbach_proved': False, 'lean_kernel_run': False,
        'new_conductor_original_error_budget_paid': 0,
        'scope': 'Finite algebra, original finite-source diagnostics, source bindings and exact replay only. '
                 'Asymptotic claims rely on manuscript proofs and stated dependencies. '
                 'Nonzero rational phase moment, complete spectral source and each-even-N positivity remain open.'
    }
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': 'PASS', 'scripts': len(results), 'additional_pole_check': True,
                      'frozen_files': len(frozen), 'goldbach_proved': False}))


if __name__ == '__main__':
    main()
