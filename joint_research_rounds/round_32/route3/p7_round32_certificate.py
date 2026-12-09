#!/usr/bin/env python3
"""Exact R32 modular candidate extraction and original-role exponent audit.
Finite endpoint diagnostics are NOT examples in the original asymptotic fine boxes.
The extraction routine never factors the supplied first parameter t.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "prior_round31" / "route3" / "p7_round31.md"
if not PRIOR.exists():
    PRIOR = HERE.parents[1] / "round31" / "route3" / "p7_round31.md"
PRIOR_SHA = "2143d2a1c397ee8874bc32d4c984830e2b38e8567a1614fdfa236779ba94b4e2"
assert PRIOR.exists() and sha256(PRIOR.read_bytes()).hexdigest() == PRIOR_SHA


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def data(point, t):
    a, x, c, b, z, d = point
    N = c*a*x+d*b*z
    assert all(prime(p) and p % 2 for p in point)
    assert len(set(point)) == 6 and gcd(c*a*x, d*b*z) == 1
    alpha, beta = a+t*d*z, b-t*c*x
    g = gcd(alpha, N)
    assert g == gcd(alpha, beta)
    u, v, M = alpha//g, beta//g, N//g
    assert c*x*u+d*z*v == M and gcd(u, v) == 1
    assert gcd(u, d*z) == gcd(v, c*x) == 1
    assert u and v
    assert gcd(z, 2*c*abs(u)) == gcd(x, 2*d*abs(v)) == 1
    return (N, alpha, beta, g, u, v, M)


def extract(point, t, fixed, bound):
    """List the single necessary residue in 0<|k|<bound; no factoring."""
    assert t and fixed in ("A", "B")
    a, x, c, b, z, d = point
    N, alpha, beta, g, u, v, M = data(point, t)
    Q, w = (2*c*abs(u), z) if fixed == "A" else (2*d*abs(v), x)
    j0 = (abs(t)*pow(w, -1, Q)) % Q
    j = j0 if j0 else Q
    values = []
    while j < bound:
        values.append(j if t > 0 else -j)
        j += Q
    assert all(0 < abs(k) < bound and k*t > 0 for k in values)
    assert all((k*w-t) % Q == 0 for k in values)
    assert len(values) <= 1+F(bound, Q)
    if bound <= Q:
        assert len(values) <= 1
    return Q, j0, values


def reconstruct(point, t, fixed, k):
    a, x, c, b, z, d = point
    N, alpha, beta, g, u, v, M = data(point, t)
    if t % k:
        return {"k": k, "rejected_at": "divisibility"}
    target = t//k
    if not prime(target) or target % 2 == 0:
        return {"k": k, "target": target, "rejected_at": "target primality"}
    s = F(z-target, c*u) if fixed == "A" else F(target-x, d*v)
    if s.denominator != 1 or s == 0 or s % 2:
        return {"k": k, "target": target, "s": str(s),
                "rejected_at": "nonzero even lattice"}
    s = int(s)
    if fixed == "A":
        A, Z, Y, B, h = a, target, x+s*d*v, b+c*k*M*s, -k*z
    else:
        B, Y, Z, A, h = b, target, z-s*c*u, a+d*k*M*s, -k*x
    r = F(s, g)
    assert Y == x+r*d*beta and Z == z-r*c*alpha
    assert A == alpha+h*d*Z and B == beta-h*c*Y
    assert c*A*Y+d*B*Z == N and z*Y-x*Z == s*M
    if not all(prime(w) and w % 2 for w in (A, Y, c, B, Z, d)):
        return {"k": k, "rejected_at": "remaining role primality"}
    assert len(set((A, Y, c, B, Z, d))) == 6
    assert gcd(c*A*Y, d*B*Z) == 1
    return {"k": k, "target": target, "A": A, "Y": Y, "B": B,
            "Z": Z, "s": s, "h": h, "r": str(r),
            "status": "valid arithmetic diagnostic; fine-box membership not claimed"}


point = (19, 199, 5, 61, 71, 7)
Q, j0, short = extract(point, 99, "A", 10)
assert (Q, j0, short) == (10, 9, [9])
_, _, long = extract(point, 99, "A", 100)
assert long == list(range(9, 100, 10))
long_results = [reconstruct(point, 99, "A", k) for k in long]
assert [r["k"] for r in long_results if "status" in r] == [9]
assert long_results[-1] == {"k": 99, "target": 1, "rejected_at": "target primality"}
assert sum(r.get("rejected_at") == "divisibility" for r in long_results) == 8
good = long_results[0]
assert (good["A"], good["Y"], good["B"], good["Z"], good["s"], good["h"]) == (19,31,601,11,12,-639)

# Swap the two physical sides. This exercises t<0, the B=b formula and s<0.
swapped = (61, 71, 7, 19, 199, 5)
Qn, jn, negative = extract(swapped, -99, "B", 10)
assert (Qn, jn, negative) == (10, 9, [-9])
negative_result = reconstruct(swapped, -99, "B", -9)
assert (negative_result["A"],negative_result["Y"],negative_result["B"],negative_result["Z"],
        negative_result["s"],negative_result["h"]) == (601,11,19,31,-12,639)

# An independent signed-residue check, with no window or supply inference.
signed_checks = 0
for pt in (point, swapped):
    for t in range(-100, 101):
        if t == 0:
            continue
        N, alpha, beta, g, u, v, M = data(pt, t)
        a, x, c, b, z, d = pt
        for fixed in ("A", "B"):
            Q, j0, ks = extract(pt, t, fixed, 30)
            w = z if fixed == "A" else x
            brute = [k for k in range(-29,30) if k*t>0 and (k*w-t)%Q==0]
            assert set(ks) == set(brute)
            signed_checks += 1

WINDOWS = {
 "P7": ((".380",".220",".308"),(".382",".310",".398"),
        (".480",".15585",".348065"),(".4805",".1716",".364")),
 "P5": ((".3554",".1945",".3221"),(".3556",".3223",".4499"),
        (".3550",".19505",".44935"),(".3553",".19535",".44995")),
}
expected = {
 ("P7","12;31"):("B",F(".033935"),F(".348065")),
 ("P7","23;31"):("B",F(".15415"),F(".15585")),
 ("P7","32;11"):("B",F(".049935"),F(".348065")),
 ("P7","33;21"):("B",F(".24215"),F(".15585")),
 ("P5","11;32"):("A",F(".1608"),F(".1945")),
 ("P5","12;31"):("A",F(".00085"),F(".1945")),
 ("P5","21;33"):("B",F(".12725"),F(".19505")),
 ("P5","31;23"):("B",F(".25485"),F(".19505")),
}
rows, seen, single = [], set(), 0
for name, raw in WINDOWS.items():
    al, au, bl, bu = [tuple(map(F,row)) for row in raw]
    remaining = 0
    for i,k,rr in permutations(range(3)):
        for j,ll,ss in permutations(range(3)):
            excluded = (bl[ss]>au[k] or al[rr]>bu[ll]
                        or (bl[ss]>au[i] and al[rr]>bu[j]))
            if excluded:
                continue
            remaining += 1
            fixed = "A" if bl[ss]>au[i] else "B" if al[rr]>bu[j] else None
            if fixed is None:
                continue
            rho = bu[j]-al[rr] if fixed == "A" else au[i]-bl[ss]
            ell = al[rr] if fixed == "A" else bl[ss]
            typ = f"{i+1}{j+1};{k+1}{ll+1}"
            assert (fixed,rho,ell) == expected[(name,typ)]
            gap = rho-ell
            if gap < 0:
                single += 1
            else:
                assert (name,typ,gap) in {
                    ("P7","33;21",F(863,10000)),
                    ("P5","31;23",F(299,5000))}
            seen.add((name,typ))
            rows.append({"window":name,"type":typ,"fixed":fixed,
                         "unchanged_roles":[rr+1,ss+1],"rho":str(rho),
                         "unchanged_label_lower":str(ell),"rho_minus_lower":str(gap),
                         "at_most_one_k":gap<0})
    assert remaining == (12 if name == "P7" else 16)
assert seen == set(expected) and single == 6

out = {
 "status":"PASS","round":32,"branch":"P5/P7",
 "main_report_sha256":sha256((HERE/"p7_round32.md").read_bytes()).hexdigest(),
 "prior_report_sha256":PRIOR_SHA,
 "candidate_extraction_uses_factorization_of_t":False,
 "candidate_extraction_uses_factorization_of_N":False,
 "upstream_unique_t_cost_not_included":True,
 "finite_diagnostics_in_original_asymptotic_fine_windows":False,
 "Goldbach_proved":False,"original_weighted_supply_proved":False,
 "six_single_candidate_types":single,"role_table":rows,
 "positive_diagnostic":{"point":point,"t":99,"Q":Qn,"j0":9,
                        "short_list":short,"long_list":long,"outcomes":long_results},
 "negative_diagnostic":{"point":swapped,"t":-99,"Q":Qn,
                        "list":negative,"outcome":negative_result},
 "signed_residue_checks":signed_checks,
}
(HERE/"p7_round32_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":out["status"],"single_types":single,
                  "signed_residue_checks":signed_checks,
                  "main_report_sha256":out["main_report_sha256"]},ensure_ascii=False))
