#!/usr/bin/env python3
"""Exact finite obstruction to automatic Rayleigh preservation by p+dq=N.

This is not a Goldbach counterexample or a test of the asymptotic critical window.
All assertions are integer/Fraction calculations.  Logs use proved rational bounds.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json


def prime_sieve(n):
    a = [True] * (n + 1)
    a[0] = a[1] = False
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p*p:n+1:p] = [False] * ((n-p*p)//p + 1)
    return a


def log_ratio_bounds(x, terms=32):
    """For 1 <= x <= 2: log x = 2 sum z^(2k+1)/(2k+1)."""
    assert Q(1) <= x <= Q(2)
    z = (x-1)/(x+1)
    lower = sum((2*z**(2*k+1)/Q(2*k+1) for k in range(terms)), Q(0))
    tail = 2*z**(2*terms+1)/(Q(2*terms+1)*(1-z*z))
    return lower, lower+tail


def log_bounds(n):
    k = n.bit_length()-1
    l2, u2 = log_ratio_bounds(Q(2))
    lr, ur = log_ratio_bounds(Q(n, 2**k))
    return k*l2+lr, k*u2+ur


def outward(a, b, denominator=10**6):
    lo = a.numerator*denominator//a.denominator
    hi = -((-b.numerator*denominator)//b.denominator)
    return Q(lo, denominator), Q(hi, denominator)


def format_interval(v):
    return {"lower": str(v[0]), "upper": str(v[1])}


def main():
    N = 2246
    primes = prime_sieve(N)
    ds = (1, 3, 5, 15)
    rows = {}
    for d in ds:
        rows[d] = [(N-d*q, d, q) for q in range(isqrt(N)+1, N//d)
                   if primes[q] and N <= 3*(N-d*q) <= 2*N and primes[N-d*q]]
    counts = [len(rows[d]) for d in ds]
    assert counts == [21, 17, 4, 6]
    a, b, c, d = map(Q, counts)
    difference = b*c-a*d
    assert difference == -58
    # Sharp l_infinity perturbation threshold for nonnegative bivariate coefficients.
    eps = Q(29, 24)
    assert (b+eps)*(c+eps) == (a-eps)*(d-eps)

    # Delta -> 0 normalized W weights, with w_N = 1_{[N/3,2N/3]}.
    # W_delta/delta -> log(p)*(log(q))^2/log(d*q).
    intervals = []
    for dd in ds:
        lower = upper = Q(0)
        for p, _, q in rows[dd]:
            lp, up = log_bounds(p)
            lq, uq = log_bounds(q)
            lm, um = log_bounds(dd*q)
            lower += lp*lq*lq/um
            upper += up*uq*uq/lm
        intervals.append(outward(lower, upper))
    ia, ib, ic, idd = intervals
    determinant = outward(ib[0]*ic[0]-ia[1]*idd[1],
                           ib[1]*ic[1]-ia[0]*idd[0])
    assert determinant[1] < 0
    # For 0 < delta <= 1/25 and log N < 8:
    # (21/25) A_d(0) <= A_d(delta) <= A_d(0).
    assert log_bounds(N)[1] < 8
    uniform_upper = ib[1]*ic[1]-Q(21,25)**2*ia[0]*idd[0]
    assert uniform_upper < 0
    result = {
        "status": "PASS_EXACT_FINITE_OBSTRUCTION_ONLY",
        "N": N,
        "support": "p,q prime; N/3 <= p <= 2N/3; q>sqrt(N); d in {1,3,5,15}",
        "counts_d_1_3_5_15": counts,
        "rayleigh_difference": str(difference),
        "sharp_linf_coefficient_distance_to_rayleigh_cone": str(eps),
        "weighted_delta0_coefficient_intervals": {
            str(dd):format_interval(v) for dd,v in zip(ds, intervals)
        },
        "weighted_delta0_rayleigh_difference_interval": format_interval(determinant),
        "weighted_delta_interval": "0 < delta <= 1/25",
        "weighted_delta_uniform_rayleigh_upper_bound": str(uniform_upper),
        "rows": {str(dd):rows[dd] for dd in ds},
        "limitations": [
            "N is finite; the chosen delta is independent of 16 loglog N/log N.",
            "This window is not the original asymptotic d<=N^(v/t) window.",
            "The central weight is an explicit indicator, not the original fixed smooth weight.",
            "The theorem disproved is automatic preservation for all arithmetic selectors.",
            "It does not disprove any sufficiently-large-N claim or Goldbach itself."
        ]
    }
    out = Path(__file__).with_name("rayleigh_obstruction_certificate.json")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="rows"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
