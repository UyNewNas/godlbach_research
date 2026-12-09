#!/usr/bin/env python3
"""Exact finite diagnostics for R29; no claim to prove the open moment bound."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod
from pathlib import Path
import hashlib
import json


def partitions(n):
    """Restricted-growth strings, hence each equality pattern exactly once."""
    def rec(prefix, largest):
        if len(prefix) == n:
            yield tuple(prefix)
            return
        for label in range(largest + 2):
            yield from rec(prefix + [label], max(largest, label))
    yield from rec([0], 0)


def eta_matrix(rows, cols):
    n = len(rows)
    eta = [[0] * (max(cols) + 1) for _ in range(max(rows) + 1)]
    for j in range(n):
        eta[rows[j]][cols[j]] += 1
        eta[rows[(j + 1) % n]][cols[j]] -= 1
    return eta


def pattern_check(k):
    n = 2 * k
    parts = list(partitions(n))
    valid_rows = [r for r in parts if all(r[j] != r[(j + 1) % n] for j in range(n))]
    counts = Counter()
    balanced_by_sizes = Counter()
    for rows in valid_rows:
        r = max(rows) + 1
        for cols in parts:
            c = max(cols) + 1
            eta = eta_matrix(rows, cols)
            c0 = sum(all(eta[i][h] == 0 for i in range(r)) for h in range(c))
            c1 = c - c0
            assert c0 <= k and r + c0 <= n + 1
            if c1:
                assert c0 <= k - 1 and r + c0 <= n
                counts['unbalanced_patterns'] += 1
            else:
                counts['balanced_patterns'] += 1
                balanced_by_sizes[(r, c)] += 1
                if r == k + 1 and c == k:
                    counts['leading_tree_patterns'] += 1
                    # Each color is precisely a pair of reversed row edges.
                    for h in range(c):
                        es = [(rows[j], rows[(j + 1) % n]) for j in range(n) if cols[j] == h]
                        assert len(es) == 2 and es[0] == es[1][::-1]
    assert counts['leading_tree_patterns'] == comb(n, k) // (k + 1)
    return {
        'k': k, 'equality_patterns_each_side': len(parts),
        'valid_row_patterns': len(valid_rows), **dict(counts),
        'balanced_patterns_by_r_c': {f'{r},{c}': v for (r, c), v in sorted(balanced_by_sizes.items())},
        'cycle_dimension_inequalities': 'PASS', 'Catalan_leading_coefficient': 'PASS'
    }


def rational_phase(rows, cols):
    return sum((Fraction(1, rows[j]) - Fraction(1, rows[(j + 1) % len(rows)])) / cols[j]
               for j in range(len(rows)))


def canon(xs):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in xs)


def actual_prime_check(k, A, B, modulus):
    n = 2 * k
    counts = Counter()
    for rows in product(A, repeat=n):
        if any(rows[j] == rows[(j + 1) % n] for j in range(n)):
            continue
        cr = canon(rows)
        rs = list(dict.fromkeys(rows))
        for cols in product(B, repeat=n):
            R = rational_phase(rows, cols)
            phase = sum((pow(rows[j], -1, modulus) - pow(rows[(j + 1) % n], -1, modulus))
                        * pow(cols[j], -1, modulus) for j in range(n)) % modulus
            assert phase == (R.numerator * pow(R.denominator, -1, modulus)) % modulus
            counts['walks'] += 1
            if phase == 0:
                counts['modular_zero'] += 1
            if R != 0:
                continue
            counts['rational_zero'] += 1
            assert phase == 0
            cc = canon(cols)
            ts = list(dict.fromkeys(cols))
            eta = eta_matrix(cr, cc)
            formal = True
            for h, t in enumerate(ts):
                if any(eta[i][h] for i in range(len(rs))):
                    formal = False
                    P = sum(eta[i][h] * prod(rs[j] for j in range(len(rs)) if j != i)
                            for i in range(len(rs)))
                    assert P != 0 and P % t == 0
            counts['formal_zero' if formal else 'extra_zero'] += 1
    # Recover exact formal-zero count from canonical equality patterns independently.
    def falling(v, m):
        return prod(v - j for j in range(m)) if m <= v else 0
    formal_formula = 0
    for rp in partitions(n):
        if any(rp[j] == rp[(j + 1) % n] for j in range(n)):
            continue
        for cp in partitions(n):
            eta = eta_matrix(rp, cp)
            if all(v == 0 for row in eta for v in row):
                formal_formula += falling(len(A), max(rp) + 1) * falling(len(B), max(cp) + 1)
    assert counts['formal_zero'] == formal_formula
    return {'k': k, 'A': A, 'B': B, 'modulus': modulus, **dict(counts),
            'formal_formula': formal_formula, 'exact_fraction_and_modular_check': 'PASS'}


def main():
    here = Path(__file__).resolve().parent
    doc = here / 'conductor_round29.md'
    nonzero = rational_phase((11, 13), (47, 89))
    assert nonzero != 0 and nonzero.numerator % 21 == 0
    upper_u, upper_v, upper_g = Fraction(57, 200), Fraction(59, 200), Fraction(11, 20)
    natural = upper_g + 6 * upper_u + 5 * upper_v
    bridge = upper_g + Fraction(3, 4) * (upper_u + upper_v) + upper_u / 20
    assert natural == Fraction(747, 200) and bridge == Fraction(3997, 4000)
    result = {
        'status': 'PASS',
        'claim_boundary': 'finite diagnostics only; nonzero-rational phase sum and Goldbach remain unproved',
        'source_sha256': hashlib.sha256(doc.read_bytes()).hexdigest(),
        'patterns': [pattern_check(k) for k in (1, 2, 3)],
        'actual_prime_samples': [actual_prime_check(k, [11, 13, 17], [43, 47, 53], 101) for k in (1, 2)],
        'nonzero_rational_modular_zero_witness': {
            'rows': [11, 13], 'columns': [47, 89], 'modulus': 21,
            'rational_phase': str(nonzero), 'modular_phase': 0,
            'boundary': 'diagnostic only, not an original-window example'
        },
        'k5_Catalan': comb(10, 5) // 6,
        'natural_zero_subsum_exponent': str(natural),
        'conditional_full_moment_bridge_exponent': str(bridge),
        'new_original_error_budget_paid': 0
    }
    target = here / 'conductor_round29_certificate.json'
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'output': str(target), 'patterns': result['patterns'],
                      'samples': result['actual_prime_samples']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
