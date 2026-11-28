#!/usr/bin/env python3
"""Pure-Python checks for Route 3 / Round 29 (not a Goldbach proof)."""
from itertools import combinations
from math import log, prod

EXPONENTS = (0.09, 0.17, 0.111, 0.125, 0.134, 0.14)
DELTA = 1e-5


def reciprocal_box_mass(delta=DELTA):
    assert 0 < delta < min(EXPONENTS)
    return prod(log(b / (b - delta)) for b in EXPONENTS)


def squarefree_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            n //= d
            if n % d == 0:
                return None
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def subset_mu(fs):
    for k in range(len(fs) + 1):
        for sub in combinations(fs, k):
            yield prod(sub), (-1) ** k, frozenset(sub)


def direct_theta_coeff(fs, U, E):
    result = {}
    for h, mu, sub in subset_mu(fs):
        if h <= U:
            continue
        for p in fs:
            if p > E and p not in sub:
                result[p] = result.get(p, 0) + mu
    return {p: a for p, a in result.items() if a}


def D(d_factors, X):
    return sum(mu for h, mu, _ in subset_mu(d_factors) if h <= X)


def formula_theta_coeff(fs, U, E):
    d_factors = [p for p in fs if p <= E]
    v_factors = [p for p in fs if p > E]
    result = {}
    j = prod(fs)
    # All-divisors convolution: Lambda(j) only when j>E.
    if len(fs) == 1 and j > E:
        result[j] = 1
    dU = D(d_factors, U)
    for p in v_factors:
        result[p] = result.get(p, 0) - dU
    for q in v_factors:
        if q > U:
            continue
        c = D(d_factors, U // q)
        for p in v_factors:
            if p != q:
                result[p] = result.get(p, 0) + c
    return {p: a for p, a in result.items() if a}


def local_root_count(u, v, N, p):
    s0 = (N * pow(u, -1, v)) % v
    t0 = (N - u * s0) // v
    return sum(((s0 + v * h) * (t0 - u * h)) % p == 0 for h in range(p))


def main():
    k = reciprocal_box_mass()
    print(f"delta = {DELTA:g}, reciprocal box mass = {k:.15e}")
    assert 2.51e-25 < k < 2.52e-25
    checked = 0
    U, E = 70, 13
    assert E * E > U
    for j in range(2, 30001):
        fs = squarefree_factors(j)
        if fs is None:
            continue
        a, b = direct_theta_coeff(fs, U, E), formula_theta_coeff(fs, U, E)
        assert a == b, (j, a, b)
        checked += 1
    assert formula_theta_coeff([2, 3, 17, 73], U, E) == {73: -1}
    assert formula_theta_coeff([2, 3, 47, 73], U, E) == {73: 1}
    print(f"exact theta identity: {checked} squarefree cases OK")
    u, v, N = 35, 143, 1002
    for p in (2, 3, 5, 7, 11, 13, 17, 167):
        expected = 1 if N % p == 0 or u * v % p == 0 else 2
        actual = local_root_count(u, v, N, p)
        assert actual == expected, (p, expected, actual)
    print("affine-form local root counts: OK")


if __name__ == "__main__":
    main()
