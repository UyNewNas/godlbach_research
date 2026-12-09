#!/usr/bin/env python3
"""Finite algebra/interface checks for R24; not a Goldbach or asymptotic proof."""
from __future__ import annotations

import cmath
import hashlib
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = {}


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    sign, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1
    return -sign if n > 1 else sign


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return list(map(list, zip(*a)))


def matsub(a, b):
    return [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def determinant(v, w):
    return v[0] * w[1] - v[1] * w[0]


def normalization_and_reflection():
    cases = 0
    for p in (5, 7, 11):
        for d1, d2 in itertools.product(range(1, 8), repeat=2):
            if d1 % p == 0 or d2 % p == 0:
                continue
            for h1, h2 in itertools.product(range(-5, 6), repeat=2):
                r = h1 * pow(d1, -1, p) % p
                if r == 0 or (h2 - r * d2) % p:
                    continue
                delta = F(h1 * d2 - h2 * d1, p)
                if delta == 0:
                    continue
                assert delta.denominator == 1
                assert ((-h1) * pow(d1, -1, p)) % p == (-r) % p
                assert F((-h1) * d2 - (-h2) * d1, p) == -delta
                for tau in (F(1), F(3, 2), F(2)):
                    n = 60 * tau
                    c10 = n * n / (p * d1 * d2)
                    c39 = n * n / (tau * d1 * d2)
                    assert c39 == p * c10 / tau
                    nu = F(2, 7)
                    assert nu * c39 / (60 * p) == nu * c10 / n
                    cases += 1
    REPORT['normalization_reflection_exact_cases'] = cases


def rank_one_commutator():
    q = [[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]]
    count = 0
    for w1, w2 in itertools.product(range(-6, 7), repeat=2):
        omega = [[F(w1), F(0)], [F(0), F(w2)]]
        c = matsub(matmul(q, omega), matmul(omega, q))
        square = matmul(transpose(c), c)
        variance = F((w2 - w1) ** 2, 4)
        assert square == [[variance, 0], [0, variance]]
        assert sum(c[i][1] ** 2 for i in range(2)) == variance
        count += 1
    REPORT['commutator_exact_cases'] = count


def random_gcd_factorization():
    ns = [1, 2, 3, 4, 6, 8, 9, 10, 12]
    ds = sorted(set(itertools.chain.from_iterable(divisors(n) for n in ns)))
    families = [lambda g: int(g < 4), lambda g: int(g == 1),
                lambda g: (-1) ** g, lambda g: int(g >= 6)]
    count = 0
    gram_count = 0
    for f in families:
        a = {d: sum(mobius(d // e) * f(e) for e in divisors(d)) for d in ds}
        ra = max(len(divisors(n)) for n in ns)
        rb = max(sum(abs(a[d]) for d in divisors(n)) for n in ns)
        assert rb > 0 and rb <= ra * ra
        totals = {(n, m): 0 for n in ns for m in ns}
        gram_total = F(0)
        vectors = {n: [F(n % 5 - 2), F(n % 7 - 3)] for n in ns}
        for signs in itertools.product((-1, 1), repeat=len(ds)):
            eps = dict(zip(ds, signs))
            av = {n: sum(eps[d] for d in divisors(n)) for n in ns}
            bv = {n: sum(a[d] * eps[d] for d in divisors(n)) for n in ns}
            assert all(abs(av[n]) <= ra and abs(bv[n]) <= rb for n in ns)
            for n in ns:
                for m in ns:
                    totals[n, m] += av[n] * bv[m]
            va = [sum(av[n] * vectors[n][k] for n in ns) for k in range(2)]
            vb = [sum(bv[n] * vectors[n][k] for n in ns) for k in range(2)]
            gram_total += dot(va, vb)
        den = 2 ** len(ds)
        for n in ns:
            for m in ns:
                assert F(totals[n, m], den) == f(math.gcd(n, m))
                count += 1
        direct = sum(f(math.gcd(n, m)) * dot(vectors[n], vectors[m])
                     for n in ns for m in ns)
        assert gram_total / den == direct
        gram_count += 1
    REPORT['rademacher_gcd_entry_equalities'] = count
    REPORT['rademacher_same_hilbert_gram_equalities'] = gram_count
    REPORT['rademacher_sign_fields_per_mask'] = 2 ** len(ds)


def joint_coefficient_aggregation():
    checked = 0
    for u in (4, 9, 17):
        for v in (3, 7, 13):
            direct = defaultdict(int)
            aggregate = defaultdict(int)
            for n in range(v, 2 * v + 1):
                residues = defaultdict(int)
                multiplicities = defaultdict(int)
                for m in range(u, 2 * u + 1):
                    if math.gcd(m, n) != 1:
                        continue
                    # Deliberately a joint matrix coefficient, not c_m d_n.
                    gamma = 1 if ((m * n + m + 3 * n) % 7) < 3 else -1
                    r = pow(m, -1, n)
                    direct[F(r, n)] += gamma
                    residues[r] += gamma
                    multiplicities[r] += 1
                max_count = u // n + 1
                for r, coeff in residues.items():
                    assert abs(coeff) <= multiplicities[r] <= max_count
                    aggregate[F(r, n)] += coeff
                    checked += 1
            assert dict(direct) == dict(aggregate)
    REPORT['joint_coefficient_residue_aggregates'] = checked


def triangular_fourier():
    cases = 0
    worst = 0.0
    for m in (1, 2, 3, 5, 8, 16, 31):
        p = 2 * m
        coef = [sum(cmath.exp(-2j * math.pi * k * s / p) for s in range(m)) / p
                for k in range(p)]
        assert sum(map(abs, coef)) <= 1 + math.log(2 * m) + 1e-12
        for x, y in itertools.product(range(m), repeat=2):
            val = sum(coef[k] * cmath.exp(2j * math.pi * k * (y - x) / p)
                      for k in range(p))
            err = abs(val - int(x <= y))
            worst = max(worst, err)
            assert err < 1e-11
            cases += 1
    REPORT['triangular_fourier_floating_cases'] = cases
    REPORT['triangular_fourier_max_error'] = worst


def zeroth_order_counterexample():
    mgrid = 257
    js = list(range((mgrid + 1) // 2, mgrid))
    m = len(js)
    weights = [(1 + 2 * math.pi * j) / math.sqrt(m) for j in js]
    capital_u = sum(f * f for f in weights)
    v0 = sum(1 / (m * f) for f in weights)
    proposed_rhs = capital_u * v0 * v0
    actual_l4 = m * m
    assert max(weights) / min(weights) <= 2
    assert proposed_rhs <= 4 * m
    assert actual_l4 > 16 * proposed_rhs
    worst = 0.0
    for n in range(mgrid, 2 * mgrid):
        tau = F(n, mgrid)
        value = sum(cmath.exp(2j * math.pi * float(tau * j)) *
                    cmath.exp(-2j * math.pi * float(tau * j)) / math.sqrt(m)
                    for j in js)
        worst = max(worst, abs(value - math.sqrt(m)))
    assert worst < 1e-11
    REPORT['zeroth_order_counterexample'] = {
        'grid': mgrid, 'columns': m, 'actual_L4_fourth_power': actual_l4,
        'U_times_sup_energy_squared': proposed_rhs,
        'ratio': actual_l4 / proposed_rhs, 'max_alignment_error': worst,
        'F_is_actual_C1_sum_norm': True}


def nonzero_threshold_geometry():
    cases = 0
    y = [F(1), F(2)]
    for c, d, t in itertools.product(range(1, 8), range(2, 7), (F(1, 3), F(1), F(2))):
        x = [F(c + d, 2), F(d)]
        xt = [x[k] + t * y[k] for k in range(2)]
        assert determinant(x, y) == c == determinant(xt, y)
        nx, nxt = [-x[1], x[0]], [-xt[1], xt[0]]
        assert determinant(nx, nxt) == t * c != 0
        cases += 1
    REPORT['nonzero_threshold_normal_checks'] = cases


def exponent_arithmetic():
    T, B, Q, delta = F(7, 40), F(27, 40), F(13, 20), F(3, 20)
    mother1 = 2 + F(3, 2) * delta - 2 * T
    mother2 = 3 + 2 * delta - 2 * B - T
    assert mother1 == F(15, 8) and mother2 == F(71, 40)
    weighted = Q + mother1 / 2
    assert weighted == F(127, 80)
    assert F(8, 5) - weighted == F(1, 80)
    REPORT['exact_exponents'] = {'mother': str(mother1), 'second_term': str(mother2),
                                 'conditional_weighted': str(weighted), 'margin': '1/80'}


def main():
    normalization_and_reflection()
    rank_one_commutator()
    random_gcd_factorization()
    joint_coefficient_aggregation()
    triangular_fourier()
    zeroth_order_counterexample()
    nonzero_threshold_geometry()
    exponent_arithmetic()
    REPORT['status'] = 'PASS'
    REPORT['scope'] = ('Finite algebra and explicit interface counterexamples only. '
                       'Does not prove asymptotic estimates, original W_alpha source, '
                       'frequency-dependent four-column masks, or Goldbach.')
    REPORT['manuscript_sha256'] = hashlib.sha256((HERE / 'spectral_round24.md').read_bytes()).hexdigest()
    REPORT['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (HERE / 'spectral_round24_certificate.json').write_text(
        json.dumps(REPORT, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(REPORT, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
