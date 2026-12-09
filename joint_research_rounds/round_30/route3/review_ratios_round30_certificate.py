#!/usr/bin/env python3
"""Independent exact algebra audit of Ratios R30.
Rational probability/amplitude examples are diagnostic, not original w*kappa.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/"route2"/"ratios_round30.md"
EXPECTED="4ef473382cf51c1b1d5deaf8ca2a7ff7f40ed43338e4e42d3a25aaf0cefe67f2"
assert sha256(SOURCE.read_bytes()).hexdigest()==EXPECTED
P=[F(1,10)]*3+[F(1,15)]*3+[F(1,8)]*2+[F(1,4)]
X=[0]*6+[1]*3
sig=[1]*3+[-1]*3+[1]*2+[-1]
a=list(map(F,["1/3","1","1/2","1/4","3/4","1/5","0","1/2","1"]))
n=len(P)
assert sum(P)==1 and all(0<=v<=1 for v in a)
U=[a[i]*sig[i] for i in range(n)]


def E(f):
    return sum((P[i]*f[i] for i in range(n)),F(0))


def norm2(f):
    return E([v*v for v in f])


def conditional(f,indices):
    mass=sum((P[i] for i in indices),F(0))
    return sum((P[i]*f[i] for i in indices),F(0))/mass


fibres={x:[i for i in range(n) if X[i]==x] for x in sorted(set(X))}
blocks={(x,s):[i for i in range(n) if (X[i],sig[i])==(x,s)]
        for x in fibres for s in (-1,1)}
px,mass,sx={}, {}, {}
Fx=[F(0)]*n
H=[F(0)]*n
for x,inds in fibres.items():
    mass[x]=sum(P[i] for i in inds)
    px[x]=sum(P[i] for i in blocks[(x,1)])/mass[x]
    sx[x]=conditional(a,blocks[(x,1)])+conditional(a,blocks[(x,-1)])
    fx=conditional(U,inds)
    for i in inds:
        Fx[i]=fx
        H[i]=sx[x]*F(sig[i]-(2*px[x]-1),2)
V=[U[i]-Fx[i]-H[i] for i in range(n)]
assert all(conditional(V,inds)==0 for inds in blocks.values())
assert all(conditional(H,inds)==0 for inds in fibres.values())
O=norm2(H)
assert O==sum(mass[x]*px[x]*(1-px[x])*sx[x]**2 for x in fibres)

# Deterministic cycles within equal-weight blocks: nonreversible on 3-cycles.
K=[[F(0) for j in range(n)] for i in range(n)]
for inds in blocks.values():
    assert len(set(P[i] for i in inds))==1
    for pos,i in enumerate(inds):
        K[i][inds[(pos+1)%len(inds)]]=1
assert all(sum(K[i])==1 for i in range(n))
assert all(sum(P[i]*K[i][j] for i in range(n))==P[j] for j in range(n))
assert any(P[i]*K[i][j] != P[j]*K[j][i] for i in range(n) for j in range(n))
h=[F((i+1)**2,7) for i in range(n)]
g=[F(1,7) if X[i]==0 else F(-2,5) for i in range(n)]
drift=[h[i]-sum(K[i][j]*h[j] for j in range(n)) for i in range(n)]
res=[U[i]-g[i]-drift[i] for i in range(n)]
rhs=O+norm2([Fx[i]-g[i] for i in range(n)])+norm2([V[i]-drift[i] for i in range(n)])
assert norm2(res)==rhs
# Block resampling with h=V attains the exact lower bound.
assert norm2([U[i]-g[i]-V[i] for i in range(n)])==O+norm2([Fx[i]-g[i] for i in range(n)])

epsx={0:F(1,10),1:F(1,3)}
J=[[F(0) for j in range(n)] for i in range(n)]
W=[[F(0) for j in range(n)] for i in range(n)]
charge=F(0)
for x,inds in fibres.items():
    p=px[x]
    q=epsx[x]/2
    j0=p*(1-p)*sx[x]
    assert 0<epsx[x]<=2*min(p,1-p)
    charge+=mass[x]*4*j0*j0/epsx[x]
    for i in inds:
        rho_i=P[i]/(mass[x]*(p if sig[i]==1 else 1-p))
        for j in inds:
            rho_j=P[j]/(mass[x]*(p if sig[j]==1 else 1-p))
            coeff=(p-q if sig[i]==1 else 1-p-q) if sig[i]==sig[j] else q
            J[i][j]=mass[x]*coeff*rho_i*rho_j
            W[i][j]=F(0) if sig[i]==sig[j] else sig[i]*j0/q
assert all(J[i][j]>=0 and J[i][j]==J[j][i] for i in range(n) for j in range(n))
assert all(sum(J[i])==P[i] for i in range(n))
assert all(W[i][j]==-W[j][i] for i in range(n) for j in range(n))
DH=[sum(J[i][j]*W[i][j] for j in range(n))/P[i] for i in range(n)]
assert DH==H
EW2=sum((J[i][j]*W[i][j]**2 for i in range(n) for j in range(n)),F(0))
assert EW2==charge
epsilon=sum((J[i][j] for i in range(n) for j in range(n) if sig[i]!=sig[j]),F(0))
psi=[sig[i]-(2*px[X[i]]-1) for i in range(n)]
B=E([psi[i]*U[i] for i in range(n)])
v=norm2(psi)
assert B==2*sum(mass[x]*px[x]*(1-px[x])*sx[x] for x in fibres)
assert B*B<=v*O and B*B<=epsilon*EW2
anti=F(1,2)*sum((J[i][j]*(psi[i]-psi[j])*W[i][j]
                      for i in range(n) for j in range(n)),F(0))
assert anti==E([psi[i]*DH[i] for i in range(n)])==B
L=max(abs(w) for row in W for w in row)
assert B<=L*epsilon
# A non-optimal scaled witness: separately audit the two Cauchy terms.
rhalf=[U[i]-Fx[i]-DH[i]/2 for i in range(n)]
psi_r=E([psi[i]*rhalf[i] for i in range(n)])
assert psi_r==B/2 and psi_r**2<=v*norm2(rhalf)
assert (B/2)**2<=epsilon*EW2/4


def mul(A,Bm):
    return [[sum((A[i][k]*Bm[k][j] for k in range(len(Bm))),F(0))
             for j in range(len(Bm[0]))] for i in range(len(A))]


def trace(A):
    return sum((A[i][i] for i in range(len(A))),F(0))


def twist(A,ss):
    return [[ss[i]*A[i][j]*ss[j] for j in range(len(A))] for i in range(len(A))]


Ks=twist(K,sig)
A0=[row[:] for row in K]
As=[row[:] for row in Ks]
for power in range(1,7):
    assert As==twist(A0,sig) and trace(As)==trace(A0)
    A0,As=mul(A0,K),mul(As,Ks)
# Two arbitrary diagonal amplitudes, not constant weights.
M1=[[F(i+1,13) if i==j else F(0) for j in range(n)] for i in range(n)]
M2=[[F(10-i,17) if i==j else F(0) for j in range(n)] for i in range(n)]
with_amp=mul(mul(mul(M1,K),M2),K)
signed_amp=mul(mul(mul(M1,Ks),M2),Ks)
assert signed_amp==twist(with_amp,sig) and trace(signed_amp)==trace(with_amp)
# Nonbacktracking lift independently assembled from directed edge states.
undirected=[(0,1),(1,2),(2,0),(2,3)]
edges=undirected+[(b,a0) for a0,b in undirected]
sv=[1,-1,1,-1]
Bmat=[[F(int(b==c and dd!=a0)) for c,dd in edges] for a0,b in edges]
DE=[sv[b] for a0,b in edges]
Bs=[[Bmat[i][j]*sv[edges[i][1]]*sv[edges[j][1]]
     for j in range(len(edges))] for i in range(len(edges))]
assert Bs==twist(Bmat,DE)
plain,signed=Bmat,Bs
for power in range(1,7):
    assert signed==twist(plain,DE) and trace(signed)==trace(plain)
    plain,signed=mul(plain,Bmat),mul(signed,Bs)

def prime(q):
    return q>=2 and all(q%d for d in range(2,isqrt(q)+1))

N=7014
m1,m2=23*211,23*11*17
for m in (m1,m2):
    assert prime(N-m) and gcd(N,m)==1 and 8*N<=27*m<=19*N
    assert 1<m//23<=300
assert all(prime(q) for q in (23,211,11,17))
assert set((23,211))^set((23,11,17))=={211,11,17}
assert all(q>7 for q in (23,211,11,17))

out={
 "status":"PASS","reviewed_source_sha256":EXPECTED,
 "review_sha256":sha256((HERE/"review_ratios_round30.md").read_bytes()).hexdigest(),
 "probability_diagnostics_are_original_arithmetic_weights":False,
 "projection":{"atoms":n,"fibres":len(fibres),"nonreversible_stationary_kernel":True,
               "O":str(O),"exact_residual_identity":True,"sharp_attainment":True},
 "flux":{"eps_by_fibre":{str(k):str(v0) for k,v0 in epsx.items()},
         "epsilon":str(epsilon),"B":str(B),"v":str(v),
         "minimal_witness_cost":str(charge),"exact_drift_H":True},
 "conjugacy":{"vertex_dimension":n,"nonbacktracking_dimension":len(edges),
              "tested_powers":list(range(1,7)),"diagonal_amplitudes_preserved":True},
 "three_bit_actual_support_example":{"N":N,"m":[m1,m2],
                                     "reflected_primes":[N-m1,N-m2],
                                     "diagnostic_y":7,"D":300,
                                     "original_chi_positivity_asserted":False},
 "Goldbach_proved":False,"asymptotic_O_B_energy_estimates_proved":False,
}
(HERE/"review_ratios_round30_certificate.json").write_text(
    json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","reviewed_source_sha256":EXPECTED,
                  "review_sha256":out["review_sha256"]}))

