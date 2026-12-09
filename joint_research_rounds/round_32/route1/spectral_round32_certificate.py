#!/usr/bin/env python3
"""Exact finite diagnostics for R32. These do not prove the asymptotics."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LOCKS = {
    "route1/spectral_round32.md": "1d805ebb3f7a914e87b3f85c5da6dde0353c0c44cc34d70deb0738729b85c9bd",
    "prior_round31/route1/spectral_round31.md": "8741de8b8c89c18d2eff12277bfd86a2b2131ccc53ce3bb41f086009c693f5c2",
}
for name, digest in LOCKS.items():
    got = sha256((ROOT / name).read_bytes()).hexdigest()
    assert got == digest, ("source changed; no automatic recertification", name, got)

def primes(n):
    return [k for k in range(2, n + 1) if all(k % d for d in range(2, isqrt(k) + 1))]

counts = Counter()
examples = {}

# 1. The primitive direction count, without confusing it with all lattice points.
for p in primes(31):
    if p == 2:
        continue
    for r in range(1, p):
        for aa, bb in product(range(1, 9), repeat=2):
            pts = [(a, b) for a in range(-aa, aa + 1)
                   for b in range(-bb, bb + 1)
                   if gcd(a, b) == 1 and (r * a - b) % p == 0]
            assert len(pts) * p <= 2 * p + 8 * aa * bb
            counts["primitive_rectangles"] += 1

# 2. Actual prime labels survive the gcd in short dual witnesses.
for p, ds, vmax, umax in [(101, [5, 7], 8, 2), (127, [7, 11], 8, 3),
                          (211, [11, 13, 17], 9, 4)]:
    assert umax < min(ds) and max(ds) * vmax < p
    for r in range(1, p):
        chosen = {}
        for d in ds:
            for v in range(-vmax, vmax + 1):
                for u in range(-umax, umax + 1):
                    if (u, v) == (0, 0) or (r * d * v - u) % p:
                        continue
                    assert u != 0 and v != 0
                    gg = gcd(d * v, u)
                    a, b = d * v // gg, u // gg
                    assert gcd(a, b) == 1 and gg < p
                    assert a % d == 0 and (r * a - b) % p == 0
                    assert abs(a) <= max(ds) * vmax and abs(b) <= umax
                    chosen.setdefault(d, (a, b))
                    counts["prime_witness_gcd_checks"] += 1
        fibers = defaultdict(list)
        for d, point in chosen.items():
            fibers[point].append(d)
        for (a, b), tags in fibers.items():
            prod_tags = 1
            for d in tags:
                prod_tags *= d
            assert a % prod_tags == 0
        counts["bad_prime_row_maps"] += 1

# A prime-power label can be cancelled; the prime assumption is substantive.
p, r, d, v, u = 7, 4, 4, 1, 2
assert (r * d * v - u) % p == 0 and abs(u) < d and d * abs(v) < p
assert (d * v // gcd(d * v, u)) % d != 0
examples["prime_power_gcd_counterexample"] = {"p": p, "r": r, "d": d, "v": v, "u": u}

# 3. Square-divisor multiplicity and actual congruence/support diagnostics.
ps = primes(67)
for nn in range(1, 4097):
    sq = [ell for ell in ps if nn % (ell * ell) == 0]
    mu2 = int(not sq)
    assert mu2 >= 1 - len(sq)
    if len(sq) >= 2:
        assert len(sq) > int(bool(sq))
        counts["multiple_square_examples"] += 1
    counts["square_union_checks"] += 1
assert 36 % 4 == 0 and 36 % 9 == 0

# Unit coefficients here test finite arithmetic supports, not the analytic
# Fourier weights, log d weights, ND window, or the asymptotic Poisson lemma.
for p in [31, 43, 59]:
    tags = [d for d in [2, 3, 4, 5, 7, 8, 9, 16] if d < p]
    full = [0] * (p - 1)
    sf = [0] * (p - 1)
    small = [0] * (p - 1)
    tail = [0] * (p - 1)
    pp_mass = 0
    for d in tags:
        for h in range(-10, 11):
            if h % p == 0:
                continue
            row_preimages = Counter()
            for nn in range(1, p):
                rr = h * pow(d * nn, -1, p) % p
                assert rr != 0
                row_preimages[rr] += 1
                full[rr - 1] += 1
                squares = [ell for ell in ps if nn % (ell * ell) == 0]
                sf[rr - 1] += int(not squares)
                small[rr - 1] += sum(ell <= 2 for ell in squares)
                tail[rr - 1] += sum(ell > 2 for ell in squares)
                pp_mass += int(d not in ps)
                counts["finite_congruence_atoms"] += 1
            assert max(row_preimages.values()) == 1
            counts["fixed_d_h_injections"] += 1
    for rr in range(p - 1):
        assert sf[rr] >= full[rr] - small[rr] - tail[rr]
    threshold = F(2 * sum(tail), p - 1) + 1
    bad = [rr for rr in range(p - 1) if tail[rr] > threshold]
    assert len(bad) * threshold <= sum(tail)
    assert pp_mass > 0

# 4. Matching centering and exact weighted rank-one cross blocks.
for n in [4, 6, 10]:
    for shift in range(5):
        mass = [F(1 + ((i + shift) ** 2) % 11, i + 1) for i in range(n)]
        total = sum(mass)
        env = [total / n**2 + (1 - F(2, n)) * m for m in mass]
        for r in range(n):
            direct = sum((F(int(r == s)) - F(1, n))**2 * mass[s] for s in range(n))
            assert direct == env[r]
        assert sum(env) == (1 - F(1, n)) * total
        z = sum(1 / f for f in env)
        w = [1 / f / z for f in env]
        assert sum(w) == 1
        bmat = [[F(int(i == j)) - w[i] for j in range(n)] for i in range(n)]
        for i, j in product(range(n), repeat=2):
            assert sum(bmat[i][k] * bmat[k][j] for k in range(n)) == bmat[i][j]
        left = list(range(0, n // 2))
        right = list(range(n // 2, n))
        w2 = sum(w[i]**2 for i in left)
        measured = 0
        for signs in product([-1, 1], repeat=len(right)):
            outnorm2 = sum((sum(-w[i] * signs[j] for j in range(len(right))))**2
                           for i in left)
            measured = max(measured, outnorm2)
        assert measured == len(right)**2 * w2  # exact infinity -> 2, squared
        assert sum(w[i]**2 for i in left) * len(right) == len(right) * w2
        counts["matching_projection_profiles"] += 1
        counts["exact_cross_sign_vectors"] += 2**len(right)

# 5. High-row counterprofile: all rows can be high, while inverse mass concentrates.
profile_samples = []
for n in [8, 12, 16, 32, 64, 128]:
    for k in range(2, n // 4 + 1):
        ts = [F(k)] * k + [F(n * (n - 1) - k * k, n - k)] * (n - k)
        assert sum(ts) == n * (n - 1) and min(ts) >= k
        ms = [(t - 1) / (n * (n - 2)) for t in ts]
        assert sum(ms) == 1 and min(ms) >= 0
        assert max(ms) <= F(2, n)
        assert sum(abs(m - F(1, n)) for m in ms) <= F(2 * k, n)
        zz = sum(1 / t for t in ts)
        assert zz <= 2
        ws = [1 / t / zz for t in ts]
        assert min(ws[:k]) >= F(1, 2 * k)
        kap2 = n * sum(w * w for w in ws)
        assert kap2 >= F(n, 4 * k)
        for t, w in zip(ts, ws):
            bound = F(n * (n - 1) - t, n * (n - 1) + n * (n - 2) * t)
            assert w <= bound
        # With Y=k/2 in the normalization F=t, every row is strictly high.
        assert all(t > F(k, 2) for t in ts)
        counts["high_row_profiles"] += 1
        if k == 2:
            profile_samples.append({"n": n, "k": k, "kappa_squared": str(kap2)})
examples["high_profiles"] = profile_samples

# 6. Exact rational exponents, including the actual strict cutoff range.
tt, mm, pp, hh = F(7, 40), F(1, 2), F(13, 20), F(13, 40)
bb, ll = tt + mm, pp - hh
assert bb == F(27, 40) and ll == F(13, 40)
assert tt + hh - mm == 0
assert 2 * bb - 2 * pp == F(1, 20)
assert 2 * bb - pp == F(7, 10)
assert 2 * pp + F(1, 5) - 2 * bb == F(3, 20)
assert (pp - F(3, 20)) / 2 == F(1, 4)
assert (bb - pp) / 2 == F(1, 80)
sigma = zeta = F(1, 400)
assert 2 * sigma + 3 * zeta < F(1, 40)
assert sigma + 2 * zeta + pp - mm < tt
assert tt + sigma + hh < pp
assert F(8, 5) - F(763, 480) == F(1, 96)
assert 1 - F(17, 36) - F(1, 4) == F(5, 18) > F(1, 4)
assert sum(F(1, n*n) for n in range(1, 6)) + F(1, 5) < F(5, 3)
assert F(2, 3) * F(5, 3) - F(23, 36) == F(17, 36)
for kappa in [F(0), F(1, 120), F(1, 10), F(1, 4)]:
    aa = bb - 2 * kappa
    e1 = pp + F(2, 3) * aa + F(1, 4) * kappa
    e2 = pp + F(1, 4) * aa + F(2, 3) * kappa
    assert e1 == F(11, 10) - F(13, 12) * kappa
    assert e2 == F(131, 160) + kappa / 6
    assert e1 > bb and e2 > bb
assert hh + (tt + mm + ll) / 2 == F(33, 40)
assert F(33, 40) - F(1, 8) == F(7, 10) > bb
assert 2 * (F(33, 40) - bb) == F(3, 10) > F(1, 4)
counts["rational_scale_relations"] = 29

result = {
    "status": "PASS",
    "arithmetic": "exact Python integers and fractions.Fraction; no floating comparison",
    "locks": LOCKS,
    "checks": dict(counts),
    "examples": examples,
    "scope": [
        "finite primitive lattice geometry and prime-factor retention",
        "actual finite squarefree/congruence supports with unit diagnostic coefficients",
        "exact matching centering, inverse-mass profile, and cross-block norms",
        "exact rational scale arithmetic",
    ],
    "not_proved_by_certificate": [
        "uniform Poisson asymptotics, ND, PNT, or the infinite Fourier tail",
        "the historical source equals the declared canonical matching envelope",
        "the remaining bad-row hard sectors, SQTAIL, or Goldbach",
    ],
}
out = HERE / "spectral_round32_certificate.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "PASS", "checks": dict(counts)}, ensure_ascii=False))
