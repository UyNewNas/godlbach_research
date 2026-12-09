#!/usr/bin/env python3
"""Finite rational diagnostics for R36; not a Goldbach/asymptotic certificate."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def ceil(q):
    return -((-q.numerator) // q.denominator)


def floor(q):
    return q.numerator // q.denominator


def partition_case(N):
    x = F(2 * N, 3)
    A0, B0 = 11, 53
    M = A0 * B0
    aa = [s for s in range(A0, 2*A0+1) if prime(s) and gcd(s, N) == 1]
    bb = [t for t in range(B0, 2*B0+1) if prime(t) and gcd(t, N) == 1]
    cc = [p*r for p, r in product([5, 7], [41, 43, 47])
          if gcd(p*r, N) == 1]
    pairs = list(product(aa, bb))
    J = len(pairs)
    assert J > 0 and cc and len({s*t for s,t in pairs}) == J
    scores = [F(0) for _ in range(4)]
    benchmark = F(0)
    events = 0
    rows = []
    for c in cc:
        H0 = F(c*M, 1)/x
        assert H0 >= 4
        hc = ceil(H0)
        upper = floor(F(3, 2)*H0)
        L = upper-hc+1
        assert L > 0 and hc <= upper
        assert H0/4 <= L <= H0
        bins = [[] for _ in range(4)]
        for s,t in pairs:
            m = s*t
            assert M <= m <= 4*M and gcd(c*m, N) == 1 and gcd(c,m) == 1
            inv = pow(m, -1, c)
            raw_x = -F(N*hc*inv, c)+F(hc, c*m)*x
            raw_half = -F(N*hc*inv, c)+F(hc, 2*c*m)*x
            z = F(hc, 2*c*m)*x
            phi = (-F(N*hc*inv, c)+F(3*hc, 4*c*m)*x+F(1, 4)) % 1
            assert raw_x-raw_half == z
            assert ((raw_x+raw_half)/2+F(1,4)) % 1 == phi
            assert F(1,8) <= z <= F(3,4)
            j = floor(4*phi)
            assert j in range(4)
            centre = F(2*j+1,8)
            assert abs(phi-centre) <= F(1,8)
            bins[j].append((s,t))
            events += 1
        sizes = [len(b) for b in bins]
        assert sum(sizes) == J
        assert 4*sum(n*n for n in sizes) >= J*J
        for j,n in enumerate(sizes):
            scores[j] += F(n*n, 4*L)
        benchmark += F(J*J, 64*L)
        classes = []
        for labels in bins:
            d = o = f = 0
            for (s,t),(u,v) in product(labels, repeat=2):
                if s == u and t == v:
                    d += 1
                elif s == u or t == v:
                    o += 1
                else:
                    assert len({s,t,u,v}) == 4
                    f += 1
            assert d+o+f == len(labels)**2
            assert o <= len(aa)*len(bb)*(len(aa)+len(bb)-2)
            classes.append({"D": d, "O": o, "F": f})
        rows.append({"c":c, "H0":str(H0), "h_fixed":hc, "band_length":L,
                     "quarter_counts":sizes, "pair_classification":classes})
    winner = max(range(4), key=lambda j:scores[j])
    assert scores[winner] >= benchmark
    return {
        "N":N, "a":len(aa), "b":len(bb), "J":J,
        "events":events, "rows":rows,
        "common_quarter":winner,
        "certified_projection_energy_lower_bound":str(scores[winner]),
        "general_J_squared_bound":str(benchmark),
        "scope":"Finite phases and counts only; the trigonometric projection inequality is proved analytically.",
    }


def exponent_checks():
    out = []
    for pi,rho,u,v in product([F(18,100),F(20,100)],
                              [F(33,100),F(35,100)],
                              [F(28,100),F(285,1000)],
                              [F(29,100),F(295,1000)]):
        g = pi+rho
        b = u+v
        h = b+g-1
        old_gate = 2-g
        lower = 1+b
        shared = 1+max(u,v)
        assert h > 0 and lower-old_gate == h and lower-shared == min(u,v)
        norm = (b+g-h)/2
        bc1 = norm+F(7,20)*(h+b+g)+F(1,4)*b
        bc2 = norm+F(3,8)*(h+b+g)+F(1,8)*(h+b)
        assert bc1 == F(3,20)+F(19,20)*b+F(7,10)*g
        assert bc2 == b+F(7,8)*g
        assert bc1 > 1 and bc2 > 1
        assert 1+h > b/10
        out.append({
            "pi":str(pi),"rho":str(rho),"u":str(u),"v":str(v),
            "binary_energy_lower_exponent":str(lower),
            "target_at_omega_zero":str(old_gate),
            "power_obstruction":str(h),
            "shared_layer_exponent":str(shared),
            "BC_first":str(bc1),"BC_second":str(bc2),
            "actual_numerator_exponent":str(1+h),
            "DRZ_allowed_numerator_exponent":str(b/10),
        })
    assert max(F(x["BC_first"]) for x in out) == F(543,500)
    assert max(F(x["BC_second"]) for x in out) == F(849,800)
    return out


def main():
    # sqrt(2)>4/3, hence 2 sin(pi/8) cos(pi/4)>1/2.
    assert F(2) > F(16,9)
    cases = [partition_case(N) for N in (10000,10002,10006,10012)]
    exponents = exponent_checks()
    report = ROOT/"conductor_round36.md"
    result = {
        "round":36, "status":"PASS_FINITE_RATIONAL_CHECKS",
        "proof_status":"NOT_PROVED",
        "report_sha256":hashlib.sha256(report.read_bytes()).hexdigest(),
        "cases":cases, "exponent_corners":exponents,
        "counts":{"rational_phase_events":sum(c["events"] for c in cases),
                  "centres":len(cases),"exponent_corners":len(exponents)},
        "limits":[
            "The chosen quarter masks are diagnostic choices, not the original arithmetic masks.",
            "The finite prime windows do not instantiate the asymptotic exponent box.",
            "No floating complex exponential or numerical eigenvalue proves an inequality.",
            "No finite computation proves the original four-distinct estimate or Goldbach.",
            "General lower bounds and the sine projection step are proved in the manuscript.",
            "No Lean or external proof kernel was run.",
        ],
    }
    dest = ROOT/"conductor_round36_certificate.json"
    dest.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":result["status"],"counts":result["counts"],
                      "report_sha256":result["report_sha256"]},ensure_ascii=False))


if __name__=="__main__":
    main()

