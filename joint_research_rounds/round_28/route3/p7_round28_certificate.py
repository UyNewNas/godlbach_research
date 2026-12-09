#!/usr/bin/env python3
"""Exact finite checks of endpoint decomposition and original envelope arithmetic."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import gcd
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def U(t):
    return [[F(1), F(t)], [F(0), F(1)]]


def L(t):
    return [[F(1), F(0)], [F(t), F(1)]]


def certify_endpoints(a, x, c, b, z, d, aa, yy, bb, zz):
    N = c * a * x + d * b * z
    assert c * aa * yy + d * bb * zz == N
    D = c * d
    delta = z * yy - x * zz
    assert delta
    t = F(N - c * a * yy - d * b * zz, D * delta)
    r = F(delta, N)
    h = F(N - c * aa * x - d * bb * z, D * delta)
    assert t.denominator == h.denominator == 1
    M = [[F(c * a), F(d * b)], [F(-z), F(x)]]
    target = [[F(c * aa), F(d * bb)], [F(-zz), F(yy)]]
    first = mm(U(-D * t), M)
    middle = mm(L(r), first)
    final = mm(U(-D * h), middle)
    assert final == target
    for matrix in (first, middle, final):
        assert all(v.denominator == 1 for row in matrix for v in row)
        assert matrix[0][0] % c == matrix[0][1] % d == 0
    alpha, beta = a + t * d * z, b - t * c * x
    g = gcd(int(alpha), int(beta))
    assert g == gcd(int(alpha), N) == gcd(int(beta), N)
    assert gcd(g, c * d) == 1
    s = r * g
    assert s.denominator == 1
    assert delta == (N // g) * s
    if all(v % 2 for v in (a, x, c, b, z, d, aa, yy, bb, zz)):
        assert int(s) % 2 == int(t + h) % 2 == 0
    return {"N": N, "delta": delta, "t": str(t), "r": str(r),
            "h": str(h), "g": g, "s": str(s)}


example = certify_endpoints(53623, 133597, 251, 106543, 65239, 257,
                             53623, 145933, 88471, 71263)
assert example["delta"] == -24
assert example["t"] == "213789" and example["h"] == "-195717"

roles = {
    "P7": ([F(".380"), F(".220"), F(".308")],
           [F(".382"), F(".310"), F(".398")],
           [F(".480"), F(".15585"), F(".348065")],
           [F(".4805"), F(".1716"), F(".364")]),
    "P5": ([F(".3554"), F(".1945"), F(".3221")],
           [F(".3556"), F(".3223"), F(".4499")],
           [F(".3550"), F(".19505"), F(".44935")],
           [F(".3553"), F(".19535"), F(".44995")])
}
coverage = {}
for name, (al, au, bl, bu) in roles.items():
    rows = []
    gaps = []
    max_height = F(0)
    for i, k, rr in permutations(range(3)):
        for j, ell, ss in permutations(range(3)):
            reasons = []
            if bl[ss] > au[k]:
                reasons.append("middle_a")
                gaps.append(bl[ss] - au[k])
            if al[rr] > bu[ell]:
                reasons.append("middle_b")
                gaps.append(al[rr] - bu[ell])
            if bl[ss] > au[i] and al[rr] > bu[j]:
                reasons.append("both_outer_fixed")
                gaps.extend((bl[ss] - au[i], al[rr] - bu[j]))
            max_height = max(max_height, au[i] + au[k] - bl[ss],
                             bu[j] + bu[ell] - al[rr])
            rows.append({"outer_type": [i + 1, j + 1],
                         "middle_type": [k + 1, ell + 1],
                         "fixed_roles": [rr + 1, ss + 1], "excluded_by": reasons})
    assert len(rows) == 36
    excluded = sum(bool(row["excluded_by"]) for row in rows)
    middle_exponent = max(au) + max(bu)
    gate_exponent = 1 - middle_exponent
    sparse_exponent = max_height - gate_exponent
    assert min(gaps) >= F(1, 10000)
    if name == "P7":
        assert excluded == 24 and max_height == F(1249, 2000)
        assert gate_exponent == F(243, 2000) and sparse_exponent == F(503, 1000)
    else:
        assert excluded == 20 and max_height == F(2443, 4000)
        assert gate_exponent == F(2003, 20000) and sparse_exponent == F(2553, 5000)
    coverage[name] = {"total_types": 36, "excluded": excluded,
                      "remaining": 36 - excluded, "minimum_used_gap": str(min(gaps)),
                      "height_exponent": str(max_height),
                      "large_gcd_exponent": str(gate_exponent),
                      "candidate_count_exponent": str(sparse_exponent), "types": rows}

# Exact gcd-frequency identity over one full modulus, separate from flow example.
N, a, cofactor = 2310, 13, 17
assert gcd(a, N) == gcd(cofactor, N) == 1
divs = [d for d in range(1, N + 1) if N % d == 0]
frequencies = {d: 0 for d in divs}
for t in range(N):
    frequencies[gcd(a + t * cofactor, N)] += 1
for d in divs:
    totient = sum(gcd(j, N // d) == 1 for j in range(1, N // d + 1))
    assert frequencies[d] == totient
T, G = 50, 10
actual = sum(gcd(a + t * cofactor, N) >= G for t in range(-T, T + 1))
bound = len(divs) * (F(2 * T, G) + 1)
assert actual <= bound

out = {"status": "PASS",
       "scope": "finite endpoint identity, 36-type envelope classification, gcd gate counts",
       "manuscript_sha256": sha256((HERE / "p7_round28.md").read_bytes()).hexdigest(),
       "R27_example_recomputed_not_original_window": example,
       "original_necessary_envelope_coverage": coverage,
       "gcd_frequency_test": {"N": N, "residues": N, "interval_count": actual,
                              "interval_bound": str(bound)},
       "original_window_prime_family_proved": False, "goldbach_proved": False}
(HERE / "p7_round28_certificate.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"status": "PASS", "P7_excluded": 24, "P5_excluded": 20,
                  "endpoint_delta": example["delta"]}, ensure_ascii=False))
