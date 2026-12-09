#!/usr/bin/env python3
"""Exact diagnostics for R30 divisor residues and original-envelope prime filters.
Finite endpoint examples are NOT examples in the original P5/P7 fine windows.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt, lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "prior_round29" / "route3" / "p7_round29.md"
EXPECTED_PRIOR = "75ef253da892fa669568e0b42ecec4bb77c508b0dbe43b4cbbb383c7be99b010"
if PRIOR.exists():
    assert sha256(PRIOR.read_bytes()).hexdigest() == EXPECTED_PRIOR


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def prime_factors(n):
    n, out, p = abs(n), [], 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def divisor_filter(N, a, dz, H, T):
    assert gcd(dz, N) == 1 and H >= 1
    divs = [m for m in range(1, H + 1) if N % m == 0]
    L = lcm(*divs)
    G = N // L
    residue = (-a * pow(dz, -1, G)) % G if G > 1 else 0
    lo = -((T + residue) // G)
    hi = (T - residue) // G
    ts = [residue + j*G for j in range(lo, hi + 1)]
    assert all(-T <= t <= T for t in ts)
    if G > 2*T:
        assert len(ts) <= 1
    return {"small_divisors": divs, "L_H": L, "G_H": G,
            "residue": residue, "candidates": ts}


# Independent exhaustive arithmetic check of the necessary residue, not a
# search for original source points and not a proof for all N.
residue_checks = 0
for N in (30, 42, 66, 210, 2310):
    for H in (1, 2, 3, 5, 10, 25):
        a = next(v for v in range(7, 50) if gcd(v, N) == 1)
        dz = next(v for v in range(11, 100) if gcd(v, N) == 1)
        L = lcm(*(m for m in range(1, H + 1) if N % m == 0))
        G = N // L
        for t in range(N):
            g = gcd(a + t*dz, N)
            if N // g <= H:
                assert (a+t*dz) % G == 0
                residue_checks += 1


a, x, c0, b, z, d = 19, 199, 5, 61, 71, 7
N = c0*a*x+d*b*z
assert N == 49222 and prime(N//2)
assert all(prime(v) for v in (a, x, c0, b, z, d))
assert gcd(c0*a*x, d*b*z) == 1
fil = divisor_filter(N, a, d*z, 100, 100)
assert fil["L_H"] == 2 and fil["G_H"] == 24611
assert fil["candidates"] == [99]
t = fil["candidates"][0]
alpha, beta = a+t*d*z, b-t*c0*x
g = gcd(alpha, beta)
assert g == gcd(alpha, N) == N
u, v, M = alpha//g, beta//g, N//g
assert (u, v, M) == (1, -2, 1)
reconstructions = []
rejected = []
for Z in prime_factors(t):
    k = t//Z
    s = F(z-Z, c0*u)
    if s.denominator != 1 or s == 0 or s % 2:
        rejected.append({"Z": Z, "reason": "s not a nonzero even integer", "s": str(s)})
        continue
    s = int(s)
    Y = x+s*d*v
    B = b+c0*k*M*s
    h = -k*z
    r = F(s, g)
    assert alpha+h*d*Z == a
    assert beta-h*c0*Y == B
    assert x+r*d*beta == Y and z-r*c0*alpha == Z
    assert c0*a*x+d*b*z == c0*a*Y+d*B*Z
    if all(prime(w) for w in (a, Y, c0, B, Z, d)) and gcd(c0*a*Y,d*B*Z)==1:
        reconstructions.append({"A": a, "Y": Y, "B": B, "Z": Z,
                                "s": s, "k": k, "h": h, "r": str(r)})
assert len(reconstructions) == 1
assert reconstructions[0] == {"A":19,"Y":31,"B":601,"Z":11,
                             "s":12,"k":9,"h":-639,"r":"6/24611"}
assert rejected == [{"Z":3,"reason":"s not a nonzero even integer","s":"68/5"}]
assert len(set((a,x,c0,b,z,d))) == len(set((a,31,c0,601,11,d))) == 6

# Frozen R27 endpoint, used only as a general-N divisor-filter diagnostic.
a0, x0, c1, b0, z0, d0 = 53623, 133597, 251, 106543, 65239, 257
N0 = c1*a0*x0+d0*b0*z0
general = divisor_filter(N0, a0, d0*z0, 100, 250000)
assert N0 == 3584476860370
assert general["L_H"] == 70 and general["G_H"] == 51206812291
assert general["candidates"] == [213789]
assert gcd(a0+213789*d0*z0, N0) == N0

# Derive the type table independently from the original role exponents.
WINDOWS = {
    "P7": ((".380",".220",".308"),(".382",".310",".398"),
           (".480",".15585",".348065"),(".4805",".1716",".364")),
    "P5": ((".3554",".1945",".3221"),(".3556",".3223",".4499"),
           (".3550",".19505",".44935"),(".3553",".19535",".44995")),
}
expected = {
 ("P7","12;31"):("B",F(6787,200000),F(4321,10000),F(77,250),1),
 ("P7","23;31"):("B",F(3083,20000),F(11043,20000),F(77,250),1),
 ("P7","32;11"):("B",F(9987,200000),F(4321,10000),F(19,50),1),
 ("P7","33;21"):("B",F(4843,20000),F(11043,20000),F(11,50),2),
 ("P5","11;32"):("A",F(201,1250),F(7123,20000),F(3901,20000),1),
 ("P5","12;31"):("A",F(17,20000),F(7123,20000),F(71,200),1),
 ("P5","21;33"):("B",F(509,4000),F(11543,20000),F(3221,10000),1),
 ("P5","31;23"):("B",F(5097,20000),F(11543,20000),F(389,2000),2),
}
tables = {}
seen = set()
for name, raw in WINDOWS.items():
    al, au, bl, bu = [tuple(map(F, row)) for row in raw]
    rows, remaining, max_tau = [], 0, F(0)
    for i,k,rr in permutations(range(3)):
        for j,ll,ss in permutations(range(3)):
            tau = max(au[i]+au[k]-bl[ss],bu[j]+bu[ll]-al[rr])
            max_tau = max(max_tau,tau)
            excluded = (bl[ss]>au[k] or al[rr]>bu[ll]
                        or (bl[ss]>au[i] and al[rr]>bu[j]))
            if excluded:
                continue
            remaining += 1
            fixed = "A" if bl[ss]>au[i] else "B" if al[rr]>bu[j] else None
            if fixed is None:
                continue
            rho = bu[j]-al[rr] if fixed=="A" else au[i]-bl[ss]
            ell = bl[ll] if fixed=="A" else al[k]
            cap = tau//ell
            m = cap+1
            margin = m*ell-tau
            assert margin > 0 and 10000*margin > m+1
            typ = f"{i+1}{j+1};{k+1}{ll+1}"
            assert (fixed,rho,tau,ell,cap) == expected[(name,typ)]
            seen.add((name,typ))
            rows.append({"type":typ,"fixed":fixed,
                         "outer_roles":[i+1,j+1],"middle_roles":[k+1,ll+1],
                         "unchanged_roles":[rr+1,ss+1],
                         "rho":str(rho),"tau":str(tau),"target_lower_exponent":str(ell),
                         "target_prime_candidates_at_most":cap,
                         "excluded_prime_count":m,"strict_exponent_gap":str(margin)})
    assert remaining == (12 if name=="P7" else 16)
    assert max_tau == (F(1249,2000) if name=="P7" else F(2443,4000))
    assert 10000*(1-max_tau)>3  # 2^3>16/3 proves 4X^tau<P=3X/4.
    assert sum(row["target_prime_candidates_at_most"] for row in rows)==5
    tables[name]={"remaining_necessary_types":remaining,"global_tau":str(max_tau),
                  "forced_types":sorted(rows,key=lambda r:r["type"])}
assert seen == set(expected)

out = {
 "status":"PASS","round":30,"branch":"P5/P7",
 "proof_scope":"All-center divisor filter; unique first t if G_H>2T; N=2P corollary; eight forced-role prime filters.",
 "original_window_supply_proved":False,"Goldbach_proved":False,
 "finite_endpoint_examples_are_original_fine_window_examples":False,
 "residue_checks":residue_checks,
 "N_2P_diagnostic":{"N":N,"filter":fil,"g":g,"M":M,"u":u,"v":v,
                    "reconstructed":reconstructions,"rejected_prime_divisors":rejected},
 "general_center_diagnostic":{"N":N0,"filter":general},
 "role_table":tables,
 "prior_report_sha256":EXPECTED_PRIOR,
 "prior_report_hash_checked":PRIOR.exists(),
 "source_sha256":sha256((HERE/"p7_round30.md").read_bytes()).hexdigest(),
}
path=HERE/"p7_round30_certificate.json"
path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","source_sha256":out["source_sha256"],
                  "residue_checks":residue_checks,"forced_types":len(seen)},ensure_ascii=False))

