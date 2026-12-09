#!/usr/bin/env python3
"""Exact finite checks for R35; no Goldbach or original-source asymptotic claim."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import json


BASE = [
    [1, 1, 1, -1],
    [1, 1, -1, 1],
    [1, -1, 1, 1],
    [-1, 1, 1, 1],
]


def kron(a, b):
    return [[x * y for x in row_a for y in row_b]
            for row_a in a for row_b in b]


def exact_sep_norm_small(a):
    """Max over b signs; the maximizing a signs give sum(abs(A b))."""
    n = len(a)
    return max(sum(abs(sum(row[j] * signs[j] for j in range(n)))
                   for row in a)
               for signs in product((-1, 1), repeat=n))


def check_hadamard(k):
    h = [[1]]
    for _ in range(k):
        h = kron(h, BASE)
    d, r = len(h), 2**k
    assert d == r*r
    assert all(h[i][j] == h[j][i] for i in range(d) for j in range(d))
    assert all(sum(row) == r for row in h)
    # Integer orthogonality, with no numerical eigenvalue calculation.
    for i in range(d):
        for j in range(d):
            assert sum(h[i][a] * h[j][a] for a in range(d)) == (d if i == j else 0)
    m = [[(1 + x)//2 for x in row] for row in h]
    ones = d*(d+r)//2
    assert sum(map(sum, m)) == ones
    assert all(sum(row) == (d+r)//2 for row in m)
    assert all(sum(m[i][j] for i in range(d)) == (d+r)//2 for j in range(d))
    pair = sum(m[i][j] * h[i][j] for i in range(d) for j in range(d))
    sep = d*r  # Upper: Cauchy + exact orthogonality; lower: all-one vectors.
    assert pair == ones
    assert sum(map(sum, h)) == sep
    lower = F(pair, sep)
    assert lower == F(1+r, 2)
    if d <= 16:
        assert exact_sep_norm_small(h) == sep

    ell, eta = F(10), F(1, 100)
    zeta = F(d+r, 2*d)
    bad_b = eta/2
    good_b = (ell-zeta*bad_b)/(1-zeta)
    assert 0 < bad_b < eta < ell < good_b
    b = [[bad_b if x else good_b for x in row] for row in m]
    assert all(sum(row) == d*ell for row in b)
    assert all(sum(b[i][j] for i in range(d)) == d*ell for j in range(d))
    assert all(int(b[i][j] < eta) == m[i][j] for i in range(d) for j in range(d))
    kap = (good_b-bad_b)/2
    assert all(b[i][j]-ell == -kap*(h[i][j]-F(1,r))
               for i in range(d) for j in range(d))
    # The actual R35.R6 algebra, on this expressly non-arithmetic diagnostic model.
    bad_mass = F(ones)
    selected_deficit = sum((ell-b[i][j])*m[i][j] for i in range(d) for j in range(d))
    assert (ell-eta)*bad_mass <= selected_deficit
    assert selected_deficit == (ell-bad_b)*bad_mass
    # The centered matrix annihilates constants; its square identity proves its op bound.
    # (H-J/r)^2=dI-J, since HJ=JH=rJ and J^2=dJ.
    for i in range(min(d, 8)):
        for j in range(min(d, 8)):
            lhs = sum((F(h[i][a])-F(1,r))*(F(h[a][j])-F(1,r))
                      for a in range(d))
            assert lhs == (d if i == j else 0)-1
    norm_upper_normalized = kap/(ell*r)
    eps = F(1, 10)
    approximate_price_lower = lower-eps*r
    assert approximate_price_lower == F(1,2)+F(2*r,5)
    return {
        "k": k, "d": d, "sqrt_d": r,
        "ones": ones,
        "exact_separable_norm_of_witness": sep,
        "exact_mask_witness_pairing": pair,
        "mask_separation_price_lower_bound": str(lower),
        "bad_fraction": str(zeta),
        "positive_supply_model": {
            "ell": str(ell), "eta": str(eta),
            "bad_supply": str(bad_b), "good_supply": str(good_b),
            "all_row_and_column_means": str(ell),
            "normalized_separable_error_upper": str(norm_upper_normalized),
            "not_original_arithmetic_source": True,
        },
        "l1_approximation_tolerance": str(eps),
        "approximate_separation_price_lower_bound": str(approximate_price_lower),
    }


def isprime(n):
    if n < 2:
        return False
    return all(n % p for p in range(2, isqrt(n)+1))


def check_integer_grid():
    pscale, qscale = 16, 128
    ps = [17, 19, 23, 29]
    qs = [131, 137, 139, 149]
    assert all(isprime(p) and pscale < p <= 2*pscale for p in ps)
    assert all(isprime(q) and qscale < q <= 2*qscale for q in qs)
    assert 2*pscale < qscale
    cores = [p*q for p in ps for q in qs]
    assert len(set(cores)) == 16
    for p in ps:
        for q in qs:
            c = p*q
            assert c > 2*qscale
            factorizations = [(a, c//a) for a in range(1,2*pscale+1)
                              if c%a == 0 and c//a <= 2*qscale]
            assert factorizations == [(p,q)]
    return {"p": ps, "q": qs, "unique_oriented_products": 16,
            "factor_caps": [2*pscale,2*qscale,1],
            "only_multiplicative_coordinate_test": True,
            "no_reflected_prime_or_original_label_claim": True}


def main():
    theta = F(7,32)
    moving = (5-theta)/8
    fixed_old = (5-4*theta)/(8-6*theta)
    assert moving == F(153,256)
    assert fixed_old == F(66,107)
    assert F(2,3)-moving == F(53,768)
    assert F(2,3)-F(5,8) == F(1,24)
    out = {
        "round": 35, "route": 2,
        "status": "PASS_FINITE_IDENTITIES_ONLY",
        "arithmetic_ABS_proved": False,
        "original_signed_energy_proved": False,
        "strong_Goldbach_proved": False,
        "method": "Python standard library; exact integers and fractions; no random sampling",
        "source_level_arithmetic": {
            "theta": str(theta), "moving_residue_level": str(moving),
            "fixed_residue_old_level": str(fixed_old),
            "gap_to_two_thirds": str(F(2,3)-moving),
            "hypothetical_five_eighths_gap": str(F(1,24)),
            "all_levels_still_require_source_weight_hypotheses": True,
        },
        "hadamard_checks": [check_hadamard(k) for k in range(1,5)],
        "integer_coordinate_grid": check_integer_grid(),
        "scope": [
            "No numerical eigenvalue is used as proof.",
            "The positive supply matrices are deliberately abstract diagnostic models.",
            "No finite test certifies the original reflected-prime source or an asymptotic estimate.",
            "General proofs are in ratios_round35.md.",
        ],
    }
    dest = Path(__file__).with_name("ratios_round35_certificate.json")
    dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status": out["status"], "dimensions": [4,16,64,256],
                      "exact_product_grid": 16,"output": dest.name},ensure_ascii=False))


if __name__ == "__main__":
    main()
