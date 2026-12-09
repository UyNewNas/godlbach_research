#!/usr/bin/env python3
"""Independent weighted formal-log and entropy checks for Ratios R32.
The original asymptotic parameters/masks are not replaced by this diagnostic.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
MAIN = HERE.parent/"route2"/"ratios_round32.md"
EXPECTED = "0403edfcb30dcec29e70a3fdf17f21d867ef711ef4b37b8aca78232b8057cd8d"
assert sha256(MAIN.read_bytes()).hexdigest() == EXPECTED


def prime(n):
    return n >= 2 and all(n % j for j in range(2,isqrt(n)+1))


def fac(n):
    fs, d = [], 2
    while d*d <= n:
        while n % d == 0:
            fs.append(d)
            n //= d
        d += 1
    if n > 1:
        fs.append(n)
    return fs


def add(table, key, value):
    table[key] += value


def upward(table, y):
    result = defaultdict(F)
    for (c, p), value in table.items():
        fs = fac(c)
        assert len(fs) == len(set(fs))
        for r in fs:
            if r > y:
                add(result,(c//r,p),value)
    return dict(result)


def cube_floor(n):
    a,b = 0,n+1
    while b-a > 1:
        mid = (a+b)//2
        if mid**3 <= n:
            a = mid
        else:
            b = mid
    return a


def test_source(N,y=3):
    A,B,C = [defaultdict(F) for _ in range(3)]
    rows = []
    for p in range((8*N+26)//27,19*N//27+1):
        m = N-p
        if not prime(p) or gcd(m,N) != 1:
            continue
        fs = fac(m)
        if len(fs) != len(set(fs)):
            continue
        rough = [q for q in fs if q > y]
        small = tuple(q for q in fs if q <= y)
        weight = prod((F(q-1,q) for q in fs),start=F(1))
        rows.append((m,p,rough,small,weight))
        for j,table in ((1,A),(2,B),(3,C)):
            for chosen in combinations(rough,j):
                c = m//prod(chosen)
                assert tuple(q for q in fac(c) if q <= y) == small
                add(table,(c,p),weight)
    up1 = upward(A,y)
    up2 = upward(up1,y)
    assert up1 == {key:2*v for key,v in B.items()}
    assert up2 == {key:6*v for key,v in C.items()}

    D = cube_floor(N*N)
    Bcores = {c for c,p in B}
    forward,backward,forward_bad,backward_bad = [defaultdict(F) for _ in range(4)]
    tags = 0
    for (c,p),weight in A.items():
        if not 1<c<=D:
            continue
        m,q = N-p,(N-p)//c
        k_c = sum(r>y for r in fac(c))
        Jc = (k_c+2)*(k_c+3)//2
        w,chi = F(1+p%7,8), F(1+(c+q)%5,6)
        # Coefficient of the exact formal label log(p)*log(q)/log(m).
        key = (p,q,m)
        forward[key] += weight*w*chi/Jc
        if c not in Bcores:
            forward_bad[key] += weight*w*chi/Jc
        tags += 1
    for m,p,rough,small,weight in rows:
        k = len(rough)
        Jm = (k+1)*(k+2)//2
        for q in rough:
            c = m//q
            if not 1<c<=D:
                continue
            w,chi = F(1+p%7,8),F(1+(c+q)%5,6)
            key = (p,q,m)
            backward[key] += weight*w*chi/Jm
            if c not in Bcores:
                backward_bad[key] += weight*w*chi/Jm
    assert dict(forward)==dict(backward)
    assert dict(forward_bad)==dict(backward_bad)
    outside = []
    for m,p,rough,small,weight in rows:
        for r,s in combinations(rough,2):
            c=m//(r*s)
            if 1<c<=D and (c*r>D or c*s>D):
                outside.append({"m":m,"reflected_prime":p,"parent_core":c,
                                "r":r,"s":s,"D":D})
    return {"N":N,"y_diagnostic":y,"delta_diagnostic":1,
            "source_points":len(rows),"weighted_one_step_entries":len(up1),
            "weighted_two_step_entries":len(up2),"formal_log_tag_checks":tags,
            "bad_formal_log_tags":len(forward_bad),
            "child_outside_D_witness":outside[0] if outside else None}


def log_small(x,terms=52):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    total = 2*sum((z**(2*j+1)/(2*j+1) for j in range(terms)),F(0))
    tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return total,total+tail


LN2 = log_small(F(2))


def logs(x):
    x=F(x)
    assert x>0
    if x<1:
        lo,hi=logs(1/x)
        return -hi,-lo
    k=0
    while x>=2:
        x/=2
        k+=1
    lo,hi=log_small(x)
    return lo+k*LN2[0],hi+k*LN2[1]


pi=[F(1,5),F(1,3),F(7,15)]
assert sum(pi)==1
ent=[]
for r in ([F(0),F(1,2),F(5)], [F(1,8),F(3,2),F(7)], [F(1)]*3):
    mean=sum(p*x for p,x in zip(pi,r))
    for tau in (F(1,64),F(1,16),F(1,4)):
        tilt=[p*(x+tau)/(mean+tau) for p,x in zip(pi,r)]
        assert sum(tilt)==1 and all(p>0 for p in tilt)
        bad=sum(p for p,x in zip(pi,r) if x<tau)
        bad_tilt=sum(p for p,x in zip(tilt,r) if x<tau)
        assert bad_tilt<=2*tau/(mean+tau)
        KLlo=sum(p*logs(p/q)[0] for p,q in zip(pi,tilt))
        KLhi=sum(p*logs(p/q)[1] for p,q in zip(pi,tilt))
        dlo,dhi=logs((mean+tau)/(2*tau))
        assert dlo>0 and bad*dhi<=KLlo+LN2[0]
        ent.append({"pi":[str(p) for p in pi],"r":[str(x) for x in r],
                    "tau":str(tau),"bad_mass":str(bad),
                    "tilted_bad_mass":str(bad_tilt),"strict_rational_enclosure_pass":True})

cases=[test_source(N) for N in (10000,12012)]
assert any(x["child_outside_D_witness"] for x in cases)
out={
    "status":"PASS","round":32,"reviewed_main_sha256":EXPECTED,
    "review_report_sha256":sha256((HERE/"review_ratios_round32.md").read_bytes()).hexdigest(),
    "scope":"independent weighted formal-log finite identities and entropy; asymptotic estimates reviewed analytically",
    "cases":cases,"entropy_checks":ent,
    "weights_and_y_are_diagnostic_not_original_asymptotic_parameters":True,
    "formal_log_factors_not_numerically_approximated":True,
    "original_core_supply_proved":False,"Goldbach_proved":False,
    "primary_sources_opened":[
       "https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/",
       "https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/"
    ]
}
(HERE/"review_ratios_round32_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","reviewed_main_sha256":EXPECTED,
                  "source_points":sum(c["source_points"] for c in cases),
                  "formal_log_tags":sum(c["formal_log_tag_checks"] for c in cases),
                  "entropy_cases":len(ent)},ensure_ascii=False))
