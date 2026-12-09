#!/usr/bin/env python3
"""Independent exact diagnostics of the R29 spectral review.

Finite character computations occur in Q[zeta_p] with p truly prime. Rational
affine diagnostic amplitudes test the algebra, not original Mobius cancellation.
No external packages and no absolute-path dependencies are required.
"""

from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
MAIN = HERE.parent / "route1" / "spectral_round29.md"
REVIEW = HERE / "review_spectral_round29.md"
OUT = HERE / "review_spectral_round29_certificate.json"
EXPECTED_MAIN_SHA256 = "70f967acaa74941559dbb1f703ecb8b7fa3a27a20995c46898589cbe952364b6"


def reduce_poly(a):
    # For prime p, zeta^(p-1)=-(1+zeta+...+zeta^(p-2)).
    tail = a[-1]
    return tuple(x - tail for x in a[:-1]) + (F(0),)


def character_sum(values, r, p):
    a = [F(0)] * p
    for m, mass in values.items():
        a[(-r * m) % p] += mass
    return reduce_poly(a)


def shift(a, exponent):
    p = len(a)
    ans = [F(0)] * p
    for j, value in enumerate(a):
        ans[(j + exponent) % p] += value
    return reduce_poly(ans)


def scalar_poly(value, p):
    return (value,) + (F(0),) * (p - 1)


def centralization_checks():
    triples = [(d, n, k) for d in (2, 3, 4) for n in (1, 2, 3) for k in (1, 2)]
    mu_n = {1: 1, 2: -1, 3: -1}
    # d=4 is a true prime-power label; its logarithmic coefficient is a
    # rational diagnostic mark here, not a claimed numerical Mangoldt value.
    label = {2: F(2, 5), 3: F(3, 5), 4: F(2, 5)}
    row_checks = scalar_checks = kernel_checks = 0
    for p in (11, 13, 17):
        assert all((d * n * k) % p for d, n, k in triples)
        for tau in (F(1), F(3, 2), F(2)):
            M = defaultdict(F)
            A1, A2 = defaultdict(F), defaultdict(F)
            for a, b in product(triples, repeat=2):
                d1, n1, k1 = a
                d2, n2, k2 = b
                m1, m2 = d1 * n1 * k1, d2 * n2 * k2
                gamma = F(((m1 + 2 * m2 + n1 * k2) % 7) - 3, 3)
                weight = (label[d1] * label[d2] * mu_n[n1] * mu_n[n2] * gamma
                          * (1 + (tau - 1) * F(k1 + 2 * k2, 7)))
                M[(m1 % p, m2 % p)] += weight
                A1[m1] += weight
                A2[m2] += weight
            T = sum(M.values())
            assert T == sum(A1.values()) == sum(A2.values())
            rows = {s: sum(M[(s, t)] for t in range(1, p)) for s in range(1, p)}
            cols = {t: sum(M[(s, t)] for s in range(1, p)) for t in range(1, p)}
            # Independent physical unit-group centering in residue coordinates.
            B = {(s, t): M[(s, t)] - rows[s] / (p - 1) - cols[t] / (p - 1) + T / (p - 1) ** 2
                 for s in range(1, p) for t in range(1, p)}
            assert all(sum(B[(s, t)] for t in range(1, p)) == 0 for s in range(1, p))
            assert all(sum(B[(s, t)] for s in range(1, p)) == 0 for t in range(1, p))
            cen, match, correction = {}, {}, {}
            for r in range(1, p):
                cv, mv = [F(0)] * p, [F(0)] * p
                for s in range(1, p):
                    for t in range(1, p):
                        exponent = (-r * (s + t)) % p
                        cv[exponent] += B[(s, t)] / (p * tau)
                        mv[exponent] += M[(s, t)] / (p * tau)
                cen[r], match[r] = reduce_poly(cv), reduce_poly(mv)
                correction[r] = tuple(x - y for x, y in zip(cen[r], match[r]))
                ah1, ah2 = character_sum(A1, r, p), character_sum(A2, r, p)
                rhs = [(x + y) / (tau * p * (p - 1)) for x, y in zip(ah1, ah2)]
                rhs[0] += T / (tau * p * (p - 1) ** 2)
                assert correction[r] == tuple(rhs)
                row_checks += 1

            for N in (p, 2 * p, p + 1, p + 3):
                R1 = sum((v for m, v in A1.items() if (m - N) % p == 0), F(0))
                R2 = sum((v for m, v in A2.items() if (m - N) % p == 0), F(0))
                cp = p - 1 if N % p == 0 else -1
                lhs = [F(0)] * p
                for r in range(1, p):
                    phaseD = shift(correction[r], N * r)
                    lhs = [x + y for x, y in zip(lhs, phaseD)]
                rhs = ((R1 + R2) / (p - 1) + F(cp - 2 * (p - 1), p * (p - 1) ** 2) * T) / tau
                assert tuple(lhs) == scalar_poly(rhs, p)
                if N % p == 0:
                    assert R1 == R2 == 0
                    assert rhs == -T / (tau * p * (p - 1))
                scalar_checks += 1

                # Direct original P5 unit-group kernel, including its exact
                # v_p(N), versus the Fourier-centered physical matrix.
                vp = p - 1 if N % p == 0 else p - 2
                kernel = F(0)
                for s in range(1, p):
                    for t in range(1, p):
                        kval = (F(int((s + t - N) % p == 0))
                                - F(int((N - s) % p != 0) + int((N - t) % p != 0), p - 1)
                                + F(vp, (p - 1) ** 2))
                        kernel += M[(s, t)] * kval / tau
                physical_center = sum((B[(s, t)] for s in range(1, p) for t in range(1, p)
                                       if (s + t - N) % p == 0), F(0)) / tau
                assert kernel == physical_center
                total_cen = [F(0)] * p
                total_match = [F(0)] * p
                for r in range(1, p):
                    total_cen = [x + y for x, y in zip(total_cen, shift(cen[r], N * r))]
                    total_match = [x + y for x, y in zip(total_match, shift(match[r], N * r))]
                assert tuple(total_cen) == scalar_poly(kernel, p)
                full_match = sum((M[(s, t)] for s in range(1, p) for t in range(1, p)
                                  if (s + t - N) % p == 0), F(0)) / tau
                total_match[0] += T / (tau * p)
                assert tuple(total_match) == scalar_poly(full_match, p)
                kernel_checks += 1
    return {"prime_moduli": [11, 13, 17], "row_identities": row_checks,
            "scalar_correction_identities": scalar_checks, "direct_P5_kernel_checks": kernel_checks,
            "zero_Fourier_row": "tau^-1 T/p checked exactly",
            "arithmetic_weights": "rational diagnostics; true prime-power label 4 retained"}


