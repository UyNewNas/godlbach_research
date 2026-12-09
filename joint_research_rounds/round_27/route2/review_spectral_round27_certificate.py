#!/usr/bin/env python3
"""R27 spectral independent finite checks; analytic proof is in the review."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import hashlib, json, math

ROOT=Path(__file__).resolve().parent
checks={}
def add(key,n=1): checks[key]=checks.get(key,0)+n

# Discrete analogue of maximum-scale coverage, with exact probability.
for radii in [(1,), (3,), (2,5), (1,3,6), (1,2,3,5), (2,2,2,2)]:
    frequency=Counter(sum(t) for t in product(*(range(-r,r+1) for r in radii)))
    total=math.prod(2*r+1 for r in radii)
    maxr=max(radii)
    assert sum(frequency.values())==total
    masses=[]
    for j in range(-sum(radii),sum(radii)+4):
        mass=F(sum(frequency.get(j-u,0) for u in range(4)),total)
        assert mass<=F(4,2*maxr+1)
        masses.append(mass)
        add("anisotropic_coverage_frequencies")
    assert sum(masses)==4
    add("coverage_total_mass")

# Exact separation between frozen mode averaging and choosing a mode after t.
for R in (2,5,11):
    fixed=[F(int(j==0)) for j in range(R)]
    assert sum(v*v for v in fixed)==1
    frozen=sum(v*v for v in fixed)/R
    adapted=sum(F(1) for j in range(R))/R
    assert frozen==F(1,R) and adapted==1
    add("frozen_vs_adaptive_countermodels")

# Weighted product-frequency Cauchy. Arbitrary rational coefficients and Z.
def divisors(n):
    return sum(n%d==0 for d in range(1,n+1))
for R,A0,H,M in [(1,2,3,6),(3,1,4,7),(2,3,5,11),(7,2,2,9)]:
    hs=[h for h in range(-H,H+1) if h]
    js=[j for j in range(-M,M+1) if j]
    beta={h:F((h*h+3*h)%7-3,3) for h in hs}
    z={ell:F((ell*ell+2*ell)%17-8,7) for ell in range(-M*H,M*H+1) if ell}
    wj={j:(1+F(abs(j),R*A0))**-4 for j in js}
    wl={ell:(1+F(abs(ell),R*A0*H))**-4 for ell in z}
    lhs=sum(wj[j]*sum(beta[h]*z[j*h] for h in hs)**2 for j in js)
    hnorm=sum(b*b for b in beta.values())
    direct=sum(wj[j]*z[j*h]**2 for j in js for h in hs)
    regroup={}
    multiplicity=Counter()
    for j in js:
        for h in hs:
            ell=j*h
            regroup[ell]=regroup.get(ell,F(0))+wj[j]
            multiplicity[ell]+=1
            assert wj[j]<=wl[ell]
            add("product_weight_orderings")
    assert direct==sum(v*z[ell]**2 for ell,v in regroup.items())
    assert lhs<=hnorm*direct
    for ell,n in multiplicity.items():
        assert n<=2*divisors(abs(ell))
    larger=sum(2*divisors(abs(ell))*wl[ell]*z[ell]**2 for ell in z)
    assert direct<=larger
    assert lhs<=hnorm*larger
    add("weighted_product_Cauchy_models")

# Formal Laurent monomial arithmetic, independent of the printed simplification.
def mono(**kwargs): return {k:F(v) for k,v in kwargs.items() if v}
def mul(*ms):
    out={}
    for m in ms:
        for k,v in m.items(): out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}
def power(m,k): return {x:v*k for x,v in m.items() if v*k}
U=mono(B=1,b=-1,q=-1)
V=mono(B=1,a=-1,q=-1)
A0=mono(X=1,q=-1)
H=mono(Delta=1,a=-1,b=-1,q=-1)
pref=mul(mono(a=-2,b=-2),power(A0,2),power(U,-2),power(V,-2))
first=mul(pref,H,mono(R=-1,T=-2),power(V,4))
second=mul(pref,power(H,2),A0,power(V,2),mono(T=-1))
assert first==mono(X=2,Delta=1,R=-1,T=-2,a=-5,b=-1,q=-3)
assert second==mono(X=3,Delta=2,B=-2,T=-1,a=-4,b=-2,q=-3)
assert mul(A0,H,power(U,-1),power(V,-1))==mono(X=1,Delta=1,B=-2)
add("exact_single_layer_monomials",3)

# Exponents, frozen costs, and improved Mellin threshold.
T=F(7,40);B=F(27,40);Q=F(13,20);Delta=F(3,20);R=F(1,5)
m1=2+2*Delta-2*T-R
m2=3+2*Delta-2*B-T
assert m1==F(7,4) and m2==F(71,40)
row=Q+max(m1,m2)/2
assert row==F(123,80)
assert Q+F(15,8)/2==F(127,80)
assert (F(128,80)-row)/16==F(1,256)
assert row+16*F(1,320)==F(127,80)
assert (F(128,80)-row)/F(5,2)==F(1,40)
assert row+F(5,2)*F(1,50)==F(127,80)
assert F(1,40)<F(3,20)<F(4,5)
add("exact_exponent_checks",9)

# Dyadic h sums: sqrt(1/2)^b <= (3/4)^b, giving sum <=4 sqrt(H).
for n in range(1,41):
    assert F(1,2)**n<=F(3,4)**(2*n)
    assert sum(F(1,2)**j for j in range(n))<2
    assert sum(F(3,4)**j for j in range(n))<4
    add("dyadic_geometric_bounds")

# Mellin real-phase identity using e^y=r/(uv), no transcendental arithmetic.
for u,v,r,tau,z,xi in product((F(1),F(3,2)),(F(5,4),F(7,4)),
                              (F(1),F(3,4)),(F(1),F(2)),
                              (F(1,5),F(3,5)),(F(-7),F(2))):
    lam=F(2,17);Hb_over_H=F(1,4)
    for sign in (-1,1):
        original=lam*sign*Hb_over_H*r*(tau*z-xi)/(u*v)
        ab=sign*lam*Hb_over_H*(tau*z-xi)
        ey=r/(u*v)
        assert original==ab*ey
        add("exact_Mellin_phase_identities")

source=ROOT.parent/"route1"/"spectral_round27.md"
review=ROOT/"review_spectral_round27.md"
result={
 "status":"PASS",
 "scope":"Finite identities and exponent audit only. Fourier/Mellin analytic claims rely on the written proof and frozen source interface.",
 "source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
 "review_sha256":hashlib.sha256(review.read_bytes()).hexdigest(),
 "checks":checks,
}
(ROOT/"review_spectral_round27_certificate.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(result,ensure_ascii=False,indent=2))

