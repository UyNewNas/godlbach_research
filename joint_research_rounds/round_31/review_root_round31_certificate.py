#!/usr/bin/env python3
"""Independent exact checks of R31 divisor and same-center cycle claims."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
EXPECTED={
    "route3/p7_round31.md":"2143d2a1c397ee8874bc32d4c984830e2b38e8567a1614fdfa236779ba94b4e2",
    "route3/quaternion_round31.md":"062d1f0bd32d54a384dde210c9515722861be2cae9753cd7c389693cd6ee49fd",
}

def factor(n):
    out={}
    p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1;n//=p
        p+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def log_interval(x,terms):
    """Exact atanh-series bounds for log(x), x >= 1 rational."""
    z=(x-1)/(x+1)
    low=2*sum((z**(2*j+1)/F(2*j+1) for j in range(terms)),F())
    remainder=2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return low,low+remainder

def divisor_classification():
    exact=unique=type_gate=0
    examples=[]
    for N in range(4,801):
        fs=factor(N)
        div=[d for d in range(1,N+1) if N%d==0]
        hs=sorted({1,isqrt(N),isqrt(N)+1,N//2,N-1,N} |
                  {p**j for p,e in fs.items() for j in range(1,e+1)})
        for H in hs:
            if not 1<=H<=N:continue
            lhs=lcm(*(d for d in div if d<=H))
            rhs=1
            for p,e in fs.items():
                z=1
                while z*p<=H and z*p<=p**e:z*=p
                rhs*=z
            assert lhs==rhs
            G=N//lhs
            exact+=1
            if H*H>N:
                exceptional=[(p,e) for p,e in fs.items() if p**e>H]
                assert len(exceptional)<=1
                unique+=1
            # Generic precise criterion behind P3: H>N^(4/5),
            # N^(1/3)<threshold<H. No floating powers.
            if H**5>N**4:
                thresholds={isqrt(N),H-1,(H+isqrt(N))//2}
                for z in thresholds:
                    if z**3<=N or z>=H:continue
                    condition=any(p>H for p in fs) or any(
                        e>=2 and p*p>H and p>z for p,e in fs.items())
                    assert (G>z)==condition,(N,H,z,G,fs)
                    type_gate+=1
                    if condition and len(examples)<4:
                        examples.append(dict(N=N,H=H,threshold=z,G=G))
    assert F(3,2)-F(1757,2000)==F(1243,2000)
    assert F(1249,2000)-F(1243,2000)==F(3,1000)
    assert F(2443,4000)-(F(3,2)-F(17997,20000))==F(53,5000)
    assert F(27,2)<16
    # Finite diagnostic of the elementary exponent inequality; the
    # manuscript supplies its all-e proof, not this loop.
    assert all(F((e+4)//5,e)<=F(1,3) for e in range(3,1001))
    return dict(lcm_checks=exact,unique_prime_power_checks=unique,
                generic_type_gate_checks=type_gate,positive_examples=examples,
                boundary="Finite checks do not certify the original large-X fine windows.")

def real_cycles():
    d,e=101,103
    ps=[2011,2213];qs=[2221,2423]
    centers=[828497160,828606846,828806220]
    expected=[[1,0,0,1],[1,1,1,0],[1,1,1,1]]
    assert all(len(factor(p))==1 and factor(p)[p]==1 for p in [d,e]+ps+qs)
    # A rigorous, convenient common roughness bound: log x < 21 <
    # log(101)^2, hence exp(sqrt(log x)) < 101.
    _,log2up=log_interval(F(2),10)
    log101lo,_=log_interval(F(101),100)
    assert log2up<F(7,10) and log101lo**2>21
    records=[]
    for N,want in zip(centers,expected):
        assert F(2*N,3)<2**30
        kval=[];ind=[];factorizations=[]
        for p,q in product(ps,qs):
            n=p*q
            numerator=N-e*n
            assert numerator%d==0
            k=numerator//d
            assert k>0 and d*k+e*n==N
            assert 3*d*k>=N and 2*d*k<N
            assert gcd(d*k,e*n)==1
            fs=factor(k)
            assert all(v==1 for v in fs.values()) and min(fs)>101
            assert all(v==1 for v in factor(n).values())
            assert p<q and p>101 and q>101
            kval.append(k);ind.append(int(fs=={k:1}));factorizations.append(fs)
        assert ind==want
        delta=ind[0]-ind[1]-ind[2]+ind[3]
        det=ind[0]*ind[3]-ind[1]*ind[2]
        mass=sum(ind)
        assert kval[0]+kval[3]-kval[1]-kval[2]==-4*d*e
        records.append(dict(N=N,k=kval,P_indicators=ind,delta=delta,
                            determinant=det,covariance=str(F(det,mass*mass)),
                            factorizations=factorizations))
    assert [r["delta"] for r in records]==[2,-1,0]
    U=101*103*1009;V=107*109*1013;N=U+V
    assert (U,V,N)==(10496627,11814619,22311246)
    assert gcd(U,V)==1 and 3*U>=N and 2*U<N
    for dd,ee in product([101,103],[107,109]):
        kk,nn=U//dd,V//ee
        assert dd*kk+ee*nn==N
        assert sum(factor(kk).values())==sum(factor(nn).values())==2
        assert all(v==1 for v in factor(U*V).values())
    return dict(cycles=records,tag_switches=4,roughness_certificate="log(2)<7/10; log(101)^2>21; x<2^30",
                original_large_window_admission=False)

def transport_interval():
    tests=0
    for r1,r2,c1 in product(range(5),repeat=3):
        T=r1+r2
        c2=T-c1
        if c2<0:continue
        lo=max(0,r1+c1-T);hi=min(r1,c1)
        actual=[]
        for w11,w12,w21,w22 in product(range(T+1),repeat=4):
            if (w11+w12,w21+w22,w11+w21,w12+w22)==(r1,r2,c1,c2):
                actual.append((w11,w12,w21,w22))
        parametrized=[(t,r1-t,c1-t,T-r1-c1+t) for t in range(lo,hi+1)]
        assert sorted(actual)==sorted(parametrized)
        for a in product([0,1],repeat=4):
            delta=a[0]-a[1]-a[2]+a[3]
            for w in parametrized:
                assert sum(x*y for x,y in zip(a,w))==a[1]*r1+a[2]*c1+a[3]*(T-r1-c1)+w[0]*delta
                tests+=1
    return dict(exact_target_evaluations=tests,
                note="Auxiliary table optimization does not select the original arithmetic coupling.")

def main():
    hashes={}
    for name,want in EXPECTED.items():
        got=sha256((ROOT/name).read_bytes()).hexdigest()
        assert got==want,(name,got)
        hashes[name]=got
    result=dict(round=31,status="PASS",reviewed_sha256=hashes,
                divisors=divisor_classification(),cycles=real_cycles(),
                transport=transport_interval(),goldbach_proved=False,
                finite_diagnostics_only=True,lean_kernel_run=False)
    (ROOT/"review_root_round31_certificate.json").write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(result,ensure_ascii=False))

if __name__=="__main__":main()