def h1sq(a, b):
    # f(tau)=a+b(tau-1), tau in [1,2].
    return a * a + a * b + F(4, 3) * b * b


def applyQ(a, b, u):
    ua = sum(x * y for x, y in zip(a, u))
    ub = sum(x * y for x, y in zip(b, u))
    return ([x - y * ua for x, y in zip(a, u)], [x - y * ub for x, y in zip(b, u)])


def vector_energy(a, b):
    return sum(h1sq(x, y) for x, y in zip(a, b))


def row_cut_checks():
    Frow = [F(1), F(4), F(9), F(16)]
    sqrtF = [F(1), F(2), F(3), F(4)]
    u = [F(1, 3), F(2, 3), F(2, 3), F(0)]
    assert sum(x * x for x in u) == 1
    ca = [f * F((i % 3) - 1, 3) for i, f in enumerate(Frow)]
    cb = [f * F((-1) ** i, 5) for i, f in enumerate(Frow)]
    da = [f * F(i + 2, 2) for i, f in enumerate(Frow)]
    db = [f * F(3 * (-1) ** i, 2) for i, f in enumerate(Frow)]
    assert all(abs(a) + abs(b) <= f and abs(b) <= f for a, b, f in zip(ca, cb, Frow))
    assert any(abs(a) + abs(b) > f for a, b, f in zip(da, db, Frow))
    tests = 0
    for weight in (F(1, 2), F(1), F(3, 2)):
        for Y in (F(1, 2), F(1), F(2), F(4), F(5), F(9), F(10), F(16), F(20)):
            low = [f <= Y for f in Frow]
            before_a = [weight * (ca[i] if low[i] else da[i]) / sqrtF[i] for i in range(4)]
            before_b = [weight * (cb[i] if low[i] else db[i]) / sqrtF[i] for i in range(4)]
            err_a, err_b = applyQ(before_a, before_b, u)
            full_a, full_b = applyQ([weight * ca[i] / sqrtF[i] for i in range(4)],
                                   [weight * cb[i] / sqrtF[i] for i in range(4)], u)
            main_a, main_b = applyQ([F(0) if low[i] else weight * (ca[i] - da[i]) / sqrtF[i] for i in range(4)],
                                   [F(0) if low[i] else weight * (cb[i] - db[i]) / sqrtF[i] for i in range(4)], u)
            assert err_a == [a - b for a, b in zip(full_a, main_a)]
            assert err_b == [a - b for a, b in zip(full_b, main_b)]
            e = vector_energy(err_a, err_b)
            pre = vector_energy(before_a, before_b)
            exact_split = sum(weight ** 2 * h1sq(ca[i] if low[i] else da[i], cb[i] if low[i] else db[i]) / Frow[i]
                              for i in range(4))
            assert pre == exact_split
            assert e <= pre
            EwD = weight ** 2 * vector_energy(da, db)
            Mw = 4 * weight ** 2
            assert pre <= 2 * Y * Mw + EwD / Y
            tests += 1
    # Necessity of the block condition for the weighted contraction argument:
    # projecting (0,1) onto span(1,1) and then weighting by diag(2,1)
    # has squared norm 5/4, exceeding the original weighted squared norm 1.
    cross_modulus_after = (2 * F(1, 2)) ** 2 + F(1, 2) ** 2
    assert cross_modulus_after == F(5, 4) > 1
    return {"exact_affine_H1_row_splits": tests, "nonuniform_projection_vector": [str(x) for x in u],
            "FD_bounded_by_F": False, "thresholds_include_equal_F": True,
            "cross_modulus_projection_warning": "5/4 > 1; actual Q must preserve scalar-weight blocks"}


