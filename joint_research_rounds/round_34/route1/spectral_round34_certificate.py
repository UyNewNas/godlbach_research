#!/usr/bin/env python3
"""Exact finite diagnostics for R34; these do not prove asymptotic estimates.

Standard library only. Run from any cwd. The main text and inherited inputs are
hard-bound; a changed proof file is not silently certified.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
R34 = HERE.parent
BINDINGS = {
    "main": (HERE / "spectral_round34.md", "91438c7afaee7c57f679d91b45b6b5c122d54c1da2c29c573b358b5068f90db9"),
    "round33": (R34 / "prior_round33/route1/spectral_round33.md", "dde5240102efe82653b765d27989897d21a770a5cab195ac69501d5c16a707c4"),
    "round32": (R34 / "prior_round33/prior_round32/route1/spectral_round32.md", "1d805ebb3f7a914e87b3f85c5da6dde0353c0c44cc34d70deb0738729b85c9bd"),
    "round30": (R34 / "prior_round33/prior_round32/prior_round31/prior_round30/route1/spectral_round30.md", "b1b519a8f6c85531778a9dc477e176f1d3ae0c580ec5c7c3f271e61cdfbe3d5d"),
}


def bind_inputs():
    out = {}
    for label, (path, expected) in BINDINGS.items():
        actual = sha256(path.read_bytes()).hexdigest()
        assert actual == expected, (label, "proof hash changed", actual)
        out[label] = {"relative_path": str(path.relative_to(R34)), "sha256": actual}
    return out


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


# Gaussian rationals, represented by a pair of exact fractions.
ZERO = (F(0), F(0))


def cadd(a, b):
    return a[0] + b[0], a[1] + b[1]


def cmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def cnorm2(a):
    return a[0] ** 2 + a[1] ** 2


def complex_product_energy(p, measure):
    products = defaultdict(lambda: ZERO)
    for x, ax in measure.items():
        for y, ay in measure.items():
            r = x * y % p
            products[r] = cadd(products[r], cmul(ax, ay))
    return sum((cnorm2(v) for v in products.values()), F(0))


def prime_square_fourth():
    cases = 0
    for p, labels in [(101, [2, 3]), (211, [2, 3, 5]),
                      (401, [2, 3, 5, 7]), (809, [2, 3, 5, 7, 11])]:
        K = (max(labels) + 1) // 2
        assert is_prime(p) and 8 * K * K < p
        assert all(is_prime(l) for l in labels)
        for seed in range(10):
            weights = [(F((j + seed) % 5 - 2, 1 + seed % 3),
                        F((2 * j + seed) % 7 - 3, 1 + seed % 2))
                       for j in range(len(labels))]
            measure = {l * l % p: a for l, a in zip(labels, weights)}
            second = sum((cnorm2(a) for a in weights), F(0))
            diagonal = sum((cnorm2(a) ** 2 for a in weights), F(0))
            assert complex_product_energy(p, measure) == 2 * second ** 2 - diagonal
            cases += 1
    return cases


def coupled_prime_fourth():
    """Finite exact check of (34.18), including nonconstant d weights."""
    p, ds, ls = 20011, [7, 11], [2, 3]
    assert is_prime(p) and max(ds) ** 2 * max(ls) ** 4 < p
    assert set(ds).isdisjoint(ls)
    cases = 0
    for seed in range(8):
        dweights = {d: (F(seed + j + 1, j + 1), F(0)) for j, d in enumerate(ds)}
        lweights = {l * l: (F(seed + j + 2, j + 2), F(j - 1, 3)) for j, l in enumerate(ls)}
        combined = {d * l2: cmul(a, b) for d, a in dweights.items() for l2, b in lweights.items()}
        lhs = complex_product_energy(p, combined)
        rhs = complex_product_energy(p, dweights) * complex_product_energy(p, lweights)
        assert lhs == rhs
        cases += 1
    return cases


def convolution(p, a, b):
    out = defaultdict(F)
    for x, ax in a.items():
        for y, by in b.items():
            out[x * y % p] += ax * by
    return dict(out)


def energy(p, a):
    return sum((v * v for v in convolution(p, a, a).values()), F(0))


def mean_and_variance():
    """Character-free exact orthogonality and both Cauchy allocations.

