#!/usr/bin/env python3
"""Independent finite checks for R31 canonical-envelope review.

All decisions use exact rational arithmetic. These checks do not establish
Poisson asymptotics, ND, historical-source identity, or the Goldbach claim.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import factorial, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'route1' / 'spectral_round31.md'
EXPECTED_SHA256 = '8741de8b8c89c18d2eff12277bfd86a2b2131ccc53ce3bb41f086009c693f5c2'
OUT = HERE / 'review_spectral_round31_certificate.json'


def sqrt_interval(x, scale=10**12):
    assert x >= 0
    a = isqrt(x.numerator * scale**2 // x.denominator)
    lo = F(a, scale)
    hi = lo if lo * lo == x else F(a + 1, scale)
    assert lo * lo <= x <= hi * hi
    return lo, hi


def cmat(n):
    return [[F(int(r == s)) - F(1, n) for s in range(n)] for r in range(n)]


def center_positive(g):
    n = len(g)
    c = cmat(n)
    return [sum(abs(c[r][s] * c[r][t]) * g[s][t]
                for s in range(n) for t in range(n)) for r in range(n)]


def centered_checks():
    cases = 0
    for n in range(2, 10):
        c = cmat(n)
        for s in range(n):
            for t in range(n):
                value = sum(abs(c[r][s] * c[r][t]) for r in range(n))
                expected = F(n - 1, n) if s == t else F(3, n) - F(4, n*n)
                assert value == expected <= 1
        for seed in range(3):
            a = [F((r + seed) % 5 + 1, 7) for r in range(n)]
            b = [F((2*r + seed) % 7 + 1, 11) for r in range(n)]
            rank = [[a[s]*b[t] for t in range(n)] for s in range(n)]
            af, bf = sum(a), sum(b)
            fg = center_positive(rank)
            for r in range(n):
                assert fg[r] == (af + (n-2)*a[r]) * (bf + (n-2)*b[r]) / n**2
            sf_upper = sum(sqrt_interval(x)[1] for x in fg)
            assert sf_upper**2 <= 4*af*bf
            e = [[F((3*s + 5*t + seed) % 4, 101) for t in range(n)] for s in range(n)]
            g = [[rank[s][t] + e[s][t] for t in range(n)] for s in range(n)]
            f = center_positive(g)
            w = sum(map(sum, g))
            e0 = sum(map(sum, e))
            assert min(f) >= w / n**2
            assert sum(f) <= w
            for r in range(n):
                assert g[r][r] <= F(n, n-1)**2 * f[r]
            lhs_upper = sum(sqrt_interval(x)[1] for x in f)
            rhs_lower = 2*sqrt_interval(af*bf)[0] + sqrt_interval(n*e0)[0]
            assert lhs_upper <= rhs_lower
            cases += 1
    return dict(exact_coefficient_and_positive_matrix_cases=cases,
                interval_square_roots_are_certified_rational=True)


def peval(coeff, x):
    ans = F(0)
    for a in reversed(coeff):
        ans = ans*x + a
    return ans


def derivative(coeff, k=1):
    out = coeff[:]
    for _ in range(k):
        out = [j*out[j] for j in range(1, len(out))]
    return out or [F(0)]


def interp(nodes, values, x):
    result = F(0)
    for j, node in enumerate(nodes):
        term = values[j]
        for k, other in enumerate(nodes):
            if j != k:
                term *= (x-other)/(node-other)
        result += term
    return result


def complex_sampling_checks():
    # t=tau-1 lies in [0,1]. Re and Im remain separate Fractions.
    count = 0
    for s in range(1, 6):
        rel = [F(j+1, s+1) for j in range(s)]
        leb = sum(F(1) / abs(product_of([rel[j]-rel[k] for k in range(s) if k != j]))
                  for j in range(s))
        for q in (1, 2, 4):
            for degree in range(1, 9):
                re = [F((-1)**j * (j+1), j+2) for j in range(degree+1)]
                im = [F((2*j+degree) % 5-2, j+3) for j in range(degree+1)]
                for shift in (0, 1):
                    aa, bb = derivative(re, shift), derivative(im, shift)
                    bound_deriv = sum(abs(x) for x in derivative(aa, s)) + sum(abs(x) for x in derivative(bb, s))
                    error_bound = (1+leb) * bound_deriv / (q**s * factorial(s))
                    for interval in range(q):
                        nodes = [(interval+x)/q for x in rel]
                        va, vb = [peval(aa,x) for x in nodes], [peval(bb,x) for x in nodes]
                        for offset in (F(0), F(1,7), F(3,7), F(6,7), F(1)):
                            x = (interval+offset)/q
                            residual = abs(peval(aa,x)-interp(nodes,va,x)) + abs(peval(bb,x)-interp(nodes,vb,x))
                            assert residual <= error_bound
                            count += 1
    return dict(exact_complex_polynomial_local_interpolation_checks=count,
                derivative_orders_tested=[0,1],fixed_sampling_orders=list(range(1,6)),
                scope='finite checks of the Taylor/interpolation inequality, not arbitrary-function proof')


def product_of(xs):
    result=F(1)
    for x in xs:
        result *= x
    return result


def projection_checks():
    tests = 0
    for n in range(2, 7):
        for seed in (0,1):
            roots = [F(((i+1)*(seed+2)) % 9 + 1) for i in range(n)]
            f = [x*x for x in roots]
            invroots = [1/x for x in roots]
            z = sum(1/x for x in f)
            spectral = [[(f[i] if i==j else F(0))-roots[i]*roots[j]/n
                         for j in range(n)] for i in range(n)]
            assert all(sum(spectral[i][j]*invroots[j] for j in range(n))==0 for i in range(n))
            qmat = [[F(int(i==j))-invroots[i]*invroots[j]/z for j in range(n)] for i in range(n)]
            assert all(sum(qmat[i][k]*qmat[k][j] for k in range(n)) == qmat[i][j]
                       for i in range(n) for j in range(n))
            assert z * sum(roots)**2 >= n**3
            for states in product((-1,0,1),repeat=n):
                selected=[i for i in range(n) if states[i]]
                if not selected:
                    continue
                m=len(selected)
                out=[invroots[i]*sum(qmat[i][j]*roots[j]*states[j] for j in selected)
                     for i in selected]
                direct2=sum(x*x for x in out)
                exact_rank2=m*m*sum(1/f[i]**2 for i in selected)/z**2
                assert direct2 <= 2*m+2*exact_rank2
                assert m*sum(1/f[i]**2 for i in selected)/z**2 <= F(m)/(min(f)*z)
                tests+=1
    return dict(exact_full_projection_and_mask_sign_tests=tests,
                scope='real cube probes; complex operator bound is proved in review by rank-one norm')


def exponent_checks():
    p,b,h=F(13,20),F(27,40),F(13,40)
    assert p+2*b==2
    assert 2*b-p==F(7,10)
    assert 4*b==F(27,10)
    assert h-p==-F(13,40)
    s=63
    chi=p/(s+2)
    k=F(1,48)-chi/3
    exponents=[F(127,80)+chi,F(123,80)+chi+F(5,2)*k,F(8,5)-k/2]
    assert chi==F(1,100) and k==F(7,400)
    assert max(exponents)==F(639,400)
    assert F(8,5)-max(exponents)==F(1,400)
    assert F(123,80)+F(5,2)*F(1,48)==F(763,480)==F(8,5)-F(1,96)
    assert F(13,80)>F(1,80)
    return dict(total_W_exponent='2',F_min_exponent='7/10',U_cen_exponent='27/10',
                retained_matching_mass_upper_exponent='-13/40',
                s=s,chi=str(chi),k=str(k),hard_main_exponent=str(max(exponents)),
                fixed_order_margin='1/400',arbitrary_fixed_order_limit='763/480')


def main():
    digest=sha256(SOURCE.read_bytes()).hexdigest()
    assert digest==EXPECTED_SHA256
    report=dict(status='PASS',reviewed_source_sha256=digest,
                reviewed_source_relative='../route1/spectral_round31.md',
                scope='independent exact finite diagnostics; asymptotic and source conditions audited in prose')
    report['centered']=centered_checks()
    report['sampling']=complex_sampling_checks()
    report['projection']=projection_checks()
    report['exponents']=exponent_checks()
    report['open_boundaries']=['ND for actual fixed cutoffs','historical F/Q atom identity',
                               'full U positive-mass payment','remaining SOURCE branches','strong Goldbach']
    OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':
    main()
