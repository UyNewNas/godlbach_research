#!/usr/bin/env python3
"""Independent R31 Ratios audit: actual finite support, exact diagnostic laws.
The uniform laws, selected demand, and a=1 Hall diagnostic are not original w*kappa.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/"route2"/"ratios_round31.md"
SOURCE_HASH="706a42e6b4eac70f7d133ea41c07698cabbe8a5929a0073b252259a965bb7929"
assert sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_HASH


def factors(n):
    out=[]
    p=2
    while p*p<=n:
        while n%p==0:
            out.append(p)
            n//=p
        p+=1
    if n>1:
        out.append(n)
    return out


def prime(n):
    return n>=2 and factors(n)==[n]


def fibre(N,y,small_value=1):
    result=[]
    for m in range((8*N+26)//27,19*N//27+1):
        fs=factors(m)
        if not prime(N-m) or gcd(m,N)!=1 or len(fs)!=len(set(fs)):
            continue
        small=1
        for p in fs:
            if p<=y:
                small*=p
        if small==small_value:
            result.append(m)
    return result


def cores(points,y):
    out={}
    for i,m in enumerate(points):
        rough=[p for p in factors(m) if p>y]
        for p in rough:
            out.setdefault(m//p,[set(),set()])[0].add(i)
        for p,q in combinations(rough,2):
            out.setdefault(m//(p*q),[set(),set()])[1].add(i)
    return {c:v for c,v in out.items() if v[0] and v[1]}


def canonical(points,rho,y):
    cc=cores(points,y)
    edges={}
    for c,(L,R) in cc.items():
        kc=sum(p>y for p in factors(c))
        J=F((kc+2)*(kc+3),2)
        mass=sum(rho[i] for i in L|R)
        for i in L:
            for j in R:
                ij=tuple(sorted((i,j)))
                assert ij not in edges
                assert gcd(points[i],points[j])==c
                assert len(set(factors(points[i]))^set(factors(points[j])))==3
                edges[ij]=rho[i]*rho[j]/(J*mass)
    brute={(i,j) for i,j in combinations(range(len(points)),2)
           if len(set(factors(points[i]))^set(factors(points[j])))==3}
    assert set(edges)==brute
    for i,m in enumerate(points):
        k=sum(p>y for p in factors(m))
        exit_mass=sum((b for ij,b in edges.items() if i in ij),F(0))
        bound=F(0) if k==0 else 1-F(4,(k+1)*(k+2))
        assert exit_mass<=rho[i]*bound<=rho[i]
    return cc,edges


# Full actual x=1 support; the four active states are only a fixed V restriction.
full=fibre(7014,7)
assert len(full)==256
points=[4807,4883,4933,4927]
assert all(m in full for m in points)
rho=[F(1,len(full))]*4
cc,edges=canonical(points,rho,7)
assert set(cc)=={1,19}
assert set(edges)=={(0,1),(1,2),(2,3)}
r=rho[0]
assert [edges[(0,1)],edges[(1,2)],edges[(2,3)]]==[r/12,r/9,r/9]
outside_self_mass=F(len(full)-4,len(full))
assert outside_self_mass+sum(rho)==1
d=[r,F(0),F(0),-r]
j={(0,1):r,(1,2):r,(2,3):r}
div=[F(0)]*4
for (u,v),value in j.items():
    div[u]+=value
    div[v]-=value
assert div==d
# Ground potential at vertex 3. Its drop along each edge is j/b.
phi=[F(30),F(18),F(9),F(0)]
assert all(edges[(u,v)]*(phi[u]-phi[v])==j[(u,v)] for u,v in edges)
cost=2*sum(j[ij]**2/b for ij,b in edges.items())
assert cost==60*r==2*sum(d[i]*phi[i] for i in range(4))
assert cost==4*sum(d[i]*phi[i] for i in range(4))-2*sum(
    b*(phi[u]-phi[v])**2 for (u,v),b in edges.items())
ratios=[]
cut_lowers=[]
for mask in range(1,15):
    T={i for i in range(4) if mask>>i&1}
    demand=sum(d[i] for i in T)
    capacity=sum((b for (u,v),b in edges.items() if (u in T)!=(v in T)),F(0))
    assert capacity>0
    ratios.append(abs(demand)/capacity)
    cut_lowers.append(2*demand*demand/capacity)
assert max(ratios)==12==max(abs(j[ij])/b for ij,b in edges.items())
assert all(v<=cost for v in cut_lowers)

# Graph distance 3; an endpoint transport forces this unique path flow.
W=3*r
epsilon=3*r
bopt={ij:epsilon*abs(j[ij])/(2*W) for ij in edges}
assert all(sum(b for ij,b in bopt.items() if i in ij)<=rho[i] for i in range(4))
assert 2*sum(bopt.values())==epsilon
optcost=2*sum(j[ij]**2/bopt[ij] for ij in edges)
assert optcost==4*W*W/epsilon==12*r
# Just beyond this budget, this proportional lower-bound optimizer violates the inner cap.
too_large=4*r
assert (too_large/(2*W))*sum(abs(j[ij]) for ij in j if 1 in ij)>rho[1]

# Exact bounded-residual optimum on the same actual path, using KKT rather than a grid.
LH=F(1)
jstar={(0,1):r/12,(1,2):7*r/72,(2,3):r/9}
divstar=[F(0)]*4
for (u,v),val in jstar.items():
    assert abs(val)<=LH*edges[(u,v)]
    divstar[u]+=val
    divstar[v]-=val
res=[(d[i]-divstar[i])/rho[i] for i in range(4)]
assert res==[F(11,12),F(-1,72),F(-1,72),F(-8,9)]
for (u,v),b in edges.items():
    gradient=res[u]-res[v]
    if gradient>0:
        assert jstar[(u,v)]==LH*b
    elif gradient<0:
        assert jstar[(u,v)]==-LH*b
primal=sum(rho[i]*res[i]**2 for i in range(4))
dual=2*sum(d[i]*res[i] for i in range(4))-sum(rho[i]*res[i]**2 for i in range(4))-2*LH*sum(
    b*abs(res[u]-res[v]) for (u,v),b in edges.items())
assert primal==dual
for mask in range(1,16):
    T={i for i in range(4) if mask>>i&1}
    dt=sum(d[i] for i in T)
    bt=sum((b for (u,v),b in edges.items() if (u in T)!=(v in T)),F(0))
    rt=sum(rho[i] for i in T)
    assert max(F(0),abs(dt)-LH*bt)**2/rt<=primal
# Empty cut and zero budget are kept as separate zero/feasibility branches.
assert sum(d)==0
zero_budget_nonzero_d_feasible=False
assert not zero_budget_nonzero_d_feasible

# A complete actual x=1 fibre at N=300, used only for an a=1 diagnostic demand.
small=fibre(300,7)
prob=[F(1,len(small))]*len(small)
cc2,ee2=canonical(small,prob,7)
assert set(cc2)=={1}
sgn=[(-1)**len(factors(m)) for m in small]
plus=[i for i,s in enumerate(sgn) if s==1]
minus=[i for i,s in enumerate(sgn) if s==-1]
assert plus and minus
assert len(ee2)==len(plus)*len(minus)
p=sum(prob[i] for i in plus)
mass=2*p*(1-p)  # s=2 for the explicitly diagnostic a=1.
dp={i:prob[i]*(1-(2*p-1)) for i in plus}
dm={i:prob[i]*(1+(2*p-1)) for i in minus}
assert sum(dp.values())==sum(dm.values())==mass
coupling={(i,j):dp[i]*dm[j]/mass for i in plus for j in minus}
assert all(tuple(sorted(ij)) in ee2 for ij in coupling)
assert all(sum(v for (u,w),v in coupling.items() if u==i)==dp[i] for i in plus)
assert all(sum(v for (u,w),v in coupling.items() if w==j)==dm[j] for j in minus)
Hall_cost=[]
for eps in (min(p,1-p),2*min(p,1-p)):
    bb={ij:eps*val/(2*mass) for ij,val in coupling.items()}
    assert all(sum(v for ij,v in bb.items() if i in ij)<=prob[i] for i in range(len(small)))
    charge=2*sum(coupling[ij]**2/bb[ij] for ij in coupling)
    assert charge==4*mass*mass/eps
    Hall_cost.append({"epsilon":str(eps),"exact_cost":str(charge)})
assert (2*p<=1 or 2*(1-p)<=1)

out={
 "status":"PASS","reviewed_source_sha256":SOURCE_HASH,
 "review_sha256":sha256((HERE/"review_ratios_round31.md").read_bytes()).hexdigest(),
 "probability_and_amplitude_are_original_weights":False,
 "actual_path":{"N":7014,"diagnostic_y":7,"full_X1_vertices":len(full),
                "restricted_V":points,"outside_points_kept_as_self_loops":len(full)-4,
                "cores":sorted(cc),"rho_each":str(r),"canonical_b":[str(edges[e]) for e in sorted(edges)],
                "demand":[str(v) for v in d],"exact_Thomson_cost":str(cost),
                "L_infinity_min":str(max(ratios)),"cuts_checked":14,
                "W1":str(W),"optimized_budget":str(epsilon),"optimized_cost":str(optcost),
                "TV_primal_dual":str(primal),"target_demand_not_original_U":True},
 "Hall_actual_fibre":{"N":300,"diagnostic_y":7,"vertices":len(small),
                      "plus":len(plus),"minus":len(minus),"p":str(p),
                      "one_step_transport_verified":True,"full_flux_endpoint_checks":Hall_cost,
                      "amplitude_a_one_is_diagnostic":True},
 "Goldbach_proved":False,"original_arithmetic_energy_estimate_proved":False
}
(HERE/"review_ratios_round31_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","reviewed_source_sha256":SOURCE_HASH,
                  "review_sha256":out["review_sha256"],"TV_value":str(primal)},ensure_ascii=False))

