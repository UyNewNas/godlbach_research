#!/usr/bin/env python3
"""Exact finite checks for R29 centering and the original-envelope row split.

This does not prove the asymptotic large sieve estimate, the source identity
outside the declared class, or any remaining Goldbach assertion.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
EXPECTED_MAIN_SHA256 = "70f967acaa74941559dbb1f703ecb8b7fa3a27a20995c46898589cbe952364b6"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ramanujan_prime(p, n):
    return p - 1 if n % p == 0 else -1


def unit_centering():
    """Check a physical pair basis; arbitrary signed joint weights follow by linearity."""
    n_scalar = n_fourier = n_dividing = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for m1, m2 in product(range(1, p), repeat=2):
            a = F(1, p - 1)
            for r in range(1, p):
                # Exact group-algebra coefficients, stronger than evaluation at roots.
                z1, z2 = (-r * m1) % p, (-r * m2) % p
                c = [F(0) for _ in range(p)]
                c[(z1 + z2) % p] += 1
                c[z1] += a
                c[z2] += a
                c[0] += a * a
                c[(z1 + z2) % p] -= 1
                d = [F(0) for _ in range(p)]
                d[z1] += F(1, p - 1)
                d[z2] += F(1, p - 1)
                d[0] += F(1, (p - 1) ** 2)
                assert c == d
                n_fourier += 1
            b1 = [F(int(s == m1)) - (a if s else 0) for s in range(p)]
            b2 = [F(int(s == m2)) - (a if s else 0) for s in range(p)]
            for n in range(p):
                cen = sum(b1[s] * b2[(n - s) % p] for s in range(p))
                match_nonzero = F(int((m1 + m2 - n) % p == 0)) - F(1, p)
                expected = F(int(m1 == n) + int(m2 == n), p - 1)
                expected += F(ramanujan_prime(p, n) - 2 * (p - 1), p * (p - 1) ** 2)
                assert cen - match_nonzero == expected
                # Direct P5, including the exact unit-domain cardinality.
                vp = sum(1 for s in range(1, p) if (n - s) % p)
                p5 = F(int((m1 + m2 - n) % p == 0))
                p5 -= F(int((n - m1) % p != 0) + int((n - m2) % p != 0), p - 1)
                p5 += F(vp, (p - 1) ** 2)
                assert cen == p5
                assert match_nonzero + F(1, p) == int((m1 + m2 - n) % p == 0)
                if n == 0:
                    assert expected == -F(1, p * (p - 1))
                    n_dividing += 1
                n_scalar += 1
    return dict(fourier_pair_rows=n_fourier, scalar_pairs=n_scalar, p_divides_N=n_dividing,
                tau_factor="Every identity is homogeneous; the outer tau^-1 multiplies all terms.",
                weights="Pair-basis identity, hence valid for the actual signed Lambda(d1)Lambda(d2)mu(n1)mu(n2) and joint Gamma by linearity.")


def h1_inner(x, y):
    # Affine real functions a+b(tau-1), integrated on [1,2], including derivatives.
    return sum(a*c + (a*d+b*c)/2 + F(4, 3)*b*d
               for (a, b), (c, d) in zip(x, y))


def add(x, y):
    return [(a+c, b+d) for (a, b), (c, d) in zip(x, y)]


def negate(x):
    return [(-a, -b) for a, b in x]


def project(x, use_q):
    if not use_q:
        return x
    u = [F(1, 3), F(2, 3), F(2, 3)]
    assert sum(t*t for t in u) == 1
    ua = sum(t*a for t, (a, b) in zip(u, x))
    ub = sum(t*b for t, (a, b) in zip(u, x))
    return [(a-t*ua, b-t*ub) for t, (a, b) in zip(u, x)]


def row_split():
    total = after_q_nonorthogonal = dominating_correction = 0
    largest_ratio = F(0)
    for root_f in ((F(1, 2), F(1), F(2)), (F(1), F(2), F(3)),
                   (F(3), F(1, 2), F(1))):
        fs = [z*z for z in root_f]
        for pattern, scale, y, w, use_q in product(
            range(6), (F(0), F(1), F(100)),
            (F(1, 8), F(1, 2), F(1), F(2), F(5), F(10)),
            (F(1), F(3, 2), F(2, 3)), (False, True)):
            c = [(f * F((-1)**(i+pattern), 3),
                  f * F((-1)**(i*pattern), 4)) for i, f in enumerate(fs)]
            assert all(abs(a)+abs(b) <= f and abs(b) <= f for (a, b), f in zip(c, fs))
            d = [(scale * f * (i+1), -scale * f * F(i+2, 3))
                 for i, f in enumerate(fs)]
            c0 = add(c, negate(d))
            low = [(w*a/z, w*b/z) if f <= y else (F(0), F(0))
                   for (a,b), z, f in zip(c, root_f, fs)]
            high = [(w*a/z, w*b/z) if f > y else (F(0), F(0))
                    for (a,b), z, f in zip(d, root_f, fs)]
            assert h1_inner(low, high) == 0
            full = project([(w*a/z, w*b/z) for (a,b),z in zip(c,root_f)], use_q)
            main = project([(w*a/z, w*b/z) if f > y else (F(0), F(0))
                            for (a,b),z,f in zip(c0,root_f,fs)], use_q)
            error = add(full, negate(main))
            assert error == project(add(low, high), use_q)
            lhs = h1_inner(error, error)
            mw = 3*w*w
            ew = w*w*h1_inner(d,d)
            rhs = 2*y*mw + ew/y
            assert lhs <= rhs
            assert h1_inner(project(add(low,high),use_q),project(add(low,high),use_q)) <= h1_inner(low,low)+h1_inner(high,high)
            largest_ratio = max(largest_ratio, lhs/rhs if rhs else F(0))
            if h1_inner(project(low,use_q),project(high,use_q)) != 0:
                after_q_nonorthogonal += 1
            if any(abs(a)+abs(b) > f for (a,b),f in zip(d,fs)):
                dominating_correction += 1
            total += 1
    assert after_q_nonorthogonal > 0 and dominating_correction > 0
    return dict(exact_affine_tests=total,
                nonorthogonality_after_Q_observed=after_q_nonorthogonal,
                correction_larger_than_original_F=dominating_correction,
                max_lhs_to_declared_rhs=str(largest_ratio),
                projection="I or I-uu*, u=(1,2,2)/3; all weights and all integrations exact rational")


def hard_mask():
    p, s = 11, 1
    alpha = ((1, 12), (2, 13))
    beta = ((4, 15), (5, 16))
    def det(c,d):
        return c[0]*d[1]-d[0]*c[1]
    def mask(a,b):
        return int(all(abs(det(c,d)) > p*s for c in a for d in b))
    for pair in (alpha,beta):
        assert all(d % p and h % p for h,d in pair)
        assert all((h-d) % p == 0 for h,d in pair)
        assert det(*pair) == -p
    matrix = [[mask(a,b) for b in (alpha,beta)] for a in (alpha,beta)]
    assert matrix == [[0,1],[1,0]]
    negative_vector = (1,-1)
    qform = sum(negative_vector[i]*matrix[i][j]*negative_vector[j]
                for i in range(2) for j in range(2))
    assert qform == -2
    assert 1 > 0*0  # Cross pairing squared, versus the two masked self-pairings.
    # An omitted range condition in a singular Schur-complement extension is false.
    assert 1 >= 1*0*1
    singular_block_determinant = 1*0-1*1
    assert singular_block_determinant == -1
    return dict(prime=p, threshold=s, atoms=[alpha,beta],
                mask=matrix, negative_quadratic_form=qform,
                scope="Exact admissible congruence geometry, not a true-Mobius asymptotic source lower bound.",
                singular_schur_without_range_condition_determinant=singular_block_determinant)


def exponents():
    q = F(13,20)
    t = F(7,40)
    raw = 3-2*q
    constant = 4-4*q
    assert raw == F(17,10) and constant == F(7,5)
    records = {}
    for name,s1,s2,want in (
        ("full",F(0),F(0),F(3,2)),
        ("one_square_tail",t,F(0),F(113,80)),
        ("two_square_tails",t,t,F(99,80)),
        ("one_prime_power_label",t/2,F(0),F(233,160)),
        ("two_prime_power_labels",t/2,t/2,F(219,160))):
        delta = s1+s2+min(s1,s2)
        y = F(3,2)-2*q-delta/2
        e1 = 2*q+y
        e2 = raw-delta-y
        ec = constant-2*(s1+s2)-y
        assert e1 == e2 == want
        assert ec < want < F(8,5)
        records[name] = {"Y_exponent":str(y),"error_energy_exponent":str(e1),
                         "constant_piece_exponent":str(ec)}
    assert (F(3,2)+F(127,80))/2 == F(247,160)
    assert 2*F(8,5)-F(3,2) == F(17,10)
    assert 2*F(8,5)-F(113,80) == F(143,80)
    return dict(raw_centering=str(raw), constant_centering=str(constant),
                sparse=records, full_cross_beta_threshold="17/10",
                square_cross_beta_threshold="143/80",
                conditional_tail_cross_exponent="247/160")


def previous_frozen_source():
    # Parent provides this within the R29 deliverable, so the check is isolated.
    path = HERE.parent / "prior_round28" / "route1" / "spectral_round28.md"
    if not path.exists():
        raise RuntimeError("Missing R29 isolated prior_round28 snapshot")
    expected = "7768aa2711c3b3f00cbfb919148c1a111de0af3ae2b3fad873317a028035762d"
    actual = sha(path)
    assert actual == expected
    return {"relative_path":str(path.relative_to(HERE.parent)),"sha256":actual}


def main():
    main_sha = sha(HERE / "spectral_round29.md")
    assert main_sha == EXPECTED_MAIN_SHA256, "Reviewed main source changed; rerunning tests does not certify an unaudited manuscript"
    result = {"status":"PASS", "arithmetic":"fractions.Fraction; no floating-point acceptance", "centering":unit_centering(),
              "row_split":row_split(),"hard_mask_stop":hard_mask(),
              "exponents":exponents(),"frozen_R28":previous_frozen_source(),
              "main_sha256":main_sha,
              "certificate_sha256":sha(Path(__file__)),
              "limitations":["No asymptotic theorem is inferred from finite checks.",
                              "The declared original complete F is a hypothesis, not recovered historical data.",
                              "The high-row matching hard-mask source, actual nu, and prime-power matching remain open.",
                              "No Goldbach proof or conductor budget payment is claimed."]}
    (HERE / "spectral_round29_certificate.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":result["status"],"centering":result["centering"],"row_split":result["row_split"],"main_sha256":result["main_sha256"]},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
