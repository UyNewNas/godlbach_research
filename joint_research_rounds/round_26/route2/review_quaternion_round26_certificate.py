#!/usr/bin/env python3
"""Independent exact finite verification of the R26 CRT identities."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "route3" / "quaternion_round26.md"
counts = Counter()


def jacobi(a, n):
    assert n > 0 and n % 2
    a %= n
    value = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                value = -value
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            value = -value
        a %= n
    return value if n == 1 else 0


primes = (3, 5, 7, 11)
factors = {prod(s): s for k in range(5) for s in combinations(primes, k)}
moduli = sorted(n for n in factors if n > 1)
mu = {n: (-1)**len(factors[n]) for n in factors}
U = {n: prod(p-1-jacobi(-1, p) for p in factors[n]) for n in factors}
A = {n: prod(p*(p-1-jacobi(-1, p))-1 for p in factors[n]) for n in factors}
for n in moduli:
    vals = [jacobi(1+t*t, n) for t in range(n)]
    assert sum(vals) == mu[n]
    assert sum(j*j for j in vals) == U[n]
    variance = F(sum((n*j)**2 for j in vals), n)-mu[n]**2
    assert variance == n*U[n]-1
    counts["complete_Jacobi_mean_second_moment"] += 1


L = lcm(*moduli)
rows = {n: [n*jacobi(1+t*t, n) for t in range(L)] for n in moduli}
for n in moduli:
    for m in moduli:
        joint = F(sum(x*y for x, y in zip(rows[n], rows[m])), L)
        covariance = joint-mu[n]*mu[m]
        g = gcd(n, m)
        assert covariance == mu[n]*mu[m]*(g*U[g]-1)
        counts["exact_CRT_covariances"] += 1


weight_families = [
    {n: F(1) for n in moduli},
    {n: F((-1)**i, i+1) for i, n in enumerate(moduli)},
    {n: F((i % 5)-2, 7) for i, n in enumerate(moduli)},
    {21: F(2), 33: F(-3), 35: F(1)},
]
for weights in weight_families:
    target = sum(w*mu[n] for n, w in weights.items())
    values = [
        sum(w*rows[n][t] for n, w in weights.items()) for t in range(L)
    ]
    assert sum(values)/L == target
    direct = sum((value-target)**2 for value in values)/L
    spectral = sum(
        A[d]*sum(w*mu[n] for n, w in weights.items() if n % d == 0)**2
        for d in moduli
    )
    assert direct == spectral
    # Pointwise orthogonal expansion, independently evaluating X_d.
    for t in range(L):
        expanded = F(0)
        for d in moduli:
            xd = prod(p*jacobi(1+t*t, p)+1 for p in factors[d])
            coefficient = mu[d]*sum(w*mu[n] for n, w in weights.items() if n % d == 0)
            expanded += coefficient*xd
        assert expanded == values[t]-target
    counts["weighted_orthogonal_variance_identities"] += 1
    counts["pointwise_CRT_orthogonal_expansions"] += L
    if min(weights) >= 20 and max(weights) < 40:
        assert direct >= sum(A[n]*w*w for n, w in weights.items())
        counts["dyadic_highest_divisor_lower_bounds"] += 1


for n in moduli:
    for h in range(1, 2*n//3+1):
        # Nearest integers to ±h/n lie among -1, 0, 1 in this range.
        error = min(abs(F(n*j, h)-1) for j in (-1, 0, 1))
        assert error >= F(1, 2)
        counts["equal_weight_lattice_checks"] += 1


for p, n in ((3, 5), (5, 21), (7, 15), (11, 105)):
    assert gcd(p, n) == 1
    for shift in (-17, 0, 1, 1000):
        vals = [
            p*n*jacobi(1+(t+shift)**2, p)*jacobi(1+t*t, n)
            for t in range(p*n)
        ]
        mean = F(sum(vals), p*n)
        variance = F(sum(z*z for z in vals), p*n)-mean**2
        assert mean == mu[p]*mu[n]
        assert variance == p*n*U[p]*U[n]-1
        counts["two_role_shifted_probe_checks"] += 1

result = {
    "status": "PASS",
    "source": str(SOURCE.relative_to(HERE.parent)),
    "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
    "checks": dict(counts),
    "scope": "Exact finite verification only; not a complexity lower bound or Goldbach proof.",
}
(HERE / "review_quaternion_round26_certificate.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
