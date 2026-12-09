#!/usr/bin/env python3
"""Independent exact finite checks of the new R30 spectral interface.

No numerical asymptotics, no claims about actual arithmetic F distribution.
All example matrices and affine H1 functions use rational coefficients.
For the diagonal/rank-one examples the infinity-to-2 norm used is exact
also over complex inputs, by the elementary rank-one formula.
"""

from fractions import Fraction as R
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
MAIN = HERE.parent / "route1" / "spectral_round30.md"
OUT = HERE / "review_spectral_round30_certificate.json"
EXPECTED_MAIN_SHA256 = "b1b519a8f6c85531778a9dc477e176f1d3ae0c580ec5c7c3f271e61cdfbe3d5d"


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), R(0))


def mv(A, v):
    return [dot(row, v) for row in A]


def h1(a, b, c, d):
    # Exact integral on s=tau-1 in [0,1], including derivative product.
    return dot(a, c) + (dot(a, d) + dot(b, c)) / 2 + R(4, 3) * dot(b, d)


def projection(kind):
    if kind == 0:
        return [[R(1), R(0)], [R(0), R(1)]], None
    u = [R(3, 5), R(4, 5)] if kind == 1 else [R(5, 13), R(12, 13)]
    assert dot(u, u) == 1
    return [[R(i == j) - u[i] * u[j] for j in range(2)] for i in range(2)], u


def exact_B_norm_squared(B, mask, roots, u):
    m = sum(mask)
    if u is None:
        ans = R(m)
    else:
        # Q=vv*, dimension two. P D^-1/2 vv* P D^1/2 is rank one.
        v = [u[1], -u[0]]
        x = [mask[i] * v[i] / roots[i] for i in range(2)]
        y = [mask[i] * v[i] * roots[i] for i in range(2)]
        ans = dot(x, x) * sum(abs(z) for z in y) ** 2
    # An independent finite extreme-point check, exact for these matrices.
    observed = max(dot(mv(B, z), mv(B, z)) for z in product((-1, 1), repeat=2))
    assert ans == observed
    return ans


def affine_checks():
    count = noncommuting = rank_bounds = 0
    masks = [(1, 1), (1, 0), (0, 1)]
    root_pairs = [(R(1), R(3)), (R(2), R(5)), (R(3), R(4))]
    for case, mask0, roots0 in product(range(8), masks, root_pairs):
        K = R(1) if case % 2 == 0 else R(3, 2)
        total_pair = total_energy = total_A = R(0)
        for block in range(3):
            kind = (case + block) % 3
            mask = mask0 if block != 1 else mask0[::-1]
            roots = roots0 if block != 2 else roots0[::-1]
            Q, u = projection(kind)
            B = [[mask[i] * Q[i][j] * mask[j] * roots[j] / roots[i]
                  for j in range(2)] for i in range(2)]
            A2 = exact_B_norm_squared(B, mask, roots, u)
            wt = [R(1), R(3, 2), R(2, 3)][block]
            a = [R((case + 2 * block + i) % 7 - 3, 3) for i in range(2)]
            b = [R((2 * case + block + i) % 5 - 2, 4) for i in range(2)]
            y0 = [R((-1) ** (case + i) * 2, 3) for i in range(2)]
            y1 = [R((-1) ** (block + i), 3) for i in range(2)]
            assert all(abs(y0[i]) + abs(y1[i]) <= 1 and abs(y1[i]) <= 1 for i in range(2))
            c = [K * roots[i] ** 2 * y0[i] for i in range(2)]
            d = [K * roots[i] ** 2 * y1[i] for i in range(2)]
            ta = mv(Q, [mask[i] * a[i] / roots[i] for i in range(2)])
            tb = mv(Q, [mask[i] * b[i] / roots[i] for i in range(2)])
            mc = mv(Q, [mask[i] * c[i] / roots[i] for i in range(2)])
            md = mv(Q, [mask[i] * d[i] / roots[i] for i in range(2)])
            direct = h1(ta, tb, mc, md)
            pa = [mask[i] * a[i] for i in range(2)]
            pb = [mask[i] * b[i] for i in range(2)]
            after_cancellation = K * h1(pa, pb, mv(B, y0), mv(B, y1))
            assert direct == after_cancellation
            E = h1(pa, pb, pa, pb)
            assert direct * direct <= 2 * K * K * A2 * E
            total_pair += wt * wt * direct
            total_energy += wt * wt * E
            total_A += wt * wt * A2
            if u is not None:
                rank2 = sum(mask[i] * u[i] ** 2 / roots[i] ** 2 for i in range(2))
                rank2 *= sum(mask[i] * abs(u[i]) * roots[i] for i in range(2)) ** 2
                m = R(sum(mask))
                excess = A2 - m - rank2
                assert excess <= 0 or excess * excess <= 4 * m * rank2
                rank_bounds += 1
                if mask[0] != mask[1] and Q[0][1]:
                    noncommuting += 1
        assert total_pair ** 2 <= 2 * K ** 2 * total_A * total_energy
        count += 1
    return dict(weighted_affine_H1_trials=count, blocks_per_trial=3,
                noncommuting_selector_projection_blocks=noncommuting,
                exact_rank_one_upper_bound_checks=rank_bounds)


