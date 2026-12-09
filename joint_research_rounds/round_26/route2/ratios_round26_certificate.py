#!/usr/bin/env python3
"""Finite exact checks for Round 26 Ratios, not a proof of asymptotics."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
counts = Counter()


def bernoulli_states(qs):
    for bits in product((0, 1), repeat=len(qs)):
        prob = prod((q if b else 1-q) for q, b in zip(qs, bits))
        yield bits, prob


# Independently enumerate probability spaces; verify the new L1 formula.
q_families = [
    [F(1, 2)] * 7,
    [F(1, j) for j in (3, 5, 7, 11, 13, 17, 19)],
    [F(2, 3), F(3, 4), F(4, 5), F(5, 6), F(6, 7), F(7, 8)],
]
for qs in q_families:
    states = list(bernoulli_states(qs))
    assert sum(p for _, p in states) == 1
    counts["bernoulli_states"] += len(states)
    for k in range(1, len(qs) + 1):
        pq = sum(p for x, p in states if sum(x) >= k)
        rq = 1-pq
        mean_w = l1 = l2 = F(0)
        for x, p in states:
            w = F(sum(x) >= k, 1) / pq
            mean_w += p*w
            l1 += p*abs(w-1)
            l2 += p*(w-1)**2
        assert mean_w == 1
        assert l1 == 2*rq
        assert l2 == rq/pq
        counts["exact_L1_support_checks"] += 1


# Beta integrals via polynomial expansion, independently of the factorial form.
# t = 1-s, so density is k*binom(n,k)*t^(k-1)*(1-t)^(n-k).
for n in range(1, 65):
    for k in range(1, n+1):
        values = []
        for moment in (0, 1, 2):
            integral = sum(
                (F((-1)**j*comb(n-k, j), k+j+moment)
                 for j in range(n-k+1)),
                F(0),
            ) * k*comb(n, k)
            values.append(integral)
        assert values == [
            F(1),
            F(k, n+1),
            F(k*(k+1), (n+1)*(n+2)),
        ]
        counts["beta_kernel_moment_triples"] += 1


# A uniform ordering of n distinct labelled factors gives a uniform k-subset.
for n in range(1, 8):
    labels = tuple(range(n))
    perms = list(permutations(labels))
    counts["label_permutations"] += len(perms)
    for k in range(1, n+1):
        tally = Counter(tuple(sorted(order[:k])) for order in perms)
        assert len(tally) == comb(n, k)
        assert set(tally.values()) == {factorial(k)*factorial(n-k)}
        counts["uniform_subset_checks"] += 1


# Joint Poisson/Beta density after z=lambda*t, with common exp(-lambda) removed.
# All entries are exact rational numbers. No numerical exponentials are used.
for lam in (F(1, 3), F(3), F(17, 2), F(100)):
    for fraction in (F(1, 7), F(1, 2), F(6, 7)):
        z = lam*fraction
        for k in range(1, 21):
            for r in range(31):
                n = k+r
                lhs = (
                    lam**n / factorial(n)
                    * k*comb(n, k)
                    * (z/lam)**(k-1)
                    * (1-z/lam)**r / lam
                )
                rhs = (
                    z**(k-1)/factorial(k-1)
                    * (lam-z)**r/factorial(r)
                )
                assert lhs == rhs
                counts["poisson_beta_joint_density_checks"] += 1


# The formal power series for Poi(x) parity:
# exp(-x) * sum_r (-x)^r/r! = exp(-2x), coefficient by coefficient.
for degree in range(101):
    coeff = sum(
        (F((-1)**j, factorial(j))
         * F((-1)**(degree-j), factorial(degree-j))
         for j in range(degree+1)),
        F(0),
    )
    assert coeff == F((-2)**degree, factorial(degree))
    counts["parity_series_coefficients"] += 1


# Pointwise genuine squarefree factors: selecting arbitrary K factors does not
# change the corrected full sign; rational f_delta with delta=1 is multiplicative.
active = (3, 5, 7, 11, 13, 17)
outside = (19, 23)
rough = (101, 103)
for active_bits in product((0, 1), repeat=len(active)):
    primes_active = tuple(p for p, b in zip(active, active_bits) if b)
    n = len(primes_active)
    if n == 0:
        continue
    for out_bits in product((0, 1), repeat=len(outside)):
        primes_out = tuple(p for p, b in zip(outside, out_bits) if b)
        for rough_bits in product((0, 1), repeat=len(rough)):
            primes_rough = tuple(p for p, b in zip(rough, rough_bits) if b)
            all_primes = primes_active+primes_out+primes_rough
            m = prod(all_primes)
            mu_m = (-1)**len(all_primes)
            f_m = prod(F(p-1, p) for p in all_primes)
            for k in range(1, n+1):
                average = F(0)
                for chosen in combinations(primes_active, k):
                    chosen_set = set(chosen)
                    rest = tuple(p for p in all_primes if p not in chosen_set)
                    a, b = prod(chosen), prod(rest)
                    mu_b = (-1)**len(rest)
                    f_a = prod(F(p-1, p) for p in chosen)
                    f_b = prod(F(p-1, p) for p in rest)
                    assert a*b == m
                    assert (-1)**k*mu_b == mu_m
                    assert f_a*f_b == f_m
                    average += F((-1)**k*mu_b, comb(n, k))*f_a*f_b
                    counts["pointwise_corrected_sign_checks"] += 1
                assert average == mu_m*f_m
                counts["exact_selected_factor_averages"] += 1


# Precise obstruction to retaining an arbitrary rough sign in Chen-Stein:
# V=parity(X) makes X_i measurable from other coordinates plus V.
for qs in q_families:
    states = list(bernoulli_states(qs))
    full_signed_mean = F(0)
    for x, p in states:
        parity = (-1)**sum(x)
        attached_sign = parity
        full_signed_mean += p*parity*attached_sign
    assert full_signed_mean == 1
    drift_total = F(0)
    for i, qi in enumerate(qs):
        groups = defaultdict(list)
        for x, p in states:
            key = (x[:i]+x[i+1:], (-1)**sum(x))
            groups[key].append((x[i], p))
        drift = F(0)
        for entries in groups.values():
            mass = sum(p for _, p in entries)
            conditional_mean = sum(v*p for v, p in entries)/mass
            assert conditional_mean in (0, 1)
            drift += mass*abs(conditional_mean-qi)
        assert drift == 2*qi*(1-qi)
        drift_total += drift
        counts["exact_conditional_drift_coordinates"] += 1
    assert drift_total == 2*sum(qs)-2*sum(q*q for q in qs)
    counts["rough_parity_countermodels"] += 1


report = HERE / "ratios_round26.md"
result = {
    "status": "PASS",
    "scope": "Finite exact algebra checks only; analytic asymptotics are proved in the report.",
    "report": report.name,
    "report_sha256": sha256(report.read_bytes()).hexdigest(),
    "checks": dict(counts),
    "not_claimed": [
        "No estimate of the actual kappa-weighted rough-factor conditional covariance.",
        "No unconditional Goldbach proof.",
        "No Lean kernel verification.",
    ],
}
output = HERE / "ratios_round26_certificate.json"
output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
