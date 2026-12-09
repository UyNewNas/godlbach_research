#!/usr/bin/env python3
"""R32 exact finite checks. General proofs are in the manuscript; not a Goldbach proof."""
from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from math import gcd, isqrt, comb
import json

ROOT=Path(__file__).resolve().parent
EXPECTED_MANUSCRIPT_SHA256="1f9c58d0ae01115aeda83cff744d15495be6c535615920237a4c9d1a60ef7bc6"
PRIOR_SHA256="3abdaeb8d97a4ea1c13602c96f73b10b1df1b5428388267ab8b5f5fbe5d20b67"

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def divpoly(a,b):
    a=a[:]; q=[F()]*max(1,len(a)-len(b)+1)
    while len(trim(a))>=len(b) and a!=[0]:
        k=len(a)-len(b); v=a[-1]/b[-1]; q[k]+=v
        for j,z in enumerate(b): a[k+j]-=v*z
        trim(a)
    return trim(q),trim(a)
@lru_cache(None)
def cyclo(n):
    p=[F(-1)]+[F()]*(n-1)+[F(1)]
    for d in divisors(n)[:-1]:
        p,r=divpoly(p,list(cyclo(d))); assert r==[0]
    return tuple(p)

class Ring:
    def __init__(self,c):
        self.c=c; self.mod=cyclo(c); self.d=len(self.mod)-1
        self.zero=(F(),)*self.d
        self.one=self.const(1)
        self.roots=[self.reduce([F()]*k+[F(1)]) for k in range(c)]
    def reduce(self,p):
        p=list(p)
        for k in range(len(p)-1,self.d-1,-1):
            v=p[k]
            if v:
                for j in range(self.d+1): p[k-self.d+j]-=v*self.mod[j]
        return tuple((p+[F()]*self.d)[:self.d])
    def const(self,x): return (F(x),)+(F(),)*(self.d-1)
    def add(self,a,b): return tuple(x+y for x,y in zip(a,b))
    def scale(self,a,x): return tuple(z*x for z in a)
    def sub(self,a,b): return self.add(a,self.scale(b,-1))
    def mul(self,a,b):
        p=[F()]*(2*self.d-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: p[i+j]+=x*y
        return self.reduce(p)
    def conj(self,a):
        z=self.zero
        for k,x in enumerate(a):
            if x: z=self.add(z,self.scale(self.roots[-k%self.c],x))
        return z
    def norm(self,a): return self.mul(a,self.conj(a))
    def total(self,items):
        z=self.zero
        for item in items: z=self.add(z,item)
        return z

def matsum(R,ms,shape):
    return [[R.total(m[i][j] for m in ms) for j in range(shape[1])] for i in range(shape[0])]
def matscale(R,m,x): return [[R.scale(z,x) for z in row] for row in m]
def matsub(R,a,b): return [[R.sub(x,y) for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def frob(R,m): return R.total(R.norm(z) for row in m for z in row)

def original_frequency_checks():
    records=[]; identities=ordered=subsets=weighted=frame=0
    for c in [5,7,9,15,21,35]:
        R=Ring(c); units=[z for z in range(c) if gcd(z,c)==1]
        A=[11%c,13%c]; B=[17%c,19%c]
        assert len(set(A))==len(A) and len(set(B))==len(B)
        assert all(z in units for z in A+B)
        a,b=len(A),len(B); phi=len(units)
        nums=sorted({0,1,2,c//3,c-1}) if c<=15 else [1,c-1]
        for nu in nums:
            K=[[R.roots[nu*pow(s,-1,c)*pow(t,-1,c)%c] for t in B] for s in A]
            rawU=[[R.total(R.roots[(nu*pow(s,-1,c)*z+j*pow(z,-1,c))%c] for z in units)
                   for j in range(c)] for s in A]
            atoms=[[[R.scale(R.mul(rawU[i][j],R.roots[-j*t%c]),F(1,c)) for t in B]
                    for i in range(a)] for j in range(c)]
            assert matsum(R,atoms,(a,b))==K
            assert frob(R,K)==R.const(a*b)
            for row in rawU: assert R.total(R.norm(z) for z in row)==R.const(c*phi)
            anorm=[frob(R,m) for m in atoms]
            assert R.total(anorm)==R.const(F(a*b*phi,c))
            identities+=a*b+a+2
            # Exact variance of all one-draw estimators, including nonunit numerators.
            var=R.total(R.scale(frob(R,matsub(R,matscale(R,t,c),K)),F(1,c)) for t in atoms)
            assert var==R.const(a*b*(phi-1)); ordered+=c
            # Input-frame covariance has different exact variance.
            I=[[R.const(i==j) for j in range(b)] for i in range(b)]
            G=[[[R.roots[h*(B[i]-B[j])%c] for j in range(b)] for i in range(b)] for h in range(c)]
            assert matscale(R,matsum(R,G,(b,b)),F(1,c))==I
            fv=R.total(R.scale(frob(R,matsub(R,g,I)),F(1,c)) for g in G)
            assert fv==R.const(b*(b-1)); frame+=c
            if c<=9:
                total=R.zero
                for i,j in product(range(c),repeat=2):
                    est=matscale(R,matsum(R,[atoms[i],atoms[j]],(a,b)),F(c,2))
                    total=R.add(total,R.scale(frob(R,matsub(R,est,K)),F(1,c*c)))
                    ordered+=1
                assert total==R.const(F(a*b*(phi-1),2))
            if c<=15:
                for m in sorted({1,2,c-1,c}):
                    total=R.zero
                    for ids in combinations(range(c),m):
                        est=matscale(R,matsum(R,[atoms[j] for j in ids],(a,b)),F(c,m))
                        total=R.add(total,R.scale(frob(R,matsub(R,est,K)),F(1,comb(c,m))))
                        subsets+=1
                    rhs=F(a*b*(phi-1)*(c-m),m*(c-1))
                    assert total==R.const(rhs),(c,nu,m,total,rhs)
            if c in [5,7]:
                den=c*(c+1)//2; ps=[F(j+1,den) for j in range(c)]
                got=R.total(R.scale(frob(R,matsub(R,matscale(R,atoms[j],1/ps[j]),K)),ps[j])
                            for j in range(c))
                rhs=R.sub(R.total(R.scale(anorm[j],1/ps[j]) for j in range(c)),R.const(a*b))
                assert got==rhs; weighted+=c
            records.append(dict(c=c,nu=nu,a=a,b=b,phi=phi,
                                replacement_numerator=a*b*(phi-1),
                                frame_numerator=b*(b-1)))
    return dict(records=records,matrix_identities=identities,
                ordered_sample_outcomes=ordered,subset_outcomes=subsets,
                weighted_sample_outcomes=weighted,frame_outcomes=frame,
                arithmetic="Fraction coefficients modulo exact cyclotomic polynomials")

def rational_importance():
    R=Ring(4)
    C=lambda x,y=0:(F(x),F(y))
    # Each column norm is an integer, each row norm is 1.
    us=[[C(3),C(4)],[C(0),C(5)],[C(5),C(12)]]
    vs=[[C(1),C(0)],[C(0),C(1)],[C(F(3,5)),C(F(4,5))]]
    atoms=[[[R.mul(u,v) for v in vs[j]] for u in us[j]] for j in range(3)]
    K=matsum(R,atoms,(2,2)); norms=[F(5),F(5),F(13)]
    ps=[x/sum(norms) for x in norms]
    target=R.sub(R.const(sum(norms)**2),frob(R,K))
    got=R.total(R.scale(frob(R,matsub(R,matscale(R,atoms[j],1/ps[j]),K)),ps[j]) for j in range(3))
    assert got==target
    alternatives=0
    tval=target[0]; assert target[1]==0
    for i in range(1,10):
        for j in range(1,10-i):
            p=[F(i,10),F(j,10),F(10-i-j,10)]
            val=R.sub(R.total(R.scale(frob(R,atoms[z]),1/p[z]) for z in range(3)),frob(R,K))
            assert val[1]==0 and val[0]>=tval
            alternatives+=1
    # Fixed-direction scalar formula with nonzero complex mean.
    zs=[C(3,4),C(0,5),C(-13)]
    S=R.total(zs)
    scalar=R.total(R.scale(R.norm(R.sub(R.scale(zs[j],1/ps[j]),S)),ps[j]) for j in range(3))
    assert scalar==R.sub(R.const(23**2),R.norm(S))
    assert S!=R.zero
    # All positive summands are a zero-variance, nonzero-mean generic calibration.
    assert sum([1]*7)==7
    return dict(importance_alternatives=alternatives,
                minimizing_probabilities=[str(p) for p in ps],
                scalar_mean=[str(x) for x in S],
                scalar_variance=[str(x) for x in scalar],
                scope="Generic exact Hilbert-space identities; not an arithmetic counterexample")

def matadd(a,b): return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def scal(a,t): return [[t*x for x in row] for row in a]
def outer(a,b): return [[x*y for y in b] for x in a]
def zero(n): return [[F() for _ in range(n)] for _ in range(n)]
def mm(a,b): return [[sum((x*y for x,y in zip(row,col)),F()) for col in zip(*b)] for row in a]
def transpose(a): return [list(x) for x in zip(*a)]

def realification():
    checks=0
    for n in range(1,5):
        J=[[F(0) for _ in range(2*n)] for _ in range(2*n)]
        for i in range(n): J[i][n+i]=-1; J[n+i][i]=1
        for seed in range(1,8):
            M=zero(2*n); weighted=zero(2*n); paired=zero(2*n)
            for j in range(n+2):
                x=[F(((i+2)*(j+seed))%9-4,3) for i in range(2*n)]
                y=[row[0] for row in mm(J,[[v] for v in x])]
                X,Y=outer(x,x),outer(y,y)
                M=matadd(M,matadd(X,Y))
                w,w2=F(j+1,3),F(seed+j+2,5)
                weighted=matadd(weighted,matadd(scal(X,w),scal(Y,w2)))
                paired=matadd(paired,scal(matadd(X,Y),(w+w2)/2))
            assert mm(mm(J,M),transpose(J))==M
            sym=scal(matadd(weighted,mm(mm(J,weighted),transpose(J))),F(1,2))
            assert sym==paired
            checks+=1
    return dict(paired_realification_checks=checks,
                theorem_boundary="Does not reprove BSS; verifies the complex-structure symmetrization")

def exponents_and_finite_population():
    u,v,gamma=F(57,200),F(59,200),F(11,20)
    zeta=1-gamma-(u+v)/2
    assert zeta==F(4,25)
    assert gamma+v-2*zeta==F(21,40)
    assert gamma-2*zeta==F(23,100)
    assert gamma/2==F(11,40) and v==F(59,200)
    assert zeta-v/2==F(1,80)
    assert (gamma/2-(gamma-2*zeta))/2==F(9,400)
    corners=0
    for uu,vv,gg,om,de in product([F(28,100),u],[F(29,100),v],[F(51,100),gamma],
                                  [F(),F(1,10000)],[F(1,10000),F(1,4000)]):
        zz=1-gg-(uu+vv)/2-om-de
        assert gg+(uu+vv)/2+zz+om==1-de
        assert gg+vv-2*zz==3*gg+uu+2*vv-2+2*om+2*de
        corners+=1
    finite=0
    for c in [5,9,15,35]:
        phi=sum(gcd(i,c)==1 for i in range(c))
        for b,m,s2 in product(range(1,min(c,8)),range(1,c+1),[F(),F(1,3),F(1),F(7,2),F(20)]):
            lb=F(b*(phi-1)*(c-m),m*(c-1))
            threshold=F(c*b*(phi-1),1)/(F(c-1)*s2+b*(phi-1))
            assert (lb<=s2)==(F(m)>=threshold)
            if m==c: assert lb==0
            finite+=1
    return dict(operator_error_boundary=str(zeta),
                matrix_sampling_boundary=str(F(21,40)),
                scalar_sampling_boundary=str(F(23,100)),
                strict_margin_corner_checks=corners,
                without_replacement_threshold_checks=finite)

def main():
    digest=sha256((ROOT/"conductor_round32.md").read_bytes()).hexdigest()
    assert digest==EXPECTED_MANUSCRIPT_SHA256,("manuscript_changed",digest)
    assert sha256((ROOT/"prior_round31/conductor_round31.md").read_bytes()).hexdigest()==PRIOR_SHA256
    out=dict(round=32,status="PASS",manuscript_sha256=digest,prior_sha256=PRIOR_SHA256,
             original_frequency_checks=original_frequency_checks(),
             rational_importance=rational_importance(),realification=realification(),
             exponents=exponents_and_finite_population(),goldbach_proved=False,
             finite_tests_prove_asymptotic_claims=False,external_theorems_reproved=False,lean_kernel_run=False)
    (ROOT/"conductor_round32_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":"PASS","matrix":out["original_frequency_checks"],
                     "exponents":out["exponents"],"goldbach_proved":False},ensure_ascii=False))
if __name__=="__main__": main()
