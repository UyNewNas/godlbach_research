#!/usr/bin/env python3
"""Independent, log-free finite checks of R26 P7 identities.
The all-finite-word conclusion is established by analytic induction in review.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
from random import Random
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "route3" / "p7_round26.md"
counts = Counter()
types = list(product(range(3), repeat=2))


def noncommute(v, w):
    return v[0] != w[0] and v[1] != w[1]


def can_append(word, v):
    occurrences = [i for i, w in enumerate(word) if w == v]
    return not occurrences or any(noncommute(v, w) for w in word[occurrences[-1]+1:])


# Exact input margins, recomputed directly from the published decimal endpoints.
windows = {
    "P7": ([".380", ".220", ".308"], [".382", ".310", ".398"],
           [".480", ".15585", ".348065"], [".4805", ".1716", ".364"]),
    "P5": ([".3554", ".1945", ".3221"], [".3556", ".3223", ".4499"],
           [".3550", ".19505", ".44935"], [".3553", ".19535", ".44995"]),
}
margin_results = {}
for name, entries in windows.items():
    la, ua, lb, ub = [[F(x) for x in row] for row in entries]
    gaps = [sum(la)-la[i]-ub[j] for i, j in types]
    gaps += [sum(lb)-lb[j]-ua[i] for i, j in types]
    kap = min(gaps)
    assert kap == (F(19, 400) if name == "P7" else F(1333, 20000))
    threshold = 8/kap
    assert threshold > 100
    margin_results[name] = {"kappa": str(kap), "threshold_log2_X": str(threshold)}
    counts["initial_cross_gaps"] += len(gaps)
assert F(1, 2)+F(1, 4)+F(1, 14)+F(1, 42) == F(71, 84) < 1
assert F(1, 15)+F(1, 14) == F(29, 210) < F(1, 4)
assert F(3, 2)*F(1, 21) == F(1, 14)
counts["exact_bootstrap_constants"] = 3


# Formal cone recurrence: independent arrays of beta and theta coefficients.
rng = Random(2607)
words = [
    [(0, 0), (1, 1)]*64,
    ([(0, 0), (1, 1), (2, 2)]*43)[:128],
]
for _ in range(30):
    word = [(0, 0)]
    while len(word) < 128:
        choices = [v for v in types if can_append(word, v)]
        word.append(rng.choice(choices))
    words.append(word)
for word in words:
    assert all(can_append(word[:h], v) for h, v in enumerate(word))
    first = word[0]
    beta_types = [v for v in types if v != first]
    beta_index = {v: i for i, v in enumerate(beta_types)}
    dimension = 8+len(word)
    gaps = {v: [0]*dimension for v in types}
    gaps[first][8] = -1
    for v in beta_types:
        gaps[v][beta_index[v]] = 1
        gaps[v][8] = int(noncommute(v, first))
    for h, v in enumerate(word[1:], 1):
        activity = gaps[v][:]
        assert min(activity) >= 0
        assert sum(activity[:8]) >= 1
        # b=1, epsilon=1/4; this check uses exact formal evaluation.
        assert 4*sum(activity[:8])-sum(activity[8:]) >= 3
        inc = activity[:]
        inc[8+h] += 1
        assert inc[8+h] == 1
        assert 4*sum(inc[:8])-sum(inc[8:]) >= 2
        for w in types:
            if w == v:
                gaps[w] = [0]*dimension
                gaps[w][8+h] = -1
            elif noncommute(w, v):
                gaps[w] = [x+y for x, y in zip(gaps[w], inc)]
        counts["formal_activity_and_cone_checks"] += 1
    counts["formal_reduced_words"] += 1


def flow(a, b, v, t):
    i, j = v
    aa, bb = a[:], b[:]
    aa[i] += t*prod(b[k] for k in range(3) if k != j)
    bb[j] -= t*prod(a[k] for k in range(3) if k != i)
    return aa, bb


def raw_gap(a, b, v):
    i, j = v
    return F(abs(prod(a)*prod(b)), (a[i]*b[j])**2)


# Log-free true dynamics with signed integer parameters; no use of a leading term.
for seed in range(6):
    a, b = [131, 137, 139], [127, 149, 151]
    n0 = prod(a)+prod(b)
    assert min(prod(a), prod(b))*3 >= n0
    row_correction, col_correction = [F(1)]*3, [F(1)]*3
    heights = []
    word = words[seed][:10]
    for h, v in enumerate(word):
        i, j = v
        t = (-1000000, -17, -1, 1, 2, 1000000)[(h+seed) % 6]
        p, q = prod(a), prod(b)
        x, y = F(p, a[i]*b[j]), F(q, a[i]*b[j])
        assert min(abs(x), abs(y)) > 16
        u, w = 1+t*y, 1-t*x
        assert min(abs(u), abs(w)) > 15
        aa, bb = flow(a, b, v, t)
        pp, qq = prod(aa), prod(bb)
        assert pp+qq == n0
        assert pp*qq < 0
        magnitude = abs(u*w)
        d_multiplier = abs(u/w)
        assert abs(F(pp, qq))/abs(F(p, q)) == d_multiplier
        old_rows, old_cols = row_correction[:], col_correction[:]
        if h >= 1:
            row_correction[i] *= d_multiplier
            col_correction[j] /= d_multiplier
        for target in types:
            ii, jj = target
            before, after = raw_gap(a, b, target), raw_gap(aa, bb, target)
            factor = (
                1/magnitude if target == v else
                magnitude if noncommute(target, v) else
                1/d_multiplier if ii == i else d_multiplier
            )
            assert after == before*factor
            if h >= 1:
                corrected_before = before*old_rows[ii]*old_cols[jj]
                corrected_after = after*row_correction[ii]*col_correction[jj]
                corrected_factor = (
                    1/magnitude if target == v else
                    magnitude if noncommute(target, v) else F(1)
                )
                assert corrected_after == corrected_before*corrected_factor
            counts["true_gap_multiplicative_identities"] += 1
        height = min(abs(pp), abs(qq))
        if heights:
            assert height > 15*heights[-1]
        heights.append(height)
        bound = F(n0, 2*heights[0])+sum((F(n0, z) for z in heights[1:]), F(0))
        assert bound < F(1, 14)
        a, b = aa, bb
        counts["signed_integer_steps"] += 1

result = {
    "status": "PASS",
    "source": str(SOURCE.relative_to(HERE.parent)),
    "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
    "scope": "Exact finite identity diagnostics. All finite word lengths require the independent analytic induction.",
    "margins": margin_results,
    "checks": dict(counts),
}
(HERE / "review_p7_round26_certificate.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
