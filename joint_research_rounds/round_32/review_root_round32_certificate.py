#!/usr/bin/env python3
"""Exact finite checks for R32 square-tail energy reduction, not Goldbach."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def convolution(a, b, p):
    out = [0] * p
    for x in range(1, p):
        for y in range(1, p):
            out[x*y % p] += a[x] * b[y]
    return out

def fourth_moment(a, p):
    counts = convolution(a, a, p)
    return sum(v*v for v in counts)

def main():
    records, row_checks = [], 0
    for p in (29, 43, 61, 97, 127, 193):
        T, L, M = isqrt(p)//2+2, isqrt(p), 3*p//4
        assert T*T < p and M < p and 2*L < p
        a = [int(prime(d) and d <= T) for d in range(p)]
        c = [int(0 < h <= L or p-L <= h < p) for h in range(p)]
        A, C = sum(a), sum(c)
        Ea, Ec = fourth_moment(a, p), fourth_moment(c, p)
        ea = F(Ea) - F(A**4, p-1)
        ec = F(Ec) - F(C**4, p-1)
        assert ea >= 0 and ec >= 0
        for K in (2, 3, 4, 5):
            ps = [q for q in range(K, 2*K) if prime(q)]
            b = [0]*p
            for n in range(1, M+1):
                b[n] = sum(n % (q*q) == 0 for q in ps)
                assert K**(2*b[n]) <= n
            S, S2 = sum(b), sum(x*x for x in b)
            if not S:
                continue
            bmax = max(b)
            assert F(S) <= F(M, K)
            assert S2 <= bmax*S
            eb = F(S2) - F(S*S, p-1)
            assert eb >= 0
            ab = convolution(a, b, p)
            observed = []
            for r in range(1, p):
                value = sum(ab[v]*c[r*v % p] for v in range(1, p))
                mean = F(A*S*C, p-1)
                assert (F(value)-mean)**4 <= ea*ec*eb**2
                observed.append(value)
                row_checks += 1
            assert sum(observed) == A*S*C
            records.append({
                "p": p, "T": T, "L": L, "M": M, "K": K,
                "square_divisor_mass": S, "square_divisor_l2_squared": S2,
                "prime_interval_energy": Ea, "signed_h_interval_energy": Ec,
                "min_count": min(observed), "max_count": max(observed),
                "centered_mean": str(mean),
                "centered_holder_rhs_fourth_power": str(ea*ec*eb**2)
            })

    zeta_values = (F(1,400), F(1,200), F(1,121))
    exponent_checks = 0
    for zeta in zeta_values:
        assert zeta < F(1,120)
        for j in range(101):
            kappa = zeta + (F(1,4)-zeta)*F(j,100)
            exponent = F(33,40)-kappa/2
            assert exponent >= F(7,10) > F(27,40)
            exponent_checks += 1
    assert 2*(F(33,40)-F(27,40)) == F(3,10)
    proofs = ["sqtail_energy_round32.md", "route3/p7_round32.md",
              "route3/quaternion_round32.md", "review_root_round32.md"]
    report = {
        "round": 32, "status": "PASS",
        "reviewed_sha256": {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in proofs},
        "records": records, "centered_holder_row_checks": row_checks,
        "exact_exponent_checks": exponent_checks,
        "best_error_exponent_in_square_range": "7/10",
        "required_mass_exponent": "27/40",
        "necessary_kappa_for_this_error_bound_to_save": ">3/10",
        "finite_weight_scope": "Prime indicators and integer square-divisor multiplicities, not logarithmic asymptotic weights.",
        "proof_scope": "Exact finite convolution/centered moment checks and rational exponents only. General estimates use the prose proof.",
        "goldbach_proved": False, "sqtail_uniform_bound_proved": False,
        "lean_kernel_run": False
    }
    dest = ROOT/"review_root_round32_certificate.json"
    dest.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status":"PASS","holder_rows":row_checks,
                      "exponent_checks":exponent_checks,"goldbach_proved":False}))

if __name__ == "__main__":
    main()

