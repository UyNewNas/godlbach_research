#!/usr/bin/env python3
"""Independent R34 spectral exact diagnostics, standard library only.
Infinite Schwartz tails, uniform asymptotics and source matching are audited
analytically in the accompanying review.
"""
from fractions import Fraction as F
from hashlib import sha256
from collections import defaultdict
from math import isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/"route1"/"spectral_round34.md"
EXPECTED_SOURCE="91438c7afaee7c57f679d91b45b6b5c122d54c1da2c29c573b358b5068f90db9"
ZERO=(F(0),F(0))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,a):return (x[0]*a,x[1]*a)
def conj(x):return (x[0],-x[1])
def norm(x):return x[0]*x[0]+x[1]*x[1]

def product_energy(a,p):
    conv=defaultdict(lambda:ZERO)
    for x,wx in a.items():
        for y,wy in a.items():
            key=x*y%p
            conv[key]=add(conv[key],mul(wx,wy))
    return sum(norm(v) for v in conv.values())

def square_fourth():
    count=0
    for p,K in ((1009,8),(5003,16),(10007,24)):
        assert prime(p) and 8*K*K<p
        qs=[q for q in range(K+1,2*K+1) if prime(q)]
        for seed in range(4):
            coeff={q*q%p:(F(i+seed+1,i+2),F((2*i+seed)%4-1,i+3))
                   for i,q in enumerate(qs)}
            s2=sum(norm(a) for a in coeff.values())
            rhs=2*s2*s2-sum(norm(a)**2 for a in coeff.values())
            assert product_energy(coeff,p)==rhs
            count+=1
    return dict(exact_complex_prime_square_fourth_moments=count)

