from fractions import Fraction as F
from math import gcd, isqrt, lcm
import json

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def factors(n):
    out={}; d=2
    while d*d<=n:
        while n%d==0:out[d]=out.get(d,0)+1;n//=d
        d+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]

def w(p):return F(p,p+1)  # rational stand-in for 1-p^(-delta)
def g(n):
    z=F(1)
    for p,k in factors(n).items():
        if k==1:z*=w(p)-1
        elif k==2:z*=-w(p)
        else:return F(0)
    return z

def f(n):
    z=F(1)
    for p,k in factors(n).items():
        if k!=1:return F(0)
        z*=w(p)
    return z

def run():
    for n in range(1,501):assert f(n)==sum(g(d) for d in divs(n))
    local=0
    for p in primes(97):
        if p==2:continue
        b=w(p); a=1+g(p)/ (p-1)+g(p*p)/(p*(p-1))
        h=(1+g(p))/(p-1)+g(p*p)/(p*(p-1))
        assert a==1-1/F(p*(p-1))-(1-b)/p and h==b/p
        local+=1
    marked=0; pairchecks=0
    for N in [100,180,300,500,1000,2000,5000,10000]:
        ps=primes(N); ms=[N-p for p in ps if 8*N<=27*p<=19*N and gcd(N-p,N)==1]
        for Q in [3,7,13,23]:
            qs=[q for q in ps if q<=Q and gcd(q,N)==1]
            # arbitrary rational marked weights; exact divisor-convolution regrouping on actual reflection primes
            direct=sum(f(m)*sum(F(q,Q) for q in qs if m%q==0) for m in ms)
            grouped={}
            for m in ms:
                for q in qs:
                    if m%q:continue
                    for d in divs(m):
                        n=lcm(q,d); grouped[(q,d)]=n
            actual=sum(F(q,Q)*g(d)*sum(m%n==0 for m in ms) for (q,d),n in grouped.items())
            assert direct==actual; marked+=1
        for m in ms:
            if not f(m):continue
            qs=[q for q in factors(m) if q>3]; k=len(qs)
            if k<3:continue
            a={q:F(q,sum(qs)) for q in qs}
            for D in [5,10,30,100,300]:
                for H in [5,11,23]:
                    K=sum(a[q] for q in qs if 1<m//q<=D)
                    W=sum(a[r]+a[s] for i,r in enumerate(qs) for s in qs[i+1:] if 1<m//(r*s)<=D)/(k-1)
                    band=sum(a[q] for q in qs if D<m//q<=D*H)
                    assert K<=W<=1 and W-K<=F(sum(q>H for q in qs),k-1)+band
                    pairchecks+=1
    # exponent margins, for the concrete endpoint D=N^(2/3), a=1/3
    a=F(1,3); eta=F(7,48); lam=F(9,10)
    assert eta+a<F(1,2) and 16*eta*lam>2
    return {'status':'PASS_FINITE_IDENTITIES_ONLY','divisor_convolution_cases':500,'local_factor_cases':local,'marked_reflection_cases':marked,'pair_band_cases':pairchecks,'bv_margin':str(F(1,2)-eta-a),'tail_log_margin':str(16*eta*lam-2)}

if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
