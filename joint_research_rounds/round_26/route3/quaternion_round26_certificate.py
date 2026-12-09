#!/usr/bin/env python3
"""Exact finite checks for quaternion_round26.md, using only standard library."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def prod(xs):
    v = 1
    for x in xs:
        v *= x
    return v


def prime_factors(n):
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            n //= p
            assert n % p != 0, "certificate support must be squarefree"
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def mu(n):
    return (-1) ** len(prime_factors(n))


def legendre(a, p):
    z = pow(a % p, (p-1)//2, p)
    return -1 if z == p-1 else z


def J(n, t):
    return prod(legendre(1+t*t, p) for p in prime_factors(n))


def U(n):
    return prod(p-1-legendre(-1, p) for p in prime_factors(n))


def A(n):
    return prod(p*(p-1-legendre(-1, p))-1 for p in prime_factors(n))


def divisors(n):
    factors = prime_factors(n)
    return [prod(c) for k in range(len(factors)+1)
            for c in combinations(factors, k)]


def moments(weights):
    period = lcm(*weights)
    values = [sum(w*n*J(n,t) for n,w in weights.items()) for t in range(period)]
    mean = sum(values, F())/period
    var = sum((z-mean)**2 for z in values)/period
    return period, mean, var


def main():
    primes = [3,5,7,11,13]
    moduli = sorted(prod(c) for k in range(1,4) for c in combinations(primes,k))
    moment_checks = 0
    for n in moduli:
        vals = [J(n,t) for t in range(n)]
        assert sum(vals) == mu(n)
        assert sum(z*z for z in vals) == U(n)
        assert F(sum((n*z)**2 for z in vals), n)-mu(n)**2 == n*U(n)-1
        moment_checks += 1

    small_moduli = [3,5,7,15,21,35,105]
    covariance_checks = 0
    for n, m in product(small_moduli, repeat=2):
        period = lcm(n,m)
        covariance = F(sum(n*m*J(n,t)*J(m,t) for t in range(period)),period) \
                     - mu(n)*mu(m)
        g = gcd(n,m)
        assert covariance == mu(n)*mu(m)*(g*U(g)-1)
        covariance_checks += 1

    cases = [
        {3:F(1),5:F(2),7:F(-1),15:F(1,3),21:F(2,3),35:F(-2),105:F(1,5)},
        {15:F(1),21:F(3,2)},
        {35:F(1),55:F(2),65:F(1,2)}
    ]
    decompositions = []
    for weights in cases:
        period, mean, variance = moments(weights)
        expected_mean = sum(w*mu(n) for n,w in weights.items())
        assert mean == expected_mean
        all_divisors = set(d for n in weights for d in divisors(n))
        components = {
            d:A(d)*sum(w*mu(n) for n,w in weights.items() if n%d==0)**2
            for d in all_divisors if d>1
        }
        assert variance == sum(components.values())
        # Exact centered product-space expansion for every residue.
        for t in range(period):
            centered = sum(w*n*J(n,t) for n,w in weights.items())-mean
            expanded = F()
            for d in all_divisors:
                if d==1:
                    continue
                xd = prod(p*J(p,t)+1 for p in prime_factors(d))
                cd = sum(w*mu(n) for n,w in weights.items() if n%d==0)
                expanded += mu(d)*cd*xd
            assert centered == expanded
        lower = sum(A(n)*w*w for n,w in weights.items())
        is_dyadic = max(weights)<2*min(weights)
        if is_dyadic:
            assert variance>=lower
        decompositions.append({
            "moduli":sorted(weights),"period":period,"mean":str(mean),
            "variance":str(variance),"components":{str(k):str(v) for k,v in sorted(components.items())},
            "dyadic":is_dyadic,"highest_divisor_lower_bound":str(lower)
        })

    # Exact positivity of the optimal second-moment gap via Cauchy:
    # c_n are chosen rational square roots of W_n^2 nU(n) only when possible.
    # General formula checked instead by rational pairwise identity:
    # sum b_i^2/pi_i - (sum b_i)^2
    # = sum_{i<j}(b_i*pi_j-b_j*pi_i)^2/(pi_i*pi_j).
    opt_checks=0
    for bs, pis in [
        ([F(2),F(3),F(5)],[F(1,3)]*3),
        ([F(2),F(3),F(5)],[F(1,5),F(3,10),F(1,2)]),
        ([F(1,2),F(3,7),F(9,4)],[F(1,7),F(2,7),F(4,7)])
    ]:
        lhs=sum(b*b/pi for b,pi in zip(bs,pis))-sum(bs)**2
        rhs=sum((bs[i]*pis[j]-bs[j]*pis[i])**2/(pis[i]*pis[j])
                for i in range(3) for j in range(i+1,3))
        assert lhs==rhs>=0
        opt_checks+=1

    grid_checks=0
    for n in moduli:
        for h in range(1, 2*n//3+1):
            # Nearest lattice point to +1 is either 0 or +n/h.
            nearest=min(F(1), abs(F(n,h)-1))
            assert nearest>=F(1,2)
            grid_checks+=1
    role_checks=0
    for p,n,c in [(3,35,0),(3,35,11),(5,21,-3),(7,15,19),(11,15,4)]:
        assert gcd(p,n)==1
        period=p*n
        vals=[p*n*J(p,t+c)*J(n,t) for t in range(period)]
        mean=F(sum(vals),period)
        variance=F(sum(z*z for z in vals),period)-mean**2
        assert mean==mu(p)*mu(n)
        assert variance==p*n*U(p)*U(n)-1
        role_checks+=1
    report={
        "status":"finite exact diagnostics passed; analytic proofs are in manuscript",
        "manuscript":"quaternion_round26.md",
        "manuscript_sha256":sha256((HERE/"quaternion_round26.md").read_bytes()).hexdigest(),
        "complete_jacobi_moment_checks":moment_checks,
        "exact_covariance_checks":covariance_checks,
        "orthogonal_decompositions":decompositions,
        "sampling_optimality_algebra_checks":opt_checks,
        "equal_weight_grid_checks":grid_checks,
        "two_role_shift_checks":role_checks,
        "scope":"Bounds apply only to specified estimators; no general complexity barrier or Goldbach proof."
    }
    (HERE/"quaternion_round26_certificate.json").write_text(
        json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__=="__main__":
    main()