def integer_interval_energy():
    count=0
    for p,U in ((101,6),(101,10),(101,38),(101,150),(1009,31)):
        pair=defaultdict(int)
        tau=[0]*(U*U+1)
        for a in range(1,U*U+1):
            for b in range(a,U*U+1,a):tau[b]+=1
        for a in range(1,U+1):
            if a%p==0:continue
            for b in range(1,U+1):
                if b%p:pair[a*b%p]+=1
        J=sum(v*v for v in pair.values())
        dmax=max(tau)
        bound=dmax*dmax*U*U*(U*U//p+1)
        assert J<=bound
        assert J==product_energy({a%p:(F(sum(1 for b in range(1,U+1) if b%p==a%p)),F(0))
                                   for a in range(1,min(U,p-1)+1)},p)
        count+=1
    return dict(interval_cases_including_U_larger_than_p=count,
                exact_divisor_envelope_checked=True)

def variance_product():
    count=0;details=[]
    for p,K,L,mmax in ((101,2,10,3),(1009,4,31,3),(1009,8,31,2)):
        assert 8*K*K<p
        ds=[d for d in (3,5,7) if d<p]
        dweights={d:F(d+1,2) for d in ds} # rational diagnostic positive weights
        qs=[q for q in range(K+1,2*K+1) if prime(q)]
        H=F(p,L)
        beta={h:F(1,1+abs(h))**3 for h in range(-2*L,2*L+1) if h%p}
        rows={r:F(0) for r in range(1,p)}
        for d,wd in dweights.items():
            for q in qs:
                for m in range(1,mmax+1):
                    inv=pow(d*q*q*m,-1,p)
                    for h,bh in beta.items():
                        rows[h*inv%p]+=H*wd*bh
        mean=sum(rows.values())/(p-1)
        exactmean=H*sum(dweights.values())*len(qs)*mmax*sum(beta.values())/(p-1)
        assert mean==exactmean
        variance=sum((r-mean)**2 for r in rows.values())
        ap={q*q%p:(F(1),F(0)) for q in qs}
        ah=defaultdict(lambda:ZERO)
        for h,bh in beta.items():ah[h%p]=add(ah[h%p],(bh,F(0)))
        ep,eh=product_energy(ap,p),product_energy(ah,p)
        rhs_squared=H**4*sum(dweights.values())**4*mmax**4*ep*eh
        assert variance**2<=rhs_squared
        details.append(dict(p=p,prime_square_labels=len(qs),m_length=mmax,
                            signed_h_points=len(beta),mean=str(mean)))
        count+=1
    return dict(exact_row_mean_and_centered_product_cases=count,
                positive_weights_are_rational_diagnostics=True,
                h_truncation_only_for_finite_algebra_not_asymptotic_claim=True,
                cases=details)

# Cyclotomic integer arithmetic verifies the Gauss completion without floats.
PHI={}
def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def divide(a,b):
    a=a[:];trim(a)
    q=[0]*max(1,len(a)-len(b)+1)
    while len(a)>=len(b) and any(a):
        k=len(a)-len(b)
        assert b[-1]==1
        c=a[-1]
        q[k]=c
        for i,v in enumerate(b):a[i+k]-=c*v
        trim(a)
    return trim(q),trim(a)
def cyclotomic(n):
    if n in PHI:return PHI[n]
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            a,r=divide(a,cyclotomic(d));assert not any(r)
    PHI[n]=a
    return a
def primitive_root(p):
    for g in range(2,p):
        if len({pow(g,k,p) for k in range(p-1)})==p-1:return g
    raise AssertionError
def gauss_completion():
    count=0
    for p in (5,7,11,13):
        g=primitive_root(p);n=p*(p-1)
        logs={pow(g,k,p):k for k in range(p-1)}
        phi=cyclotomic(n)
        for k in range(1,p-1):
            tau=defaultdict(int)
            for a in range(1,p):
                tau[(p*k*logs[a]+(p-1)*a)%n]+=1
            for U in sorted(set((1,isqrt(p),p//2,p-1))):
                bhat=defaultdict(int)
                for v in range(1,p):
                    for m in range(1,U+1):
                        bhat[(-p*k*logs[v]-(p-1)*m*v)%n]+=1
                diff=[0]*n
                for a,wa in tau.items():
                    for b,wb in bhat.items():diff[(a+b)%n]+=wa*wb
                for m in range(1,U+1):
                    diff[p*k*logs[m]%n]-=p
                _,rem=divide(diff,phi)
                assert not any(rem)
                count+=1
    return dict(all_nonprincipal_exact_cyclotomic_completion_cases=count,
                no_numerical_complex_approximations=True)

def hard_low_cap():
    count=0
    phases=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-4,5),F(3,5))]
    for n in (5,7,9):
        # Constant-time atoms; C1 norm equals the positive rational amplitude.
        atoms=[]
        mass=[F(0)]*n
        for r in range(n):
            for j in range(2):
                a=F((r+2*j)%5+1,j+2)
                z=scale(phases[(r+j)%4],a)
                atoms.append((r,a,z,j))
                mass[r]+=a
        W=sum(mass)
        ff=[W/(n*n)+(1-F(2,n))*m for m in mass]
        Z=sum(1/f for f in ff)
        cap=F(4)
        assert all(m<=cap*f for m,f in zip(mass,ff))
        for e in (1,2,3):
            I=set(range(e));J=set(range(n))
            total=ZERO
            for ri,ai,zi,ji in atoms:
                if ri not in I:continue
                for rj,aj,zj,jj in atoms:
                    if rj not in J:continue
                    # A genuinely pair-dependent bounded mask.
                    mask=F(0) if (ri+2*rj+ji+3*jj)%3==0 else F(1)
                    total=add(total,scale(mul(conj(zi),zj),mask/(Z*ff[ri]*ff[rj])))
            bound=2*cap*cap*len(I)*len(J)/Z
            assert norm(total)<=bound*bound
            count+=1
    return dict(exact_nonseparable_mask_low_mode_cases=count,
                cap_squared_retained=True,full_Z_retained=True)

def exponents():
    b=F(49,200);H=F(13,40);p=F(13,20);M=F(1,2);W=F(27,20)
    assert H+p-3*b==F(6,25)
    assert H+p+W-p+p-3*b==F(159,100)
    assert F(93,40)-3*b==F(159,100)
    assert F(29,120)<b<F(1,4)
    assert F(763,480)<F(159,100)<F(8,5)
    assert H+p-M==F(19,40)
    assert W+F(19,40)==F(73,40)>F(8,5)
    assert H+p/F(2)-2*F(1,400)==F(129,200)
    assert F(4,5)-3*F(3,40)==F(23,40)
    assert F(3,8)<F(19,40)
    return dict(large_square_rows="6/25",paid_bad_subsector="159/100",
                original_all_bad_rows="19/40",all_bad_absolute_stop="73/40",
                retained_weight="V_nu^2",remaining_medium_square="OPEN")

def main():
    d=sha256(SOURCE.read_bytes()).hexdigest()
    assert d==EXPECTED_SOURCE,(d,EXPECTED_SOURCE)
    report=dict(status="PASS",reviewed_source_sha256=d,
                scope="exact finite identities only; complete analytic source/Schwartz/quantifier review in accompanying text")
    report["prime_square_fourth"]=square_fourth()
    report["integer_h_energy"]=integer_interval_energy()
    report["row_variance"]=variance_product()
    report["Gauss_completion"]=gauss_completion()
    report["hard_low_mode"]=hard_low_cap()
    report["exponents"]=exponents()
    report["open"]=["remaining medium-square bad output","original signed inverse-weight sum",
                    "historical SOURCE","upstream F-squared price","strong Goldbach"]
    (HERE/"review_spectral_round34_certificate.json").write_text(
        json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(report,ensure_ascii=False))

if __name__=="__main__":
    main()

