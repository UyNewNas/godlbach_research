#!/usr/bin/env python3
"""Exact finite diagnostics for R33. They do not prove the asymptotic input."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
INPUTS = {
    "route1/spectral_round33.md": "dde5240102efe82653b765d27989897d21a770a5cab195ac69501d5c16a707c4",
    "prior_round32/route1/spectral_round32.md": "1d805ebb3f7a914e87b3f85c5da6dde0353c0c44cc34d70deb0738729b85c9bd",
    "prior_round32/prior_round31/prior_round30/route1/spectral_round30.md": "b1b519a8f6c85531778a9dc477e176f1d3ae0c580ec5c7c3f271e61cdfbe3d5d",
    "prior_round32/prior_round31/prior_round30/prior_round29/prior_round28/route1/spectral_round28.md": "7768aa2711c3b3f00cbfb919148c1a111de0af3ae2b3fad873317a028035762d",
    "prior_round32/prior_round31/prior_round30/prior_round29/prior_round28/prior_round27/route1/spectral_round27.md": "708a4c1597953cd78aa75f2858a7a549109bc412c75b7914f29e22c0c18e9e79",
}


def check_inputs():
    for relative, expected in INPUTS.items():
        actual = sha256((ROOT / relative).read_bytes()).hexdigest()
        assert actual == expected, (relative, actual, expected)


def canonical(mass):
    n = len(mass)
    assert n > 2 and sum(mass) > 0
    w = sum(mass)
    weights = [w / n**2 + (1 - F(2, n)) * m for m in mass]
    z = sum(1 / f for f in weights)
    prob = [1 / (z * f) for f in weights]
    assert sum(weights) == (1 - F(1, n)) * w
    assert sum(prob) == 1
    return weights, z, prob


def rectangular_blocks():
    cases = sign_cases = h1_cases = 0
    # B = F^{-1/2} Q F^{1/2} is rational even when Q itself has radicals.
    for n in (3, 5, 7, 9):
        for seed in range(4):
            mass = [F(((i + 2) ** 2 + seed * (i + 1)) % 13 + 1, seed + 1) for i in range(n)]
            f, z, prob = canonical(mass)
            b = [[F(i == j) - prob[i] for j in range(n)] for i in range(n)]
            # Original projection identity, with the original weighted metric.
            for i in range(n):
                for j in range(n):
                    assert sum(b[i][k] * b[k][j] for k in range(n)) == b[i][j]
                    assert f[i] * b[i][j] == f[j] * b[j][i]
            g = tuple(range(n // 2))
            e = tuple(range(n // 2, n))
            if len(e) > 4:
                e = e[:4]
            bound2 = len(e) ** 2 * sum(prob[i] ** 2 for i in g)
            for signs in product((-1, 1), repeat=len(e)):
                image = [sum(b[i][j] * s for j, s in zip(e, signs)) for i in g]
                norm2 = sum(x * x for x in image)
                assert norm2 <= bound2
                if len(set(signs)) == 1:
                    assert norm2 == bound2
                sign_cases += 1
            reverse2 = len(g) ** 2 * sum(prob[i] ** 2 for i in e)
            assert bound2 >= 0 and reverse2 >= 0
            # Disjoint-row original Gram is only the rank-one term.
            for i in g:
                for j in e:
                    gram = (F(i == j) / f[i]) - 1 / (z * f[i] * f[j])
                    assert gram == -1 / (z * f[i] * f[j])
            # Exact affine H^1 test of (33.6), including the derivative term.
            for pattern in range(3):
                ta = {i: f[i] * F((-1) ** (i + pattern), 3) for i in g}
                tb = {i: f[i] * F((-1) ** (2 * i + pattern), 5) for i in g}
                ma = {j: f[j] * F((-1) ** (j + pattern), 2) for j in e}
                mb = {j: f[j] * F((-1) ** (j + 1), 4) for j in e}
                energy = sum(ta[i] ** 2 + ta[i] * tb[i] + F(4, 3) * tb[i] ** 2 for i in g)
                pair = F(0)
                for i in g:
                    for j in e:
                        integral = (ta[i] * ma[j] + (ta[i] * mb[j] + tb[i] * ma[j]) / 2
                                    + F(4, 3) * tb[i] * mb[j])
                        pair -= integral / (z * f[i] * f[j])
                # Main values and derivatives are capped by F; K=1.
                assert all(abs(ma[j]) + abs(mb[j]) <= f[j] and abs(mb[j]) <= f[j] for j in e)
                assert pair**2 <= 2 * bound2 * energy
                h1_cases += 1
            cases += 1
    return {"canonical_projection_cases": cases, "signed_infinity_norm_cases": sign_cases,
            "exact_affine_H1_cases": h1_cases}


def nonlinear_cap():
    cases = 0
    for n in (4, 6, 9):
        for seed in range(4):
            weights, z, _ = canonical([F((i * i + seed) % 9 + 1, 3) for i in range(n)])
            for kcap in (F(1), F(3, 2), F(3)):
                for pattern in range(5):
                    tail = [kcap * weights[i] * F((i + pattern) % 5, 4) for i in range(n // 2)]
                    s = sum(t / weights[i] for i, t in enumerate(tail))
                    energy = sum(t * t for t in tail)
                    assert s**3 <= kcap * energy * z**2
                    jcard = n - n // 2
                    lval = s * kcap * jcard / z
                    assert lval**3 <= kcap**4 * jcard**3 * energy / z
                    cases += 1
    return cases


def saturated_profiles():
    cases, ratios = 0, []
    for n in (17, 31, 61, 101):
        for k in range(2, min(n // 4, 9) + 1):
            w = F(n * n, 7)
            levels = [F(k)] * k + [F(n * (n - 1) - k * k, n - k)] * (n - k)
            weights = [w * level / n**2 for level in levels]
            mass = [(f - w / n**2) / (1 - F(2, n)) for f in weights]
            assert min(mass) >= 0 and sum(mass) == w
            f, z, prob = canonical(mass)
            assert f == weights
            assert all(f[i] / 2 <= mass[i] for i in range(n))
            assert all(n * prob[i] <= 2 for i in range(k, n))
            # These two diagnostic vectors have disjoint row supports.
            energy = k * f[0] ** 2 / 4
            lval = F(k * (n - k), 4) / z
            assert energy == F(k**3, 4 * n**4) * w**2
            ratio = lval**3 / (n * w * energy)
            assert F(1, 1024) <= ratio <= 1
            assert min(f) > f[0] / 2  # All rows exceed this diagnostic threshold.
            ratios.append(ratio)
            cases += 1
    return {"cases": cases, "minimum_ratio_Lcubed_over_nWE": str(min(ratios)),
            "maximum_ratio_Lcubed_over_nWE": str(max(ratios)),
            "status": "abstract envelope model only; no actual Lambda/mu atoms constructed"}


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def prime_square_products():
    cases = 0
    for p, cutoff in ((101, 6), (503, 15), (2003, 31)):
        assert is_prime(p) and 2 * cutoff**2 < p
        labels = [v for v in range(2, cutoff + 1) if is_prime(v)]
        for size in range(1, len(labels) + 1):
            for subset in combinations(labels, size):
                for a in (1, 2, p - 1):
                    u = {a * ell * ell % p for ell in subset}
                    products = {left * right % p for left in u for right in u}
                    assert len(u) == size
                    assert len(products) == size * (size + 1) // 2
                    cases += 1
    for size in range(1, 45):
        exact = size * (size + 1) // 2
        assert (exact < 10 * size) == (size <= 18)
        assert (exact <= 10 * size) == (size <= 19)
    return cases


def exact_exponents():
    zeta = sigma = F(1, 400)
    kappa = F(1, 50)
    assert 2 * sigma + 3 * zeta < F(1, 40)
    empty = F(127, 80) - zeta
    nonempty = F(123, 80) - zeta + F(5, 2) * kappa
    thin = F(8, 5) - kappa
    assert empty == nonempty == F(317, 200)
    assert thin == F(79, 50) < empty
    assert max(empty, F(763, 480)) == F(763, 480) < F(8, 5)
    cap = F(15, 8) / 3 + F(33, 20) * F(2, 3)
    assert cap == F(69, 40) > F(8, 5)
    pexp, wexp, kexp = F(13, 20), F(27, 20), F(3, 8)
    floor = kexp + wexp - 2 * pexp
    e = kexp + 2 * floor
    l = kexp + wexp - pexp
    assert floor == F(17, 40) > F(1, 5)
    assert e == F(49, 40) and e + pexp == F(15, 8)
    assert l == F(43, 40) and l + pexp == F(69, 40)
    assert kexp < pexp - zeta
    hstar, usize = F(13, 40), F(7, 40)
    cg = [hstar, usize + 2 * hstar - pexp, F(3, 4) * usize + hstar - pexp / 4]
    assert cg == [F(13, 40), F(7, 40), F(47, 160)]
    assert max(cg) + hstar == F(13, 20) < F(27, 40)
    assert usize / pexp == F(7, 26)
    assert F(8, 5) - kappa / 2 == F(159, 100) < F(639, 400) < F(8, 5)
    return {"GE_hard": str(empty), "good_output_all_high_main": "763/480",
            "nonlinear_cap_cost": str(cap), "abstract_energy_total": "15/8",
            "abstract_lowmode_total": "69/40", "hypothetical_CG_count_terms": list(map(str, cg)),
            "CG_status": "not admissible: genuine prime-square tags have fixed-power doubling",
            "reopen_lowmode_gate": "639/400"}


def main():
    check_inputs()
    result = {"status": "PASS", "round": 33, "route": 1,
              "input_sha256": INPUTS, "exact_arithmetic": "Python Fraction and integer residues",
              "rectangular": rectangular_blocks(), "nonlinear_cap_cases": nonlinear_cap(),
              "saturated_profiles": saturated_profiles(),
              "prime_square_subset_cases": prime_square_products(), "exponents": exact_exponents(),
              "not_certified": ["the asymptotic mother bound", "the infinite arithmetic source bridge",
                                "the historical original F identity", "uniform SQTAIL",
                                "the bad-tail-output arithmetic estimate", "Goldbach", "Lean kernel proof"]}
    output = HERE / "spectral_round33_certificate.json"
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
