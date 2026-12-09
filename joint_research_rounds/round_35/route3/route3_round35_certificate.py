#!/usr/bin/env python3
"""Exact local diagnostics for route3, joint Round 35.

The analytic universal proofs are in the two Markdown reports.
These finite checks do not certify any original asymptotic prime window.
Python standard library only; run from any working directory.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
BASE_COMMIT = "ec256c41eb9e0136901d3029aa2e7b66d47bccbe"

# Small polynomial ring over Z, enough to verify the cleared identity without
# substituting sampled values for its free variables.
VARIABLES = ("a", "b", "c", "d", "x", "t1", "t2", "M1", "M2", "s1", "s2")
ZERO = (0,) * len(VARIABLES)


def const(n):
    return {} if n == 0 else {ZERO: n}


def var(name):
    e = [0] * len(VARIABLES)
    e[VARIABLES.index(name)] = 1
    return {tuple(e): 1}


def add(*polys):
    ans = {}
    for poly in polys:
        for e, value in poly.items():
            ans[e] = ans.get(e, 0) + value
    return {e: value for e, value in ans.items() if value}


def scale(poly, value):
    return {e: value * a for e, a in poly.items() if value * a}


def mul(*polys):
    ans = const(1)
    for poly in polys:
        nxt = {}
        for e, a in ans.items():
            for f, b in poly.items():
                ef = tuple(x + y for x, y in zip(e, f))
                nxt[ef] = nxt.get(ef, 0) + a * b
        ans = {e: a for e, a in nxt.items() if a}
    return ans


def check_cancellation():
    a, b, c, d, x, t1, t2, m1, m2, s1, s2 = map(var, VARIABLES)
    beta1 = add(b, scale(mul(t1, c, x), -1))
    beta2 = add(b, scale(mul(t2, c, a), -1))
    det = add(mul(x, t1), scale(mul(a, t2), -1))
    assert add(beta2, scale(beta1, -1), scale(mul(c, det), -1)) == {}
    # N * (Y_i - starting coordinate) = s_i d M_i beta_i.
    delta1_N = mul(s1, d, m1, beta1)
    delta2_N = mul(s2, d, m2, beta2)
    cleared_lhs = mul(c, d, m1, m2, s1, s2, det)
    cleared_rhs = add(mul(m1, s1, delta2_N),
                      scale(mul(m2, s2, delta1_N), -1))
    assert add(cleared_lhs, scale(cleared_rhs, -1)) == {}
    return {
        "beta_difference_polynomial": "IDENTICAL_ZERO",
        "cleared_coordinate_identity_polynomial": "IDENTICAL_ZERO",
        "scope": "formal integer coefficient identities, not sampled substitutions",
    }


def check_windows():
    original = {
        "P7": {
            "a_lower": list(map(F, (".380", ".220", ".308"))),
            "a_upper": list(map(F, (".382", ".310", ".398"))),
            "b_lower": list(map(F, (".480", ".15585", ".348065"))),
            "b_upper": list(map(F, (".4805", ".1716", ".364"))),
            "H": F(".8785"), "tau_max": F(".55215"), "z_index": 0,
        },
        "P5": {
            "a_lower": list(map(F, (".3554", ".1945", ".3221"))),
            "a_upper": list(map(F, (".3556", ".3223", ".4499"))),
            "b_lower": list(map(F, (".3550", ".19505", ".44935"))),
            "b_upper": list(map(F, (".3553", ".19535", ".44995"))),
            "H": F(".89985"), "tau_max": F(".57715"), "z_index": 2,
        },
    }
    rows = {}
    for label, w in original.items():
        # New pair has c=a_1, d=b_2, and swaps a_2,a_3.
        lower_cd = w["a_lower"][0] + w["b_lower"][1]
        upper_sum = max(w["a_upper"][1], w["a_upper"][2])
        new_exp = 1 - lower_cd + upper_sum
        gap = w["H"] - new_exp
        power = 10000 * gap
        floor_power = power.numerator // power.denominator
        assert gap > 0 and 2 ** floor_power > 12
        # D=0 implies |Z-z| >= 2 c a. Prove this beats original z window.
        nonzero_gap = w["a_lower"][0] + w["a_lower"][1] - w["b_upper"][w["z_index"]]
        nz_power = 10000 * nonzero_gap
        assert 2 ** (nz_power.numerator // nz_power.denominator) > 2
        # H > 4 X^tau gives unique integer t in [-2X^tau,2X^tau].
        unique_gap = w["H"] - w["tau_max"]
        up = 10000 * unique_gap
        assert 2 ** (up.numerator // up.denominator) > 8
        rows[label] = {
            "constant": str(F(3, 2) * 4 * 2 / 2),
            "new_D_exponent": str(new_exp),
            "new_D_exponent_decimal": format(float(new_exp), ".5f"),
            "H_exponent": str(w["H"]),
            "strict_exponent_margin": str(gap),
            "at_X_2_power_10000_margin_exponent": str(power),
            "floor_power_check": floor_power,
            "floor_power_greater_than_12": True,
            "new_lcm_exponent": str(1 - new_exp),
            "new_lcm_constant": "1/4",
            "nonzero_D_window_margin": str(nonzero_gap),
            "unique_t_window_margin": str(unique_gap),
        }
    assert rows["P5"]["new_D_exponent"] == str(F(".89945"))
    assert rows["P7"]["new_D_exponent"] == str(F(".86215"))
    assert rows["P5"]["strict_exponent_margin"] == "1/2500"
    return rows


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def projective_vectors(q):
    # Canonical representative: first nonzero coordinate is 1.
    return [(1, a, b) for a, b in product(range(q), repeat=2)] + \
           [(0, 1, a) for a in range(q)] + [(0, 0, 1)]


def check_projective_plane(q):
    assert is_prime(q)
    vectors = projective_vectors(q)
    n = q*q + q + 1
    h = q + 1
    assert len(vectors) == n
    A = [[int(sum(x*y for x, y in zip(p, line)) % q == 0)
          for line in vectors] for p in vectors]
    assert all(sum(row) == h for row in A)
    assert all(sum(A[i][j] for i in range(n)) == h for j in range(n))
    gram = [[sum(A[i][j] * A[k][j] for j in range(n))
             for k in range(n)] for i in range(n)]
    assert all(gram[i][k] == q * int(i == k) + 1
               for i in range(n) for k in range(n))
    rho = F(h, n)
    # Compute F F^T from actual integer Gram and actual row sums.
    center_gram = [[F(gram[i][k]) - rho * (sum(A[i]) + sum(A[k])) + n*rho*rho
                    for k in range(n)] for i in range(n)]
    assert all(center_gram[i][k] == q*(int(i == k) - F(1, n))
               for i in range(n) for k in range(n))
    row_abs = max(sum(abs(v) for v in row) for row in center_gram) / n**2
    assert row_abs == F(2*q*(n-1), n**3)
    assert row_abs / rho**2 < 1
    spectral_relative_square = F(q, h*h)
    frobenius_relative_square = F(2*(n-1)*q, h*h)
    assert spectral_relative_square < 1 < frobenius_relative_square
    assert frobenius_relative_square == F(2*q*q, q+1)
    return {
        "q": q, "n_each_side": n, "degree": h,
        "density": str(rho), "degree_defect": "0",
        "candidate_normalized_gap": "1",
        "all_common_neighbor_identity": "PASS",
        "operator_relative_error_squared": str(spectral_relative_square),
        "codegree_row_bound_relative_squared": str(row_abs / rho**2),
        "frobenius_relative_error_squared": str(frobenius_relative_square),
        "codegree_row_gate_epsilon_less_than_1": True,
        "frobenius_gate_epsilon_less_than_1": False,
        "original_Goldbach_arithmetic_instance": False,
    }


def main():
    result = {
        "round": 35, "route": 3, "date": "2026-12-09",
        "timezone": "Asia/Shanghai", "base_commit": BASE_COMMIT,
        "status": "PASS", "Goldbach_proved": False,
        "universal_claim_evidence": "analytic proofs in reports; not finite testing",
        "symbolic_checks": check_cancellation(),
        "original_envelope_thresholds": check_windows(),
        "projective_auxiliary_diagnostics": [
            check_projective_plane(q) for q in (2, 3, 5, 7)
        ],
        "original_prime_windows_verified": False,
        "original_weighted_mass_lower_bound_proved": False,
        "report_sha256": {
            name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
            for name in ("p7_round35.md", "quaternion_round35.md")
        },
    }
    out = ROOT / "route3_round35_certificate.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                   encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "P5_new_D_exponent": ".89945",
        "P5_strict_margin": ".00040",
        "projective_diagnostics": len(result["projective_auxiliary_diagnostics"]),
        "Goldbach_proved": False,
        "output": str(out),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

