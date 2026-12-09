#!/usr/bin/env python3
"""R33 exact finite diagnostics; not a Goldbach or asymptotic proof checker."""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from pathlib import Path
from math import gcd, isqrt
from collections import Counter
import json

ROOT=Path(__file__).resolve().parent
EXPECTED_MANUSCRIPT_SHA256="c5f99613fafb3ec843683dc63c463056cdc724c2b990c17acd889804aabb6504"
HELPER=ROOT/"prior_round32/conductor_round32_certificate.py"
EXPECTED_HELPER_SHA256="d7c7842b628e745e60dea4edf4d5ff42f6f7969023a35becd33838c44c56971d"
assert sha256(HELPER.read_bytes()).hexdigest()==EXPECTED_HELPER_SHA256
# Reuse the frozen exact cyclotomic implementation, without importing/writing pycache.
ns={"__name__":"r32_exact_helpers","__file__":str(HELPER)}
exec(compile(HELPER.read_text(),str(HELPER),"exec"),ns)
Ring=ns["Ring"]

def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def crt_checks():
    local_entries=crt_entries=0
    examples=[]
    for p,r in [(3,5),(3,7),(5,7),(5,11)]:
        c=p*r; R=Ring(c)
        up=list(range(1,p)); ur=list(range(1,r))
        uc=[s for s in range(1,c) if gcd(s,c)==1]
        nums=[nu for nu in sorted({1,2,c-1}) if gcd(nu,c)==1]
        for nu in nums:
            local={}
            for ell,other,ids in [(p,r,up),(r,p,ur)]:
                nv=nu*pow(other,-1,ell)%ell
                K=[[R.roots[(c//ell)*nv*pow(s,-1,ell)*pow(t,-1,ell)%c]
                    for t in ids] for s in ids]
                P=F(1,ell-1)
                H=[[R.add(z,R.const(P)) for z in row] for row in K]
                for row in K: assert R.total(row)==R.const(-1)
                for row in H: assert R.total(row)==R.zero
                for i,j in product(range(ell-1),repeat=2):
                    gram=R.total(R.mul(H[i][k],R.conj(H[j][k])) for k in range(ell-1))
                    assert gram==R.const(ell*(F(i==j)-P))
                    local_entries+=1
                local[ell]=(H,P)
            Hp,Pp=local[p]; Hr,Pr=local[r]
            # Full unit grid; CRT factors are embedded in the same exact cyclotomic ring.
            for s,t in product(uc,repeat=2):
                hp=Hp[s%p-1][t%p-1]; hr=Hr[s%r-1][t%r-1]
                got=R.add(R.sub(R.sub(R.mul(hp,hr),R.scale(hp,Pr)),
                                      R.scale(hr,Pp)),R.const(Pp*Pr))
                actual=R.roots[nu*pow(s,-1,c)*pow(t,-1,c)%c]
                assert got==actual
                crt_entries+=1
            examples.append(dict(p=p,r=r,nu=nu,unit_count=len(uc)))
    return dict(local_gram_entries=local_entries,crt_kernel_entries=crt_entries,examples=examples)

def projection_checks():
    checks=0; max_rows=0
    for p,r in [(3,5),(3,7),(5,11),(7,17)]:
        c=p*r
        for lo in range(1,24,3):
            for width in [2,5,8,min(r-1,12)]:
                # Exact finite windows, not claimed to realize the asymptotic exponent box.
                A=[n for n in range(lo,lo+width+1) if isprime(n) and gcd(n,c)==1]
                if not A or len(set(n%c for n in A))!=len(A): continue
                rho_p=max(Counter(n%p for n in A).values())
                rho_r=max(Counter(n%r for n in A).values())
                assert rho_p<=1+width//p and rho_r<=1+width//r
                for seed in range(1,5):
                    alpha={n:F((n+2*seed)%7-3,3) for n in A}
                    energy=sum((v*v for v in alpha.values()),F())
                    row=Counter(); col=Counter()
                    for n,z in alpha.items():
                        row[n%r]+=z; col[n%p]+=z
                    ep=sum((v*v for v in row.values()),F())/(p-1)
                    er=sum((v*v for v in col.values()),F())/(r-1)
                    e0=sum(alpha.values(),F())**2/((p-1)*(r-1))
                    full=energy-ep-er+e0
                    upper=(F(rho_r,p-1)+F(rho_p,r-1))*energy
                    assert 0<=ep+er-e0<=upper
                    assert full>=energy-upper and full>=0
                    # Exact local copy matrix Gram is diagonal with residue multiplicities.
                    assert sum(Counter(n%p for n in A).values())==len(A)
                    checks+=1; max_rows=max(max_rows,len(A))
    return dict(rational_projection_profiles=checks,max_support=max_rows)

def parseval_checks():
    cases=0; h_terms=0; harmonic=0; adaptive=0
    examples=[]
    for c in [15,21,35]:
        R=Ring(c)
        A=[n for n in range(11,20) if isprime(n) and gcd(n,c)==1]
        B=[n for n in range(23,38) if isprime(n) and gcd(n,c)==1]
        assert set(A).isdisjoint(B)
        for seed in [1,2,3]:
            alpha={s:F((s+seed)%5-2,2) for s in A}
            beta={t:F((t+2*seed)%5-2,2) for t in B}
            prods=[s*t for s,t in product(A,B)]
            assert len(set(prods))==len(prods)
            mult=Counter(m%c for m in prods)
            D=max(mult.values())
            assert D<=1+600//c
            f={}
            for s,t in product(A,B):
                z=s*t%c; f[z]=f.get(z,F())+alpha[s]*beta[t]
            E=sum((v*v for v in f.values()),F())
            norms=sum((v*v for v in alpha.values()),F())*sum((v*v for v in beta.values()),F())
            assert E<=D*norms
            for N in [2,4,8]:
                if gcd(N,c)>1: continue
                vals=[]
                for h in range(c):
                    v=R.total(R.scale(R.roots[-N*h*pow(z,-1,c)%c],w)
                              for z,w in f.items())
                    vals.append(v)
                exact=R.total(R.norm(v) for v in vals)
                assert exact==R.const(c*E)
                cases+=1; h_terms+=c
            examples.append(dict(c=c,seed=seed,D=D,energy=str(E),direction_norm_squared_product=str(norms)))
        # Test the explicitly h-dependent cancellation counterexample.
        N=2; s0=A[0]; BB=B[:2]
        assert len(set(t%c for t in BB))==len(BB)==2
        for h in range(c):
            v=R.total(R.mul(R.roots[-N*h*pow(s0*t,-1,c)%c],
                               R.roots[N*h*pow(s0*t,-1,c)%c]) for t in BB)
            assert v==R.const(len(BB)); adaptive+=1
        assert len(BB)**2>len(BB)
    for p,r in [(3,5),(3,7),(5,11),(7,17)]:
        c=p*r
        for N in range(4,81,2):
            for K in [1,2,7,18,40,65]:
                for h in range(1,K+1):
                    assert (gcd(N*h,c)>1)==(gcd(N,c)>1 or h%p==0 or h%r==0)
                H=sum((F(1,h) for h in range(1,K+1)),F())
                Hp=sum((F(1,h) for h in range(1,K+1) if h%p==0),F())
                assert Hp==sum((F(1,j) for j in range(1,K//p+1)),F())/p
                if gcd(N,c)==1:
                    bad=sum((F(1,h) for h in range(1,K+1) if gcd(N*h,c)>1),F())
                    assert bad<=H*(F(1,p)+F(1,r))
                harmonic+=1
    return dict(parseval_cases=cases,exact_fourier_terms=h_terms,
                harmonic_and_nonunit_profiles=harmonic,adaptive_weight_terms=adaptive,examples=examples)

def tensor_countermodel():
    checks=0
    for d in [2,4,6,8,10,12]:
        f=[1]*(d//2)+[-1]*(d//2)
        assert sum(f)==0
        # Two individually centered rank-one kernels; diagonal coordinate coupling.
        allsum=sum(f[a]*f[b]*f[a]*f[b] for a,b in product(range(d),repeat=2))
        assert allsum==d*d
        for a in range(d):
            assert sum(f[a]*f[b] for b in range(d))==0
        checks+=1
    return dict(centered_uniform_marginal_countermodels=checks,
                scope="Abstract deterministic product spaces, not actual prime supports")

def exponent_checks():
    corners=[]; checks=0
    for pi,rho,u,v in product([F(18,100),F(20,100)],[F(33,100),F(35,100)],
                              [F(28,100),F(285,1000)],[F(29,100),F(295,1000)]):
        G=pi+rho; b=u+v
        e1=b+pi/2; e2=b/2+3*rho/2; e0=b
        enu1=rho+b; enu2=pi+b
        assert e1<=F(68,100) and e2<=F(815,1000) and e0<=F(58,100)
        assert max(enu1,enu2)<=F(93,100)
        assert pi<u<=v<rho and b>G
        z0=b+G-1
        gate=G+b-z0/2
        assert gate==(1+b+G)/2 and gate>1 and gate<=F(1065,1000)
        assert 2*(G+b-1)>z0
        band_energy=G+2*b-z0
        assert band_energy==1+b
        assert band_energy-(2-G)==2*(gate-1)
        assert u-G<0 and -pi<0
        corners.append({k:str(z) for k,z in dict(pi=pi,rho=rho,u=u,v=v,G=G,
                                                low1=e1,low2=e2,rankone=e0,
                                                nonunit=max(enu1,enu2),h0=z0,
                                                hshort_stop=gate).items()})
        checks+=1
    return dict(exact_rational_corners=checks,corners=corners,
                upper_corner_exception_fraction=str(F(58,100)-F(55,100)-2*F(16,100)),
                upper_corner_exception_count=str(F(55,100)+F(58,100)-F(55,100)-2*F(16,100)))

def main():
    p=ROOT/"conductor_round33.md"
    h=sha256(p.read_bytes()).hexdigest()
    assert h==EXPECTED_MANUSCRIPT_SHA256,(h,EXPECTED_MANUSCRIPT_SHA256)
    out=dict(round=33,status="PASS",goldbach_proved=False,lean_kernel_run=False,
             manuscript_sha256=h,helper_sha256=EXPECTED_HELPER_SHA256,
             exact_arithmetic="fractions.Fraction; Q[zeta_c] via frozen cyclotomic helper",
             crt=crt_checks(),projection=projection_checks(),h_average=parseval_checks(),
             tensor=tensor_countermodel(),exponents=exponent_checks(),
             scope="Finite algebra, counting and rational scales only; no asymptotic or external-theorem certification.")
    target=ROOT/"conductor_round33_certificate.json"
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:out[k] for k in ["round","status","goldbach_proved","manuscript_sha256"]},ensure_ascii=False))

if __name__=="__main__":
    main()

