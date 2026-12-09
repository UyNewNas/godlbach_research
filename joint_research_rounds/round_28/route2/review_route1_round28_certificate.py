#!/usr/bin/env python3
"""Independent exact diagnostics for the R28 spectral review.

The integer experiments use true prime moduli, bounded truncations of the
unbounded column set, and exact rational arithmetic. They check falsifiable
algebraic steps and costs; they are not proofs of asymptotic arithmetic claims.
No external packages are required. Paths remain valid after unpacking the bundle.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
MAIN = HERE.parent / "route1" / "spectral_round28.md"
REVIEW = HERE / "review_route1_round28.md"
OUT = HERE / "review_route1_round28_certificate.json"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def finite_geometry(p: int, B: int, H: int, Delta: int, S: int, w: F) -> dict:
    assert prime(p) and S >= 2 and 0 < w <= F(S, 4)
    columns = []
    for D in range(B, 2 * B + 1):
        if D % p == 0:
            continue
        inv = pow(D, -1, p)
        for h in range(-H, H + 1):
            g = gcd(h, D)
            if g <= Delta:
                columns.append((h, D, g, h * inv % p))
    n = len(columns)
    idx = {(h, D): i for i, (h, D, _, _) in enumerate(columns)}
    same_deg = [0] * n
    cross_deg = [0] * n
    fiber = [0] * n
    block_row_degs = Counter()
    block_col_degs = Counter()
    atoms = []
    same_edges = cross_edges = block_checks = 0

    for i, (h, D, g, r) in enumerate(columns):
        assert gcd(p, g) == 1
        for j in range(i + 1, n):
            hp, Dp, gp, rp = columns[j]
            K = h * Dp - hp * D
            assert (K % p == 0) == (r == rp)
            if K and K % p == 0 and abs(K) <= p * Delta:
                ell = K // p
                assert ell % g == ell % gp == 0
                fiber[i] += 1
                fiber[j] += 1
                atoms.extend(((i, j, ell), (j, i, -ell)))

            # Exact rational membership in ||det|/p - S| <= w.
            thin = abs(abs(K) * w.denominator - p * S * w.denominator) <= p * w.numerator
            if not thin:
                continue
            assert K != 0
            cross_edges += 1
            cross_deg[i] += 1
            cross_deg[j] += 1
            if r != rp:
                continue
            same_edges += 1
            ell = K // p
            assert ell % (g * gp) == 0
            assert g * gp <= 2 * S
            same_deg[i] += 1
            same_deg[j] += 1
            G = 1 << (g.bit_length() - 1)
            Gp = 1 << (gp.bit_length() - 1)
            assert G * Gp <= 2 * S
            assert (w + G) * (w + Gp) <= 3 * S * (w + 1)
            block_checks += 1
            block_row_degs[(G, Gp, i)] += 1
            block_row_degs[(Gp, G, j)] += 1
            block_col_degs[(G, Gp, j)] += 1
            block_col_degs[(Gp, G, i)] += 1

    for i, (_, _, g, _) in enumerate(columns):
        assert fiber[i] <= 4 * Delta
        assert same_deg[i] <= 8 * w + 4 * g
        assert cross_deg[i] <= 8 * p * w + 4 * g
        assert cross_deg[i] <= 8 * p * w + 4 * Delta
    for (G, Gp, _), degree in block_row_degs.items():
        assert degree <= 8 * w + 8 * G
    for (G, Gp, _), degree in block_col_degs.items():
        assert degree <= 8 * w + 8 * Gp

    # P_i P_i^* is exactly diagonal, with these atom-fiber counts.
    P1 = Counter(i for i, _, _ in atoms)
    P2 = Counter(j for _, j, _ in atoms)
    assert P1 == P2
    assert all(P1[i] == fiber[i] for i in range(n))

    # Use a deliberately asymmetric source mask; pull it back under reflection.
    source = [(i, j, ell) for a, (i, j, ell) in enumerate(atoms) if a % 3 != 0]
    reflected = []
    for i, j, ell in source:
        h, D, _, r = columns[i]
        hp, Dp, _, rp = columns[j]
        ii, jj = idx[(-h, D)], idx[(-hp, Dp)]
        assert columns[ii][3] == (-r) % p
        assert columns[jj][3] == (-rp) % p
        assert (-h) * Dp - (-hp) * D == -p * ell
        reflected.append((ii, jj, -ell))
    assert len(set(reflected)) == len(source)

    # Actual full-row envelope and a proper subfamily. Affine scalar amplitudes
    # b(tau)=c+d(tau-1), with rational positive c,d and envelope omega=c+2d.
    # Integral (|b|^2+|b'|^2) = c^2+c*d+4*d^2/3 is exact.
    Fs = defaultdict(F)
    transformed_Fs = defaultdict(F)
    records = []
    Omega = F(0)
    for a, (i, j, ell) in enumerate(source):
        r = columns[i][3]
        c = F(1 + (7 * i + 11 * j) % 17, 13)
        d = F(1 + (5 * i + 3 * j) % 11, 19)
        omega = c + 2 * d
        h1sq = c * c + c * d + F(4, 3) * d * d
        assert h1sq <= 2 * omega * omega
        Fs[r] += omega
        transformed_Fs[(-r) % p] += p * omega
        Omega = max(Omega, omega)
        records.append((a, r, omega, h1sq))
        # C1 homogeneity including the ordinary time derivative.
        assert p * c + 2 * p * d == p * omega

    assert all(transformed_Fs[(-r) % p] == p * Fr for r, Fr in Fs.items())
    zsq_by_row = defaultdict(F)
    for a, r, omega, h1sq in records:
        if a % 2:
            zsq_by_row[r] += h1sq / Fs[r]
    assert all(z <= 2 * Omega for z in zsq_by_row.values())
    rows = sorted(Fs)
    assert len(rows) >= 2
    u = {r: F(0) for r in rows}
    u[rows[0]], u[rows[1]] = F(3, 5), F(4, 5)
    assert sum(v * v for v in u.values()) == 1
    trace = sum(u[r] ** 2 * zsq_by_row[r] for r in rows)
    assert trace <= 2 * Omega
    for r in rows:
        for s in rows:
            delta = F(int(r == s))
            q_entry = delta - u[r] * u[s]
            assert abs(q_entry) <= delta + abs(u[r]) * abs(u[s])

    # Exact weight/Gram scaling: the p^2 amplitude scale and p row-mass
    # scale leave p*w39^2, precisely the square of nu/(X*sqrt(p)).
    X, nu = 101, F(37, 9)
    w39 = nu / (X * p)
    wtilde_sq = nu * nu / (X * X * p)
    assert wtilde_sq == p * w39 * w39
    assert w39 * w39 * F(p * p, p) == wtilde_sq

    return {
        "p": p, "B": B, "H": H, "Delta": Delta, "S": S, "w": str(w),
        "columns": n, "ordered_internal_atoms": len(atoms),
        "masked_source_atoms": len(source), "same_row_thin_edges": same_edges,
        "all_row_thin_edges": cross_edges, "content_block_checks": block_checks,
        "max_atom_fiber": max(fiber, default=0),
        "max_same_degree": max(same_deg, default=0),
        "max_cross_degree": max(cross_deg, default=0),
        "active_rows": len(rows), "rank_one_trace": str(trace),
        "two_Omega": str(2 * Omega),
        "unbounded_height_status": "analytic proof, not inferred from this truncation",
    }


def cost_checks() -> dict:
    # (power of X, power of log X), with theta displayed separately.
    Omega, Delta, S = (F(0), F(2)), (F(3, 20), F(6)), (F(3, 20), F(-5))
    Mw = P1 = (F(13, 10), F(-1))
    P0, block = (F(13, 20), F(-1)), (F(0), F(2))
    def add(*terms):
        return tuple(sum(x[j] for x in terms) for j in range(2))
    halfS = (S[0] / 2, S[1] / 2)
    costs = {
        "diagonal_width_theta_half": add(Omega, Delta, Mw, block, S),
        "diagonal_integer_grid": add(Omega, Delta, Mw, block, halfS),
        "rank_one_width_theta": add(Omega, Delta, P1, S),
        "rank_one_integer_grid": add(Omega, Delta, Delta, P0),
    }
    assert costs == {
        "diagonal_width_theta_half": (F(8, 5), F(4)),
        "diagonal_integer_grid": (F(61, 40), F(13, 2)),
        "rank_one_width_theta": (F(8, 5), F(2)),
        "rank_one_integer_grid": (F(19, 20), F(13)),
    }
    simple, optimal = F(1, 50), F(1, 48)
    def exponent(kappa):
        assert 0 < kappa < F(1, 40)
        return max(F(127, 80), F(123, 80) + F(5, 2) * kappa,
                   F(8, 5) - kappa / 2, F(61, 40),
                   F(8, 5) - kappa, F(19, 20))
    assert exponent(simple) == F(159, 100)
    assert exponent(optimal) == F(763, 480)
    assert F(8, 5) - exponent(optimal) == F(1, 96)
    assert F(123, 80) + F(5, 2) * optimal == F(8, 5) - optimal / 2
    return {
        "costs_X_log": {k: list(map(str, v)) for k, v in costs.items()},
        "simple_kappa": str(simple), "simple_exponent": str(exponent(simple)),
        "optimal_kappa": str(optimal), "optimal_exponent": str(exponent(optimal)),
        "optimal_margin_to_8_over_5": "1/96",
    }


def main() -> None:
    cases = [
        finite_geometry(5, 8, 20, 5, 4, F(1)),
        finite_geometry(7, 10, 24, 6, 7, F(1, 2)),
        finite_geometry(11, 12, 28, 8, 8, F(2)),
    ]
    result = {
        "status": "PASS",
        "scope": "Independent exact diagnostics of R28 spectral sections 2-7",
        "source_main": "../route1/spectral_round28.md",
        "source_main_sha256": digest(MAIN),
        "review_sha256": digest(REVIEW),
        "certificate_sha256": digest(Path(__file__).resolve()),
        "geometry_cases": cases,
        "cost_checks": cost_checks(),
        "not_certified_by_finite_experiment": [
            "unbounded h and all asymptotic X: supported by the reviewed analytic proof",
            "Schwartz/Fourier analytic bounds: supported by the reviewed fixed-mode proof",
            "actual historical nu size, complete SOURCE and tail-main terms remain open",
            "no assertion of strong Goldbach or new Mobius cancellation",
        ],
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "source_main_sha256": result["source_main_sha256"],
                      "cases": len(cases), "columns": sum(c["columns"] for c in cases),
                      "same_row_thin_edges": sum(c["same_row_thin_edges"] for c in cases),
                      "ordered_internal_atoms": sum(c["ordered_internal_atoms"] for c in cases),
                      "output": str(OUT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
