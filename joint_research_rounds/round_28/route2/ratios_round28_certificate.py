#!/usr/bin/env python3
"""Independent finite identities for R28; no arithmetic asymptotic claim."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import prod, gcd, isqrt
import hashlib, json

ROOT=Path(__file__).resolve().parent
checks={}
def add(k,n=1): checks[k]=checks.get(k,0)+n
def cube(q):
    states=list(product((0,1),repeat=len(q)))
    Q={x:prod(q[i] if z else 1-q[i] for i,z in enumerate(x)) for x in states}
    return states,Q
def edges(states):
    for x in states:
        for i,z in enumerate(x):
            if not z:
                y=list(x);y[i]=1
                yield i,x,tuple(y)
def energy(states,law,vals):
    out=F(0)
    for i,x,y in edges(states):
        p0,p1=law.get(x,F(0)),law.get(y,F(0))
        if p0+p1:
            out+=p0*p1/(p0+p1)*(vals[y]-vals[x])**2
    return out

for q in ([F(1,5),F(1,7),F(1,11)],
          [F(1,3),F(1,8),F(2,9),F(1,13)],
          [F(1,7),F(1,11),F(1,13),F(1,17),F(1,19)]):
    states,Q=cube(q);lam=sum(q)
    vals_list=[
        {x:F((-1)**sum(x)) for x in states},
        {x:F(sum(x),len(q)) for x in states},
        {x:F((sum((i+2)*z for i,z in enumerate(x))%7)-3,3) for x in states},
    ]
    for vals in vals_list:
        I=energy(states,Q,vals)
        v=sum(Q[x]*vals[x]**2 for x in states); B=max(abs(t) for t in vals.values())
        excess=max(F(0),I-4*lam*v)
        assert excess**2<=4*B*B*lam*v
        add("L2_energy_continuity_bounds")
    for selector in (0,1,2):
        raw={x:Q[x]*F((sum((i+1)*z for i,z in enumerate(x))+selector)%4,2) for x in states}
        z=sum(raw.values()); assert z>0
        pi={x:v/z for x,v in raw.items()}
        e=sum(abs(pi[x]-Q[x]) for x in states)/2
        for tau in (F(1,4),F(1,2),F(3,4)):
            bad={x for x in states if pi[x]<(1-tau)*Q[x]}
            d=sum(Q[x] for x in bad)
            assert tau*d<=e
            badflow=F(0)
            for i,x,y in edges(states):
                cq=Q[x]*Q[y]/(Q[x]+Q[y])
                cp=pi[x]*pi[y]/(pi[x]+pi[y]) if pi[x]+pi[y] else F(0)
                if x not in bad and y not in bad:
                    assert cp>=(1-tau)*cq
                    add("good_edge_conductance_comparisons")
                if x in bad: badflow+=cq
                if y in bad: badflow+=cq
            cflow=sum(Q[x]*sum(q[i] if not z else 1-q[i] for i,z in enumerate(x)) for x in bad)
            assert badflow==cflow
            delta=max(F(0),badflow-2*lam*d)
            assert delta**2<=lam*d
            for vals in vals_list:
                iq=energy(states,Q,vals);dp=energy(states,pi,vals)
                assert iq<=dp/(1-tau)+4*badflow
                add("TV_to_real_Dirichlet_comparisons")
    # Algorithmic query bound for short-circuit OR, independently computed energy.
    vals={x:F(1 if any(x) else -1) for x in states}
    reveal=[prod(1-q[j] for j in range(i)) for i in range(len(q))]
    assert energy(states,Q,vals)<=4*sum(q[i]*(1-q[i])*reveal[i] for i in range(len(q)))
    add("revealment_OR_bounds")
    # Whole-window zero does not force interval-test smallness.
    chi={x:F((-1)**sum(x)) for x in states}
    whole={x:F(0) for x in states};half={x:chi[x]/2 for x in states}
    assert energy(states,Q,whole)==0
    assert energy(states,Q,half)==sum(4*p*(1-p) for p in q)/4
    add("whole_vs_interval_countermodels")

def factor(n):
    out=[];d=2
    while d*d<=n:
        e=0
        while n%d==0:n//=d;e+=1
        if e:out.append((d,e))
        d+=1
    if n>1:out.append((n,1))
    return out
def mu(n):
    fac=factor(n)
    return 0 if any(e>1 for p,e in fac) else (-1)**len(fac)
def fone(n):
    return prod(F(p-1,p) for p,e in factor(n))
def prime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

source_stats=[]
for N in (98,500,2246):
    support=[m for m in range((8*N+26)//27,19*N//27+1)
             if prime(N-m) and mu(m)!=0 and gcd(m,N)==1]
    assert support
    primes=[p for p in (3,5,7,11,13) if N%p]
    states=list(product((0,1),repeat=len(primes)))
    # Rational positive weights exercise identities on genuine arithmetic support.
    # p replaces log(p) only in this finite diagnostic, not in the report's theorem.
    raw={m:F(N-m)*fone(m) for m in support}; total=sum(raw.values())
    mass={m:r/total for m,r in raw.items()}
    bits={m:tuple(int(m%p==0) for p in primes) for m in support}
    smooth={m:prod(p for p in primes if m%p==0) for m in support}
    rough={m:m//smooth[m] for m in support}
    kap={m:F(1+m%5,5) for m in support} # bounded fixed mark for algebra diagnostic
    weight={m:F((N-m)%7,6) for m in support}
    U={m:weight[m]*kap[m]*mu(rough[m]) for m in support}
    pi={x:sum(mass[m] for m in support if bits[m]==x) for x in states}
    FN={x:(sum(mass[m]*U[m] for m in support if bits[m]==x)/pi[x] if pi[x] else F(0)) for x in states}
    fibre_sum=F(0);coupling_cost=F(0)
    for i,ell in enumerate(primes):
        for x0 in states:
            if x0[i]:continue
            x1=list(x0);x1[i]=1;x1=tuple(x1)
            r=prod(p for j,p in enumerate(primes) if j!=i and x0[j])
            fibre0=[m for m in support if bits[m]==x0]
            fibre1=[m for m in support if bits[m]==x1]
            beta=F(ell-1,ell);Cr=fone(r)/total
            Z=[];A=[]
            for eps,ms in enumerate((fibre0,fibre1)):
                zz=F(0);aa=F(0)
                for m in ms:
                    b=m//(r*ell**eps);p=N-m
                    omega=F(p)*fone(b)
                    zz+=omega;aa+=omega*U[m]
                Z.append(zz);A.append(aa)
                assert pi[(x0,x1)[eps]]==Cr*beta**eps*zz
                add("exact_fibre_mass_factorizations")
            if Z[0] and Z[1]:
                assert FN[x1]-FN[x0]==(A[1]*Z[0]-A[0]*Z[1])/(Z[0]*Z[1])
                term=Cr*beta*(A[1]*Z[0]-A[0]*Z[1])**2/(Z[0]*Z[1]*(Z[0]+beta*Z[1]))
                fibre_sum+=term
                c=pi[x0]*pi[x1]/(pi[x0]+pi[x1])
                cost=sum((mass[m0]/pi[x0])*(mass[m1]/pi[x1])*(U[m1]-U[m0])**2
                         for m0 in fibre0 for m1 in fibre1)
                assert term<=c*cost
                coupling_cost+=c*cost
                b0={rough[m] for m in fibre0};b1={rough[m] for m in fibre1}
                assert b0.isdisjoint(b1)
                for m0 in fibre0:
                    outflow=sum(c*(mass[m0]/pi[x0])*(mass[m1]/pi[x1]) for m1 in fibre1)
                    assert outflow==mass[m0]*pi[x1]/(pi[x0]+pi[x1])
                add("nonempty_fibre_determinants_and_couplings")
    assert fibre_sum==energy(states,pi,FN)
    assert fibre_sum<=coupling_cost
    add("complete_real_Dirichlet_fibre_sums")
    M=sum(mass[m]*kap[m] for m in support)
    signed=sum(mass[m]*kap[m]*mu(m) for m in support)
    plus=sum(mass[m]*kap[m] for m in support if mu(m)==1)
    minus=sum(mass[m]*kap[m] for m in support if mu(m)==-1)
    assert max(plus,minus)==(M+abs(signed))/2
    if len(support)<=12:
        brute=max(abs(sum(mass[m]*kap[m]*mu(m)*w for m,w in zip(support,ws)))
                  for ws in product((0,1),repeat=len(support)))
        assert brute==(M+abs(signed))/2
        add("exhaustive_weight_duality_vertices",2**len(support))
    add("actual_support_weight_duality_identities")
    # Exact chi-square equality for the Bayes kernel with disjoint fibres.
    rraw={x:pi[x]*F(1+(sum(x)%3)) for x in states}
    rz=sum(rraw.values());R={x:v/rz for x,v in rraw.items()}
    input_div=sum(pi[x]*(R[x]/pi[x]-1)**2 for x in states if pi[x])
    output_div=sum(mass[m]*(R[bits[m]]/pi[bits[m]]-1)**2 for m in support)
    assert input_div==output_div
    add("Bayes_channel_chi_square_isometries")
    source_stats.append({"N":N,"actual_source_points":len(support),"small_primes":primes})

report=ROOT/"ratios_round28.md"
result={
 "status":"PASS",
 "report_sha256":hashlib.sha256(report.read_bytes()).hexdigest(),
 "scope":"Finite exact TV/Dirichlet identities, actual arithmetic support and rational-weight fibre algebra. No macro-interval asymptotic or original signed o(lambda) is established by this code.",
 "rational_diagnostic_note":"Fibre tests retain prime reflection, squarefreeness and gcd. For exact arithmetic they set delta=1, replace log(p) by p, and use a fixed rational nonnegative kappa mark. The manuscript's analytic identities hold with the original real weights.",
 "checks":checks,
 "arithmetic_support_models":source_stats,
 "arithmetic_influence_budget_proved":False,
 "goldbach_proved":False,
}
(ROOT/"ratios_round28_certificate.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(result,ensure_ascii=False,indent=2))

