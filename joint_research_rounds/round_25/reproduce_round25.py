#!/usr/bin/env python3
"""Re-run finite Round 25 certificates. No asymptotic or Goldbach certification."""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = [
    'route1/verify_highmoment_audit.py',
    'route1/verify_fibre_gate.py',
    'route2/ratios_round25_certificate.py',
    'route2/review_p7_round25_certificate.py',
    'route2/review_quaternion_round25_certificate.py',
    'route2/verify_rayleigh_obstruction.py',
    'route3/q_p7_round25_certificate.py',
    'route3/review_ratios_round25_certificate.py',
]

def read(name):
    return json.loads((ROOT / name).read_text())

def digest(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()

def main():
    results = []
    for name in SCRIPTS:
        run = subprocess.run([sys.executable, str(ROOT / name)], cwd=ROOT, capture_output=True, text=True, timeout=60)
        if run.returncode:
            raise RuntimeError(name + '\n' + run.stdout + '\n' + run.stderr)
        output = json.loads(run.stdout)
        status = output.get('status', 'PASS_ASSERTIONS_AND_NORMAL_EXIT')
        if status.startswith('FAIL'):
            raise AssertionError(name + ': ' + status)
        results.append({'script': name, 'status': status})

    checks = [
        ('route2/review_p7_round25_certificate.json', 'reviewed_source_sha256', 'route3/p7_round25.md'),
        ('route2/review_quaternion_round25_certificate.json', 'source_sha256', 'route3/quaternion_round25.md'),
        ('route3/review_ratios_round25_certificate.json', 'reviewed_sha256', 'route2/ratios_round25.md'),
    ]
    hashes = []
    for report, field, source in checks:
        observed = digest(source)
        assert read(report)[field] == observed
        hashes.append({'source': source, 'sha256': observed})

    ledger = read('ledger_round25.json')
    upper = (F(8000, 7) - F(200, 89)) / 284474025
    price = F('0.00000401')
    remainder = F('0.000195345') - price
    assert upper == F(2584, 644462973) < price
    assert F(40, 5018121801) < F(8, 10**9)
    assert remainder == F('0.000191335')
    assert F(1, 420) > 12 * remainder
    rho, eta = F(87499, 10**8), F(1, 50000000)
    exponent = F(3993, 4000) + 2 * rho + eta / 2
    assert exponent == 1 - F(1, 10**8)
    assert (1 / rho - F(200, 89)) / 284474025 < price
    assert F('.073') + 2 * rho + eta < F('.18')
    assert ledger['claims_unconditional_goldbach_proof'] is False
    assert ledger['conductor_budget']['remaining_budget_is_proven'] is False
    assert F(ledger['conductor_budget']['remaining_target']) == remainder
    assert ledger['conductor_budget']['new_source_deduction_count'] == 1

    result = {
        'status': 'PASS_FINITE_CERTIFICATES_AND_DELIVERY_CONSISTENCY',
        'scripts': results,
        'independent_review_source_hashes': hashes,
        'root_exact_checks': {
            'optimized_quotation_upper': str(upper),
            'chosen_strict_price': str(price),
            'remaining_unproved_target': str(remainder),
            'explicit_fixed_rho': str(rho),
            'explicit_fixed_eta': str(eta),
            'explicit_fixed_nonzero_exponent': str(exponent),
        },
        'claims_unconditional_goldbach_proof': False,
        'lean_kernel_run': False,
        'scope': 'Finite identities, exact rational inequalities, source hashes and ledger consistency only. Analytic statements depend on the proofs and inherited inputs in the reports.'
    }
    (ROOT / 'verification_round25.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