def exponent_checks():
    Q, T = F(13, 20), F(7, 40)
    classes = [(F(0), F(0), F(3, 2)), (T, F(0), F(113, 80)),
               (T, T, F(99, 80)), (T / 2, F(0), F(233, 160)),
               (T / 2, T / 2, F(219, 160))]
    output = []
    for a, b, expected in classes:
        d = a + b + min(a, b)
        main = F(3, 2) - d / 2
        Y = F(3, 2) - 2 * Q - d / 2
        marginal_raw = 3 - 2 * Q - d
        constant_raw = 4 - 4 * Q - 2 * a - 2 * b
        assert main == expected
        assert Y + 2 * Q == main
        assert marginal_raw - Y == main
        assert constant_raw - Y < main
        output.append({"sigma_exponents": [str(a), str(b)], "threshold_exponent": str(Y),
                       "main_exponent": str(main), "constant_remainder_exponent": str(constant_raw - Y)})
    assert 2 * F(8, 5) - F(3, 2) == F(17, 10)
    assert (F(3, 2) + F(127, 80)) / 2 == F(247, 160)
    assert 2 * F(8, 5) - F(113, 80) == F(143, 80)
    return {"classes": output, "unmasked_cross_threshold": "17/10", "example_cross_exponent": "247/160"}


def hard_mask_check():
    p, S, Delta = 5, 4, 3
    alpha = ((1, 6), (4, 9))
    beta = tuple((h + p * D, D) for h, D in alpha)
    def det(a, b):
        return a[0] * b[1] - b[0] * a[1]
    assert det(*alpha) == det(*beta) == -p * Delta
    assert all((h - D) % p == 0 and D % p for h, D in alpha + beta)
    def mask(a, b):
        return int(all(abs(det(c, d)) > p * S for c in a for d in b))
    matrix = [[mask(a, b) for b in (alpha, beta)] for a in (alpha, beta)]
    assert matrix == [[0, 1], [1, 0]]
    negative_quadratic = sum(matrix[i][j] * [1, -1][i] * [1, -1][j] for i in range(2) for j in range(2))
    assert negative_quadratic == -2
    return {"p": p, "S": S, "Delta": Delta, "alpha": alpha, "beta": beta,
            "hard_mask": matrix, "negative_quadratic": negative_quadratic,
            "scope": "admissible integer geometry and algebra, not an original-source asymptotic"}


def main():
    actual_main_sha256 = sha256(MAIN.read_bytes()).hexdigest()
    assert actual_main_sha256 == EXPECTED_MAIN_SHA256, "Source manuscript changed: rereview before updating the binding"
    result = {"status": "PASS", "reviewed_sections": "1-6",
              "source_main_sha256": actual_main_sha256,
              "review_sha256": sha256(REVIEW.read_bytes()).hexdigest(),
              "certificate_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "centralization": centralization_checks(),
              "row_cut": row_cut_checks(), "exponents": exponent_checks(),
              "hard_mask_nonpositivity": hard_mask_check(),
              "limits": ["complete historical SOURCE not proved", "large-sieve asymptotics rest on analytic argument",
                         "four-hard-mask replacement and original modulus weight remain open",
                         "finite amplitudes are explicit rational diagnostics, not claimed original arithmetic weights"]}
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "source_main_sha256": result["source_main_sha256"],
                      "rows": result["centralization"]["row_identities"],
                      "P5_checks": result["centralization"]["direct_P5_kernel_checks"],
                      "row_splits": result["row_cut"]["exact_affine_H1_row_splits"],
                      "output": str(OUT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
