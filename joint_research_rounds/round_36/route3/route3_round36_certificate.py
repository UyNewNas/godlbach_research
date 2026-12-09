#!/usr/bin/env python3
"""Exact diagnostics for R36 route3. Standard library only.

The universal proofs are in the two Markdown reports. The explicit finite
arithmetic box is not an asymptotic P5/P7 window or a complete upstream cover.
No random sampling, floating-point spectral inference, or Lean claim.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
BASE_COMMIT = "9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed"


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def factor(n):
    ans = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            ans.append(d)
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        ans.append(n)
    assert all(is_prime(p) for p in ans)
    return ans


def exp_bounds(a, n):
    """Rational bounds for exp(a), a >= 0, using a geometric tail bound."""
    assert 0 <= a < n + 2
    term = F(1)
    partial = term
    for k in range(1, n + 1):
        term *= a / k
        partial += term
    first_tail = term * a / (n + 1)
    upper = partial + first_tail / (1 - a / (n + 2))
    return partial, upper


def check_y(n):
    x = F(2 * n, 3)
    _, upper_43_10 = exp_bounds(F(43, 10), 40)
    lower_square, _ = exp_bounds(F(1849, 100), 100)
    assert upper_43_10 < 83
    assert lower_square > x
    assert x > 83
    # exp(4) < exp(4.3) < 83 < X, hence sqrt(log X) > 2.
    # exp(2) > 1+2+2 = 5 > 3.  Also log X < 4.3^2, so Y < 83.
    return {
        "X_exact": str(x),
        "Y_interval_proved": ["3", "83"],
        "exp_43_over_10_upper_below_83": True,
        "exp_1849_over_100_lower_above_X": True,
        "method": "rational Taylor sums with explicit geometric remainder",
    }


def check_target_forms():
    # Formal polynomial ring using sorted variable-name tuples as monomials.
    def add(*polys):
        out = defaultdict(int)
        for poly in polys:
            for key, value in poly.items():
                out[key] += value
        return {key: val for key, val in out.items() if val}

    def mul(*polys):
        out = {(): 1}
        for poly in polys:
            nxt = defaultdict(int)
            for a, x in out.items():
                for b, y in poly.items():
                    nxt[tuple(sorted(a + b))] += x * y
            out = dict(nxt)
        return out

    def scale(poly, n):
        return {key: val * n for key, val in poly.items() if val * n}

    c, d, u, v, x, z, h = ({(name,): 1} for name in "c d u v x z h".split())
    psi1 = add(x, scale(mul(d, v, h), 2))
    psi2 = add(z, scale(mul(c, u, h), -2))
    lhs = add(mul(c, u, psi1), mul(d, v, psi2))
    rhs = add(mul(c, u, x), mul(d, v, z))
    assert add(lhs, scale(rhs, -1)) == {}

    # Signed arithmetic sample retained from R33, not an original large window.
    c, d, u, v, x, z = 5, 7, 1, -2, 31, 11
    m = c * u * x + d * v * z
    assert m == 1 and gcd(c * u, d * v) == 1
    assert gcd(x, d * v) == gcd(z, c * u) == 1
    local = []
    for ell in range(2, 98):
        if not is_prime(ell):
            continue
        roots = [
            hh for hh in range(ell)
            if ((x + 2 * d * v * hh) * (z - 2 * c * u * hh)) % ell == 0
        ]
        expected = 0 if ell == 2 else (
            1 if (c * u * d * v * m) % ell == 0 else 2
        )
        assert len(roots) == expected < ell
        local.append({"prime": ell, "bad_residues": len(roots)})
    return {
        "target_conservation_polynomial": "IDENTICAL_ZERO",
        "mandatory_linear_parts": ["2dv", "-2cu"],
        "signed_sample": {"c": c, "d": d, "u": u, "v": v, "x": x, "z": z, "M": m},
        "local_roots_up_to_97": local,
        "scope": "algebra and local root diagnostics, not prime-pair supply",
    }


def check_mod3():
    rows = 0
    for n in (1, 2):
        for d in (1, 2):
            for e in (1, 2):
                for p in (1, 2):
                    for q in (1, 2):
                        k = ((n - e * p * q) * pow(d, -1, 3)) % 3
                        if k:
                            assert (p * q + n * pow(e, -1, 3)) % 3 == 0
                            rows += 1
    assert rows == 16
    return {"admissible_nonzero_mod3_cases": rows, "forced_product_identity": "PASS"}


def components(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        seen, todo = {root}, [root]
        while todo:
            a = todo.pop()
            for b in adjacency[a]:
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
        unseen -= seen
        result.append(sorted(seen))
    return result


def inverse(mat):
    n = len(mat)
    aug = [
        [F(x) for x in row] + [F(i == j) for j in range(n)]
        for i, row in enumerate(mat)
    ]
    for j in range(n):
        pivot = next(i for i in range(j, n) if aug[i][j])
        aug[j], aug[pivot] = aug[pivot], aug[j]
        div = aug[j][j]
        aug[j] = [v / div for v in aug[j]]
        for i in range(n):
            if i == j:
                continue
            div = aug[i][j]
            if div:
                aug[i] = [a - div * b for a, b in zip(aug[i], aug[j])]
    return [row[n:] for row in aug]


def matmul(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def charpoly(mat):
    """Faddeev-LeVerrier over Q: coefficients of det(t I - mat)."""
    n = len(mat)
    b = [[F(i == j) for j in range(n)] for i in range(n)]
    out = [F(1)]
    for k in range(1, n + 1):
        ab = matmul(mat, b)
        ck = -sum((ab[i][i] for i in range(n)), F(0)) / k
        out.append(ck)
        b = [[ab[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    return out


def finite_box():
    n, d, e = 100000570, 83, 89
    ilo, ihi, jlo, jhi = 307, 797, 809, 3001
    assert gcd(n, 3 * d * e) == 1
    assert 2 * d < ihi - ilo < 6 * d
    y_check = check_y(n)
    ps = [p for p in range(ilo, ihi + 1) if is_prime(p)]
    qs = [q for q in range(jlo, jhi + 1) if is_prime(q)]
    rows = []
    for p in ps:
        for q in qs:
            assert p < q and p > e
            dk = n - e * p * q
            if dk % d or not (n <= 3 * dk and 2 * dk < n):
                continue
            if gcd(dk, e * p * q) != 1:
                continue
            k = dk // d
            fs = factor(k)
            if not fs or min(fs) <= d or len(set(fs)) != len(fs):
                continue
            prod = 1
            for f in fs:
                prod *= f
            assert prod == k
            rows.append({"p": p, "q": q, "k": k, "factors": fs, "prime_edge": len(fs) == 1})

    expected = [
        (331, 1741, 586897), (331, 2239, 410143), (347, 1721, 564469),
        (359, 1823, 503059), (389, 1877, 421891), (457, 1249, 592771),
        (547, 1201, 500389), (593, 1259, 404269), (653, 1109, 428299),
        (683, 983, 484903),
    ]
    assert [(a["p"], a["q"], a["k"]) for a in rows] == expected
    edges = [(("p", a["p"]), ("q", a["q"])) for a in rows]
    vertices = set(v for pair in edges for v in pair)
    comps = components(vertices, edges)
    actual_edges = [pair for pair, row in zip(edges, rows) if row["prime_edge"]]
    actual_comps = components(vertices, actual_edges)
    assert (len(vertices), len(comps), len(edges), len(actual_edges), len(actual_comps)) == (19, 9, 10, 6, 13)

    component_certificates = []
    total_tau = F(0)
    for verts in comps:
        ids = {v: i for i, v in enumerate(verts)}
        ce = [pair for pair in edges if pair[0] in ids]
        size = len(verts)
        lap = [[F(0) for _ in verts] for _ in verts]
        bs = []
        for a, b in ce:
            ia, ib = ids[a], ids[b]
            lap[ia][ia] += 1
            lap[ib][ib] += 1
            lap[ia][ib] -= 1
            lap[ib][ia] -= 1
            vec = [F(0)] * size
            vec[ia], vec[ib] = F(1), F(-1)
            bs.append(vec[:-1])
        grounded_inv = inverse([row[:-1] for row in lap[:-1]])
        # Edge-space projection, computed without numerical square roots.
        projection = matmul(matmul(bs, grounded_inv), list(map(list, zip(*bs))))
        for i in range(len(bs)):
            for j in range(len(bs)):
                assert projection[i][j] == (1 if i == j else 0)
        taus = [projection[i][i] for i in range(len(bs))]
        assert all(tau == 1 for tau in taus)
        total_tau += sum(taus)
        degrees = [lap[i][i] for i in range(size)]
        random_walk_lap = [[lap[i][j] / degrees[i] for j in range(size)] for i in range(size)]
        polynomial = charpoly(random_walk_lap)
        assert polynomial == ([F(1), F(-2), F(0)] if size == 2
                              else [F(1), F(-3), F(2), F(0)])
        left = [v[1] for v in verts if v[0] == "p"]
        right = [v[1] for v in verts if v[0] == "q"]
        assert len(left) == 1
        for a in left:
            for b in left:
                assert (a - b) % (6 * d) == 0
        for a in right:
            for b in right:
                assert (a - b) % (6 * d) == 0
        component_certificates.append({
            "left": left, "right": right,
            "normalized_characteristic_polynomial_desc": [str(x) for x in polynomial],
            "edge_leverages": [str(tau) for tau in taus],
        })
    assert total_tau == len(vertices) - len(comps) == 10

    rho, epsilon = F(1, 4), F(1, 2)
    lower, upper = (1 - epsilon) * rho, (1 + epsilon) * rho
    witnesses = []
    for row in rows:
        # Every q vertex is a leaf. Its indicator has energies 1 and I.
        cand_energy, act_energy = F(1), F(row["prime_edge"])
        assert not (lower * cand_energy <= act_energy <= upper * cand_energy)
        if row["prime_edge"]:
            assert F(1) > upper
        else:
            assert F(1) > 1 - lower
        witnesses.append({
            "leaf_q": row["q"], "candidate_cut_energy": "1",
            "actual_cut_energy": str(act_energy),
            "violated_side": "upper" if row["prime_edge"] else "lower",
        })

    return {
        "N": n, "d": d, "e": e, "I": [ilo, ihi], "J": [jlo, jhi],
        "Y_check": y_check,
        "candidate_definition": "prime p,q; N/3<=dk<N/2; gcd(dk,epq)=1; squarefree k with least prime factor>83",
        "common_weight": 1, "edges": rows,
        "vertices": len(vertices), "candidate_components": len(comps),
        "actual_components_on_same_vertices": len(actual_comps),
        "candidate_edges": len(edges), "actual_prime_edges": len(actual_edges),
        "lambda0_exact": "1", "tau_conn_exact": "1", "leverage_sum_exact": str(total_tau),
        "components": component_certificates,
        "comparison_test": {"rho": str(rho), "epsilon": str(epsilon),
                            "lower": str(lower), "upper": str(upper), "witnesses": witnesses},
        "scope": "explicit finite arithmetic box; NOT an asymptotic original inner cover",
    }


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    result = {
        "round": 36,
        "route": "route3",
        "base_commit": BASE_COMMIT,
        "status": "PASS",
        "goldbach": "NOT_PROVED",
        "proof_scope": "exact finite checks; universal mathematical arguments are in reports",
        "target_forms": check_target_forms(),
        "mod3": check_mod3(),
        "finite_arithmetic_box": finite_box(),
        "bound_files_sha256": {
            name: sha(ROOT / name)
            for name in ["p7_round36.md", "quaternion_round36.md", "route3_round36_sources.json",
                         "route3_round36_certificate.py"]
        },
    }
    output = ROOT / "route3_round36_certificate.json"
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"], "goldbach": result["goldbach"],
        "candidate_edges": 10, "actual_prime_edges": 6,
        "lambda0": "1", "all_leverages": "1",
        "output": str(output),
        "bound_files_sha256": result["bound_files_sha256"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

