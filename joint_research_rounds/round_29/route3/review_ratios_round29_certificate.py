#!/usr/bin/env python3
"""Independent finite audit of local Euler and edge-mass algebra."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "route2" / "ratios_round29.md"
EXPECTED = "e0f8c8a31f92186f4328942b7a4d1536f360e6918d89dcc06cfa7783328b44da"
assert sha256(SOURCE.read_bytes()).hexdigest() == EXPECTED


def valuation(a, p, cap):
    if not a:
        return cap
    v = 0
    while a % p == 0 and v < cap:
        a //= p
        v += 1
    return v


local_tests = []
for p in (3, 5, 7):
    K, period = 2, p ** 3
    beta = F(p - 1, p)  # delta=1 diagnostic; the equality is linear in beta.
    for N in (10 * p, 10 * p + 1):
        density = {}
        for j in (1, 2):
            count = sum(valuation(N - n, p, K + 1) == j and
                        valuation(n, p, K + 1) == 0 for n in range(period))
            density[j] = F(count, period)
            assert density[j] == (F(p - 1, p ** (j + 1)) if N % p else 0)
        for s in (F(1, 2), F(3, 2)):
            finite = 1 + s * beta * sum(density.values())
            tail = s * beta / p ** (K + 1) if N % p else 0
            total = finite + tail
            assert total == (1 + s * beta / p if N % p else 1)
            local_tests.append({"p": p, "N_mod_p": N % p, "s": str(s),
                                "local_factor_with_geometric_tail": str(total)})

states = list(product((0, 1), repeat=3))
qs = [F(1, 11), F(1, 7), F(1, 5)]
Q = {}
for x in states:
    w = F(1)
    for bit, q in zip(x, qs):
        w *= q if bit else 1 - q
    Q[x] = w
pi = dict(Q)
shift = min(Q[(0, 0, 0)], Q[(1, 1, 1)]) / 2
pi[(0, 0, 0)] -= shift
pi[(1, 1, 1)] += shift
assert sum(pi.values()) == sum(Q.values()) == 1
e = sum(abs(pi[x] - Q[x]) for x in states) / 2
lam = sum(qs)
tau = F(1, 4)
bad = {x for x in states if pi[x] < (1 - tau) * Q[x]}
d = sum(Q[x] for x in bad)
assert d <= e / tau
edges = []
for i in range(3):
    for x in states:
        if x[i]:
            continue
        y = tuple(1 if j == i else x[j] for j in range(3))
        cp = pi[x] * pi[y] / (pi[x] + pi[y])
        cq = Q[x] * Q[y] / (Q[x] + Q[y])
        assert cp <= pi[y]
        if x not in bad and y not in bad:
            assert cp >= (1 - tau) * cq
        edges.append((x, y, cp, cq))

Lp = sum(cp for _, _, cp, _ in edges)
Lq = sum(cq for _, _, _, cq in edges)
delta = sum(abs(cp - cq) for _, _, cp, cq in edges)
deficit = sum(max(F(0), cq - cp) for _, _, cp, cq in edges)
EK = sum(sum(x) * pi[x] for x in states)
assert Lp <= EK
assert Lq == sum(q * (1 - q) for q in qs)
assert delta == Lp - Lq + 2 * deficit
# Square only if the residual is positive; this checks the sqrt term exactly.
residual = deficit - tau * Lq - 2 * lam * d
assert residual <= 0 or residual ** 2 <= lam * d

G = {x: F(2 * sum(x) - 3, 3) for x in states}
Dp = sum(cp * (G[y] - G[x]) ** 2 for x, y, cp, _ in edges)
Iq = sum(cq * (G[y] - G[x]) ** 2 for x, y, _, cq in edges)
assert abs(Dp - Iq) <= 4 * delta

parity_pairs = 0
for p0, p1 in product((F(0), F(1, 3), F(2, 3), F(1)), repeat=2):
    mean_diff = 2 * (p1 - p0)
    optimal = 4 * abs(p1 - p0)
    assert optimal == 2 * abs(mean_diff)
    assert mean_diff ** 2 <= optimal
    parity_pairs += 1
# delta_0 versus symmetric {-1,1}: equal mean, shape cost exactly one.
assert F(1, 2) * (-1) ** 2 + F(1, 2) * 1 ** 2 == 1

out = {
    "status": "PASS",
    "scope": "local exact-valuation and probability-edge identities; no asymptotic arithmetic certification",
    "reviewed_manuscript_sha256": EXPECTED,
    "review_sha256": sha256((HERE / "review_ratios_round29.md").read_bytes()).hexdigest(),
    "local_euler_tests": local_tests,
    "probability_edges": len(edges),
    "state_TV": str(e), "lambda": str(lam),
    "real_edge_mass": str(Lp), "product_edge_mass": str(Lq),
    "edge_L1": str(delta), "real_active_mean": str(EK),
    "parity_transport_pairs": parity_pairs,
    "original_signed_energy_proved_small": False,
    "goldbach_proved": False,
}
(HERE / "review_ratios_round29_certificate.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"status": "PASS", "local_tests": len(local_tests),
                  "probability_edges": len(edges), "parity_pairs": parity_pairs}))
