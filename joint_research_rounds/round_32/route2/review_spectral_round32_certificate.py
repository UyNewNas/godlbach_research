#!/usr/bin/env python3
"""Independent exact finite diagnostics for the R32 spectral review.

The asymptotic Poisson statement, ND, prime number theorem, squarefree
density, original source identification and all-X estimates are reviewed
analytically; no finite check certifies these assertions.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "route1" / "spectral_round32.md"
EXPECTED_SHA256 = "1d805ebb3f7a914e87b3f85c5da6dde0353c0c44cc34d70deb0738729b85c9bd"
OUT = HERE / "review_spectral_round32_certificate.json"


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def primitive_points(p, r, aa, bb):
    return {(a, b) for a in range(-aa, aa + 1)
            for b in range(-bb, bb + 1)
            if (a or b) and gcd(abs(a), abs(b)) == 1 and (r*a-b) % p == 0}


def geometry_checks():
    cases = 0
    noncollinear = 0
    for p in (31, 43, 67, 101):
        for aa, bb in ((3, 2), (7, 5), (11, 9), (23, 9)):
            for r in range(1, p):
                pts = primitive_points(p, r, aa, bb)
                assert len(pts) <= 2 + F(8*aa*bb, p)
                assert all((-a, -b) in pts for a, b in pts)
                noncollinear += int(len(pts) > 2)
                cases += 1
    witness_count = 0
    bad_cases = 0
    for p, t, u, v, rr in ((101, 5, 2, 1, 1),
                           (101, 5, 2, 2, 2),
                           (257, 11, 3, 2, 2),
                           (509, 17, 4, 3, 2)):
        aa, bb = 2*t*rr*u, rr*v
        assert bb < t and aa < p
        ds = [d for d in range(t, 2*t+1) if prime(d)]
        max_factors = 0
        while t**(max_factors+1) <= aa:
            max_factors += 1
        for r in range(1, p):
            pts = primitive_points(p, r, aa, bb)
            bad = {}
            for d in ds:
                for x in range(-rr*u, rr*u+1):
                    if not x:
                        continue
                    y = (r*d*x) % p
                    if y > p//2:
                        y -= p
                    if abs(y) <= bb:
                        assert y != 0
                        div = gcd(abs(d*x), abs(y))
                        a, b = d*x//div, y//div
                        assert div < d and gcd(div, p) == 1
                        assert a % d == 0 and (a, b) in pts
                        bad[d] = (a, b)
                        witness_count += 1
                        break
            for a, b in pts:
                assert sum(a % d == 0 for d in ds) <= max_factors
            assert len(bad) <= max_factors * len(pts)
            assert len(bad) <= max_factors*(2+F(8*aa*bb, p))
            bad_cases += 1
    dual_checks = 0
    for p in (31, 43):
        for r in range(1, p):
            for d in (2, 3, 5, 7):
                for b in (-3, -1, 0, 2):
                    for k in (-1, 0, 1):
                        a = -r*d*b + k*p
                        for n in (1, 2, 4):
                            for z in (-1, 0, 1):
                                h = r*d*n + z*p
                                assert (a*n+b*h) % p == 0
                                dual_checks += 1
    return dict(primitive_box_cases=cases,
                noncollinear_box_cases=noncollinear,
                bad_prime_parameter_row_cases=bad_cases,
                explicit_prime_survives_normalization_witnesses=witness_count,
                exact_dual_lattice_sign_checks=dual_checks)


def overlap_and_square_checks():
    pointwise = 0
    grid = [F(j, 4) for j in range(5)]
    for a, b in product(grid, repeat=2):
        assert a*b >= a+b-1
        pointwise += 1
    binary = 0
    for n in (4, 5, 6):
        for aa in product((0, 1), repeat=n):
            for bb in product((0, 1), repeat=n):
                lhs = sum(a*b for a, b in zip(aa, bb))
                assert lhs >= sum(aa)+sum(bb)-n
                binary += 1
    zeta_upper = sum(F(1, k*k) for k in range(1, 6)) + F(1, 5)
    assert zeta_upper < F(5, 3)
    prime_square_upper = F(2, 3)*zeta_upper-F(23, 36)
    assert prime_square_upper < F(17, 36)
    assert 1-F(17, 36)-F(1, 4) == F(5, 18) > F(1, 4)

    atom_count = 0
    row_checks = 0
    for p in (101, 131):
        for cut in (2, 3, 5):
            a0 = [F(0) for _ in range(p)]
            amu = a0[:]
            small = a0[:]
            large = a0[:]
            full_direct = F(0)
            large_direct = F(0)
            for d in (5, 7, 11, 13):
                assert prime(d) and d < p
                for n in range(20, 61):
                    sq = [ell for ell in range(2, isqrt(n)+1)
                          if prime(ell) and n % (ell*ell) == 0]
                    for h in range(-18, 19):
                        if h % p == 0:
                            continue
                        r = (h * pow(d*n, -1, p)) % p
                        assert r and (r*d*n-h) % p == 0
                        # Explicit rational diagnostic profile, not the original cutoff.
                        weight = F(d+n+1, 101*(1+h*h))
                        a0[r] += weight
                        if not sq:
                            amu[r] += weight
                        small[r] += weight*sum(ell <= cut for ell in sq)
                        large[r] += weight*sum(ell > cut for ell in sq)
                        full_direct += weight
                        large_direct += weight*sum(ell > cut for ell in sq)
                        atom_count += 1
            assert sum(a0) == full_direct
            assert sum(large) == large_direct
            for r in range(1, p):
                assert 0 <= amu[r] <= a0[r]
                assert amu[r] >= a0[r]-small[r]-large[r]
                row_checks += 1
    # An actual congruence point can contribute twice to the large-square sum.
    p, d, n, cutoff = 2003, 11, 5**2*7**2, 3
    assert prime(p) and prime(d) and n < p
    h = (d*n) % p
    assert (d*n-h) % p == 0 and h
    multiplicity = sum(n % (ell*ell) == 0
                       for ell in range(cutoff+1, isqrt(n)+1) if prime(ell))
    assert multiplicity == 2
    return dict(pointwise_cap_overlap_checks=pointwise,
                all_binary_overlap_pairs=binary,
                rational_zeta2_upper=str(zeta_upper),
                rational_prime_square_upper=str(prime_square_upper),
                actual_congruence_diagnostic_atoms=atom_count,
                exact_square_deletion_row_checks=row_checks,
                multiplicity_example=dict(p=p, d=d, n=n, h=h,
                                          tail_cutoff=cutoff, multiplicity=multiplicity),
                scope="rational diagnostic weights; no claim of finite Poisson accuracy")


def matching_and_projection_checks():
    cases = 0
    cube_checks = 0
    cross_checks = 0
    sharp_cases = 0
    for n in range(3, 10):
        for seed in range(3):
            mass = [F(((j+1)*(seed+2)) % 13, j+seed+1) for j in range(n)]
            total = sum(mass)
            assert total > 0
            ff = [sum((F(int(i == j))-F(1, n))**2*mass[j]
                      for j in range(n)) for i in range(n)]
            assert ff == [total/F(n*n)+(1-F(2, n))*x for x in mass]
            tt = [n*n*x/total for x in ff]
            assert min(tt) >= 1 and sum(tt) == n*(n-1)
            denom = sum(1/x for x in tt)
            ww = [(1/x)/denom for x in tt]
            assert sum(ww) == 1 and denom >= F(n, n-1)
            for i in range(n):
                sharp = F(n*(n-1)-tt[i], n*(n-1)+n*(n-2)*tt[i])
                assert ww[i] <= sharp
            for indices in (list(range(n)), list(range(0, n, 2)), [0, 1]):
                m = len(indices)
                kappa2 = m*sum(ww[i]**2 for i in indices)
                max_real_norm2 = F(0)
                for signs in product((-1, 1), repeat=m):
                    signed_sum = sum(signs)
                    norm2 = sum((signs[j]-ww[i]*signed_sum)**2
                                for j, i in enumerate(indices))
                    diff = norm2/m-1-kappa2
                    assert diff <= 0 or diff*diff <= 4*kappa2
                    max_real_norm2 = max(max_real_norm2, norm2)
                    cube_checks += 1
                ones_norm2 = sum((1-m*ww[i])**2 for i in indices)
                assert ones_norm2 >= m*(kappa2-1)
                assert max_real_norm2 >= ones_norm2
            ii, jj = list(range(0, n, 2)), list(range(1, n, 2))
            normw2 = sum(ww[i]**2 for i in ii)
            infnorm2 = len(jj)**2*normw2
            opnorm2 = len(jj)*normw2
            assert infnorm2 == len(jj)*opnorm2
            for signs in product((-1, 1), repeat=len(jj)):
                actual = sum((ww[i]*sum(signs))**2 for i in ii)
                assert actual <= infnorm2
                cross_checks += 1
            # Exact Jensen route for genuine good indices, no re-normalization of w.
            for i in range(n):
                bound = sum(ff)/(n*n*ff[i])
                assert ww[i] <= bound
            cases += 1
        # Equality in the single-row bound when all other t's are equal.
        t = F(3, 2)
        rest = (n*(n-1)-t)/(n-1)
        denom = 1/t+(n-1)/rest
        w0 = (1/t)/denom
        sharp = (n*(n-1)-t)/(n*(n-1)+n*(n-2)*t)
        assert w0 == sharp
        sharp_cases += 1

    counters = []
    for n, k in ((16, 2), (32, 4), (64, 4), (128, 8)):
        assert 2 <= k <= n/4
        t_rest = F(n*(n-1)-k*k, n-k)
        tt = [F(k)]*k+[t_rest]*(n-k)
        assert min(tt) >= k and sum(tt) == n*(n-1)
        mm = [(t-1)/(n*(n-2)) for t in tt]
        assert sum(mm) == 1 and max(mm) <= F(2, n)
        assert sum(abs(m-F(1, n)) for m in mm) <= F(2*k, n)
        denom = sum(1/t for t in tt)
        assert denom <= 2
        ww = [(1/t)/denom for t in tt]
        kappa2 = n*sum(w*w for w in ww)
        assert kappa2 >= F(n, 4*k)
        bad, good = list(range(k)), list(range(k, n))
        reverse2 = len(good)*sum(ww[i]**2 for i in bad)
        forward2 = len(bad)*sum(ww[i]**2 for i in good)
        assert reverse2 > forward2
        counters.append(dict(n=n, k=k, kappa_squared=str(kappa2),
                             good_to_bad_l2_norm_squared=str(reverse2),
                             bad_to_good_l2_norm_squared=str(forward2)))
    return dict(canonical_mass_cases=cases,
                real_cube_tests=cube_checks,
                exact_cross_rank_one_tests=cross_checks,
                sharp_single_row_equalities=sharp_cases,
                high_row_concentration_examples=counters,
                scope="complex infinity norm upper bound is analytic; real-cube tests are diagnostics")


def exponent_checks():
    p, t, m, b, h = F(13, 20), F(7, 40), F(1, 2), F(27, 40), F(13, 40)
    ell = p-h
    u, v = p-ell, p-m
    assert t+u+v-p == 0
    assert b-p == F(1, 40)
    sigma = zeta = F(1, 400)
    assert 2*sigma+3*zeta < F(1, 40)
    assert sigma+2*zeta+v < t
    assert t+sigma+u < p
    assert p+2*sigma+3*zeta < b
    assert zeta < F(1, 120)
    assert p-b == -F(1, 40)
    w = 2*b
    assert w-2*p == F(1, 20)
    assert w-p == F(7, 10)
    t0 = 2*p+F(1, 5)-w
    assert t0 == F(3, 20)
    loss = (p-t0)/2
    assert loss == F(1, 4) > F(1, 80)
    assert t0 < p-zeta
    assert F(123, 80)+F(5, 2)*F(1, 48) == F(763, 480)
    assert F(8, 5)-F(1, 96) == F(763, 480)
    # Even granting both Nunes short-box candidates outside their true domains,
    # the direct absolute h-sum cannot reach the target exponent.
    first_min = F(11, 10)-F(13, 12)*F(1, 4)
    second_min = F(131, 160)
    assert first_min > b and second_min > b
    return dict(sigma=str(sigma),zeta=str(zeta),
                small_square_cost_gap=str(b-p-2*sigma-3*zeta),
                prime_power_squared_l2_relative_exponent=str(p-b),
                matching_W_exponent=str(w),F_floor_exponent=str(w-2*p),
                F_average_exponent=str(w-p),high_row_t0_exponent=str(t0),
                remaining_reverse_projection_cost_exponent=str(loss),
                good_good_hard_exponent="763/480",
                hard_margin="1/96",Nunes_absolute_h_candidates_both_fail=True)


def main():
    digest = sha256(SOURCE.read_bytes()).hexdigest()
    assert digest == EXPECTED_SHA256, (digest, EXPECTED_SHA256)
    report = dict(status="PASS",reviewed_source_sha256=digest,
                  reviewed_source_relative="../route1/spectral_round32.md",
                  scope="independent exact finite diagnostics; all asymptotic assertions reviewed in prose")
    report["geometry"] = geometry_checks()
    report["overlap_square_tail"] = overlap_and_square_checks()
    report["matching_low_mode"] = matching_and_projection_checks()
    report["exponents"] = exponent_checks()
    report["open_boundaries"] = [
        "ND must hold for the actual fixed cutoffs",
        "exceptional-output and exceptional-exceptional signed hard pairings",
        "uniform large-square tail or an adequate negative-moment substitute",
        "historical F/Q/nu atom and cutoff identity",
        "full SOURCE and strong Goldbach"
    ]
    OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(report,ensure_ascii=False))


if __name__ == "__main__":
    main()

