#!/usr/bin/env python3
"""Exact finite diagnostics for R35; not an asymptotic or Goldbach proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parent


def circle_distance(q):
    q %= 1
    return min(q, 1 - q)


def centered_residue(n, c):
    d = n % c
    return d - c if 2 * d > c else d


def main():
    events = 0
    near_events = 0
    zeros = 0
    shared_events = 0
    divisor_checks = 0
    centres = []
    for N in (10000, 10002, 10006, 10010):
        x = F(2 * N, 3)
        aa = [s for s in (11, 13, 17, 19) if N % s]
        bb = [t for t in (23, 29, 31, 37) if N % t]
        assert set(aa).isdisjoint(bb)
        labels = list(product(aa, bb))
        mvalues = [s * t for s, t in labels]
        assert len(mvalues) == len(set(mvalues))
        M = 200
        assert all(M <= m <= 4 * M for m in mvalues)
        moduli = [p * r for p, r in product((5, 7), (41, 43, 47))
                  if gcd(N, p * r) == 1]
        classes = {"D": 0, "O": 0, "F": 0}
        for st1, st2 in product(labels, repeat=2):
            s1, t1 = st1
            s2, t2 = st2
            equal = (s1 == s2) + (t1 == t2)
            cl = "D" if equal == 2 else "O" if equal == 1 else "F"
            classes[cl] += 1
            m1, m2 = s1 * t1, s2 * t2
            assert (gcd(m1, m2) == 1) == (cl == "F")
            for c in moduli:
                assert gcd(c, N * m1 * m2) == 1
                H0 = F(c * M, 1) / x
                assert H0 >= 1
                H = max(1, H0.numerator // H0.denominator)
                assert F(1, 2) * H0 <= H <= H0
                d = centered_residue(N * (m1 - m2)
                                     * pow(m1 * m2, -1, c), c)
                val = N * (m1 - m2) - d * m1 * m2
                assert val % c == 0
                if val == 0:
                    assert cl == "D" and d == 0
                    zeros += 1
                else:
                    divisor_checks += 1
                    assert abs(val) // c >= 1
                for T, U in product((x / 2, x), repeat=2):
                    theta1 = -F(N * pow(m1, -1, c), c) + T / (c * m1)
                    theta2 = -F(N * pow(m2, -1, c), c) + U / (c * m2)
                    base = -F(N * pow(m1, -1, c), c) + F(N * pow(m2, -1, c), c)
                    assert (base - F(d, c)).denominator == 1
                    drift = T / (c * m1) - U / (c * m2)
                    assert abs(drift) <= 1 / H0
                    dist = circle_distance(theta1 - theta2)
                    assert abs(d) <= c * dist + x / M
                    events += 1
                    shared_events += (cl == "O")
                    for j in range(0, 1 + H.bit_length()):
                        delta = F(2**j, H)
                        if dist <= delta:
                            assert abs(d) <= c * delta + x / M
                            # H >= H0/2; exact constant for the counting proof.
                            assert abs(d) <= (2**(j+1) + 1) * x / M
                            near_events += 1
        a, b = len(aa), len(bb)
        assert classes["D"] == a * b
        assert classes["O"] == a * b * (a + b - 2)
        assert classes["F"] == a * (a - 1) * b * (b - 1)
        assert sum(classes.values()) == (a * b)**2
        centres.append({"N": N, "a": a, "b": b,
                        "moduli": moduli, "ordered_pair_classes": classes})

    corners = []
    for pi, rho, u, v in product((F(18,100), F(20,100)),
                                 (F(33,100), F(35,100)),
                                 (F(28,100), F(285,1000)),
                                 (F(29,100), F(295,1000))):
        Gamma, bstar = pi + rho, u + v
        diag = Gamma + bstar
        shared = 1 + max(u, v)
        gate = 2 - Gamma
        Hexp = Gamma + bstar - 1
        assert diag <= F(113,100)
        assert shared <= F(259,200)
        assert gate - shared >= F(31,200)
        assert Hexp < v
        corners.append({"pi": str(pi), "rho": str(rho), "u": str(u),
                        "v": str(v), "diagonal_exponent": str(diag),
                        "overlap_exponent": str(shared),
                        "gate_at_omega_zero": str(gate),
                        "overlap_margin": str(gate - shared),
                        "short_band_exponent": str(Hexp)})

    report = BASE / "conductor_round35.md"
    result = {
        "status": "PASS",
        "proof_status": "NOT_PROVED_GOLDBACH",
        "scope": "Finite exact diagnostics only; general claims are proved in the report.",
        "report_sha256": hashlib.sha256(report.read_bytes()).hexdigest(),
        "centres": centres,
        "counts": {"endpoint_pair_events": events,
                   "shared_factor_endpoint_events": shared_events,
                   "near_frequency_assertions": near_events,
                   "zero_integer_events": zeros,
                   "nonzero_divisibility_events": divisor_checks,
                   "exponent_corners": len(corners)},
        "corners": corners,
        "limits": ["No finite test proves the asymptotic divisor bound.",
                   "No numerical complex exponential is used as an inequality certificate.",
                   "No four-distinct-prime cancellation is proved.",
                   "No Lean or independent kernel is run.",
                   "The small examples do not represent the asymptotic prime windows."]
    }
    out = BASE / "conductor_round35_certificate.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": result["counts"],
                      "report_sha256": result["report_sha256"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