def inverse_lowmode_checks():
    cases = 0
    roots = [R(1, 2), R(1), R(2), R(3), R(4)]
    F = [x * x for x in roots]
    ri = [1 / x for x in roots]
    Z = dot(ri, ri)
    Q = [[R(i == j) - ri[i] * ri[j] / Z for j in range(len(F))] for i in range(len(F))]
    for Y in (R(1, 8), R(1, 2), R(2), R(5), R(10)):
        mask = [int(f > Y) for f in F]
        m = sum(mask)
        if not m:
            continue
        B = [[mask[i] * Q[i][j] * mask[j] * roots[j] / roots[i]
              for j in range(len(F))] for i in range(len(F))]
        predicted = [[R(i == j) * mask[i] - mask[i] * mask[j] / (F[i] * Z)
                      for j in range(len(F))] for i in range(len(F))]
        assert B == predicted
        kappa2 = m * sum(R(mask[i]) / F[i] ** 2 for i in range(len(F))) / Z ** 2
        assert kappa2 <= R(m) / (Y * Z)
        cases += 1
    nonuniform_examples = []
    for m in (4, 16, 64):
        big = 1000
        F = [R(1)] + [R(big * big)] * (m - 1)
        Z = sum(1 / f for f in F)
        v = [(1 / f) / Z for f in F]
        out = [1 - m * vi for vi in v]
        lower_ratio = dot(out, out) / m
        assert all(f > R(1, 2) for f in F)
        assert lower_ratio > m - 2
        nonuniform_examples.append(dict(m=m, all_F_above_Y=True, A2_over_m_lower_bound=str(lower_ratio)))
    return dict(original_Z_high_selector_checks=cases, high_only_nonuniformity_examples=nonuniform_examples)


def rectangular_K_scaling():
    tail = [R(1, 6), R(1, 3)]
    main = [R(1, 4), R(1, 8), R(1, 8)]
    assert sum(tail) + sum(main) == 1
    A = [[1, 0, 1], [0, 1, 1]]
    base = dot(tail, mv(A, main))
    row_degree = max(sum(row) for row in A)
    col_degree = max(sum(A[i][j] for i in range(len(A))) for j in range(len(A[0])))
    trials = 0
    for kroot in (1, 2, 3, 5):
        K = R(kroot * kroot)
        F = 1 / K
        zt = [kroot * x for x in tail]
        zm = [kroot * x for x in main]
        pair = dot(zt, mv(A, zm))
        assert pair == K * base
        assert pair ** 2 <= row_degree * col_degree * dot(zt, zt) * dot(zm, zm)
        assert (sum(tail) + sum(main)) / F == K
        trials += 1
    return dict(linear_K_scaling_trials=trials)


def det(a, b):
    return a[0] * b[1] - b[0] * a[1]


def mask_kernel_check():
    p, S = 11, 1
    beta = ((1, 12), (2, 13))
    a1 = ((2, 13), (3, 14))
    a2 = ((5, 16), (6, 17))
    for atom in (beta, a1, a2):
        assert det(*atom) == -p
        assert all((h - d) % p == 0 and d % p != 0 for h, d in atom)
    values = [int(all(abs(det(c, d)) > p * S for c in a for d in beta)) for a in (a1, a2)]
    assert values == [0, 1]
    cancelled = [R(1), R(-1)]
    assert sum(cancelled) == 0 and dot(cancelled, values) == -1
    return dict(mask=values, aggregate_value=0, masked_value=-1,
                original_arithmetic_amplitudes_not_asserted=True)


def exponent_checks():
    vals_eta = (R(0), R(1, 400), R(1, 200), R(1, 100), R(1, 96), R(1, 80))
    vals_chi = (R(0), R(1, 400), R(1, 200), R(1, 100), R(1, 80), R(1, 64))
    target = R(8, 5)
    tests = admissible = 0
    for eta, chi in product(vals_eta, vals_chi):
        empty_ok = eta + chi < R(1, 80)
        low, high = 2 * eta, R(1, 40) - R(2, 5) * (eta + chi)
        region = empty_ok and 6 * eta + chi < R(1, 16)
        assert region == (empty_ok and low < high)
        if region:
            k = R(1, 48) - chi / 3
            assert 0 < k < R(1, 40) and low < k < high
            exponents = [eta + chi + R(127, 80),
                         eta + chi + R(123, 80) + R(5, 2) * k,
                         eta + target - k / 2,
                         eta + R(61, 40), eta + target - k, eta + R(19, 20)]
            assert max(exponents) < target
            assert exponents[1] == exponents[2] == eta + R(763, 480) + chi / 6
            assert max(exponents) == eta + max(R(127, 80) + chi, R(763, 480) + chi / 6)
            admissible += 1
        tests += 1
    assert R(8, 5) - R(763, 480) == R(1, 96)
    return dict(rational_parameter_cases=tests, admissible_cases=admissible,
                QI_balanced_exponent="763/480", strict_margin="1/96")


def main():
    digest = sha256(MAIN.read_bytes()).hexdigest()
    assert digest == EXPECTED_MAIN_SHA256
    report = dict(status="PASS", reviewed_main="../route1/spectral_round30.md", main_sha256=digest,
                  affine=affine_checks(), lowmode=inverse_lowmode_checks(),
                  rectangular_K=rectangular_K_scaling(), kernel_counterexample=mask_kernel_check(),
                  exponents=exponent_checks(),
                  scope="finite interface identities only; original F comparison, lowmode costs and full SOURCE remain open")
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "main_sha256": digest,
                      "affine_H1_trials": report["affine"]["weighted_affine_H1_trials"],
                      "parameter_cases": report["exponents"]["rational_parameter_cases"],
                      "output": str(OUT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
