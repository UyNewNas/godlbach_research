#!/usr/bin/env python3
"""R25 exact finite diagnostics for two independently written analytic lemmas.

This script does not certify all word lengths by enumeration.  The universal
claim is proved in p7_round25.md.  The Jacobi diagnostic checks finite CRT and
Fourier identities, not the general Weil bound or any prime supply theorem.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod, isqrt
from pathlib import Path
import json
import hashlib

TYPES = tuple(product(range(3), repeat=2))


def commute(v, w):
    return v[0] == w[0] or v[1] == w[1]


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def reduced(word):
    last = {}
    for j, v in enumerate(word):
        if v in last and all(commute(v, w) for w in word[last[v]+1:j]):
            return False
        last[v] = j
    return True


def positive_gap_check(word):
    assert word and reduced(word)
    v0 = word[0]
    gaps = {}
    for v in TYPES:
        if v == v0:
            gaps[v] = {"t1": -1}
        else:
            gaps[v] = {"b%d%d" % v: 1}
            if not commute(v, v0):
                gaps[v]["t1"] = 1
    maximum = 1
    min_base = None
    for h, v in enumerate(word[1:], 2):
        s = add(gaps[v], {"t%d" % h: 1})
        assert all(c >= 0 for c in s.values())
        base = sum(c for k, c in s.items() if k.startswith("b"))
        assert base >= 1
        min_base = base if min_base is None else min(min_base, base)
        maximum = max(maximum, max(s.values()))
        for w in TYPES:
            if w == v:
                gaps[w] = {"t%d" % h: -1}
            elif not commute(v, w):
                gaps[w] = add(gaps[w], s)
    return {"length": len(word), "min_base_coefficient_sum": min_base,
            "max_integer_coefficient_digits": len(str(maximum)),
            "all_increment_coefficients_nonnegative": True}


def original_monomial_transition_check(word):
    """Independent vector-of-exponents verification of the slack transition."""
    width = 6 + len(word)
    mon = [[int(i == k) for k in range(width)] for i in range(6)]
    for h, (i, j) in enumerate(word):
        old = [r[:] for r in mon]
        an = [sum(old[3+k][q] for k in range(3) if k != j) for q in range(width)]
        bn = [sum(old[k][q] for k in range(3) if k != i) for q in range(width)]
        an[6+h] += 1
        bn[6+h] += 1
        mon[i], mon[3+j] = an, bn
        product_a = [sum(mon[k][q] for k in range(3)) for q in range(width)]
        product_b = [sum(mon[3+k][q] for k in range(3)) for q in range(width)]
        assert product_a == product_b
        if h:
            previous_total = [sum(old[k][q] for k in range(3)) for q in range(width)]
            s = [an[q]-old[i][q] for q in range(width)]
            assert s == [bn[q]-old[3+j][q] for q in range(width)]
            for v in TYPES:
                a, b = v
                before = [previous_total[q]-old[a][q]-old[3+b][q] for q in range(width)]
                after = [product_a[q]-mon[a][q]-mon[3+b][q] for q in range(width)]
                if v == (i, j):
                    expected = [-int(q == 6+h) for q in range(width)]
                elif commute(v, (i, j)):
                    expected = before
                else:
                    expected = [before[q]+s[q] for q in range(width)]
                assert after == expected
    return True


def p7_diagnostics():
    cycle = ((0,0),(1,1),(2,2),(0,1),(1,2),(2,0),(0,2),(1,0),(2,1))
    words = [((0,0),), cycle, cycle*2, cycle*8, cycle*32,
             ((0,0),(0,1),(1,0),(1,1),(2,2))*16]
    checks = []
    for w in words:
        checks.append(positive_gap_check(w))
    assert original_monomial_transition_check(cycle*4)
    windows = {
        "P7": ([380000,220000,308000,480000,155850,348065],
               [382000,310000,398000,480500,171600,364000]),
        "P5": ([355400,194500,322100,355000,195050,449350],
               [355600,322300,449900,355300,195350,449950])}
    kappas = {}
    for name, (lo, hi) in windows.items():
        k = min([sum(lo[t] for t in range(3) if t != i)-hi[3+j]
                 for i,j in TYPES] +
                [sum(lo[3+t] for t in range(3) if t != j)-hi[i]
                 for i,j in TYPES])
        kappas[name] = Fraction(k, 10**6)
    assert kappas == {"P7": Fraction(19,400), "P5": Fraction(1333,20000)}
    thresholds = {name: {str(m): str(max(Fraction(100),Fraction(3*2**(m-1), 1)/k))
                        for m in (1, 7, 10, 20)}
                  for name, k in kappas.items()}
    for m in range(1, 101):
        # log2(R) = k log2(X)-2. At the threshold this equals the
        # necessary log2(2 B_(m-1)^3); strict X gives strict domination.
        assert 3*2**(m-1)-2 == 1+3*(2**(m-1)-1)
    return {"type_enumeration_extended": False,
            "scope": "diagnostics only; all-length theorem uses analytic induction",
            "tests": checks, "monomial_transition_verified": True,
            "kappas": {k: str(v) for k,v in kappas.items()},
            "upstream_log2_X_baseline": 100,
            "log2_X_threshold_by_max_word_length": thresholds}


def legendre(a, p):
    b = pow(a % p, (p-1)//2, p)
    return -1 if b == p-1 else b


def local_vector(t, p, shifts):
    return tuple(legendre(-1-(t+c)**2, p) for c in shifts)


def jacobi_vector(t, primes, shifts):
    return tuple(prod(legendre(-1-(t+c)**2, p) for p in primes)
                 for c in shifts)


def jacobi_diagnostics():
    shifts = (0, 1, 3)
    k = len(shifts)
    discriminant = 2*prod((shifts[i]-shifts[j])*((shifts[i]-shifts[j])**2+4)
                         for i in range(k) for j in range(i+1,k))
    primes_used = (17, 19, 31, 41, 101, 103, 1009)
    local = {}
    for p in primes_used:
        assert discriminant % p
        vecs = [local_vector(t, p, shifts) for t in range(p)]
        sums = []
        for mask in range(1 << k):
            total = sum(prod(v[j] for j in range(k) if mask >> j & 1)
                        for v in vecs if all(v))
            sums.append(total)
            if mask:
                # An integer-only check of the stated local bound.
                s = mask.bit_count()
                assert max(abs(total)-2*k, 0)**2 <= (2*s-1)**2*p
        local[p] = sums
    results = []
    for ps in [(17,), (101,), (1009,), (17,19), (31,41), (101,103)]:
        n = prod(ps)
        counts = Counter(jacobi_vector(t, ps, shifts) for t in range(n))
        coeffs = []
        for mask in range(1 << k):
            direct = sum(count*prod(v[j] for j in range(k) if mask >> j & 1)
                         for v, count in counts.items() if all(v))
            by_crt = prod(local[p][mask] for p in ps)
            assert direct == by_crt
            coeffs.append(direct)
        signs = list(product((-1,1), repeat=k))
        for sig in signs:
            inv = sum(prod(sig[j] for j in range(k) if mask >> j & 1)*coeffs[mask]
                      for mask in range(1 << k))
            assert inv == (1 << k)*counts[sig]
        outside = sum(count for sig,count in counts.items() if not all(sig))
        tv = (sum(abs(Fraction(counts[sig],n)-Fraction(1,1 << k))
                  for sig in signs) + Fraction(outside,n))/2
        # Bound using exact local Fourier coefficients, stronger than Weil.
        fourier_bound = Fraction(outside,n)+sum(Fraction(abs(c),2*n) for c in coeffs[1:])
        assert tv <= fourier_bound
        # Outward rational variant of (25.Q7), replacing sqrt(p) by floor sqrt(p).
        bound = 2*k*sum(Fraction(1,p) for p in ps)
        bound += sum(prod(min(Fraction(1),Fraction(2*mask.bit_count()-1,isqrt(p))+
                              Fraction(2*k,p)) for p in ps)/2
                     for mask in range(1,1 << k))
        assert tv <= bound
        results.append({"n": n, "factorization_for_diagnostic": ps,
                        "TV_exact": str(tv), "TV_decimal": float(tv),
                        "CRT_and_Fourier_exact": True,
                        "zero_mass": str(Fraction(outside,n)),
                        "rational_Weil_upper_diagnostic": str(bound)})
    return {"scope": "finite algebraic identities only; no original terminal factorization",
            "shifts": shifts, "bad_integer_Delta": discriminant,
            "moduli": results}


def main():
    out = {"status": "PASS_FINITE_DIAGNOSTICS",
           "p7": p7_diagnostics(), "quaternion": jacobi_diagnostics(),
           "strong_goldbach_proved": False,
           "lean_kernel_verified": False}
    here = Path(__file__).resolve().parent
    out["manuscript_sha256"] = {
        f: hashlib.sha256((here/f).read_bytes()).hexdigest()
        for f in ("p7_round25.md", "quaternion_round25.md")}
    target = here / "q_p7_round25_certificate.json"
    target.write_text(json.dumps(out, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
