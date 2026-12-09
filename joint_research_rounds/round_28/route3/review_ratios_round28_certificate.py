#!/usr/bin/env python3
"""Independent exact edge and scalar-duality checks; no arithmetic estimate."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "route2" / "ratios_round28.md"
q = [F(1, 11), F(2, 17), F(1, 23)]
states = list(product((0, 1), repeat=3))
lookup = {x: i for i, x in enumerate(states)}
Q = [prod(q[i] if x[i] else 1 - q[i] for i in range(3)) for x in states]
lambda_ = sum(q)
weights = [F(0), F(1, 3), F(5, 4), F(2), F(1), F(7, 3), F(3, 5), F(4)]
normalizer = sum(p * w for p, w in zip(Q, weights))
pi = [p * w / normalizer for p, w in zip(Q, weights)]
tv = sum(abs(p - r) for p, r in zip(Q, pi)) / 2
edges = []
for a, x in enumerate(states):
    for i, qi in enumerate(q):
        if x[i]:
            continue
        y = list(x)
        y[i] = 1
        b = lookup[tuple(y)]
        cq = qi * Q[a]
        cp = pi[a] * pi[b] / (pi[a] + pi[b]) if pi[a] + pi[b] else F(0)
        f0, f1 = pi[a] / Q[a], pi[b] / Q[b]
        if f0 + f1:
            assert cp / cq == f0 * f1 / ((1 - qi) * f0 + qi * f1)
        edges.append((a, b, cq, cp))

functions = [
    [F((-1) ** sum(x)) for x in states],
    [F(sum((i + 1) * x[i] for i in range(3)) - 3, 3) for x in states],
    [F(1 if x[0] == x[2] else -1, 2) for x in states]
]
checks = 0
for tau in (F(1, 4), F(1, 2), F(3, 4)):
    event = [pi[i] < (1 - tau) * Q[i] for i in range(len(states))]
    d = sum(p for p, yes in zip(Q, event) if yes)
    assert tau * d <= tv
    endpoint_weight = sum(Q[a] * sum(q[i] if x[i] == 0 else 1 - q[i] for i in range(3))
                          for a, x in enumerate(states) if event[a])
    bad_edge_weight = sum(cq for a, b, cq, cp in edges if event[a] or event[b])
    assert bad_edge_weight <= endpoint_weight
    for a, b, cq, cp in edges:
        if not event[a] and not event[b]:
            assert cp >= (1 - tau) * cq
    for values in functions:
        IQ = sum(cq * (values[b] - values[a]) ** 2 for a, b, cq, cp in edges)
        DP = sum(cp * (values[b] - values[a]) ** 2 for a, b, cq, cp in edges)
        assert IQ <= DP / (1 - tau) + 4 * endpoint_weight
        excess = max(F(0), IQ - DP / (1 - tau) - 8 * lambda_ * d)
        assert excess ** 2 <= 16 * lambda_ * d
        second = sum(p * v * v for p, v in zip(Q, values))
        B = max(map(abs, values))
        remainder = max(F(0), IQ - 4 * lambda_ * second)
        assert remainder ** 2 <= 4 * B * B * lambda_ * second
        checks += 1

# Scalar algebra of the exact true-fiber energy, independent of the cube above.
Z0, Z1, A0, A1, beta, C = F(3), F(7), F(-2), F(3), F(2, 5), F(1, 17)
mass0, mass1 = C * Z0, C * beta * Z1
direct = mass0 * mass1 / (mass0 + mass1) * (A1 / Z1 - A0 / Z0) ** 2
formula = C * beta * (A1 * Z0 - A0 * Z1) ** 2 / (Z0 * Z1 * (Z0 + beta * Z1))
assert direct == formula

# Finite positive/negative-mass extremization; only a probability identity.
P = [F(1, 6), F(1, 3), F(1, 2)]
kappa = [F(1, 2), F(2, 3), F(3, 5)]
sign = [1, -1, -1]
M = sum(p * k for p, k in zip(P, kappa))
S = sum(p * k * s for p, k, s in zip(P, kappa, sign))
actual_sup = max(abs(sum(p * k * s * w for p, k, s, w in zip(P, kappa, sign, ww)))
                 for ww in product((0, 1), repeat=3))
assert actual_sup == (M + abs(S)) / 2
out = {"status": "PASS",
       "reviewed_manuscript_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
       "review_sha256": sha256((HERE / "review_ratios_round28.md").read_bytes()).hexdigest(),
       "scope": "probability and algebra diagnostics only, no original arithmetic o(lambda) claim",
       "edge_tests": checks, "TV": str(tv), "fiber_energy": str(direct),
       "bounded_weight_sup": str(actual_sup), "arithmetic_gate_proved": False,
       "goldbach_proved": False}
(HERE / "review_ratios_round28_certificate.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))
