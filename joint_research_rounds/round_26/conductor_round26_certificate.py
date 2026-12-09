#!/usr/bin/env python3
"""Finite diagnostics for R26 conductor identities; not an asymptotic proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, pi
from cmath import exp
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def energy(q, aset, k):
    counts = Counter({0: 1})
    for _ in range(k):
        nxt = Counter()
        for t, n in counts.items():
            for a in aset:
                nxt[(t + pow(a, -1, q)) % q] += n
        counts = nxt
    e = sum(n*n for n in counts.values())
    centered = sum((F(counts[z]) - F(len(aset)**k, q))**2 for z in range(q))
    assert F(e) == F(len(aset)**(2*k), q) + centered
    return e


energy_checks = 0
for q in (5, 7, 11, 15, 21, 33, 55, 77):
    units = [a for a in range(1, q) if gcd(a, q) == 1]
    for aset in (units, units[:3], units[1::3]):
        for k in (1, 2, 3):
            assert q * energy(q, aset, k) >= len(aset)**(2*k)
            energy_checks += 1

counterexamples = []
for q in (3, 5, 7, 11, 17, 31):
    aset = list(range(1, q))
    e = energy(q, aset, 2)
    assert F(e) - F((q-1)**4, q) == F(q-1, q)
    # Hypothetical centered H1 would give (q-1)^4 <= q-1.
    assert (q-1)**4 > q-1
    counterexamples.append({"q": q, "sum_abs": q-1, "hypothetical_bound_fourth_power": q-1})


def mul(a, b):
    return [[sum(a[i][j] * b[j][k] for j in range(len(b)))
             for k in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def gram(a):
    return [[sum(x*y.conjugate() for x, y in zip(row, other))
             for other in a] for row in a]


matrix_checks = []
for p, r, aset, bset in ((3, 11, [5,7,13], [17,19,23]),
                         (5, 17, [7,11,13], [19,23,29,31]),
                         (3, 19, [5,7,11,13], [23,29,31,37])):
    q = p*r
    assert max(aset)-min(aset) < r and max(bset)-min(bset) < r
    assert all(gcd(n, q) == 1 for n in aset+bset)
    aa, bb = len(aset), len(bset)
    deltas, offdiags = [], []
    cycle_error = 0.0
    for numerator in range(1, q):
        if gcd(numerator, q) != 1:
            continue
        k = [[exp(2j*pi*((numerator*pow(u,-1,q)*pow(v,-1,q)) % q)/q)
              for v in bset] for u in aset]
        g = gram(k)
        delta_c = trace(mul(mul(g,g),g)) - aa*bb**3
        assert abs(delta_c.imag) < 1e-8
        delta = delta_c.real
        offdiag = sum(abs(g[i][j])**2 for i in range(aa) for j in range(aa) if i != j)
        assert delta >= 2*bb*offdiag-1e-7
        h = [[g[i][j]-(bb if i==j else 0) for j in range(aa)] for i in range(aa)]
        gplus = [[g[i][j]+(2*bb if i==j else 0) for j in range(aa)] for i in range(aa)]
        convexity = trace(mul(mul(h,h),gplus))
        assert abs(convexity-delta) < 1e-7
        if numerator == 1:
            cyc = 0j
            for us in product(aset, repeat=3):
                if us[0] == us[1] == us[2]:
                    continue
                xi = [pow(u, -1, q) for u in us]
                for vs in product(bset, repeat=3):
                    z = [pow(v, -1, q) for v in vs]
                    f = (xi[0]-xi[1])*z[0]+(xi[1]-xi[2])*z[1]+(xi[2]-xi[0])*z[2]
                    cyc += exp(2j*pi*(f % q)/q)
            cycle_error = abs(cyc-delta)
            assert cycle_error < 1e-7
        deltas.append(delta)
        offdiags.append(offdiag)
    exact_lower = 2*aa*(aa-1)*bb**2*(1-F(bb-1,r-1))
    assert sum(deltas)/len(deltas) >= float(exact_lower)-1e-7
    matrix_checks.append({"p":p,"r":r,"unit_numerators":len(deltas),
                          "mean_delta":sum(deltas)/len(deltas),
                          "rigorous_formula_lower":str(exact_lower),
                          "max_cycle_identity_residual":cycle_error})

corners = []
for u,v,g in product((F(28,100),F(285,1000)),
                     (F(29,100),F(295,1000)),
                     (F(51,100),F(55,100))):
    b = u+v
    first = g+u/2+v
    need = 6-5*g-3*b
    uniform_floor = g+2*b
    six_barrier = g+5*b/6
    bc_best_first = F(19,20)*b+F(7,10)*g+F(3,20)
    bc_second = b+F(7,8)*g
    assert first <= F(79,80)
    assert (uniform_floor > need) == (six_barrier > 1)
    assert bc_best_first >= F(2097,2000)
    assert bc_second >= F(813,800)
    corners.append({"u":str(u),"v":str(v),"Gamma":str(g),
                    "baseline_exponent":str(first),"needed_deficit_exponent":str(need),
                    "uniform_deficit_floor_exponent":str(uniform_floor),
                    "uniform_sixth_method_exponent":str(six_barrier),
                    "BC_favourable_first":str(bc_best_first),"BC_second":str(bc_second)})

report = {
    "status":"PASS",
    "scope":"Finite exact identities and rational gates, plus floating-point matrix diagnostics; analytic proofs are in the manuscript.",
    "goldbach_proved":False,
    "new_source_paid":False,
    "remaining_target":"0.000191335",
    "energy_exact_checks":energy_checks,
    "rephasing_counterexamples":counterexamples,
    "matrix_diagnostics":matrix_checks,
    "rational_corners":corners,
    "manuscript_sha256":hashlib.sha256((ROOT/'conductor_round26.md').read_bytes()).hexdigest()
}
out = ROOT/'conductor_round26_certificate.json'
out.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({"status":"PASS","energy_exact_checks":energy_checks,
                  "matrix_cases":len(matrix_checks),"corners":len(corners)}, ensure_ascii=False))
