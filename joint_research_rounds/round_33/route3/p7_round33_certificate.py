#!/usr/bin/env python3
"""Exact R33 complete-fiber closure; finite points are NOT original fine-box examples."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
MAIN = HERE / "p7_round33.md"
MAIN_SHA = "bd4eed48d29ff33cc93a1b04e709547ba1321f5844488a1b9000efc677685f9d"
PRIOR = HERE.parent / "prior_round32" / "route3" / "p7_round32.md"
if not PRIOR.exists():
    PRIOR = HERE.parents[1] / "round32" / "route3" / "p7_round32.md"
PRIOR_SHA = "583ae2a66b4c37d81c4394118d225d389509608c2419b3e6e54d65c0b3f0e1b8"
assert sha256(MAIN.read_bytes()).hexdigest() == MAIN_SHA
assert sha256(PRIOR.read_bytes()).hexdigest() == PRIOR_SHA


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def data(point, t, fixed):
    a, x, c, b, z, d = point
    assert all(prime(p) and p % 2 for p in point)
    assert len(set(point)) == 6
    N = c*a*x+d*b*z
    assert N % 2 == 0 and gcd(c*a*x, d*b*z) == 1
    alpha, beta = a+t*d*z, b-t*c*x
    g = gcd(alpha, N)
    assert g == gcd(alpha, beta)
    u, v, M = alpha//g, beta//g, N//g
    assert u*v and gcd(u, v) == 1 and gcd(c*u, d*v) == 1
    assert c*x*u+d*z*v == M
    if fixed == "B":
        C = F(b-g*v, c)
        assert C.denominator == 1 and C == t*x
        key = (b, c, d, g, u, v)
        assert z == F(M-c*u*x, d*v)
        assert a == g*u-F(C,x)*d*z
    else:
        C = F(g*u-a, d)
        assert C.denominator == 1 and C == t*z
        key = (a, c, d, g, u, v)
        assert x == F(M-d*v*z, c*u)
        assert b == g*v+F(C,z)*c*x
    return dict(N=N, g=g, u=u, v=v, M=M, C=int(C), key=key)


def edge(point, target, t, target_t, fixed):
    a, x, c, b, z, d = point
    A, Y, cc, B, Z, dd = target
    assert (c,d) == (cc,dd)
    q, qq = data(point,t,fixed), data(target,target_t,fixed)
    assert q == qq
    g,u,v,M,C = (q[k] for k in ("g","u","v","M","C"))
    if fixed == "B":
        k = F(C,x*Y)
        s = F(Y-x,d*v)
        h = -k*x
        assert B == b and A-a == d*k*M*s
    else:
        k = F(C,z*Z)
        s = F(z-Z,c*u)
        h = -k*z
        assert A == a and B-b == c*k*M*s
    assert k.denominator == s.denominator == h.denominator == 1
    k,s,h = map(int,(k,s,h))
    assert k*s*h and s % 2 == 0 and target_t == -h
    alpha,beta = a+t*d*z,b-t*c*x
    r = F(s,g)
    assert Y == x+r*d*beta and Z == z-r*c*alpha
    assert A == alpha+h*d*Z and B == beta-h*c*Y
    assert z*Y-x*Z == s*M
    # Reverse path really has the same intermediate integers and exact gcd.
    assert A+target_t*d*Z == alpha and B-target_t*c*Y == beta
    assert x == Y-r*d*beta and z == Z+r*c*alpha
    return {"start":list(point),"target":list(target),"t":t,"h":h,
            "s":s,"r":str(r),"k":k,"reverse_t":target_t}


C = 2264023
xs = [31,199,367]
assert prod(xs) == C and all(prime(x) for x in xs)
points = [(35311,31,5,2411,11,7),
          (4483,199,5,2411,71,7),
          (1879,367,5,2411,131,7)]
ts = [C//x for x in xs]
assert ts == [73033,11377,6169]
cases=[]
for fixed, pts, pars in (
    ("B",points,ts),
    ("A",[(b,z,d,a,x,c) for a,x,c,b,z,d in points],[-t for t in ts]),
):
    invariants=[data(pt,t,fixed) for pt,t in zip(pts,pars)]
    assert all(x == invariants[0] for x in invariants)
    assert (invariants[0]["N"],invariants[0]["g"],invariants[0]["M"]) == (5658852,5658852,1)
    edges=[edge(pts[i],pts[j],pars[i],pars[j],fixed) for i,j in permutations(range(3),2)]
    assert len(edges) == 6
    assert len(set(e["k"] for e in edges)) == 3
    for i,j in permutations(range(3),2):
        forward=next(e for e in edges if e["start"]==list(pts[i]) and e["target"]==list(pts[j]))
        reverse=next(e for e in edges if e["start"]==list(pts[j]) and e["target"]==list(pts[i]))
        assert forward["k"] == reverse["k"] and forward["s"] == -reverse["s"]
    # Formal original weights: compare each weight's coefficient, no equal-weight assumption.
    coefficients={str(i):{"pair_coefficient":sum(i in ij for ij in ((0,1),(0,2),(1,2))),
                           "triple_coefficient":1,"return_coefficient":1} for i in range(3)}
    assert all(v["pair_coefficient"]-v["triple_coefficient"]==v["return_coefficient"]
               for v in coefficients.values())
    cases.append({"fixed":fixed,"invariants":invariants[0],"directed_edges":edges,
                  "formal_weight_coefficients":coefficients})

# The new capacity conversion uses precisely the frozen eight-type diagnostic,
# without duplicating its original-role exponent audit.
old_json = PRIOR.with_name("p7_round32_certificate.json")
old = json.loads(old_json.read_text())
assert old["status"] == "PASS" and old["main_report_sha256"] == PRIOR_SHA
groups=[]
for row in old["role_table"]:
    cap=2 if row["at_most_one_k"] else 3
    groups.append({"window":row["window"],"type":row["type"],"group_cap":cap})
assert len(groups)==8 and sum(x["group_cap"]==2 for x in groups)==6

out={"status":"PASS","round":33,"branch":"P5/P7",
     "main_report_sha256":MAIN_SHA,"prior_report_sha256":PRIOR_SHA,
     "directed_closure_checks":12,"signed_group_cases":cases,"group_caps":groups,
     "finite_examples_validate_original_fine_boxes":False,
     "finite_examples_validate_global_unique_t":False,
     "original_weighted_singleton_mass_estimated":False,
     "Goldbach_proved":False}
(HERE/"p7_round33_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","directed_closure_checks":12,
                  "main_report_sha256":MAIN_SHA},ensure_ascii=False))
