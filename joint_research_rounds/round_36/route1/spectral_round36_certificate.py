#!/usr/bin/env python3
"""Exact finite checks for spectral R36; not an infinite-parameter proof.

Uses only Python's standard library. No floating point or approximate character
values enter a certificate. Run this file from any working directory.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
PARENT = "9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed"


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def conv(a, b, p):
    out = Counter()
    for x, u in a.items():
        for y, v in b.items():
            out[x * y % p] += u * v
    return out


def power(a, k, p):
    out = Counter({1: 1})
    for _ in range(k):
        out = conv(out, a, p)
    return out


def norm_sq(a):
    return sum(v * v for v in a.values())


def moment(a, k, p):
    # Multiplicative character orthogonality: E_chi |A(chi)|^(2k).
    return norm_sq(power(a, k, p))


def integer_product_hist(labels, k):
    out = Counter()
    for tup in product(labels, repeat=k):
        a = 1
        for m in tup:
            a *= m
        out[a] += 1
    return out


# 1. Inverse Fourier normalized on characters, counting on rows.
# Walsh characters are exact integers. A_j is a signed perfect square, so that
# |A_j|^(3/2) is an integer and HY's endpoint powers can be compared exactly.
walsh_cases = []
for bits in (1, 2, 3, 4):
    n = 1 << bits
    arrays = [
        ("constant_dual", [1] * n),
        ("principal_delta", [4] + [0] * (n - 1)),
        ("nonprincipal_delta", [0, 4] + [0] * (n - 2)),
    ]
    for seed in range(3):
        a = []
        for j in range(n):
            q = (3 * j + seed) % 5 - 2
            a.append((-1 if (j + seed) % 2 else 1) * q * q)
        arrays.append((f"signed_squares_{seed}", a))
        arrays.append((f"centered_signed_squares_{seed}", [0] + a[1:]))
    for name, a in arrays:
        f = [F(sum(aj * (-1 if (r & j).bit_count() % 2 else 1)
                   for j, aj in enumerate(a)), n) for r in range(n)]
        for aj in a:
            assert isqrt(abs(aj)) ** 2 == abs(aj)
        lhs = sum(abs(fr) ** 3 for fr in f)
        rhs = F(sum(isqrt(abs(aj)) ** 3 for aj in a), n) ** 2
        assert lhs <= rhs
        assert sum(f) == a[0]
        if a[0] == 0:
            assert sum(f) == 0
        if name in {"constant_dual", "principal_delta", "nonprincipal_delta"}:
            assert lhs == rhs
        walsh_cases.append(dict(bits=bits, name=name, centered=a[0] == 0,
                                row_cubic=str(lhs), normalized_dual_bound=str(rhs)))


# 2. Initial-interval sixth moments in the exact no-wrap range.
sixth_cases = []
for p in (29, 43, 67, 101, 127):
    assert prime(p)
    u = 1
    while u ** 3 < p:
        raw = integer_product_hist(range(1, u + 1), 3)
        modular = power(Counter({m: 1 for m in range(1, u + 1)}), 3, p)
        assert max(raw) < p
        assert dict(raw) == dict(modular)
        exact = norm_sq(raw)
        assert exact == moment(Counter({m: 1 for m in range(1, u + 1)}), 3, p)
        bound = max(raw.values()) * u ** 3
        assert exact <= bound
        assert F(u ** 6, p - 1) <= exact  # The principal contribution is included.
        sixth_cases.append(dict(p=p, U=u, sixth_moment=exact,
                                 max_triple_coefficient=max(raw.values()), bound=bound))
        u += 1

# A genuine collision if the U^3<p premise is discarded.
wrap_p, wrap_u = 29, 4
wrap_raw = integer_product_hist(range(1, wrap_u + 1), 3)
wrap_modular = power(Counter({m: 1 for m in range(1, wrap_u + 1)}), 3, wrap_p)
assert 32 in wrap_raw and 3 in wrap_raw and (32 - 3) % wrap_p == 0
assert wrap_u ** 3 >= wrap_p
assert norm_sq(wrap_modular) > norm_sq(wrap_raw)
wrap_example = dict(p=wrap_p, U=wrap_u, A=32, B=3,
                    A_triple=[2, 4, 4], B_triple=[1, 1, 3],
                    integer_sixth=norm_sq(wrap_raw),
                    modular_sixth=norm_sq(wrap_modular))


# 3. Actual prime-modulus congruence rows, exact centering, and the NEW
# combined 8/8/6/4 HY bound. All finite h weights remain positive and rational.
# Finite h support here tests the finite identity, not the manuscript's
# infinite Schwartz estimate (whose proof is in the manuscript).
row_cases = []
for p in (43, 67, 101, 127):
    max_u = 1
    while (max_u + 1) ** 3 < p:
        max_u += 1
    for u in (1, max_u):
        for ell_labels in ((2, 3), (3, 5), (5, 7)):
            L = 2 + (p + u + ell_labels[0]) % 4
            Hscale = 1 + u % 3
            d_weights = {2: 1, 3: 2, 5: 3}
            assert all(prime(q) and q < p for q in d_weights)
            assert all(prime(q) and q < p for q in ell_labels)
            D = Counter(d_weights)
            P = Counter(q * q % p for q in ell_labels)
            M = Counter({m: 1 for m in range(1, u + 1)})
            B = Counter()
            signed_h = []
            for h in range(-L, L + 1):
                if h % p:
                    weight = L + 1 - abs(h)
                    signed_h.append((h, weight))
                    B[h % p] += weight

            direct = Counter()
            for d, wd in d_weights.items():
                for ell in ell_labels:
                    for m in range(1, u + 1):
                        den = d * ell * ell * m % p
                        for h, wh in signed_h:
                            direct[h * pow(den, -1, p) % p] += Hscale * wd * wh
            den_conv = conv(conv(D, P, p), M, p)
            inverse_den = Counter({pow(a, -1, p): w for a, w in den_conv.items()})
            by_conv = conv(inverse_den, B, p)
            by_conv = Counter({r: Hscale * w for r, w in by_conv.items()})
            assert direct == by_conv
            mass = Hscale * sum(D.values()) * sum(P.values()) * sum(M.values()) * sum(B.values())
            assert sum(direct.values()) == mass
            mean = F(mass, p - 1)
            centered = [F(direct[r]) - mean for r in range(1, p)]
            assert sum(centered) == 0
            row_cube = sum(abs(v) ** 3 for v in centered)
            assert sum(v * v for v in centered) == norm_sq(direct) - F(mass * mass, p - 1)

            d8, p8 = moment(D, 4, p), moment(P, 4, p)
            m6, h4 = moment(M, 3, p), moment(B, 2, p)
            assert m6 == norm_sq(integer_product_hist(range(1, u + 1), 3))
            lhs = row_cube ** 8
            rhs = Hscale ** 24 * d8 ** 3 * p8 ** 3 * m6 ** 4 * h4 ** 6
            assert lhs <= rhs
            row_cases.append(dict(p=p, U=u, ell_labels=list(ell_labels), L=L, H=Hscale,
                                  mean=str(mean), centered_cube=str(row_cube),
                                  D8=d8, P8=p8, M6=m6, H4=h4,
                                  cube_to_eighth=str(lhs), holder_rhs=str(rhs)))


# 4. Zero principal Fourier coefficient and positive pre-centered rows do not
# give any uniform extra saving in the universal HY constant.
sharp_cases = []
for p in (3, 5, 7, 11, 43, 101):
    n = p - 1
    legendre = {r: (1 if pow(r, (p - 1) // 2, p) == 1 else -1) for r in range(1, p)}
    assert sum(legendre.values()) == 0
    assert all(legendre[r * s % p] == legendre[r] * legendre[s]
               for r in legendre for s in legendre)
    positive = {r: 1 + legendre[r] for r in legendre}
    assert set(positive.values()) == {0, 2}
    assert F(sum(positive.values()), n) == 1
    assert sum(abs(positive[r] - 1) ** 3 for r in positive) == n
    assert sum(legendre[r] * legendre[r] for r in legendre) == n
    # The unique nonzero Fourier coefficient is n at the nonprincipal
    # quadratic character: (E |A|^(3/2))^2 = n, without numerical radicals.
    sharp_cases.append(dict(p=p, row_cubic=n, exact_HY_rhs=n,
                            nonzero_character="quadratic_nonprincipal",
                            positive_row_values=[0, 2]))


# 5. Rational exponents and a diagnostic grid for the proved all-k method
# obstruction. The manuscript proves the all-integer statement; a finite
# search alone is not treated as that proof.
modulus_exp = F(13, 20)


def moment_exp(length, x):
    return max(length, 2 * length - modulus_exp * x)


def cost(length, x):
    return moment_exp(length, x) + x / 4


def available_min_cost(length):
    endpoints = [F(0)] + [F(1, k) for k in range(1, 65)]
    vals = [(cost(length, x), x) for x in endpoints]
    return min(vals)


method_cases = []
intervals = [(F(0), F(2, 15)), (F(2, 15), F(17, 120)),
             (F(17, 120), F(57, 400)), (F(57, 400), F(7, 48))]
seen = set()
for left, right in intervals:
    for t in range(21):
        beta = left + (right - left) * F(t, 20)
        if beta in seen:
            continue
        seen.add(beta)
        lengths = [F(7, 40), beta, F(1, 2) - 2 * beta, F(13, 40)]
        assert sum(lengths) == 1 - beta
        minima = [available_min_cost(a) for a in lengths]
        total = sum(v for v, _ in minima)
        continuous_lower = F(18, 13) * (1 - beta)
        assert total >= continuous_lower
        assert total >= F(6, 5)
        if beta >= F(2, 15):
            if beta <= F(17, 120):
                formula = F(223, 150) - 2 * beta
            elif beta <= F(57, 400):
                formula = F(361, 300)
            else:
                formula = F(323, 240) - beta
            assert total == formula
        method_cases.append(dict(beta=str(beta), finite_grid_min_cost=str(total),
                                 continuous_lower=str(continuous_lower),
                                 minimizing_x=[str(x) for _, x in minima]))

xs = [F(1, 4), F(1, 4), F(1, 3), F(1, 2)]
assert sum(xs) == F(4, 3)
assert F(2) / (2 - sum(xs)) == 3
threshold = F(7, 48)
threshold_lengths = [F(7, 40), threshold, F(1, 2) - 2 * threshold, F(13, 40)]
assert sum(cost(l, x) for l, x in zip(threshold_lengths, xs)) == F(6, 5)
assert (sum(moment_exp(l, x) for l, x in zip(threshold_lengths, xs)) - F(7, 10)) / (2 - sum(xs)) == F(1, 4)
assert F(17, 120) < threshold
assert F(9, 40) < F(1, 4)
assert F(323, 240) - threshold == F(6, 5)

options = []
for label, beta in (("lower_cutoff", F(3, 20)), ("preserve_round35_price", F(61, 400))):
    row_exp = max(F(15, 32) - F(3, 2) * beta, F(9, 40))
    lowmode_price = F(27, 20) + row_exp
    total_price = max(F(763, 480), lowmode_price)
    assert beta > threshold > F(17, 120)
    assert 3 * (F(1, 2) - 2 * beta) < modulus_exp
    assert total_price < F(8, 5)
    assert beta < F(41, 200)
    options.append(dict(label=label, beta=str(beta), bad_row_exponent=str(row_exp),
                        lowmode_price=str(lowmode_price), hard_price=str(total_price),
                        margin=str(F(8, 5) - total_price)))
assert options[0]["bad_row_exponent"] == "39/160"
assert options[0]["hard_price"] == "51/32"
assert options[0]["margin"] == "1/160"
assert options[1]["bad_row_exponent"] == "6/25"
assert options[1]["hard_price"] == "159/100"
assert options[1]["margin"] == "1/100"

main = HERE / "spectral_round36.md"
out = {
    "round": 36,
    "status": "FINITE_CHECKS_PASS_NOT_GOLDBACH_PROOF",
    "parent_commit": PARENT,
    "main_sha256": hashlib.sha256(main.read_bytes()).hexdigest(),
    "certificate_arithmetic": "integer_and_rational_only",
    "checks": {
        "walsh_HY_normalization": len(walsh_cases),
        "initial_interval_no_wrap_sixth_moments": len(sixth_cases),
        "deliberate_sixth_moment_wrap_counterexample": 1,
        "direct_prime_modulus_rows_and_cubic_8_8_6_4_bound": len(row_cases),
        "positive_centered_HY_sharpness": len(sharp_cases),
        "method_cost_rational_diagnostic_grid": len(method_cases),
        "distinct_cutoff_price_options": len(options),
    },
    "unconditional_options": options,
    "method_threshold": "7/48",
    "no_wrap_sixth_threshold_strict": "17/120",
    "HM12_used": False,
    "GRH_used": False,
    "walsh_cases": walsh_cases,
    "sixth_moment_cases": sixth_cases,
    "wrap_example": wrap_example,
    "row_cases": row_cases,
    "HY_sharpness_cases": sharp_cases,
    "method_diagnostic_cases": method_cases,
    "boundary": "Finite exact identities and inequalities only. The general arithmetic estimates and the all-fixed-integer-moment obstruction are proved in the manuscript. No Lean, GRH supplier, infinite-parameter theorem, or Goldbach proof was machine-verified by this script.",
}
(HERE / "spectral_round36_certificate.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": out["status"], "checks": out["checks"],
                  "main_sha256": out["main_sha256"]}, ensure_ascii=False))
