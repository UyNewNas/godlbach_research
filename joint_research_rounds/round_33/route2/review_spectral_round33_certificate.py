#!/usr/bin/env python3
"""Independent R33 spectral diagnostics, exact arithmetic only.

The fixed Fourier/Mellin transfer and all asymptotic bounds are reviewed in
prose. Finite atom profiles below test geometry/algebra, not the actual
smooth Fourier amplitudes or the infinite-X theorem.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import gcd, isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/"route1"/"spectral_round33.md"
EXPECTED_SHA256="dde5240102efe82653b765d27989897d21a770a5cab195ac69501d5c16a707c4"
OUT=HERE/"review_spectral_round33_certificate.json"


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def mu(n):
    sign=1
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            n//=p
            sign=-sign
            if n%p==0:
                return 0
    return -sign if n>1 else sign


def canonical(mass):
    n=len(mass)
    w=sum(mass)
    ff=[w/F(n*n)+(1-F(2,n))*v for v in mass]
    z=sum(1/f for f in ff)
    q=[1/(f*z) for f in ff]
    return w,ff,z,q


def rectangular_checks():
    checks=0
    for n in (8,12,20,32):
        for k in (2,3):
            if 4*k>n:
                continue
            w=F(7,3)
            rest=F(n*(n-1)-k*k,n-k)
            tt=[F(k)]*k+[rest]*(n-k)
            ff=[w*t/(n*n) for t in tt]
            mass=[(f-w/F(n*n))/(1-F(2,n)) for f in ff]
            _,direct,z,q=canonical(mass)
            assert direct==ff and sum(mass)==w
            gg=list(range(k,n))
            ee=list(range(k))
            inf2=k*k*sum(q[i]**2 for i in gg)
            assert max(q[i] for i in gg)<=F(2,n)
            assert inf2<=F(4*k*k,n)
            for signs in product((-1,1),repeat=k):
                output=[-q[i]*sum(signs) for i in gg]
                norm2=sum(v*v for v in output)
                assert norm2<=inf2
                if all(s==1 for s in signs):
                    assert norm2==inf2
                checks+=1
            for i in gg:
                for j in ee:
                    # F^{-1/2} Q F^{-1/2} is rational even when sqrt(F) is not.
                    gram=F(int(i==j),ff[i])-1/(z*ff[i]*ff[j])
                    assert gram==-1/(z*ff[i]*ff[j])
                    checks+=1
    return dict(exact_rectangular_rank_one_checks=checks,
                diagonal_is_exactly_zero_for_disjoint_rows=True)


def thin_atom_graph():
    p,B,delta=17,30,3
    S,width=F(3),F(1,3)
    byrow=defaultdict(list)
    for d in (5,7):
        for n in range(6,13):
            if not mu(n):
                continue
            D=d*n
            if not (B<=D<=2*B) or D%p==0:
                continue
            for h in range(-12,13):
                if h%p:
                    r=(h*pow(D,-1,p))%p
                    byrow[r].append((h,D,d,n))
    atoms=[]
    for r,cols in byrow.items():
        for c0 in cols:
            for c1 in cols:
                det=c0[0]*c1[1]-c1[0]*c0[1]
                if det%p==0 and 0<abs(det//p)<=delta:
                    assert gcd(c0[0],c0[1])<=delta
                    assert gcd(c1[0],c1[1])<=delta
                    atoms.append((r,c0,c1))
    assert atoms
    weights=[F((i%5)+1,11) for i in range(len(atoms))]
    mass=[F(0) for _ in range(p-1)]
    for a,w in zip(atoms,weights):
        mass[a[0]-1]+=w
    W,ff,z,q=canonical(mass)
    K=F(p-1,p-2)**2
    omega=max(weights)
    assert all(mass[r]<=K*ff[r] for r in range(p-1))
    left=[i for i,a in enumerate(atoms) if a[0]<=8]
    right=[i for i,a in enumerate(atoms) if a[0]>8]
    rowdeg=CounterLike(left)
    coldeg=CounterLike(right)
    total=F(0)
    edge_count=0
    for i in left:
        ai=atoms[i]
        for j in right:
            aj=atoms[j]
            assert ai[0]!=aj[0]
            det=ai[1][0]*aj[2][1]-aj[2][0]*ai[1][1]
            if abs(F(abs(det),p)-S)<=width:
                rowdeg[i]+=1
                coldeg[j]+=1
                total+=weights[i]*weights[j]/(z*ff[ai[0]-1]*ff[aj[0]-1])
                edge_count+=1
    assert edge_count>0
    dr=max(rowdeg.values())
    dc=max(coldeg.values())
    # Explicit safe constant from the integer-line counting proof, with unique labels.
    bound=32*delta*(p*width+delta)
    assert dr<=bound and dc<=bound
    left2=sum(weights[i]**2/(z*ff[atoms[i][0]-1]**2) for i in left)
    right2=sum(weights[j]**2/(z*ff[atoms[j][0]-1]**2) for j in right)
    assert left2<=K*omega and right2<=K*omega
    assert total**2<=dr*dc*left2*right2
    return dict(actual_finite_prime_label_atoms=len(atoms),
                disjoint_row_thin_edges=edge_count,
                maximum_rectangular_degrees=[dr,dc],
                exact_rank_one_graph_Cauchy_verified=True,
                profile="positive rational constant-time diagnostic amplitudes",
                asymptotic_tail_energy_not_claimed=True)


def CounterLike(xs):
    return {x:0 for x in xs}


def cadd(a,b):
    return (a[0]+b[0],a[1]+b[1])


def cscale(a,s):
    return (a[0]*s,a[1]*s)


def norm2(a):
    return a[0]*a[0]+a[1]*a[1]


def cap_checks():
    phases=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-4,5),F(3,5))]
    count=0
    for n in range(3,10):
        for seed in range(5):
            mass=[F((3*i+seed)%11+1,i+1) for i in range(n)]
            _,ff,z,_=canonical(mass)
            K=F(3,2)
            for split in (False,True):
                ii=[i for i in range(n) if not split or i%2==0]
                jj=[j for j in range(n) if not split or j%2==1]
                st=(F(0),F(0));sm=(F(0),F(0));energy=F(0)
                for i in ii:
                    amp=F((i+seed)%3,2)
                    val=cscale(phases[(i+seed)%4],K*ff[i]*amp)
                    assert norm2(val)<=K*K*ff[i]*ff[i]
                    st=cadd(st,cscale(val,1/ff[i]))
                    energy+=norm2(val)
                for j in jj:
                    amp=F((2*j+seed+1)%3,2)
                    val=cscale(phases[(j+2*seed+1)%4],K*ff[j]*amp)
                    assert norm2(val)<=K*K*ff[j]*ff[j]
                    sm=cadd(sm,cscale(val,1/ff[j]))
                low2=norm2(st)*norm2(sm)/(z*z)
                assert low2**3<=K**8*len(jj)**6*energy**2/(z*z)
                count+=1
    saturated=[]
    for n,k in ((16,2),(32,4),(64,4),(128,8)):
        W=F(19,7)
        rest=F(n*(n-1)-k*k,n-k)
        tt=[F(k)]*k+[rest]*(n-k)
        ff=[W*t/(n*n) for t in tt]
        mass=[(f-W/F(n*n))/(1-F(2,n)) for f in ff]
        assert all(f/2<=m for f,m in zip(ff,mass))
        Z=sum(1/f for f in ff)
        energy=k*ff[0]**2/4
        low=F(k*(n-k),4)/Z
        ratio=low**3/(n*W*energy)
        assert F(1,1024)<=ratio<=1
        saturated.append(dict(n=n,k=k,cubic_saturation_ratio=str(ratio)))
    return dict(exact_complex_cap_cases=count,
                compatible_mass_profiles=saturated)


def doubling_checks():
    cases=0
    last=None
    for p,kmax in ((1009,19),(5003,47),(100003,199)):
        assert prime(p) and 2*kmax*kmax<p
        ps=[q for q in range(2,kmax+1) if prime(q)]
        for size in sorted(set((1,2,len(ps)//2,len(ps)))):
            subset=ps[:size]
            for a in (1,2,17):
                us={(a*q*q)%p for q in subset}
                products={(u*v)%p for u in us for v in us}
                assert len(us)==size
                assert len(products)==size*(size+1)//2
                assert (len(products)<10*len(us))==(size<=18)
                cases+=1
                last=dict(p=p,prime_labels=size,product_set_size=len(products))
    return dict(exact_prime_square_product_set_cases=cases,largest_case=last)


def exponents():
    zeta=F(1,400);k=F(1,50)
    soft0=F(127,80)-zeta
    soft1=F(123,80)-zeta+F(5,2)*k
    thin1=F(8,5)-k
    assert soft0==soft1==F(317,200)
    assert thin1==F(79,50)<soft0
    assert F(19,20)<soft0<F(763,480)<F(8,5)
    cap=F(15,8)/3+F(33,20)*F(2,3)
    assert cap==F(69,40)>F(8,5)
    p,W,kbad=F(13,20),F(27,20),F(3,8)
    assert kbad+W-2*p==F(17,40)>F(1,5)
    assert 3*kbad+2*W-4*p==F(49,40)
    assert F(49,40)+p==F(15,8)
    assert kbad+W-p==F(43,40)
    assert F(43,40)+p==cap
    assert kbad<p-zeta
    H,U=F(13,40),F(7,40)
    assert U<F(2,5)*p
    costs=[H,U+2*H-p,F(3,4)*U+H-p/4]
    assert costs==[F(13,40),F(7,40),F(47,160)]
    assert max(costs)+H==F(13,20)<F(27,40)
    assert F(639,400)==F(8,5)-F(1,400)
    assert F(159,100)<F(639,400)
    return dict(good_from_bad_hard="317/200",
                good_from_all_high_hard="763/480",
                cap_interface_stop="69/40",
                next_low_mode_gate="639/400",
                all_prices_retain_V_nu_squared=True)


def main():
    digest=sha256(SOURCE.read_bytes()).hexdigest()
    assert digest==EXPECTED_SHA256,(digest,EXPECTED_SHA256)
    report=dict(status="PASS",reviewed_source_sha256=digest,
                reviewed_source_relative="../route1/spectral_round33.md",
                scope="exact finite diagnostics, with asymptotic source and Fourier conditions reviewed analytically")
    report["rectangular"]=rectangular_checks()
    report["thin_graph"]=thin_atom_graph()
    report["cap_and_saturation"]=cap_checks()
    report["square_doubling"]=doubling_checks()
    report["exponents"]=exponents()
    report["open"]=["bad tail output","SQTAIL","historical source identity","full SOURCE","strong Goldbach"]
    OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(report,ensure_ascii=False))


if __name__=="__main__":
    main()

