#!/usr/bin/env python3
"""Independent generator/Poisson-equation audit, no Fourier reconstruction."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "route2" / "ratios_round27.md"


def solve(matrix, rhs):
    a = [list(row) + [b] for row, b in zip(matrix, rhs)]
    n = len(a)
    for c in range(n):
        pivot = next(r for r in range(c, n) if a[r][c])
        a[c], a[pivot] = a[pivot], a[c]
        scale = a[c][c]
        a[c] = [v / scale for v in a[c]]
        for r in range(n):
            if r != c:
                scale = a[r][c]
                a[r] = [v - scale * w for v, w in zip(a[r], a[c])]
    return [row[-1] for row in a]


q = [F(1, 7), F(2, 13), F(1, 17)]
states = list(product((0, 1), repeat=len(q)))
index = {x: i for i, x in enumerate(states)}
prob = [prod(q[i] if x[i] else 1 - q[i] for i in range(len(q))) for x in states]
parity = [F((-1) ** sum(x)) for x in states]
mean = sum(p * c for p, c in zip(prob, parity))
generator = [[F(0) for _ in states] for _ in states]
for a, x in enumerate(states):
    for i, qi in enumerate(q):
        y = list(x)
        y[i] = 1 - y[i]
        b = index[tuple(y)]
        rate = qi if x[i] == 0 else 1 - qi
        generator[a][a] += rate
        generator[a][b] -= rate
g = [F(0)] + solve([row[1:] for row in generator[1:]],
                    [v - mean for v in parity[1:]])
for row, c in zip(generator, parity):
    assert sum(a * b for a, b in zip(row, g)) == c - mean
dual = sum(p * v * (c - mean) for p, v, c in zip(prob, g, parity))
energy = sum(prob[a] * g[a] * sum(v * w for v, w in zip(row, g))
             for a, row in enumerate(generator))
assert dual == energy
pmf = [F(1)]
for qi in q:
    r = 4 * qi * (1 - qi)
    new = [F(0)] * (len(pmf) + 1)
    for j, p in enumerate(pmf):
        new[j] += (1 - r) * p
        new[j + 1] += r * p
    pmf = new
V = sum((pmf[j] / j for j in range(1, len(pmf))), F(0))
assert V == dual

# Outside coordinate remains inside the true test, never discarded.
qo = F(3, 19)
all_states = list(product(states, (0, 1)))
all_prob = [prob[index[x]] * (qo if o else 1 - qo) for x, o in all_states]
values = [F((sum((i + 2) * b for i, b in enumerate(x)) + 3 * o) % 9 - 4, 4)
          for x, o in all_states]


def active_energy(vals):
    out = F(0)
    lookup = {state: vals[i] for i, state in enumerate(all_states)}
    for o in (0, 1):
        po = qo if o else 1 - qo
        fv = [lookup[(x, o)] for x in states]
        out += po * sum(prob[a] * fv[a] *
                        sum(v * w for v, w in zip(row, fv))
                        for a, row in enumerate(generator))
    return out


centered = sum(p * (parity[index[x]] - mean) * (-1) ** o * f
               for p, (x, o), f in zip(all_prob, all_states, values))
assert centered ** 2 <= V * active_energy(values)
lam = sum(q)
event = [o == 1 and x[0] == 1 for x, o in all_states]
H = [2 * parity[index[x]] if inside else F(0)
     for (x, o), inside in zip(all_states, event)]
d = sum(p for p, yes in zip(all_prob, event) if yes)
IH = active_energy(H)
excess = max(F(0), IH - 16 * lam * d)
assert excess ** 2 <= 64 * lam * d
out = {
    "status": "PASS",
    "reviewed_manuscript_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
    "review_sha256": sha256((HERE / "review_ratios_round27.md").read_bytes()).hexdigest(),
    "method": "exact generator Poisson equation, independent of source Fourier code",
    "V": str(V), "poisson_energy": str(energy),
    "outside_test_centered_correlation": str(centered),
    "outside_test_energy": str(active_energy(values)),
    "extension_event_mass": str(d), "extension_energy": str(IH),
    "arithmetic_o_lambda_estimate_proved": False,
    "goldbach_proved": False
}
(HERE / "review_ratios_round27_certificate.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))
