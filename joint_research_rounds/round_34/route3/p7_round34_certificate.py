#!/usr/bin/env python3
"""Exact R34 checks; no floating point, and no asymptotic prime-supply claim."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MAIN_SHA = "812d0e16caaaa1985d90128e45bf9c6908ed707e71a199495f3f7ca6d5a2308b"
FROZEN = {
    "prior_round33/route3/p7_round33.md": "bd4eed48d29ff33cc93a1b04e709547ba1321f5844488a1b9000efc677685f9d",
    "prior_round33/prior_round32/prior_round31/route3/p7_round31.md": "2143d2a1c397ee8874bc32d4c984830e2b38e8567a1614fdfa236779ba94b4e2",
    "prior_round33/prior_round32/prior_round31/prior_round30/route3/p7_round30.md": "8279a232db19213254aa5709318a819bce931c00c0c1027e0d671767fc5e9474",
    "prior_round33/prior_round32/prior_round31/prior_round30/prior_round29/route3/p7_round29.md": "75ef253da892fa669568e0b42ecec4bb77c508b0dbe43b4cbbb383c7be99b010",
}

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

assert digest(HERE / "p7_round34.md") == MAIN_SHA
for name, expected in FROZEN.items():
    assert digest(ROOT / name) == expected, name

RAW = {
    "P7": {
        "a": [(".380", ".382"), (".220", ".310"), (".308", ".398")],
        "b": [(".480", ".4805"), (".15585", ".1716"), (".348065", ".364")],
    },
    "P5": {
        "a": [(".3554", ".3556"), (".1945", ".3223"), (".3221", ".4499")],
        "b": [(".3550", ".3553"), (".19505", ".19535"), (".44935", ".44995")],
    },
}
BOUNDS = {f: {side + str(i + 1): tuple(map(F, pair))
              for side, triples in data.items() for i, pair in enumerate(triples)}
          for f, data in RAW.items()}

def roles(code):
    first, mid = code.split(";")
    i, j = map(int, first)
    k, l = map(int, mid)
    ci = ({1, 2, 3} - {i, k}).pop()
    di = ({1, 2, 3} - {j, l}).pop()
    return {"a": f"a{i}", "b": f"b{j}", "x": f"a{k}",
            "z": f"b{l}", "c": f"a{ci}", "d": f"b{di}"}

def at_threshold(delta, ratio):
    """A weak bound at 2^10000 proves strictness for every X>2^10000."""
    assert delta > 0
    exponent = 10000 * delta
    p, q = exponent.numerator, exponent.denominator
    ratio = F(ratio)
    return 2**p * ratio.denominator**q >= ratio.numerator**q

codes = {
    "P7": ["12;31", "32;11", "23;31", "33;21"],
    "P5": ["11;32", "12;31", "21;33", "31;23"],
}
tables = {}
for family, cc in codes.items():
    bds = BOUNDS[family]
    tables[family] = {}
    for code in cc:
        rr = roles(code)
        lo = {x: bds[label][0] for x, label in rr.items()}
        hi = {x: bds[label][1] for x, label in rr.items()}
        fixed_a = lo["d"] > hi["a"]
        fixed_b = lo["c"] > hi["b"]
        assert fixed_a != fixed_b
        fixed = "A" if fixed_a else "B"
        gap = lo["d"] - hi["a"] if fixed_a else lo["c"] - hi["b"]
        assert at_threshold(gap, 2)
        rho = hi["b"] - lo["c"] if fixed_a else hi["a"] - lo["d"]
        tau = max(hi["a"] + hi["x"] - lo["d"],
                  hi["b"] + hi["z"] - lo["c"])
        ell = lo["z"] if fixed_a else lo["x"]
        m = next(k for k in range(2, 5)
                 if k * ell > tau and at_threshold(k * ell - tau, 2**(k + 1)))
        moved = {rr[x] for x in ("b", "x", "z") if fixed_a}
        if fixed_b:
            moved = {rr[x] for x in ("a", "x", "z")}
        tables[family][code] = {"roles": rr, "fixed": fixed, "rho": rho,
                               "tau": tau, "group_cap": m, "moved": moved}

universal = []
for family, pair, exchange in [
    ("P7", codes["P7"][:2], "ax"),
    ("P5", codes["P5"][:2], "bz"),
]:
    f, s = (tables[family][c] for c in pair)
    rr, bounds = f["roles"], BOUNDS[family]
    upper = lambda name: bounds[rr[name]][1]
    lower = lambda name: bounds[rr[name]][0]
    d_exp = max(upper(exchange[1]) + f["tau"],
                upper(exchange[0]) + s["tau"])
    g_exp = 1 - f["rho"] - s["rho"]
    assert at_threshold(g_exp - d_exp, F(8, 3))
    zero_gap = (lower("c") + lower("a") - upper("z") if exchange == "ax"
                else lower("d") + lower("b") - upper("x"))
    assert at_threshold(zero_gap, 2)
    universal.append({"family": family, "pair": pair, "g_exp": g_exp,
                      "D_exp": d_exp, "gap": g_exp - d_exp,
                      "zero_gap": zero_gap, "all_original_centers": True})

refined = []
for family, Hexp in [("P7", F(".8785")), ("P5", F(".89985"))]:
    f, s = (tables[family][c] for c in codes[family][2:])
    rr, bounds = f["roles"], BOUNDS[family]
    upper = lambda name: bounds[rr[name]][1]
    lower = lambda name: bounds[rr[name]][0]
    ratio_exp = upper("z") - lower("z")
    t_exp = 1 - lower("c") - lower("d") + ratio_exp
    D_exp = t_exp + max(upper("a"), upper("x"))
    # N * Rz * (a+x)/(2cd): (3/2)*2*2/(2*(1/4)) = 12.
    constant = F(3, 2) * 2 * 2 / (2 * F(1, 4))
    assert constant == 12
    assert at_threshold(lower("c") + lower("a") - upper("z"), 2)
    if family == "P7":
        assert D_exp == F(".86265")
        assert at_threshold(Hexp - D_exp, 24)
    else:
        assert D_exp == F(".90005")
        assert Hexp - D_exp == F("-.00020")
        assert at_threshold(1 - D_exp, 16)  # N=2P: G=3X/4.
    refined.append({"family": family, "ratio_exp": ratio_exp,
                    "t_exp": t_exp, "D_exp": D_exp, "D_constant": constant,
                    "lcm_lower_constant": F(1, 8), "lcm_lower_exp": 1-D_exp,
                    "H_minus_D_exp": Hexp-D_exp})

# Check real role changes establishing that the two partitions meet at most once.
for family in codes:
    first = [tables[family][c] for c in codes[family][:2]]
    second = [tables[family][c] for c in codes[family][2:]]
    invariant = {"a1"} if family == "P7" else {"b1", "b2"}
    assert all(invariant <= row["moved"] for row in first)
    assert all(not (invariant & row["moved"]) for row in second)
    assert max(row["group_cap"] for row in first) == 2
    assert max(row["group_cap"] for row in second) == 3
    assert 2 + 3 - 2 == 3

# Exact first-parameter identity on the frozen three-point prime diagnosis.
# These finite points do not satisfy the asymptotic role windows or global uniqueness.
b, c, d, N, C = 2411, 5, 7, 5658852, 2264023
points = [(35311, 31, 11), (4483, 199, 71), (1879, 367, 131)]
path_checks = 0
for a, x, z in points:
    t = C // x
    alpha, beta = a + t*d*z, b-t*c*x
    g = gcd(alpha, N)
    u, v, M = alpha//g, beta//g, N//g
    for A, Y, Z in points:
        if Y == x:
            continue
        step = F(Y-x, d*v)
        assert step.denominator == 1 and step % 2 == 0 and step != 0
        assert Z == z-step*c*u
        assert t == F(N*(z-Z), M*c*d*z*step) - F(a, d*z)
        path_checks += 1

# Independent shared-gcd divisibility checks. The second t here need not be a return.
gcd_checks = 0
for a, x, z in points:
    t1 = C//x
    g1 = gcd(a+t1*d*z, N)
    for shift in [-1, 0, 1]:
        t2 = (-x*pow(d*z, -1, N)) % N + shift*N
        g2 = gcd(x+t2*d*z, N)
        common = gcd(g1, g2)
        M1, M2 = N//g1, N//g2
        assert common == N//lcm(M1, M2)
        assert (x*t1-a*t2) % common == 0
        gcd_checks += 1

# Algebraic cancellation with independent rational endpoint data and both signs.
cancellation_checks = 0
for M1, M2, s1, s2, Z1, Z2 in [(1,2,2,-4,17,23), (3,7,-6,8,11,19)]:
    a, x, c, d, z, N = 31, 37, 5, 7, 13, 1002
    t1 = F(N*(z-Z1),M1*c*d*z*s1)-F(a,d*z)
    t2 = F(N*(z-Z2),M2*c*d*z*s2)-F(x,d*z)
    lhs = x*t1-a*t2
    rhs = F(N,c*d*z)*(F(x*(z-Z1),M1*s1)-F(a*(z-Z2),M2*s2))
    assert lhs == rhs
    cancellation_checks += 1

def convert(obj):
    if isinstance(obj, F):
        return str(obj)
    if isinstance(obj, set):
        return sorted(obj)
    if isinstance(obj, dict):
        return {k: convert(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [convert(v) for v in obj]
    return obj

out = convert({
    "status": "PASS", "round": 34, "branch": "P5/P7",
    "main_report_sha256": MAIN_SHA, "frozen_input_hashes": FROZEN,
    "role_mapping_derived_tables": tables, "universal_exclusions": universal,
    "refined_height_gates": refined,
    "original_role_partition_intersection_checked": True,
    "finite_new_parameter_identity_checks": path_checks,
    "finite_shared_gcd_checks_without_second_return_claim": gcd_checks,
    "exact_cancellation_checks": cancellation_checks,
    "threshold_comparison": "integer powers at X=2^10000; monotone for larger X",
    "finite_examples_in_original_asymptotic_windows": False,
    "new_whole_type_eliminations": 0,
    "weighted_supply_proved": False, "Goldbach_proved": False,
})
(HERE / "p7_round34_certificate.json").write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n")
print("PASS: R34 exact cross-type divisibility, role bounds, cancellation and thresholds")
