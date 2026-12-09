#!/usr/bin/env python3
"""Exact original-line role diagnostic and localizing-moment obstruction."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def factors(n):
    out = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def jacobi(a, n):
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def J(n, t):
    return jacobi(1 + t * t, n)


def log_interval(x, count=40):
    x = F(x)
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    assert 1 <= x < 2

    def reduced(v):
        z = (v - 1) / (v + 1)
        low = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(count)), F(0))
        tail = 2 * z ** (2 * count + 1) / ((2 * count + 1) * (1 - z * z))
        return low, low + tail
    l2, u2 = reduced(F(2))
    lr, ur = reduced(x)
    return k * l2 + lr, k * u2 + ur


N, d, e = 100308, 29, 31
x = F(2 * N, 3)
support = []
for k in range((N + 3 * d - 1) // (3 * d), (N - 1) // (2 * d) + 1):
    if factors(k) != [k] or k <= d or (N - d * k) % e:
        continue
    n = (N - d * k) // e
    ff = factors(n)
    if len(ff) not in (1, 2) or len(set(ff)) != len(ff) or min(ff) <= e:
        continue
    if gcd(d * k, e * n) != 1:
        continue
    support.append({"k": k, "n": n, "factors": ff, "weight": 1,
                    "source_endpoint": d * k, "target_endpoint": e * n})
assert [(s["k"], s["n"]) for s in support] == [(1399, 1927), (1523, 1811), (1709, 1637)]
lx, ux = log_interval(x)
l29, u29 = log_interval(F(29))
assert ux < l29 * l29  # e^sqrt(log x) < 29, rigorous rational comparison.
assert d ** 7 >= x and e ** 9 >= x
assert d ** 125 >= x ** 27 and e ** 5 >= x  # both marker counts are zero.
assert d ** 100 <= x ** 49 and e ** 100 <= x ** 49  # stronger than both tag caps.
assert (d * e) ** 10 <= x ** 9
for s in support:
    assert N <= 3 * s["source_endpoint"] and 2 * s["source_endpoint"] < N
    assert N < 2 * s["target_endpoint"] and 3 * s["target_endpoint"] <= 2 * N
    assert all(p >= 29 for p in factors(s["k"]) + s["factors"])
    assert len(set([d] + factors(s["k"]))) == 2
    assert len(set([e] + s["factors"])) == 1 + len(s["factors"])

primes = sorted({p for s in support for p in s["factors"]})
vertex = {p: sum(p in s["factors"] for s in support) for p in primes}
edge = {tuple(s["factors"]): 1 for s in support if len(s["factors"]) == 2}
Wprime = {s["n"]: 1 for s in support if len(s["factors"]) == 1}
mass = len(support)
assert sum(vertex.values()) == len(Wprime) + 2 * len(edge)
V, T = {}, {}
for p in primes:
    vals = [p * J(p, t) + 1 for t in range(p)]
    up = p - 1 - jacobi(-1, p)
    assert sum(vals) == 0
    V[p] = F(sum(v * v for v in vals), p)
    T[p] = F(sum(v ** 3 for v in vals), p)
    assert V[p] == p * up - 1
    assert T[p] == -p * p + 3 * p * up - 2

sign_values = []
witness = {p: next(t for t in range(p) if J(p, t) == -1) for p in primes}
period = prod(primes)
for signs in product((-1, 1), repeat=len(primes)):
    yy = dict(zip(primes, signs))
    xx = {p: p * yy[p] + 1 for p in primes}
    raw = sum((-1) ** len(s["factors"]) * s["n"] *
              prod(yy[p] for p in s["factors"]) for s in support)
    centered = mass - sum(vertex[p] * xx[p] for p in primes)
    centered += sum(w * xx[p] * xx[q] for (p, q), w in edge.items())
    assert raw == centered
    residue = sum((0 if yy[p] == 1 else witness[p]) * (period // p) *
                  pow(period // p, -1, p) for p in primes) % period
    actual = sum((-1) ** len(s["factors"]) * s["n"] * J(s["n"], residue)
                 for s in support)
    assert actual == raw
    sign_values.append(raw)
assert sum(sign_values) == 0 and min(sign_values) == -5375 and max(sign_values) == 5375

# Degree-two CRT moment constraints yield exactly the original count.
moment_value = sum((-1) ** len(s["factors"]) * s["n"] *
                   prod(F(-1, p) for p in s["factors"]) for s in support)
assert moment_value == mass == 3
variance = sum(V[p] * vertex[p] ** 2 for p in primes)
variance += sum(V[p] * V[q] * w ** 2 for (p, q), w in edge.items())
assert variance * sum(1 / V[p] for p in primes) >= sum(vertex.values()) ** 2

# Genuine p=41 component from the enumerated row, direct complete average.
chosen = [s for s in support if 41 in s["factors"]]
assert len(chosen) == 1 and chosen[0]["n"] == 1927
localizer = F(sum(1927 * J(1927, t) * (41 * J(41, t) + 1) ** 2
                  for t in range(1927)), 1927)
assert localizer == V[41] - T[41] == -1516

out = {"status": "PASS",
       "scope": "true finite integer-line P/S2 weights; algebra only, not an asymptotic inner-cover certificate",
       "manuscript_sha256": sha256((HERE / "quaternion_round28.md").read_bytes()).hexdigest(),
       "N": N, "d": d, "e": e, "support": support,
       "roughness_comparison": "log(x) upper < log(29) lower squared, rational atanh series",
       "factor_cover": primes, "original_mass": mass,
       "vertex_masses": vertex, "fair_cube_min": min(sign_values),
       "fair_cube_max": max(sign_values), "moment_reconstruction": str(moment_value),
       "variance_from_exact_local_moments": str(variance),
       "original_p41_component_localizing_diagonal": str(localizer),
       "new_uniform_arithmetic_lower_bound": False, "goldbach_proved": False}
(HERE / "quaternion_round28_certificate.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"status": "PASS", "true_source_points": len(support),
                  "mass": mass, "min": min(sign_values), "localizer": str(localizer)}))