Rational d weights test the general weighted identity; no numerical values of
log primes or an infinite Schwartz tail are being certified by these examples.
"""
    cases = 0
    max_rows = 0
    for p in [43, 59, 83, 131]:
        n = p - 1
        d = {5: F(2), 7: F(3)}
        ell = {4: F(1), 9: F(1)}
        h = defaultdict(F)
        for k in list(range(-7, 0)) + list(range(1, 8)) + [p + 1, -p - 2]:
            h[k % p] += F(3, 3 + abs(k)) ** 4
        h = dict(h)
        H = F(3, 2)
        for mlength in [1, 3, 5, 8]:
            m = {j: F(1) for j in range(1, mlength + 1)}
            denominator = convolution(p, convolution(p, d, ell), m)
            rows = {r: H * sum((az * h.get(r * z % p, 0) for z, az in denominator.items()), F(0))
                    for r in range(1, p)}
            total_d, total_p, total_m, total_h = map(sum, [d.values(), ell.values(), m.values(), h.values()])
            mean = H * total_d * total_p * total_m * total_h / n
            assert sum(rows.values()) == n * mean
            variance = sum(((v - mean) ** 2 for v in rows.values()), F(0))
            corr = {t: sum((bx * h.get(x * t % p, 0) for x, bx in h.items()), F(0))
                    for t in range(1, p)}
            second = H ** 2 * sum((az * aw * corr[w * pow(z, -1, p) % p]
                                    for z, az in denominator.items() for w, aw in denominator.items()), F(0))
            assert variance == second - n * mean ** 2
            # (34.9): D and M in L-infinity, P and h in normalized L4.
            ep, eh, em = energy(p, ell), energy(p, h), energy(p, m)
            assert variance ** 2 <= H ** 4 * total_d ** 4 * total_m ** 4 * ep * eh
            # Nonprincipal fourth moment means subtracting the exact chi0 term /n.
            em_non = em - total_m ** 4 / n
            eh_non = eh - total_h ** 4 / n
            assert em_non >= 0 and eh_non >= 0
            assert variance ** 2 <= H ** 4 * total_d ** 4 * total_p ** 4 * em_non * eh_non
            cases += 1
            max_rows = max(max_rows, n)
    return {"cases": cases, "largest_group_rows": max_rows,
            "weights": "exact positive rational majorants; m is a complete initial interval"}


def c1(a, b):
    return max(abs(a), abs(a + b)) + abs(b)


def h1_pair(a, b, c, d):
    # Integral on tau in [1,2] of f*g + f'*g', for affine real f,g.
    return a * c + (a * d + b * c) / 2 + F(4, 3) * b * d


def original_low_mode():
    cases = 0
    for p in [5, 7, 11, 13]:
        n = p - 1
        for seed in range(5):
            mass = [F(1 + (j * j + seed * j + 3) % 17) for j in range(n)]
            W = sum(mass)
            fs = [W / n ** 2 + (1 - F(2, n)) * m for m in mass]
            Z = sum((1 / f for f in fs), F(0))
            assert sum(fs) == (1 - F(1, n)) * W
            assert Z >= F(n ** 2, 1) / sum(fs)
            atoms = [[(f / 4, f / 8), (-f / 4, f / 8)] for f in fs]
            cap = F(1)
            for f, aa in zip(fs, atoms):
                assert sum((c1(a, b) for a, b in aa), F(0)) <= cap * f
                assert all(h1_pair(a, b, a, b) <= 2 * c1(a, b) ** 2 for a, b in aa)
            # Fixed selectors and a nonpositive arbitrary mask; no PSD assumption.
            I = [j for j in range(n) if (j + seed) % 3 == 0]
            J = [j for j in range(n) if (2 * j + seed) % 4 != 0]
            value = F(0)
            for r in I:
                for s in J:
                    for ai, (a, b) in enumerate(atoms[r]):
                        for bi, (c, d) in enumerate(atoms[s]):
                            mask = [-1, 0, 1][(r + 2 * s + ai + bi + seed) % 3]
                            value -= mask * h1_pair(a, b, c, d) / (Z * fs[r] * fs[s])
            assert abs(value) <= 2 * cap ** 2 * len(I) * len(J) / Z
            cases += 1
    return cases


def exponents():
    beta = F(49, 200)
    p, H, M, T, B = F(13, 20), F(13, 40), F(1, 2), F(7, 40), F(27, 40)
    rows = H + p - 3 * beta
    low = p + (2 * B - p) + rows
    assert rows == F(6, 25) and low == F(159, 100)
    assert low > F(763, 480) and F(8, 5) - low == F(1, 100)
    assert (H + 2 * B + p - F(8, 5)) / 3 == F(29, 120)
    assert 2 * T + 4 * F(3, 40) == p
    assert H + p - T == F(4, 5)
    assert (M - p / 2) / 2 == F(7, 80)
    assert H + p - M == F(19, 40)
    assert H + p / 2 - 2 * F(1, 400) == F(129, 200)
    assert p - F(1, 400) == F(259, 400)
    assert 2 * B + F(19, 40) == F(73, 40)
    assert F(3, 8) < F(19, 40)
    assert H + p - 3 * F(1, 6) == F(19, 40)
    # Original threshold accounting: total > U/4 and high <= U/8 forces mid > U/8.
    for den in [8, 16, 32, 64]:
        for high_num in range(den // 8 + 1):
            high = F(high_num, den)
            for total_num in range(den // 4 + 1, den + 1):
                assert F(total_num, den) - high > F(1, 8)
    return {"hi_square_beta": str(beta), "hi_rows": str(rows),
            "new_bad_output": str(low), "identity_part": str(F(763, 480)),
            "all_original_bad_rows": str(F(19, 40)),
            "all_bad_absolute_price_still_fails": str(F(73, 40))}


def main():
    result = {
        "status": "PASS",
        "scope": "exact finite diagnostics only; analytic proofs and source gates remain separate",
        "bindings": bind_inputs(),
        "prime_square_gaussian_rational_fourth_cases": prime_square_fourth(),
        "combined_d_square_prime_fourth_cases": coupled_prime_fourth(),
        "centered_row_variance": mean_and_variance(),
        "original_Z_low_mode_affine_H1_cases": original_low_mode(),
        "exact_exponents": exponents(),
        "not_certified": ["Goldbach", "full historical SOURCE", "unbounded nu weights",
                          "infinite Schwartz tail by enumeration", "remaining middle-square bad outputs",
                          "upstream F squared cost", "prime-power and other delta sources"],
    }
    destination = HERE / "spectral_round34_certificate.json"
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
