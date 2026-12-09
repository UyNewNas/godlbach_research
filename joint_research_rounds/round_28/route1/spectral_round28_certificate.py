"""Finite regression checks for the self-contained R28 thin-layer proof.

This is not a proof of an asymptotic estimate or of Goldbach.
Arithmetic counts, exponents, and projection algebra use exact rational
arithmetic; optional numerical matrix norms are explicitly marked.
Run: python spectral_round28_certificate.py
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import math

import numpy as np


HERE = Path(__file__).resolve().parent
stats = Counter()
cases = []


def det(c, d):
    return c[0] * d[1] - d[0] * c[1]


def content(c):
    return math.gcd(c[0], c[1])


def row(c, p):
    return c[0] * pow(c[1], -1, p) % p


def is_thin(c, d, p, S, w):
    return abs(F(abs(det(c, d)), p) - S) <= w


def bin_content(g):
    return 1 << (g.bit_length() - 1)


def norm2(mat):
    if not mat.size:
        return 0.0
    return float(np.linalg.norm(mat, 2))


def check_geometry(p, B, H, Delta):
    initial = [
        (h, D)
        for D in range(B, 2 * B + 1)
        if D % p
        for h in range(-H, H + 1)
        if h % p
    ]
    atoms = []
    for c in initial:
        for d in initial:
            K = det(c, d)
            if K % p == 0 and 0 < abs(K // p) <= Delta:
                atoms.append((c, d))
                delta = K // p
                assert delta % content(c) == 0
                assert delta % content(d) == 0
                assert content(c) <= Delta and content(d) <= Delta
                assert row(c, p) == row(d, p)
                stats["internal_atoms"] += 1
    columns = sorted(set(c for atom in atoms for c in atom))
    fibers = [Counter(a[i] for a in atoms) for i in (0, 1)]
    for i in (0, 1):
        assert max(fibers[i].values(), default=0) <= 4 * Delta
    by_row = defaultdict(list)
    for c in columns:
        by_row[row(c, p)].append(c)
    max_norm_ratio = 0.0
    for S in (2, 3, 4, 6):
        for w in (F(1, 4), F(1, 2), F(1)):
            if w > F(S, 4):
                continue
            for r, cols in by_row.items():
                graph = np.zeros((len(cols), len(cols)), dtype=float)
                for i, c in enumerate(cols):
                    degree = 0
                    for j, d in enumerate(cols):
                        if is_thin(c, d, p, S, w):
                            ell = det(c, d) // p
                            assert det(c, d) % p == 0
                            assert ell != 0
                            assert ell % (content(c) * content(d)) == 0
                            assert content(c) * content(d) <= 2 * S
                            graph[i, j] = 1
                            degree += 1
                            stats["same_row_edges"] += 1
                    assert degree <= 8 * w + 4 * content(c)
                block_ids = defaultdict(list)
                for i, c in enumerate(cols):
                    block_ids[bin_content(content(c))].append(i)
                schur_sum = 0.0
                for G, ix in block_ids.items():
                    for Gp, jx in block_ids.items():
                        block = graph[np.ix_(ix, jx)]
                        if not block.any():
                            continue
                        assert G * Gp <= 2 * S
                        drow = float(block.sum(axis=1).max())
                        dcol = float(block.sum(axis=0).max())
                        assert drow <= 8 * float(w + G)
                        assert dcol <= 8 * float(w + Gp)
                        schur = math.sqrt(drow * dcol)
                        assert norm2(block) <= schur + 1e-9
                        assert schur <= 16 * math.sqrt(float(S * (w + 1))) + 1e-9
                        schur_sum += schur
                        stats["nonempty_content_blocks"] += 1
                actual = norm2(graph)
                assert actual <= schur_sum + 1e-8
                explicit = 16 * (1 + math.floor(math.log2(2 * S)))**2 * math.sqrt(float(S * (w + 1)))
                assert actual <= explicit + 1e-8
                max_norm_ratio = max(max_norm_ratio, actual / explicit)
                stats["ordinary_operator_norm_checks"] += 1
            for c in columns:
                cross_degree = sum(is_thin(c, d, p, S, w) for d in columns)
                assert cross_degree <= 8 * p * w + 4 * content(c)
                assert cross_degree <= 8 * p * w + 4 * Delta
                stats["cross_row_degree_checks"] += 1
    cases.append({
        "p": p, "B": B, "h_abs_limit": H, "Delta": Delta,
        "physical_columns": len(columns), "physical_atoms": len(atoms),
        "max_partner_fiber": max(fibers[0].values(), default=0),
        "max_actual_norm_over_explicit_bound": max_norm_ratio,
    })
    return atoms


def h1_inner(a, b):
    # Functions a0+a1*(tau-1), b0+b1*(tau-1), tau in [1,2].
    return a[0]*b[0] + (a[0]*b[1] + a[1]*b[0])/2 + F(4, 3)*a[1]*b[1]


def c1_norm(a):
    # Exact max norm of the affine function and its derivative.
    return max(abs(a[0]), abs(a[0]+a[1]), abs(a[1]))


def check_q_and_source(atoms, p):
    grouped = defaultdict(list)
    for atom in atoms:
        grouped[row(atom[0], p)].append(atom)
    selected = []
    for r in sorted(grouped):
        selected.extend(grouped[r][::max(1, len(grouped[r]) // 12)][:12])
    rows = sorted({row(a[0], p) for a in selected})
    rindex = {r: i for i, r in enumerate(rows)}
    vals = [
        (F((-1)**i * (i % 5 + 1), 7), F((-1)**(i+1) * (i % 3 + 1), 11))
        for i in range(len(selected))
    ]
    env = defaultdict(F)
    for atom, val in zip(selected, vals):
        env[row(atom[0], p)] += c1_norm(val)
    vals = [
        tuple(v / env[row(atom[0], p)] for v in val)
        for atom, val in zip(selected, vals)
    ]
    fresh = defaultdict(F)
    for atom, val in zip(selected, vals):
        fresh[row(atom[0], p)] += c1_norm(val)
    assert all(v == 1 for v in fresh.values())
    omega = [c1_norm(v) for v in vals]
    Omega = max(omega)
    z2 = [h1_inner(v, v) for v in vals]
    for r in rows:
        mass = sum(z for a, z in zip(selected, z2) if row(a[0], p) == r)
        assert mass <= 2 * Omega
    # Exact rational stereographic unit vector, deliberately nonuniform.
    ts = [F(i+1, 2*len(rows)) for i in range(len(rows)-1)]
    t2 = sum(t*t for t in ts)
    u = [(1-t2)/(1+t2)] + [2*t/(1+t2) for t in ts]
    assert sum(x*x for x in u) == 1
    Q = [[F(i == j) - u[i]*u[j] for j in range(len(rows))] for i in range(len(rows))]
    for i in range(len(rows)):
        for j in range(len(rows)):
            assert sum(Q[i][k]*Q[k][j] for k in range(len(rows))) == Q[i][j]
            assert abs(Q[i][j]) <= F(i == j) + abs(u[i]*u[j])
    ar_mass = sum(u[rindex[row(a[0], p)]]**2 * z for a, z in zip(selected, z2))
    assert ar_mass <= 2 * Omega
    S, w = 3, F(1, 2)
    mat = np.array([
        [int(is_thin(a[0], b[1], p, S, w)) for b in selected]
        for a in selected
    ], dtype=float)
    lhs = F(0)
    for i, a in enumerate(selected):
        ri = rindex[row(a[0], p)]
        for j, b in enumerate(selected):
            if not mat[i, j]:
                continue
            rj = rindex[row(b[0], p)]
            ip = h1_inner(vals[i], vals[j])
            assert ip*ip <= z2[i]*z2[j]  # exact H1 Cauchy
            lhs += abs(Q[ri][rj]*ip)
            stats["exact_gram_pair_checks"] += 1
    diagonal_bound = 0.0
    for r in rows:
        ids = [i for i, a in enumerate(selected) if row(a[0], p) == r]
        block = mat[np.ix_(ids, ids)]
        schur = math.sqrt(float(block.sum(axis=0).max()) * float(block.sum(axis=1).max()))
        diagonal_bound += schur * float(sum(z2[i] for i in ids))
    cross_schur = math.sqrt(float(mat.sum(axis=0).max()) * float(mat.sum(axis=1).max()))
    bound = diagonal_bound + cross_schur * float(ar_mass)
    assert float(lhs) <= bound + 1e-9
    # Exact Gram normalization under b39=p*btilde, F39=p*Ftilde.
    wp39 = F(2, 11)
    reflection = {r: (-r) % p for r in rows}
    assert len(set(reflection.values())) == len(rows)
    for i, a in enumerate(selected):
        for j, b in enumerate(selected):
            ri, rj = rindex[row(a[0], p)], rindex[row(b[0], p)]
            ip = h1_inner(vals[i], vals[j])
            b39_i = tuple(p*x for x in vals[i])
            b39_j = tuple(p*x for x in vals[j])
            assert c1_norm(b39_i) == p*c1_norm(vals[i])
            lhs39 = wp39**2 * Q[ri][rj] * h1_inner(b39_i, b39_j) / p
            rhs_tilde = (p*wp39**2) * Q[ri][rj] * ip
            assert lhs39 == rhs_tilde
            assert abs(det(a[0], b[1])) == abs(det((-a[0][0], a[0][1]), (-b[1][0], b[1][1])))
            stats["exact_source_scaling_checks"] += 1
    return {
        "atoms": len(selected), "rows": rows,
        "Omega": str(Omega),
        "exact_abs_gram_sum": str(lhs),
        "numerical_schur_upper_bound": bound,
        "rank_one_squared_mass": str(ar_mass),
    }


def check_exponents():
    uT, uB, uQ = F(7,40), F(27,40), F(13,20)
    uD = uS = F(3,20)
    # Explicit log exponents use Omega L^2 and prime counts Q/log X.
    powers = [
        uD + 2*uQ + uS,
        uD + 2*uQ + uS/2,
        uD + 2*uQ + uS,
        2*uD + uQ,
    ]
    logs = [2+6-1+2-5, F(2+6-1+2)-F(5,2), 2+6-1-5, 2+12-1]
    assert powers == [F(8,5), F(61,40), F(8,5), F(19,20)]
    assert logs == [4, F(13,2), 2, 13]
    kappa = F(1,48)
    soft = max(F(127,80), F(123,80) + F(5,2)*kappa)
    hard = max(powers[0]-kappa/2, powers[1], powers[2]-kappa, powers[3])
    assert kappa < F(1,40)
    assert soft == hard == F(763,480)
    assert F(8,5) - hard == F(1,96)
    kappa_simple = F(1,50)
    assert max(F(127,80), F(123,80)+F(5,2)*kappa_simple, F(8,5)-kappa_simple/2) == F(159,100)
    return {
        "thin_base_powers": list(map(str, powers)),
        "explicit_log_powers": list(map(str, logs)),
        "balanced_kappa": str(kappa), "balanced_exponent": str(hard),
        "power_margin": str(F(8,5)-hard), "simple_exponent": "159/100",
    }


def main():
    first = None
    for params in [(5,6,10,4), (7,8,12,5), (11,9,15,6)]:
        atoms = check_geometry(*params)
        if first is None:
            first = (atoms, params[0])
    report = {
        "status": "PASS",
        "scope": "Finite arithmetic / algebra regression only; not an asymptotic or Goldbach proof.",
        "main_document_sha256": sha256((HERE / "spectral_round28.md").read_bytes()).hexdigest(),
        "cases": cases, "counts": dict(stats),
        "q_and_source": check_q_and_source(*first),
        "exponents": check_exponents(),
        "numerics": "Only matrix operator norms and final Schur comparison use floating point, tolerance 1e-8; all divisibility, content, C1, H1 Cauchy, projection, source scaling and exponents are exact.",
    }
    report["counts"] = dict(stats)
    (HERE / "spectral_round28_certificate.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": report["status"], "counts": report["counts"], "exponents": report["exponents"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()

