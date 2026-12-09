#!/usr/bin/env python3
"""Primal/dual certificate on the actual R28 integer-line source."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "prior_round28" / "route3"
if not OLD.is_dir():
    OLD = HERE / "source_snapshots"


def factors(n):
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


N, d, e = 100308, 29, 31
potential, actual = [], []
for k in range((N + 3 * d - 1) // (3 * d), (N - 1) // (2 * d) + 1):
    if (N - d * k) % e:
        continue
    n = (N - d * k) // e
    ff = factors(n)
    if len(ff) not in (1, 2) or len(set(ff)) != len(ff) or min(ff) <= e:
        continue
    if gcd(d * k, e * n) != 1:
        continue
    row = {"k": k, "n": n, "factors": ff}
    potential.append(row)
    if factors(k) == [k] and k > d:
        actual.append(row)

assert [(r["k"], r["n"]) for r in actual] == [
    (1399, 1927), (1523, 1811), (1709, 1637)]
assert {r["n"] for r in potential} == {1927, 1811, 1753, 1637}
extra = next(r for r in potential if r["n"] == 1753)
assert factors(extra["k"])[0] == 5  # Enlarged graph does not impose first-end roughness.
old_json = json.loads((OLD / "quaternion_round28_certificate.json").read_text())
assert old_json["status"] == "PASS"
assert old_json["manuscript_sha256"] == sha256((OLD / "quaternion_round28.md").read_bytes()).hexdigest()
assert [(r["k"], r["n"]) for r in old_json["support"]] == [
    (r["k"], r["n"]) for r in actual]

vertices = sorted({p for r in potential for p in r["factors"]})
edges = sorted({tuple(r["factors"]) for r in potential if len(r["factors"]) == 2})
assert edges == [(41, 47)]
D = {p: F(sum(p in r["factors"] for r in actual)) for p in vertices}
Wp = {r["n"]: F(1) for r in actual if len(r["factors"]) == 1}
Wpq = {tuple(r["factors"]): F(1) for r in actual if len(r["factors"]) == 2}
U = {edge: F(sum(tuple(r["factors"]) == edge for r in potential)) for edge in edges}
A = F(len(actual))
assert sum(D.values()) == 4 and A == 3

feasible = []
extended_max, zero_input_max = None, None
for vals in product((F(0), F(1, 2), F(1)), repeat=len(vertices)):
    c = dict(zip(vertices, vals))
    objective = sum(c[p] * D[p] for p in vertices)
    remainder = sum((1 - c[p]) * w for p, w in Wp.items())
    remainder += sum((1 - c[p] - c[q]) * w for (p, q), w in Wpq.items())
    assert A - objective == remainder
    penalty = sum(max(F(0), c[p] + c[q] - 1) * U[p, q] for p, q in edges)
    extended = objective - penalty
    assert extended <= A
    extended_max = extended if extended_max is None else max(extended_max, extended)
    zero_value = -penalty
    zero_input_max = zero_value if zero_input_max is None else max(zero_input_max, zero_value)
    if all(c[p] + c[q] <= 1 for p, q in edges):
        assert objective <= A
        feasible.append((objective, c))

optimum = max(v for v, _ in feasible)
assert optimum == extended_max == A
assert zero_input_max == 0
cstar = {p: F(p != 47) for p in vertices}
assert all(cstar[p] + cstar[q] <= 1 for p, q in edges)
assert sum(cstar[p] * D[p] for p in vertices) == 3
assert sum(F(1, 2) * D[p] for p in vertices) == 2
# The actual positive source is also a matching primal solution.
assert sum(Wpq.values()) == 1
assert sum(D.values()) - sum(Wpq.values()) == optimum
for p in vertices:
    assert Wp.get(p, F(0)) + sum(w for edge, w in Wpq.items() if p in edge) == D[p]

out = {
    "status": "PASS",
    "scope": "actual finite original-line weights and terminal-only enlarged graph; no asymptotic lower bound",
    "manuscript_sha256": sha256((HERE / "quaternion_round29.md").read_bytes()).hexdigest(),
    "prior_certificate_sha256": sha256((OLD / "quaternion_round28_certificate.json").read_bytes()).hexdigest(),
    "prior_manuscript_sha256": old_json["manuscript_sha256"],
    "N": N, "d": d, "e": e,
    "enlarged_terminal_points": potential, "actual_source_points": actual,
    "extra_terminal_point_first_end_factors": factors(extra["k"]),
    "vertices": vertices, "edges": edges,
    "actual_D": {str(p): str(v) for p, v in D.items()},
    "half_integral_candidates": 3 ** len(vertices),
    "feasible_half_integral_candidates": len(feasible),
    "constant_half_certificate": "2",
    "nonconstant_certificate": str(optimum),
    "extended_upper_penalty_certificate": str(extended_max),
    "zero_frechet_input_optimum": str(zero_input_max),
    "dual_witness": {str(p): str(v) for p, v in cstar.items()},
    "primal_mass": str(A),
    "uniform_actual_D_lower_bound_supplied": False,
    "goldbach_proved": False,
}
(HERE / "quaternion_round29_certificate.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"status": "PASS", "actual_source_points": len(actual),
                  "enlarged_points": len(potential), "primal_dual_optimum": str(optimum)}))
