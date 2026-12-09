#!/usr/bin/env python3
"""Exact finite diagnostics for R29; no external dependencies.

The actual finite arithmetic support has true reflected primes, squarefreeness,
and gcd(m,N)=1. Rational diagnostic probabilities use delta=1 and replace log p
by p; diagnostic amplitudes are explicitly specified below, not the unknown
frozen w/chi. The kappa peeling identity is additionally checked symbolically,
retaining all log/w/chi factors as formal labels and f_delta as a polynomial.
No finite test asserts a Henriot asymptotic or original signed cancellation.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt, prod
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
MAIN = HERE / "ratios_round29.md"
OUT = HERE / "ratios_round29_certificate.json"
EXPECTED_MAIN_SHA256 = "e0f8c8a31f92186f4328942b7a4d1536f360e6918d89dcc06cfa7783328b44da"


def factors(n):
    result = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            result.append(d)
            n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result


def isprime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def mu(n):
    fs = factors(n)
    return 0 if len(set(fs)) != len(fs) else (-1) ** len(fs)


def f1(n):
    return prod((F(q - 1, q) for q in set(factors(n))), start=F(1))


def formal_f(fs):
    fs = tuple(sorted(fs))
    return {tuple(c): (-1) ** k for k in range(len(fs) + 1) for c in combinations(fs, k)}


def times_one_minus_q(poly, q):
    ans = defaultdict(int)
    for mon, coeff in poly.items():
        ans[mon] += coeff
        ans[tuple(sorted(mon + (q,)))] -= coeff
    return {k: v for k, v in ans.items() if v}


def normalized(measure):
    s = sum(measure.values(), F(0))
    assert s > 0
    return {x: a / s for x, a in measure.items() if a}


def qcoupling(a, b):
    """Monotone coupling, constructed with exact rational mass splitting."""
    aa, bb = sorted(a.items()), sorted(b.items())
    assert sum(a.values()) == sum(b.values()) == 1
    i = j = 0
    ra, rb = aa[0][1], bb[0][1]
    coupling = defaultdict(F)
    while i < len(aa) and j < len(bb):
        mass = min(ra, rb)
        coupling[(aa[i][0], bb[j][0])] += mass
        ra -= mass
        rb -= mass
        if ra == 0:
            i += 1
            if i < len(aa):
                ra = aa[i][1]
        if rb == 0:
            j += 1
            if j < len(bb):
                rb = bb[j][1]
    row, col = defaultdict(F), defaultdict(F)
    for (x, y), mass in coupling.items():
        row[x] += mass
        col[y] += mass
    assert dict(row) == a and dict(col) == b
    return dict(coupling)


def quantile_checks(a, b):
    coupling = qcoupling(a, b)
    m0 = sum(x * p for x, p in a.items())
    m1 = sum(x * p for x, p in b.items())
    cost = sum(mass * (x - y) ** 2 for (x, y), mass in coupling.items())
    shape = sum(mass * ((x - m0) - (y - m1)) ** 2 for (x, y), mass in coupling.items())
    assert cost == (m1 - m0) ** 2 + shape
    assert cost >= (m1 - m0) ** 2
    return cost, shape, m0, m1, coupling


def local_euler_checks():
    tests = 0
    for ell in (3, 5, 7):
        for N in (30, 98, 500):
            for V in (1, 2, 3):
                partial = F(0)
                for v in range(1, V + 1):
                    modulus = ell ** (v + 1)
                    # Exact valuation in one coordinate plus the corrected
                    # cross-coordinate condition in the other coordinate.
                    count = sum(n % (ell ** v) == 0 and n % modulus != 0
                                and (N - n) % ell != 0 for n in range(modulus))
                    if N % ell == 0:
                        assert count == 0
                    else:
                        assert count == ell - 1
                        partial += F(count, modulus)
                if N % ell == 0:
                    assert partial == 0
                else:
                    assert partial + F(1, ell ** (V + 1)) == F(1, ell)
                    b = F(ell - 1, ell)
                    for s in (F(1, 3), F(1, 2), F(2), F(3)):
                        tilted = 1 + s * b * (partial + F(1, ell ** (V + 1)))
                        base = 1 + b / ell
                        assert tilted / base == (1 + s * b / ell) / (1 + b / ell)
                        tests += 1
    return {"tilted_local_factor_checks": tests,
            "bad_discriminant_primes": "cross-coordinate exclusion checked explicitly"}


def finite_source(N, y, z, D):
    assert D ** 3 <= N ** 2
    small = [ell for ell in range(2, y + 1) if isprime(ell) and N % ell]
    states = list(product((0, 1), repeat=len(small)))
    records = []
    symbolic_checks = 0
    for p in range((8 * N + 26) // 27, 19 * N // 27 + 1):
        if not isprime(p):
            continue
        m = N - p
        fs = factors(m)
        if gcd(m, N) != 1 or len(fs) != len(set(fs)):
            continue
        x = tuple(int(m % ell == 0) for ell in small)
        b = prod(q for q in fs if q > y)
        selected = [q for q in fs if 1 < m // q <= D]
        kappa = F(0)
        for q in selected:
            assert q > z > y
            c = b // q
            assert q not in factors(c)
            assert sum(y < q0 <= z for q0 in factors(c)) == sum(y < q0 <= z for q0 in fs)
            # Formal coefficient of log(p)*w(p)*log(q)/log(m)*chi(p,m/q,q).
            # It remains symbolic; we do not replace the frozen chi.
            lhs = {mon: mu(b) * coeff for mon, coeff in formal_f(factors(b)).items()}
            rhs = {mon: -mu(c) * coeff for mon, coeff in times_one_minus_q(formal_f(factors(c)), q).items()}
            assert lhs == rhs
            symbolic_checks += 1
            # Separate rational diagnostic mark for observable transport.
            chi_diag = int((p + m // q + q) % 3 != 0)
            kappa += F(q, sum(fs)) * chi_diag
        assert 0 <= kappa <= 1
        w_diag = F(1 + p % 7, 7)
        U = w_diag * kappa * mu(b)
        records.append({"p": p, "m": m, "x": x, "b": b,
                        "weight": p * f1(m), "U": U, "sign": F(mu(b))})
    assert records
    total = sum(r["weight"] for r in records)
    pi = {x: F(0) for x in states}
    numerator = {x: F(0) for x in states}
    conditional = defaultdict(list)
    for r in records:
        mass = r["weight"] / total
        pi[r["x"]] += mass
        numerator[r["x"]] += mass * r["U"]
        conditional[r["x"]].append(r)
    Freg = {x: numerator[x] / pi[x] if pi[x] else F(0) for x in states}
    q = []
    for ell in small:
        a = F(ell - 1, ell * (ell - 2)) * F(ell - 1, ell)
        q.append(a / (1 + a))
    Q = {x: prod((q[i] if xi else 1 - q[i] for i, xi in enumerate(x)), start=F(1)) for x in states}
    lam = sum(q)
    e = sum(abs(pi[x] - Q[x]) for x in states) / 2
    Ecount = sum(pi[x] * sum(x) for x in states)
    edges = []
    Denergy = Ienergy = transport = shape_energy = F(0)
    parity_energy = parity_transport = F(0)
    quantile_count = 0
    for i in range(len(small)):
        for x0 in states:
            if x0[i]:
                continue
            x1 = x0[:i] + (1,) + x0[i + 1:]
            den = pi[x0] + pi[x1]
            cp = pi[x0] * pi[x1] / den if den else F(0)
            cq = Q[x0] * q[i]
            assert cp <= pi[x1]
            edges.append((x0, x1, cp, cq))
            diff = Freg[x1] - Freg[x0]
            Denergy += cp * diff * diff
            Ienergy += cq * diff * diff
            if not cp:
                continue
            laws, signlaws = [], []
            for x in (x0, x1):
                law, slaw = defaultdict(F), defaultdict(F)
                for r in conditional[x]:
                    law[r["U"]] += r["weight"]
                    slaw[r["sign"]] += r["weight"]
                laws.append(normalized(law))
                signlaws.append(normalized(slaw))
            cost, shape, m0, m1, coupling = quantile_checks(*laws)
            assert m0 == Freg[x0] and m1 == Freg[x1]
            transport += cp * cost
            shape_energy += cp * shape
            scost, _, sm0, sm1, _ = quantile_checks(*signlaws)
            assert scost == 2 * abs(sm1 - sm0)
            parity_energy += cp * (sm1 - sm0) ** 2
            parity_transport += cp * scost
            quantile_count += 1

    Lp = sum(cp for _, _, cp, _ in edges)
    Lq = sum(cq for _, _, _, cq in edges)
    deficit = sum(max(F(0), cq - cp) for _, _, cp, cq in edges)
    edgeL1 = sum(abs(cq - cp) for _, _, cp, cq in edges)
    assert Lp <= Ecount
    assert edgeL1 == Lp - Lq + 2 * deficit
    assert abs(Denergy - Ienergy) <= 4 * edgeL1
    assert transport == Denergy + shape_energy
    assert parity_energy <= parity_transport
    assert parity_transport ** 2 <= 4 * Lp * parity_energy
    for tau in (F(1, 3), F(1, 2), F(3, 4)):
        bad = {x for x in states if pi[x] < (1 - tau) * Q[x]}
        d = sum(Q[x] for x in bad)
        assert tau * d <= e
        residual = max(F(0), deficit - tau * Lq - 2 * lam * d)
        assert residual * residual <= lam * d

    # L1-small conditional layers: exact finite quantities are calculated, but
    # no asymptotic smallness is asserted from these finite examples.
    rare_num = {x: F(0) for x in states}
    rare_mass = F(0)
    for r in records:
        if len(factors(r["b"])) <= 2:
            mass = r["weight"] / total
            rare_num[r["x"]] += mass * r["U"]
            rare_mass += mass
    H = {x: rare_num[x] / pi[x] if pi[x] else F(0) for x in states}
    assert sum(Q[x] * abs(H[x]) for x in states) <= rare_mass + e

    return {"N": N, "y": y, "z": z, "D": D, "support_points": len(records),
            "small_coordinates": small, "nonempty_edges": quantile_count,
            "symbolic_kappa_peeling_checks": symbolic_checks,
            "edge_identity": "PASS", "mean_shape_identity": "PASS",
            "pure_parity_equivalence_inequalities": "PASS",
            "rational_marks_are_diagnostic": True}


def independent_optimality_checks():
    checks = 0
    for k in range(8):
        xs = [F(((3 * i + k) % 5) - 2, 2) for i in range(5)]
        ys = [F(((i * i + 2 * k) % 5) - 2, 2) for i in range(5)]
        a = {x: F(count, 5) for x, count in Counter(xs).items()}
        b = {x: F(count, 5) for x, count in Counter(ys).items()}
        cost, _, _, _, _ = quantile_checks(a, b)
        minimum = min(sum((xs[i] - ys[j]) ** 2 for i, j in enumerate(perm)) / 5
                      for perm in permutations(range(5)))
        assert cost == minimum
        checks += 1
    cost, shape, m0, m1, _ = quantile_checks({F(0): F(1)}, {F(-1): F(1, 2), F(1): F(1, 2)})
    assert m0 == m1 == 0 and cost == shape == 1
    return {"all_permutations_per_case": 120, "cases": checks,
            "strict_shape_cost_counterexample": "mean gap=0, optimal cost=1"}


def even_binomial_checks():
    tests = 0
    for n in (4, 8, 16, 32):
        law = {k: F(comb(n, k), 2 ** (n - 1)) for k in range(0, n + 1, 2)}
        assert sum(law.values()) == 1
        assert sum(k * p for k, p in law.items()) == F(n, 2)
        assert sum((k - F(n, 2)) ** 2 * p for k, p in law.items()) == F(n, 4)
        assert sum((-1) ** k * p for k, p in law.items()) == 1
        for s in (F(1, 3), F(1, 2), F(3, 2), F(2), F(4)):
            moment = sum(s ** k * p for k, p in law.items())
            assert moment == ((1 + s) ** n + (1 - s) ** n) / 2 ** n
            assert moment <= 2 * ((1 + s) / 2) ** n
            tests += 1
    return {"positive_moment_parity_countermodel_checks": tests,
            "scope": "logical diagnostic only; not an arithmetic source model"}


def main():
    actual_main_sha256 = sha256(MAIN.read_bytes()).hexdigest()
    assert actual_main_sha256 == EXPECTED_MAIN_SHA256, "Manuscript changed: review the change before updating this binding"
    result = {
        "status": "PASS",
        "main_sha256": actual_main_sha256,
        "certificate_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "local_euler": local_euler_checks(),
        "true_support_diagnostics": [finite_source(500, 7, 13, 10),
                                     finite_source(2246, 7, 13, 20),
                                     finite_source(10006, 7, 13, 30)],
        "independent_transport_optimality": independent_optimality_checks(),
        "positive_moments_countermodel": even_binomial_checks(),
        "limits": [
            "finite probability weights use delta=1 and p in place of log p",
            "observable w/chi/log-ratio marks in transport examples are rational diagnostics",
            "kappa peeling is separately symbolic and retains all original log/w/chi labels",
            "Henriot applicability, asymptotic edge comparison and rare-layer estimates rest on the analytic proof",
            "original signed fiber energy o(lambda) is not proved",
        ],
        "arithmetic_gate_proved": False,
        "goldbach_proved": False,
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "main_sha256": result["main_sha256"],
                      "source_points": sum(c["support_points"] for c in result["true_support_diagnostics"]),
                      "observable_edges": sum(c["nonempty_edges"] for c in result["true_support_diagnostics"]),
                      "symbolic_kappa_checks": sum(c["symbolic_kappa_peeling_checks"] for c in result["true_support_diagnostics"]),
                      "output": str(OUT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
