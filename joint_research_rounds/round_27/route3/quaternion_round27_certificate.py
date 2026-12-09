#!/usr/bin/env python3
"""Exact CRT conditioning and positive cubature diagnostics; no prime-count claim."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    if n == 1:
        return 1
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def J(n, t):
    return jacobi(1 + t * t, n)


def divisors(primes):
    out = {1: ()}
    for p in primes:
        out.update({d * p: factors + (p,) for d, factors in list(out.items())})
    return out


def U(factors):
    return prod(p - 1 - jacobi(-1, p) for p in factors)


def A(factors):
    return prod(p * (p - 1 - jacobi(-1, p)) - 1 for p in factors)


def conditioning_checks():
    primes = (3, 5, 7, 11)
    divs = divisors(primes)
    L = prod(primes)
    support = sorted(d for d in divs if d > 1)
    weights = {n: F((-1) ** i * (i + 1), i + 2) for i, n in enumerate(support)}
    mu = {n: (-1) ** len(f) for n, f in divs.items()}
    S = sum(weights[n] * mu[n] for n in support)
    values = [sum(weights[n] * n * J(n, t) for n in support) for t in range(L)]
    assert sum(values) / L == S
    C = {d: sum(weights[n] * mu[n] for n in support if n % d == 0)
         for d in divs}
    raw_var = sum((v - S) ** 2 for v in values) / L
    assert raw_var == sum(A(divs[d]) * C[d] ** 2 for d in divs if d > 1)
    records = []
    previous = raw_var
    for D in (1, 3, 15, 105, L):
        R = L // D
        aggregate = {}
        for n, w in weights.items():
            r, m = gcd(n, D), n // gcd(n, D)
            aggregate[m] = aggregate.get(m, F(0)) + w * mu[r]
        cond_values = []
        for s in range(R):
            literal = sum(values[s + R * h] for h in range(D)) / D
            closed = sum(weights[n] * mu[gcd(n, D)] *
                         (n // gcd(n, D)) * J(n // gcd(n, D), s)
                         for n in support)
            aggregated = sum(w * m * J(m, s) for m, w in aggregate.items())
            assert literal == closed == aggregated
            cond_values.append(closed)
        assert sum(cond_values) / R == S
        variance = sum((v - S) ** 2 for v in cond_values) / R
        predicted = sum(A(divs[d]) * C[d] ** 2 for d in divs
                        if d > 1 and gcd(d, D) == 1)
        assert variance == predicted and variance <= previous
        previous = variance
        records.append({"D": D, "remaining_period": R, "variance": str(variance),
                        "aggregated_moduli": len(aggregate)})
    assert previous == 0
    assert 105 * U((3, 5, 7)) - 1 == 6614
    assert 7 * U((7,)) - 1 == 48
    return {"period": L, "original_variance": str(raw_var), "mean": str(S),
            "stages": records, "single_modulus_example": {"n": 105, "D": 15,
             "before": 6614, "after": 48}}


def features(signs):
    return [1] + list(signs) + [signs[i] * signs[j]
            for i, j in combinations(range(len(signs)), 2)]


def nullvector(columns):
    """RREF on feature columns; caller guarantees more columns than rows."""
    a = [list(map(F, row)) for row in zip(*columns)]
    rows, cols = len(a), len(columns)
    pivot_cols = []
    rank = 0
    for col in range(cols):
        candidates = [r for r in range(rank, rows) if a[r][col]]
        if not candidates:
            continue
        pivot = candidates[0]
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [v / scale for v in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                scale = a[r][col]
                a[r] = [v - scale * w for v, w in zip(a[r], a[rank])]
        pivot_cols.append(col)
        rank += 1
        if rank == rows:
            break
    free = next(col for col in range(cols) if col not in pivot_cols)
    c = [F(0)] * cols
    c[free] = F(1)
    for row, col in enumerate(pivot_cols):
        c[col] = -a[row][free]
    assert all(sum(c[j] * columns[j][i] for j in range(cols)) == 0
               for i in range(rows))
    assert any(v > 0 for v in c) and any(v < 0 for v in c)
    return c


def compress(nodes, dimension):
    while len(nodes) > dimension:
        columns = [features(signs) for signs, _ in nodes]
        c = nullvector(columns)
        alpha = min(w / v for (_, w), v in zip(nodes, c) if v > 0)
        new = []
        for (signs, w), v in zip(nodes, c):
            w -= alpha * v
            assert w >= 0
            if w:
                new.append((signs, w))
        assert len(new) < len(nodes)
        nodes = new
    return nodes


def crt(residues, primes):
    L = prod(primes)
    return sum(r * (L // p) * pow(L // p, -1, p)
               for r, p in zip(residues, primes)) % L


def cubature_checks():
    primes = (3, 5, 7, 11, 13, 17)
    witnesses = [next(t for t in range(p) if J(p, t) == -1) for p in primes]
    nodes = [((), F(1))]
    stage_sizes = []
    for k, p in enumerate(primes, start=1):
        split = []
        for signs, w in nodes:
            split.append((signs + (1,), w * F(p - 1, 2 * p)))
            split.append((signs + (-1,), w * F(p + 1, 2 * p)))
        dimension = 1 + k + k * (k - 1) // 2
        nodes = compress(split, dimension)
        assert all(w > 0 for _, w in nodes)
        assert sum(w for _, w in nodes) == 1
        for i in range(k):
            assert sum(w * signs[i] for signs, w in nodes) == F(-1, primes[i])
        for i, j in combinations(range(k), 2):
            assert sum(w * signs[i] * signs[j] for signs, w in nodes) == F(
                1, primes[i] * primes[j])
        assert k + 1 <= len(nodes) <= dimension
        stage_sizes.append({"primes": k, "before_compression": len(split),
                            "after_compression": len(nodes), "upper": dimension})
    crt_nodes = [(crt([0 if s == 1 else witnesses[i] for i, s in enumerate(signs)],
                      primes), signs, weight) for signs, weight in nodes]
    support = list(primes) + [p * q for p, q in combinations(primes, 2)]
    for n in support:
        expected = -1 if n in primes else 1
        assert sum(w * n * J(n, t) for t, _, w in crt_nodes) == expected
    weights = {n: F((-1) ** i * (i + 2), i + 3) for i, n in enumerate(support)}
    target = sum(w * (-1 if n in primes else 1) for n, w in weights.items())
    actual = sum(lam * sum(w * n * J(n, t) for n, w in weights.items())
                 for t, _, lam in crt_nodes)
    assert actual == target
    triple = None
    for pp in combinations(primes, 3):
        n = prod(pp)
        value = sum(w * n * J(n, t) for t, _, w in crt_nodes)
        if value != -1:
            triple = {"factors": list(pp), "n": n, "quadrature_value": str(value),
                      "true_mu": -1, "error": str(value + 1)}
            break
    assert triple is not None
    return {"primes": list(primes), "negative_witnesses": witnesses,
            "period": prod(primes), "stage_sizes": stage_sizes,
            "nodes": [{"t": t, "signs": list(signs), "weight": str(w)}
                      for t, signs, w in crt_nodes],
            "P_S2_test_count": len(support), "weighted_target": str(target),
            "weighted_quadrature": str(actual),
            "three_factor_out_of_scope": triple}


def main():
    report = {"status": "PASS",
              "scope": "exact finite CRT integration and rational positive cubature",
              "manuscript_sha256": sha256(
                  (HERE / "quaternion_round27.md").read_bytes()).hexdigest(),
              "conditioning": conditioning_checks(), "cubature": cubature_checks(),
              "original_role_supply_proved": False, "goldbach_proved": False}
    out = HERE / "quaternion_round27_certificate.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "nodes": len(report["cubature"]["nodes"]),
                      "degree_two_tests": report["cubature"]["P_S2_test_count"],
                      "three_factor_error": report["cubature"]["three_factor_out_of_scope"],
                      "output": out.name}, ensure_ascii=False))


if __name__ == "__main__":
    main()
