#!/usr/bin/env python3
"""Finite rational certificates for the Round 25 optimal support weight.

Checks algebra/probability identities only, not asymptotic distribution or Goldbach.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import json


def prod(xs):
    ans = F(1)
    for x in xs:
        ans *= x
    return ans


def beta_kernel(r, k):
    return k * sum((F((-1)**j*comb(k-1,j), r+j+1)
                    for j in range(k)), F(0))


def main():
    q = [F(1,7), F(1,11), F(2,13), F(1,5), F(3,17), F(2,19)]
    distribution = []
    for mask in range(1 << len(q)):
        chosen = [i for i in range(len(q)) if mask >> i & 1]
        probability = prod(q[i] if i in chosen else 1-q[i] for i in range(len(q)))
        distribution.append((chosen, probability))
    assert sum(p for _,p in distribution) == 1
    optimum = []
    for k in range(1,5):
        mass = sum(p for chosen,p in distribution if len(chosen)>=k)
        values = [(F(1,mass) if len(chosen)>=k else F(0),p)
                  for chosen,p in distribution]
        mean = sum(w*p for w,p in values)
        variance = sum((w-1)**2*p for w,p in values)
        assert mean == 1
        assert variance == (1-mass)/mass
        # The positive Beta mixture has exactly this support normalization.
        beta_mass = sum(p*comb(len(chosen), k)*beta_kernel(len(chosen)-k,k)
                        for chosen,p in distribution if len(chosen)>=k)
        assert beta_mass == mass
        optimum.append({"K":k, "support_probability":str(mass),
                        "mean":str(mean), "minimum_variance":str(variance)})
    beta_checks = 0
    for k in range(1,9):
        for r in range(41):
            assert beta_kernel(r,k) == F(1,comb(k+r,k))
            beta_checks += 1

    primes = [3,5,7,11,13,17]
    identity_checks = 0
    for mask in range(1 << len(primes)):
        active = [p for i,p in enumerate(primes) if mask >> i & 1]
        # Unselected outside primes stay in b and retain the Möbius sign.
        for outside in [[], [19], [19,23]]:
            all_primes = active+outside
            mu_m = (-1)**len(all_primes)
            f_m = prod(F(p-1,p) for p in all_primes)
            for k in range(1,5):
                lhs = mu_m*f_m if len(active)>=k else F(0)
                rhs = F(0)
                for aa in combinations(active,k):
                    bb = [p for p in all_primes if p not in aa]
                    f_a = prod(F(p-1,p) for p in aa)
                    f_b = prod(F(p-1,p) for p in bb)
                    rhs += (-1)**k * f_a * (-1)**len(bb) * f_b * beta_kernel(len(active)-k,k)
                assert lhs == rhs
                identity_checks += 1
    result = {
        "status":"PASS_FINITE_RATIONAL_IDENTITIES_ONLY",
        "probability_states":len(distribution),
        "optimal_weight_cases":optimum,
        "beta_kernel_identity_checks":beta_checks,
        "actual_factor_sign_identity_checks":identity_checks,
        "scope":"Algebraic identities; no infinite asymptotic or signed arithmetic cancellation is certified."
    }
    path=Path(__file__).with_name("ratios_round25_certificate.json")
    path.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(result,indent=2,ensure_ascii=False))


if __name__=="__main__":
    main()
