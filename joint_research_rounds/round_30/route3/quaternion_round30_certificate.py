#!/usr/bin/env python3
"""Exact original-line diagnostics for R30 fixed-label graph and moment claims.
This finite source is not an asymptotic original P5/P7-window supply theorem.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent/"prior_round29"/"route3"/"quaternion_round29.md"
EXPECTED_PRIOR = "bede8bf856d0b937cb35b429b5608e1f133cefbfd5d9471cbf3baf8f1a6ee79d"
if PRIOR.exists():
    assert sha256(PRIOR.read_bytes()).hexdigest() == EXPECTED_PRIOR


def factors(n):
    out, p = [], 2
    while p*p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def prime(n):
    return n >= 2 and factors(n) == [n]


def log_interval(x, count=40):
    x, k = F(x), 0
    while x >= 2:
        x /= 2
        k += 1
    assert 1 <= x < 2

    def series(v):
        z=(v-1)/(v+1)
        low=2*sum((z**(2*j+1)/(2*j+1) for j in range(count)),F(0))
        tail=2*z**(2*count+1)/((2*count+1)*(1-z*z))
        return low,low+tail
    l2,u2=series(F(2))
    lr,ur=series(x)
    return k*l2+lr,k*u2+ur


def rank(matrix):
    if not matrix:
        return 0
    A=[list(map(F,row)) for row in matrix]
    rows,cols=len(A),len(A[0])
    r=0
    for j in range(cols):
        pivot=next((i for i in range(r,rows) if A[i][j]),None)
        if pivot is None:
            continue
        A[r],A[pivot]=A[pivot],A[r]
        a=A[r][j]
        A[r]=[x/a for x in A[r]]
        for i in range(rows):
            if i != r and A[i][j]:
                a=A[i][j]
                A[i]=[x-a*y for x,y in zip(A[i],A[r])]
        r+=1
        if r==rows:
            break
    return r


N,d,e=100308,29,31
assert prime(d) and prime(e) and gcd(d,e*N)==1
x=F(2*N,3)
lx,ux=log_interval(x)
l29,u29=log_interval(F(29))
l5,u5=log_interval(F(5))
assert u5*u5 < lx and ux < l29*l29  # rigorously 5<Y<29.
super_support=[]
for k in range((N+3*d-1)//(3*d),(N-1)//(2*d)+1):
    if (N-d*k)%e:
        continue
    n=(N-d*k)//e
    ff=factors(n)
    if len(ff) not in (1,2) or len(set(ff)) != len(ff) or min(ff)<=e:
        continue
    if gcd(d*k,e*n) != 1:
        continue
    assert d*k+e*n==N and N<=3*d*k and 2*d*k<N
    assert N<2*e*n and 3*e*n<=2*N
    original_first=prime(k)
    if original_first:
        assert k>29 and all(p>31 for p in ff)
    else:
        assert min(factors(k))==5  # not shallow-rough since Y>5.
    super_support.append({"k":k,"n":n,"factors":ff,"weight":1,
                          "original_first_indicator":int(original_first)})
assert [(r["k"],r["n"]) for r in super_support]==[
    (1399,1927),(1523,1811),(1585,1753),(1709,1637)]
support=[r for r in super_support if r["original_first_indicator"]]
assert [(r["k"],r["n"]) for r in support]==[(1399,1927),(1523,1811),(1709,1637)]
assert all(len(set([d]+factors(r["k"])))==2 for r in support)
assert all(len(set([e]+r["factors"]))==1+len(r["factors"]) for r in support)
# Frozen finite box compatibility checks.
assert d**7>=x and e**9>=x
assert d**125>=x**27 and e**5>=x
assert d**100<=x**49 and e**100<=x**49 and (d*e)**10<=x**9

# All terminal permutations: only identity can preserve the same center pointwise.
ks=[r["k"] for r in super_support]
ns=[r["n"] for r in super_support]
good=[]
for pp in permutations(range(len(ns))):
    if all(d*ks[i]+e*ns[pp[i]]==N for i in range(len(ns))):
        good.append(pp)
assert good==[(0,1,2,3)]
# Verify the exact center drift for several nonzero parameter shifts.
k0,n0=ks[0],ns[0]
for j in (-2,0,3):
    for h in (-3,1,4):
        kj,njh=k0+e*j,n0-d*(j+h)
        assert d*kj+e*njh==N-d*e*h

# Independently enumerate candidate S2 edges from their prime factor slots.
nmax=(2*N)//(3*e)
left=[p for p in range(e+1,isqrt(nmax)+1) if prime(p)]
qmax=nmax//left[0]
right=[p for p in range(e+1,qmax+1) if prime(p)]
assert left==[37,41,43] and right==[37,41,43,47,53]
assert max(left)-min(left)<2*d and max(right)-min(right)<2*d
c0=(N*pow(e,-1,d))%d
edges=[]
for p in left:
    for q in right:
        if p>=q or (N-e*p*q)%d:
            continue
        k=(N-e*p*q)//d
        if not (N<=3*d*k and 2*d*k<N and gcd(d*k,e*p*q)==1):
            continue
        assert p*q%d==c0 and gcd(p*q,d)==1
        edges.append((p,q))
assert edges==[(41,47)]
assert edges==[tuple(r["factors"]) for r in super_support if len(r["factors"])==2]
vertices=[("L",p) for p in left]+[("R",q) for q in right]
B=[[int(v==("L",p) or v==("R",q)) for p,q in edges] for v in vertices]
assert rank(B)==len(edges)
remaining=set(range(len(edges)))
leaf_order=[]
while remaining:
    leaf=next((v for v in vertices if sum(
        v in (("L",edges[j][0]),("R",edges[j][1])) for j in remaining)==1),None)
    assert leaf is not None
    j=next(j for j in remaining if leaf in (("L",edges[j][0]),("R",edges[j][1])))
    leaf_order.append({"leaf":list(leaf),"edge":list(edges[j])})
    remaining.remove(j)

# Actual unit weights, no free substitute coefficients.
T=sum(r["weight"] for r in super_support)
A=sum(r["weight"]*r["original_first_indicator"] for r in super_support)
assert (T,A)==(4,3)
moments={r:sum((F(s["weight"],T)*s["original_first_indicator"]**r
               for s in super_support),F(0)) for r in range(1,9)}
assert all(v==F(3,4) for v in moments.values())
cauchy=moments[1]**2/moments[2]
positive_probability=sum((F(s["weight"],T) for s in super_support
                          if s["original_first_indicator"]),F(0))
assert cauchy==positive_probability==F(3,4)
empty_T=empty_A=0
assert empty_T==0 and empty_A==0  # no normalization or 0/0 in this branch.

out={
 "status":"PASS","round":30,"branch":"quaternion",
 "Goldbach_proved":False,"original_joint_positive_asymptotic_proved":False,
 "finite_diagnostic_is_large_N_original_fine_window_supply":False,
 "source":{"N":N,"d":d,"e":e,"super_support":super_support,"actual_mass":A},
 "roughness_check":"Exact rational atanh intervals prove 5 < exp(sqrt(log(2N/3))) < 29.",
 "endpoint_permutation_count":24,"center_preserving_permutations":[list(v) for v in good],
 "factor_graph":{"left_prime_slots":left,"right_prime_slots":right,
                 "residue_c0":c0,"edges":[list(v) for v in edges],
                 "incidence_rank":rank(B),"edge_count":len(edges),"leaf_elimination":leaf_order},
 "moment_check":{"T":T,"A":A,"positive_probability":str(positive_probability),
                 "moments":{str(k):str(v) for k,v in moments.items()},
                 "cauchy_bound":str(cauchy),"zero_weight_branch":"handled without division"},
 "prior_report_sha256":EXPECTED_PRIOR,"prior_report_hash_checked":PRIOR.exists(),
 "source_sha256":sha256((HERE/"quaternion_round30.md").read_bytes()).hexdigest(),
}
(HERE/"quaternion_round30_certificate.json").write_text(
    json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","source_sha256":out["source_sha256"],
                  "actual_points":len(support),"super_points":len(super_support),
                  "factor_edges":len(edges)},ensure_ascii=False))

