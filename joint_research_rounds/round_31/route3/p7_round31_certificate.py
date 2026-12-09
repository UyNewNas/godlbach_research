#!/usr/bin/env python3
"""Exact R31 prime-power cutoff / role-height certificate.
No finite example certifies original large-N fine-window supply.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt, lcm
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
PRIOR=HERE.parent/"prior_round30"/"route3"/"p7_round30.md"
if not PRIOR.exists():
    PRIOR=HERE.parents[1]/"round30"/"route3"/"p7_round30.md"
PRIOR_HASH="8279a232db19213254aa5709318a819bce931c00c0c1027e0d671767fc5e9474"
assert PRIOR.exists() and sha256(PRIOR.read_bytes()).hexdigest()==PRIOR_HASH


def factor(n):
    out={}
    p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
        p+=1
    if n>1:
        out[n]=out.get(n,0)+1
    return out


def divisors(ff):
    ds=[1]
    for p,e in ff.items():
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)


def cutoff_formula(N,H):
    ff=factor(N)
    L=1
    missing=[]
    for p,e in ff.items():
        k=0
        while p**(k+1)<=H:
            k+=1
        L*=p**min(e,k)
        if e>k:
            missing.append((p,e,k))
    assert L==lcm(*(d for d in divisors(ff) if d<=H))
    return L,N//L,missing


checked=0
samples=list(range(2,501))+[2**12,3**10,5**9,2*101**2,2*101**3,70*101]
for N in samples:
    for H in sorted({1,2,isqrt(N)+1,2*isqrt(N),N//2,N}):
        if H<1:
            continue
        L,G,missing=cutoff_formula(N,H)
        checked+=1
        if H*H>N:
            assert len(missing)<=1
            if missing:
                p,e,k=missing[0]
                assert G==p**(e-k)
                if e>=2:
                    assert G*H<N*p and p*p<=N
                    assert (G*H)**2<N**3
        if H**5>N**4 and missing and missing[0][1]>=3:
            assert G**3<=N

WINDOWS={
 "P7":((".380",".220",".308"),(".382",".310",".398"),
       (".480",".15585",".348065"),(".4805",".1716",".364")),
 "P5":((".3554",".1945",".3221"),(".3556",".3223",".4499"),
       (".3550",".19505",".44935"),(".3553",".19535",".44995"))
}
PARAM={"P7":(F(1757,2000),F(1249,2000)),
       "P5":(F(17997,20000),F(2443,4000))}
expected_tau_groups={
 "P7":{"4321/10000":2,"1073/2000":4,"11043/20000":2,"1249/2000":4},
 "P5":{"7123/20000":2,"1127/2500":4,"9663/20000":4,
       "11543/20000":2,"2443/4000":4}
}
expected_auto={"P7":{"12;31","32;11"},"P5":{"11;32","12;31"}}
tables={}
for name,raw in WINDOWS.items():
    al,au,bl,bu=[tuple(map(F,row)) for row in raw]
    nu,tau_global=PARAM[name]
    # Sufficient X>2^10000 comparisons, with generous integer constants:
    # H>N^(4/5) since X^(nu-4/5)>4>2*(3/2)^(4/5).
    assert 10000*(nu-F(4,5))>2
    assert 10000*(nu-tau_global)>3  # H>2T.
    assert F(27,2)<16 and tau_global-(F(3,2)-nu)>0
    rows=[]
    for i,k,r in permutations(range(3)):
        for j,ll,s in permutations(range(3)):
            if bl[s]>au[k] or al[r]>bu[ll] or (bl[s]>au[i] and al[r]>bu[j]):
                continue
            tau=max(au[i]+au[k]-bl[s],bu[j]+bu[ll]-al[r])
            typ=f"{i+1}{j+1};{k+1}{ll+1}"
            assert tau>F(1,3)
            if tau<nu/2:
                square_case="automatic"
                assert 10000*(nu/2-tau)>3  # 2^3>4sqrt(2).
            elif tau>F(1,2):
                square_case="never"
            else:
                square_case="requires_p_gt_4Xtau"
            if tau<F(1,2):
                assert 10000*(F(1,2)-tau)>3  # N=2p^2: 2^3>8/sqrt(3).
            rows.append({"type":typ,"tau":str(tau),"square_gap":square_case,
                         "outer":[i+1,j+1],"middle":[k+1,ll+1],
                         "unchanged":[r+1,s+1],
                         "N_2p2_unique":tau<F(1,2)})
    groups={}
    for row in rows:
        groups[row["tau"]]=groups.get(row["tau"],0)+1
    assert groups==expected_tau_groups[name]
    assert {r["type"] for r in rows if r["square_gap"]=="automatic"}==expected_auto[name]
    assert sum(r["N_2p2_unique"] for r in rows)==(2 if name=="P7" else 10)
    assert len(rows)==(12 if name=="P7" else 16)
    tables[name]={"nu":str(nu),"uniform_tau":str(tau_global),
                  "uniform_power_gap":str(tau_global-(F(3,2)-nu)),
                  "rows":rows}
# All integer exponents in the high-power proof, plus its algebraic tail condition.
assert all(F((e+4)//5,e)<=F(1,3) for e in range(3,1001))
assert all(3*(e+4)<=5*e for e in range(6,1001))

# General even center from an earlier true-prime endpoint diagnostic; not N=2P.
N=3584476860370
P=51206812291
assert N==70*P and factor(P)=={P:1}
# Strict original rational-power cutoff checks, no logarithmic rounding.
assert (2*P)**2000 * 3**1757 > (2*N)**1757  # P > H_P7.
assert P**2000 * 3**1249 > 4**2000 * (2*N)**1249  # P > 2T_P7.
a,d,z=53623,257,65239
assert gcd(d*z,N)==1
assert (a+213789*d*z)%P==0
assert gcd(a+213789*d*z,N)==N

# Density constants enclosed by exact positive atanh series.
density={}
for name,(nu,_) in PARAM.items():
    x=1/nu
    zz=(x-1)/(x+1)
    count=30
    lo=2*sum((zz**(2*j+1)/(2*j+1) for j in range(count)),F(0))
    hi=lo+2*zz**(2*count+1)/((2*count+1)*(1-zz*zz))
    scale=10**12
    lower=(lo.numerator*scale)//lo.denominator
    upper=-((-hi.numerator*scale)//hi.denominator)
    assert upper-lower==1
    density[name]={"lower":f"{lower//scale}.{lower%scale:012d}",
                   "upper":f"{upper//scale}.{upper%scale:012d}",
                   "method":"rational atanh enclosure of -log(nu)"}

# Exact Fourier identities over Q[zeta_7], using Phi_7=1+...+z^6.
p=7
measure=list(map(F,["2","0","1/3","4/5","7/2","0","1"]))
D={1,2,5}
S=sum(measure)
V=sum(measure[r] for r in D)
def hat(values,h):
    out=[F(0)]*p
    for r,v in enumerate(values):
        out[h*r%p]+=v
    return out
def conjugate(poly):
    return [poly[(-j)%p] for j in range(p)]
def conv(a,b):
    out=[F(0)]*p
    for i in range(p):
        for j in range(p):
            out[(i+j)%p]+=a[i]*b[j]
    return out
def scalar_reduce(poly):
    reduced=[poly[i]-poly[-1] for i in range(p-1)]
    assert all(v==0 for v in reduced[1:])
    return reduced[0]
indicator=[F(int(r in D)) for r in range(p)]
error_poly=[F(0)]*p
energy_poly=[F(0)]*p
for h in range(1,p):
    ah,bh=hat(measure,h),hat(indicator,h)
    term=conv(ah,conjugate(bh))
    energy=conv(ah,conjugate(ah))
    error_poly=[x+y for x,y in zip(error_poly,term)]
    energy_poly=[x+y for x,y in zip(energy_poly,energy)]
assert scalar_reduce(error_poly)/p==V-F(len(D),p)*S
variance=sum((m-S/p)**2 for m in measure)
assert scalar_reduce(energy_poly)==p*variance
assert (V-F(len(D),p)*S)**2<=variance*len(D)*(1-F(len(D),p))

out={
 "status":"PASS","round":31,"branch":"P5/P7",
 "cutoff_formula_cases":checked,"role_height_tables":tables,"center_densities":density,
 "general_center_diagnostic":{"N":N,"large_prime":P,"cofactor":70,
                             "strict_H_T_comparisons":"integer powers",
                             "original_fine_window_example":False},
 "fourier_diagnostic":{"modulus":p,"field":"Q(zeta_7), exact cyclotomic reduction",
                       "potential_mass":str(V),"original_origin_distribution_estimate":False},
 "prior_sha256":PRIOR_HASH,"prior_hash_checked":PRIOR.exists(),
 "source_sha256":sha256((HERE/"p7_round31.md").read_bytes()).hexdigest(),
 "Goldbach_proved":False,"original_joint_supply_proved":False,
 "classification_only_of_declared_uniqueness_criterion":True
}
(HERE/"p7_round31_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","source_sha256":out["source_sha256"],
                  "cutoff_cases":checked,"N_2p2_types":{"P7":2,"P5":10}},ensure_ascii=False))

