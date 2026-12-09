#!/usr/bin/env python3
"""Finite exact checks for R34. Not an asymptotic proof or a Lean certificate."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
from itertools import product

HERE = Path(__file__).resolve().parent


def prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def frac(x):
    return x - x.numerator // x.denominator


def circle_distance(x, y):
    d = frac(x-y)
    return min(d, 1-d)


def ceil(x):
    return -((-x.numerator)//x.denominator)


def floor(x):
    return x.numerator//x.denominator


def signed_residue(z, c):
    z %= c
    return z if 2*z <= c else z-c


def cluster_number(theta, H):
    # A maximizing closed arc can start at one of its included frequencies.
    return max((sum(frac(v-u) <= F(1, H) for v in theta)
                for u in theta), default=0)


def color_check(theta, H, density):
    if H == 1:
        return len(theta)
    colors = []
    for j, z in enumerate(theta):
        forbidden = {colors[i] for i in range(j)
                     if circle_distance(z, theta[i]) < F(1, H)}
        k = 0
        while k in forbidden:
            k += 1
        colors.append(k)
    count = max(colors, default=-1)+1
    assert count <= max(0, 2*density-1)
    assert all(colors[i] != colors[j] or
               circle_distance(theta[i], theta[j]) >= F(1, H)
               for i in range(len(theta)) for j in range(i))
    return count


def main():
    N = 2018
    x = F(2*N, 3)
    A0, B0 = 11, 23
    M = A0*B0
    left = [s for s in range(A0, 2*A0+1) if prime(s)]
    right = [t for t in range(B0, 2*B0+1) if prime(t)]
    labels = [(s*t, s, t) for s in left for t in right]
    assert set(left).isdisjoint(right)
    assert len({m for m, _, _ in labels}) == len(labels)
    assert all(M <= m <= 4*M for m, _, _ in labels)
    assert all(math.gcd(N, m) == 1 for m, _, _ in labels)
    rows, near_count, zero_count = [], 0, 0
    for c, D0 in product([35, 55, 77, 91], [1, 2, 3]):
        assert math.gcd(N*D0, c) == 1
        support = [m for m, _, _ in labels if math.gcd(m, c) == 1]
        J = len(support)
        H0 = F(c*D0*M, 1)/x
        Dc = 1+floor(F(3*M, c))
        residues = {}
        for m in support:
            residues[m % c] = residues.get(m % c, 0)+1
        assert max(residues.values()) <= Dc
        base = {m: frac(F(-N*pow(D0*m, -1, c), c)) for m in support}
        assert len(set(base.values())) == len(residues)
        for T in [x/2, x]:
            theta = [frac(base[m]+T/F(c*D0*m)) for m in support]
            for H in [1, 2, 3, 5, 7, 11, 23, 64]:
                density = cluster_number(theta, H)
                bound = Dc*(2+F(c, H)+F(3*c, 4)/H0)
                assert density <= bound
                nc = color_check(theta, H, density)
                rows.append({"c": c, "D0": D0, "T_over_x": str(T/x),
                             "H": H, "H0": str(H0), "J": J,
                             "actual_max_cluster": density,
                             "proved_density_upper": str(bound),
                             "greedy_colors": nc})
            if D0 == 1:
                for i, m1 in enumerate(support):
                    for j, m2 in enumerate(support):
                        if circle_distance(theta[i], theta[j]) <= 1/H0:
                            d = signed_residue(-N*(pow(m1, -1, c)
                                                   -pow(m2, -1, c)), c)
                            assert abs(F(d, c)) <= F(7, 4)/H0
                            value = N*(m1-m2)-d*m1*m2
                            assert value % c == 0
                            if value == 0:
                                assert m1 == m2 and d == 0
                                zero_count += 1
                            near_count += 1
        if H0 >= 4:
            band = range(ceil(H0), floor(F(3, 2)*H0)+1)
            assert len(band) >= H0/4
            for h, m in product(band, support):
                phase = F(h*M, 2*m)/H0
                assert F(1, 8) <= phase <= F(3, 4)
    corners = []
    for pi, rho, u, v in product([F(18,100), F(20,100)],
                                 [F(33,100), F(35,100)],
                                 [F(28,100), F(285,1000)],
                                 [F(29,100), F(295,1000)]):
        gamma, b = pi+rho, u+v
        z0 = gamma+b-1
        amplitude = gamma+b-z0/2
        energy = gamma+2*b-z0
        target_omega_epsilon_zero = 2-gamma
        assert z0 > 0 and b > gamma and gamma > z0
        assert amplitude == (1+b+gamma)/2
        assert energy == 1+b
        corners.append({"pi":str(pi),"rho":str(rho),"u":str(u),"v":str(v),
                        "z0":str(z0),"amplitude":str(amplitude),
                        "energy":str(energy),
                        "zero_fee_limit":str(target_omega_epsilon_zero),
                        "energy_gap_before_strict_slack":str(
                            energy-target_omega_epsilon_zero)})
    assert max(F(r["amplitude"]) for r in corners) == F(213,200)
    assert max(F(r["energy"]) for r in corners) == F(79,50)
    assert max(F(r["energy_gap_before_strict_slack"]) for r in corners) == F(13,100)
    source = HERE/"conductor_round34.md"
    result = {
        "round":34,
        "status":"PASS_FINITE_EXACT_CHECKS_ONLY",
        "scope":"Rational frequencies, collision counting, legal coloring, exact endpoint phase range, congruence and nonzero exception, rational exponent corners. No asymptotic or Lean claim.",
        "source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
        "seed_example":{"N":N,"x":str(x),"left_primes":left,
                        "right_primes":right,"M":M,"products":len(labels),
                        "original_asymptotic_box_claim":False},
        "cluster_cases":len(rows),
        "near_pair_congruences_checked":near_count,
        "zero_exception_cases_all_diagonal":zero_count,
        "trace_bound_sine_range":"[1/8,3/4], lower sin-square constant proved analytically in manuscript",
        "rows":rows,
        "rational_corners":corners,
        "upper_corner":{"amplitude":"213/200","energy":"79/50",
                        "target":"29/20 - 2*omega - epsilon",
                        "missing_energy_power":"13/100 + 2*omega + epsilon"},
        "goldbach":"NOT_PROVED"
    }
    out = HERE/"conductor_round34_certificate.json"
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:result[k] for k in
          ["status","source_sha256","cluster_cases",
           "near_pair_congruences_checked","zero_exception_cases_all_diagonal",
           "goldbach"]},ensure_ascii=False))


if __name__ == "__main__":
    main()
