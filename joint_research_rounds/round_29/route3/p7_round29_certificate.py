#!/usr/bin/env python3
"""Exact diagnostics for the single-divisor and fixed-prime endpoint lemmas."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def endpoint_test(values, expected):
    a, x, c, b, z, d, A, Y, B, Z = values
    assert all(prime(n) for n in values)
    N = c * a * x + d * b * z
    assert N == c * A * Y + d * B * Z
    assert gcd(c * a * x, d * b * z) == 1
    assert gcd(c * A * Y, d * B * Z) == 1
    delta = z * Y - x * Z
    assert delta and (Y - x) % d == (Z - z) % c == 0
    q, e = (Y - x) // d, (Z - z) // c
    s = (1 if delta > 0 else -1) * gcd(abs(q), abs(e))
    u, v, M = -e // s, q // s, delta // s
    assert gcd(u, v) == 1 and M > 0
    assert c * x * u + d * z * v == c * Y * u + d * Z * v == M
    legal = N % M == 0
    t, h, r = F(b * u - a * v, M), F(A * v - B * u, M), F(delta, N)
    assert t == F(N - c * a * Y - d * b * Z, c * d * delta)
    assert h == F(N - c * A * x - d * B * z, c * d * delta)
    assert legal == (t.denominator == h.denominator == 1) == expected
    out = dict(N=N, delta=delta, q=q, e=e, s=s, u=u, v=v, M=M,
               legal=legal, t=str(t), h=str(h), r=str(r),
               original_window_example=False)
    if legal:
        g = N // M
        alpha, beta = a + t * d * z, b - t * c * x
        assert alpha == g * u and beta == g * v
        assert alpha.denominator == beta.denominator == 1
        assert gcd(int(alpha), int(beta)) == g
        assert x + r * d * beta == Y and z - r * c * alpha == Z
        assert alpha + h * d * Z == A and beta - h * c * Y == B
        assert gcd(M, c*x*d*z*c*Y*d*Z) == 1
        for v1, v2 in ((v, c*x), (v, c*Y), (u, d*z), (u, d*Z)):
            assert gcd(v1, v2) == 1
        out["g"] = g
        if A == a and Z != z:
            k = t / Z
            assert k.denominator == 1 and h == -k * z
            assert B - b == c * k * delta == c * k * M * s
            out["fixed_a_k"] = str(k)
        if B == b and Y != x:
            k = t / Y
            assert k.denominator == 1 and h == -k * x
            assert A - a == d * k * delta == d * k * M * s
            out["fixed_b_k"] = str(k)
    return out


examples = {
    "prior_R27": endpoint_test(
        (53623, 133597, 251, 106543, 65239, 257,
         53623, 145933, 88471, 71263), True),
    "primitive_prime_endpoints_M6": endpoint_test(
        (31, 17, 5, 23, 13, 7, 17, 31, 13, 23), True),
    "middle_congruences_but_divisor_fails": endpoint_test(
        (11, 13, 5, 29, 19, 7, 11, 13, 19, 29), False),
}
assert examples["prior_R27"]["M"] == 1
assert examples["prior_R27"]["fixed_a_k"] == "3"
assert examples["primitive_prime_endpoints_M6"]["M"] == 6
assert examples["primitive_prime_endpoints_M6"]["g"] == 788
assert examples["middle_congruences_but_divisor_fails"]["M"] == 65

# Why product coprimality cannot be silently dropped: M divides N but t,h are not integers.
a, x, b, z, A, Y, B, Z = 1, 2, 2, 2, 1, 4, 1, 2
N, c, d = 6, 1, 1
q, e, s, u, v, M = 2, 0, 2, 0, 1, 2
assert c*a*x + d*b*z == c*A*Y + d*B*Z == N
assert N % M == 0 and F(b*u-a*v, M) == F(-1, 2)

WINDOWS = {
    "P7": ((".380", ".220", ".308"), (".382", ".310", ".398"),
           (".480", ".15585", ".348065"), (".4805", ".1716", ".364")),
    "P5": ((".3554", ".1945", ".3221"), (".3556", ".3223", ".4499"),
           (".3550", ".19505", ".44935"), (".3553", ".19535", ".44995")),
}
expected_rhos = {
    "P7": {"12;31": F(6787, 200000), "23;31": F(3083, 20000),
           "32;11": F(9987, 200000), "33;21": F(4843, 20000)},
    "P5": {"11;32": F(201, 1250), "12;31": F(17, 20000),
           "21;33": F(509, 4000), "31;23": F(5097, 20000)},
}
window_checks = {}
for name, tup in WINDOWS.items():
    la, ua, lb, ub = (list(map(F, v)) for v in tup)
    survivors, rhos = [], {}
    for i, k in permutations(range(3), 2):
        rr = 3 - i - k
        for j, ell in permutations(range(3), 2):
            ss = 3 - j - ell
            fixed_a, fixed_b = lb[ss] > ua[i], la[rr] > ub[j]
            excluded = (lb[ss] > ua[k] or la[rr] > ub[ell]
                        or (fixed_a and fixed_b))
            if excluded:
                continue
            key = f"{i+1}{j+1};{k+1}{ell+1}"
            survivors.append(key)
            if fixed_a or fixed_b:
                rho = ub[j] - la[rr] if fixed_a else ua[i] - lb[ss]
                assert rho > 0
                rhos[key] = rho
    assert len(survivors) == (12 if name == "P7" else 16)
    assert rhos == expected_rhos[name]
    window_checks[name] = {
        "surviving_types": survivors,
        "fixed_outer_divisor_product_exponents": {k: str(v) for k, v in rhos.items()},
        "new_whole_type_exclusions": 0,
    }

out = {
    "status": "PASS",
    "scope": "finite arithmetic diagnostics plus exact frozen-window exponent arithmetic",
    "manuscript_sha256": sha256((HERE / "p7_round29.md").read_bytes()).hexdigest(),
    "examples": examples,
    "nonprimitive_hypothesis_counterexample": {
        "N": 6, "M": 2, "t": "-1/2", "h": "1/2",
        "primitive_assumption": False,
    },
    "windows": window_checks,
    "original_window_prime_family_proved": False,
    "new_budget_charge": False,
    "goldbach_proved": False,
}
(HERE / "p7_round29_certificate.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"status": "PASS", "endpoint_diagnostics": len(examples),
                  "new_divisor_exponents": 8, "new_whole_type_exclusions": 0}))
