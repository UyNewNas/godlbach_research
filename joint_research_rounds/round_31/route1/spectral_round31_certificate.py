#!/usr/bin/env python3
"""R31 finite rational diagnostics. Not a proof of asymptotics or SOURCE.

Run from any working directory. Only the Python standard library is used.
The manuscript and frozen upstream SHA assertions prevent certifying edits.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import hashlib
import json
import random

HERE = Path(__file__).resolve().parent
EXPECTED_MAIN = '8741de8b8c89c18d2eff12277bfd86a2b2131ccc53ce3bb41f086009c693f5c2'
EXPECTED_R30 = 'b1b519a8f6c85531778a9dc477e176f1d3ae0c580ec5c7c3f271e61cdfbe3d5d'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def positive_transform(g):
    n = len(g)
    c = [[abs(F(r == s) - F(1, n)) for s in range(n)] for r in range(n)]
    out = [sum((c[r][s] * c[r][t] * g[s][t]
                for s in range(n) for t in range(n)), F(0)) for r in range(n)]
    return out


def main():
    main_path = HERE / 'spectral_round31.md'
    upstream = HERE.parent / 'prior_round30' / 'route1' / 'spectral_round30.md'
    assert sha(main_path) == EXPECTED_MAIN, 'Manuscript changed; independent review required'
    assert sha(upstream) == EXPECTED_R30, 'Frozen R30 dependency changed'
    rng = random.Random(310120261208)
    counts = {}

    # Re-read source snapshots are exact Git blobs, not just matching filenames.
    history = json.loads((HERE/'source_snapshots/history_manifest.json').read_text())
    for item in history['read_files']:
        raw = (HERE/item['path']).read_bytes()
        git_blob = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        assert git_blob == item['git_blob_sha']
        assert hashlib.sha256(raw).hexdigest() == item['local_sha256']
    counts['exact_historical_git_blobs'] = len(history['read_files'])

    # The canonical absolute centering transform; no PSD assumption on hard masks.
    cnt = 0
    for n in range(2, 10):
        mats = []
        for s in range(n):
            for t in range(n):
                g = [[F(0) for _ in range(n)] for _ in range(n)]
                g[s][t] = F(1)
                mats.append(g)
        mats += [[[F(rng.randrange(10), rng.randrange(1, 6))
                   for _ in range(n)] for _ in range(n)] for _ in range(8)]
        for g in mats:
            w = sum(map(sum, g), F(0))
            f = positive_transform(g)
            assert all(x >= w / n**2 for x in f)
            assert sum(f) <= w
            assert all(g[r][r] <= F(n*n, (n-1)**2) * f[r] for r in range(n))
            if w:
                assert all(x > 0 for x in f)
            cnt += 1
    counts['absolute_centering_matrices'] = cnt

    # Exact rank-one identities and the rational AM-GM/Cauchy majorant.
    cnt = 0
    for n in range(2, 11):
        for _ in range(12):
            a = [F(rng.randrange(1, 12), rng.randrange(1, 5)) for _ in range(n)]
            b = [F(rng.randrange(1, 12), rng.randrange(1, 5)) for _ in range(n)]
            aa, bb = sum(a), sum(b)
            d = [F(1, n) + (1-F(2, n)) * x/aa for x in a]
            e = [F(1, n) + (1-F(2, n)) * x/bb for x in b]
            g = [[x*y for y in b] for x in a]
            f = positive_transform(g)
            assert f == [aa*bb*x*y for x, y in zip(d, e)]
            assert sum(d) == sum(e) == 2-F(2, n)
            assert all((x+y)**2 >= 4*x*y for x, y in zip(d, e))
            # The same row transform acts linearly on positive sums and errors.
            err = [[F(rng.randrange(3), 17) for _ in range(n)] for _ in range(n)]
            total = [[g[i][j]+err[i][j] for j in range(n)] for i in range(n)]
            ef = positive_transform(err)
            assert positive_transform(total) == [x+y for x, y in zip(f, ef)]
            assert sum(ef) <= sum(map(sum, err), F(0))
            cnt += 1
    counts['rank_one_and_positive_error_cases'] = cnt

    # Original weighted projection. Rational square roots make all arithmetic exact.
    # The selected I need not commute with Q; Z remains over ALL original rows.
    cnt = 0
    noncommuting = 0
    phase_checks = 0
    for n in range(2, 9):
        for case in range(7):
            roots = [F(1 + ((3*r+case*5) % 13), 1+(r % 3)) for r in range(n)]
            f = [x*x for x in roots]
            invroot = [1/x for x in roots]
            z = sum((1/x for x in f), F(0))
            q = [[F(i == j)-invroot[i]*invroot[j]/z for j in range(n)] for i in range(n)]
            a = [[F(i == j)*f[i]-roots[i]*roots[j]/n for j in range(n)] for i in range(n)]
            assert mm(q, q) == q
            assert all(sum(a[i][j]*invroot[j] for j in range(n)) == 0 for i in range(n))
            assert mm(a, q) == a
            sf = sum(roots)
            assert z*sf**2 >= n**3
            inds = [r for r in range(n) if (r+case) % 3 != 0]
            if not inds:
                inds = [0]
            m = len(inds)
            p = [[F(i == j and i in inds) for j in range(n)] for i in range(n)]
            dplus = [[F(i == j)*roots[i] for j in range(n)] for i in range(n)]
            dminus = [[F(i == j)*invroot[i] for j in range(n)] for i in range(n)]
            bmat = mm(mm(mm(mm(p, dminus), q), p), dplus)
            target = [[F(i in inds and j in inds)*(F(i == j)-1/(f[i]*z))
                       for j in range(n)] for i in range(n)]
            assert bmat == target
            if mm(p, q) != mm(q, p):
                noncommuting += 1
            k2 = m*sum((1/f[r]**2 for r in inds), F(0))/z**2
            w = n*n*min(f)  # exact admissible mass for the F_min step
            assert k2 <= m/(min(f)*z) <= F(m, n)*sf**2/w
            # Real and imaginary parts of unit phases, all rational.
            for phase_offset in range(4):
                phases = [(1,0),(0,1),(-1,0),(0,-1)]
                re = [F(phases[(r+phase_offset) % 4][0]) for r in range(n)]
                im = [F(phases[(r+phase_offset) % 4][1]) for r in range(n)]
                ore = [sum(bmat[i][j]*re[j] for j in range(n)) for i in range(n)]
                oim = [sum(bmat[i][j]*im[j] for j in range(n)) for i in range(n)]
                norm2 = sum((x*x+y*y for x, y in zip(ore, oim)), F(0))
                rank2 = m*k2
                excess = norm2-m-rank2
                assert excess <= 0 or excess**2 <= 4*m*rank2
                phase_checks += 1
            cnt += 1
    counts['inverse_sqrt_projection_cases'] = cnt
    counts['noncommuting_selector_projection_cases'] = noncommuting
    counts['exact_complex_direction_checks'] = phase_checks

    # An incomplete active block has a strictly positive low root.
    n, active, const = 7, 4, F(3)
    lam = const*(1-F(active, n))
    assert 0 < lam < const
    assert sum((const/(const-lam) for _ in range(active)), F(0)) == n
    counts['incomplete_active_low_root_diagnostic'] = 1

    # Polynomial interpolation, including complex coefficients as two rationals.
    # Verify exact reproduction AND the q^{-s} error scaling in a degree-s example.
    interp = errors = 0
    for s in range(1, 7):
        refs = [F(0)] if s == 1 else [F(j, s-1) for j in range(s)]
        for cells in range(1, 5):
            for cell in range(cells):
                left = 1+F(cell, cells)
                nodes = [left+t/cells for t in refs]
                x = left+F(7, 13*cells)
                lag = []
                for j, tj in enumerate(nodes):
                    value = F(1)
                    for h, th in enumerate(nodes):
                        if h != j:
                            value *= (x-th)/(tj-th)
                    lag.append(value)
                for degree in range(s):
                    # Two independent coefficients model a complex monomial.
                    cr, ci = F(degree+2, 7), F(3-degree, 11)
                    pr = sum(lag[j]*cr*nodes[j]**degree for j in range(s))
                    pi = sum(lag[j]*ci*nodes[j]**degree for j in range(s))
                    assert (pr, pi) == (cr*x**degree, ci*x**degree)
                    interp += 1
                remainder = x**s-sum(lag[j]*nodes[j]**s for j in range(s))
                prod = F(1)
                for tj in nodes:
                    prod *= x-tj
                refprod = F(1)
                for tj in refs:
                    refprod *= F(7,13)-tj
                assert remainder == prod == refprod/cells**s
                errors += 1
    counts['complex_polynomial_reproductions'] = interp
    counts['exact_local_error_scalings'] = errors

    # All exponent gates are rational, not floating-point comparisons.
    be, pe, he = F(27,40), F(13,20), F(13,40)
    assert pe+2*be == 2
    assert 2*be-pe == F(7,10)
    assert 4*be == F(27,10)
    assert he-pe == -F(13,40)
    chi = pe/F(65)
    assert chi == F(1,100) < F(1,80)
    kappa = F(1,48)-chi/3
    assert kappa == F(7,400)
    empty = F(127,80)+chi
    soft = F(123,80)+chi+F(5,2)*kappa
    thin = F(8,5)-kappa/2
    assert soft == thin == F(1273,800)
    assert empty == F(639,400) > soft
    assert F(8,5)-empty == F(1,400)
    assert F(763,480) < F(8,5)
    assert F(8,5)-F(763,480) == F(1,96)
    counts['rational_exponent_assertions'] = 11

    result = {
        'status': 'PASS',
        'date': '2026-12-08',
        'main_sha256': sha(main_path),
        'frozen_r30_sha256': sha(upstream),
        'checks': counts,
        'arithmetic': 'Python fractions.Fraction and integers only; no floating point',
        'scope': 'Finite diagnostics of centering, positive separation, fixed-time interpolation, original projection order and exponent arithmetic.',
        'not_certified': ['Poisson/PNT asymptotics', 'ND for historical cutoffs', 'historical F identity', 'arbitrary frequency masks', 'global SOURCE', 'Goldbach'],
    }
    dest = HERE / 'spectral_round31_certificate.json'
    dest.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
