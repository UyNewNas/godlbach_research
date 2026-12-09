#!/usr/bin/env python3
"""Exact finite diagnostics for R27; the manuscript supplies general proofs."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def cofactors(z, i, j):
    return prod(z[k] for k in range(3) if k != i), prod(
        z[3 + k] for k in range(3) if k != j
    )


def total(z):
    return prod(z[:3]) + prod(z[3:])


def flow(z, i, j, t):
    a, b = cofactors(z, i, j)
    out = list(map(Fraction, z))
    out[i] += t * b
    out[j + 3] -= t * a
    assert total(out) == total(z)
    return tuple(out)


def integer_tuple(z):
    assert all(Fraction(v).denominator == 1 for v in z)
    return tuple(int(v) for v in z)


def main():
    initial = (251, 133597, 53623, 257, 65239, 106543)
    target = (251, 145933, 53623, 257, 71263, 88471)
    n = total(initial)
    assert n == 3584476860370 == total(target) and n % 2 == 0
    assert all(prime(v) for v in initial + target)
    assert len(set(initial)) == len(set(target)) == 6
    products = []
    for z in (initial, target):
        p, q = prod(z[:3]), prod(z[3:])
        assert gcd(p, q) == 1
        assert n <= 3 * p <= 2 * n and n <= 3 * q <= 2 * n
        products.append([p, q])
    word = [(2, 2, Fraction(213789)), (1, 1, Fraction(-24, n)),
            (2, 2, Fraction(-195717))]
    states = [initial]
    records = []
    for i, j, t in word:
        a, b = cofactors(states[-1], i, j)
        g = gcd(abs(a), abs(b))
        assert n % g == 0 and g % t.denominator == 0
        new = integer_tuple(flow(states[-1], i, j, t))
        records.append({"type": [i + 1, j + 1], "parameter": str(t),
                        "cofactor_gcd": g, "state_after": list(new)})
        states.append(new)
    assert states[-1] == target
    assert states[1][2] == n and states[1][5] == -2 * n
    assert records[1]["cofactor_gcd"] == n
    assert word[1][2].denominator > 1
    upper = tuple(max(x, y) for x, y in zip(initial, target))
    ratios = []
    for i, j in product(range(3), repeat=2):
        a, b = cofactors(initial, i, j)
        ratios += [Fraction(a, upper[3 + j]), Fraction(b, upper[i])]
    ratio = min(ratios)
    assert ratio == Fraction(16766423, 145933) and ratio > 114
    # Both original a1 lower exponents exceed 1/3.
    x = Fraction(2 * n, 3)
    assert (2 * initial[0]) ** 3 < x
    assert (2 * target[0]) ** 3 < x

    # All nine unit congruence gates on the same actual primitive point.
    gates = []
    for i, j in product(range(3), repeat=2):
        a, b = cofactors(initial, i, j)
        assert gcd(a, n) == gcd(b, n) == 1
        t = (-initial[i] * pow(b, -1, n)) % n
        z = integer_tuple(flow(initial, i, j, Fraction(t)))
        assert z[i] % n == z[j + 3] % n == 0
        u, v = z[i] // n, z[j + 3] // n
        assert a * u + b * v == 1
        for k, ell in product(range(3), repeat=2):
            if k != i and ell != j:
                aa, bb = cofactors(z, k, ell)
                assert gcd(abs(aa), abs(bb)) == n
                zz = integer_tuple(flow(z, k, ell, Fraction(3, n)))
                for kk, ll in product(range(3), repeat=2):
                    if kk != i and ll != j:
                        aaa, bbb = cofactors(zz, kk, ll)
                        assert gcd(abs(aaa), abs(bbb)) == n
        gates.append({"type": [i + 1, j + 1], "t0": t, "u": u, "v": v})

    # Reduced denominator iff output integral, including zeros and signs.
    examples = [(0, 3, 5, 2, 7, 11), (-2, 3, 5, 7, 11, 13),
                (2, 0, 5, 3, 7, 11), (2, 3, 5, 0, 7, 11),
                (6, 10, 15, 14, 21, 35), initial]
    checked = 0
    for z in examples:
        assert total(z) != 0
        for i, j in product(range(3), repeat=2):
            a, b = cofactors(z, i, j)
            g = gcd(abs(a), abs(b))
            assert g > 0 and total(z) % g == 0
            for numerator in (-3, -1, 1, 2):
                for denominator in range(1, 13):
                    t = Fraction(numerator, denominator)
                    out = flow(z, i, j, t)
                    integral = all(v.denominator == 1 for v in out)
                    assert integral == (g % t.denominator == 0)
                    checked += 1

    payload = {
        "status": "PASS",
        "scope": "exact finite diagnostics, not the proof of general theorems",
        "manuscript_sha256": sha256((HERE / "p7_round27.md").read_bytes()).hexdigest(),
        "N": n, "initial": list(initial), "target": list(target),
        "products": products, "word": records, "cross_ratio_min": str(ratio),
        "not_original_P5_P7_windows": True,
        "nine_exact_N_gates": gates,
        "integrality_equivalence_cases": checked,
        "general_results_are_proved_in_manuscript": True,
        "goldbach_proved": False
    }
    out = HERE / "p7_round27_certificate.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "N": n, "cross_ratio_min": str(ratio),
                      "cases": checked, "output": out.name}, ensure_ascii=False))


if __name__ == "__main__":
    main()
