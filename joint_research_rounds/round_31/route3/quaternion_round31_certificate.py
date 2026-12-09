#!/usr/bin/env python3
"""Exact R31 arithmetic-cycle and label-refactorization diagnostics.
These finite examples do not certify the original asymptotic fine-box cover.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
PRIOR=HERE.parent/"prior_round30"/"route3"/"quaternion_round30.md"
if not PRIOR.exists():
    PRIOR=HERE.parents[1]/"round30"/"route3"/"quaternion_round30.md"
PRIOR_HASH="ea62b415898c20200f10cbc738e07389c25ccbde9479c7d1b1c087ef300ec15d"
assert PRIOR.exists() and sha256(PRIOR.read_bytes()).hexdigest()==PRIOR_HASH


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


def log_interval(x,count=40):
    x,k=F(x),0
    while x>=2:
        x/=2
        k+=1
    assert 1<=x<2
    def reduced(v):
        z=(v-1)/(v+1)
        low=2*sum((z**(2*j+1)/(2*j+1) for j in range(count)),F(0))
        tail=2*z**(2*count+1)/((2*count+1)*(1-z*z))
        return low,low+tail
    l2,u2=reduced(F(2))
    lr,ur=reduced(x)
    return k*l2+lr,k*u2+ur


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    a=[list(map(F,row)) for row in matrix]
    r=0
    for col in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][col]),None)
        if pivot is None:
            continue
        a[r],a[pivot]=a[pivot],a[r]
        scale=a[r][col]
        a[r]=[v/scale for v in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][col]:
                scale=a[i][col]
                a[i]=[x-scale*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):
            break
    return r


d,e=101,103
ps,qs=[2011,2213],[2221,2423]
assert all(prime(v) for v in [d,e]+ps+qs)
assert max(ps)<min(qs)
assert ps[1]-ps[0]==qs[1]-qs[0]==2*d
pairs=[(p,q) for p in ps for q in qs]
ns=[p*q for p,q in pairs]
assert ns==[4466431,4872653,4915073,5362099]
cases=[
 (828497160,[3648067,3233801,3190541,2734663],[1,0,0,1],2,F(1,4)),
 (828606846,[3649153,3234887,3191627,2735749],[1,1,1,0],-1,F(-1,9)),
 (828806220,[3651127,3236861,3193601,2737723],[1,1,1,1],0,F(0)),
]
vertices=[("L",p) for p in ps]+[("R",q) for q in qs]
B=[[int(v==("L",p) or v==("R",q)) for p,q in pairs] for v in vertices]
z=[1,-1,-1,1]
assert all(sum(row[j]*z[j] for j in range(4))==0 for row in B)
assert sum(z)==0 and rank(B)==3
case_results=[]
for N,ks,flags,delta,cov in cases:
    assert N%2==0 and gcd(d,e*N)==1
    K=ks[0]
    predicted=[K,K-2*e*ps[0],K-2*e*qs[0],
               K-2*e*(qs[0]+ps[0]+2*d)]
    assert predicted==ks
    assert ks[0]+ks[3]-ks[1]-ks[2]==-4*e*d
    x=F(2*N,3)
    lx,ux=log_interval(x)
    l101,u101=log_interval(F(101))
    assert ux<l101*l101  # Y<101, strict and rational.
    assert d**7>=x and e**9>=x and d**125>=x**27 and e**5>=x
    assert d**100<=x**49 and e**100<=x**49 and (d*e)**10<=x**9
    ff=[factors(k) for k in ks]
    assert [int(prime(k)) for k in ks]==flags
    for (p,q),n,k,fac in zip(pairs,ns,ks,ff):
        assert d*k+e*n==N and N<=3*d*k and 2*d*k<N
        assert N<2*e*n and 3*e*n<=2*N
        assert gcd(d*k,e*n)==1
        assert min(fac)>101 and len(fac)==len(set(fac))
        assert len(set([d]+fac+[e,p,q]))==len([d]+fac+[e,p,q])
        assert factors(n)==[p,q]
    assert sum(flags[j]*z[j] for j in range(4))==delta
    total=sum(flags)
    EX=F(flags[2]+flags[3],total)
    EY=F(flags[1]+flags[3],total)
    EXY=F(flags[3],total)
    determinant=flags[0]*flags[3]-flags[1]*flags[2]
    assert EXY-EX*EY==F(determinant,total*total)==cov
    actual_columns=[j for j in range(4) if flags[j]]
    B_actual=[[row[j] for j in actual_columns] for row in B]
    kernel_dimension=len(actual_columns)-rank(B_actual)
    assert kernel_dimension==(1 if total==4 else 0)
    # Transport identity is checked algebraically at the two endpoints
    # of a symbolic equal-margin interval; this does not modify source weights.
    r1=r2=c1=c2=F(1)
    low,high=max(F(0),r1+c1-2),min(r1,c1)
    for t in (low,high):
        w=[t,r1-t,c1-t,2-r1-c1+t]
        lhs=sum(flags[j]*w[j] for j in range(4))
        rhs=flags[1]*r1+flags[2]*c1+flags[3]*(2-r1-c1)+t*delta
        assert lhs==rhs
    case_results.append({"N":N,"first_coordinates":ks,"factorizations":ff,
                         "P_indicator":flags,"cycle_difference":delta,
                         "indicator_determinant":determinant,"conditional_covariance":str(cov),
                         "actual_graph_kernel_dimension":kernel_dimension,
                         "original_asymptotic_fine_box_example":False})
assert case_results[0]["factorizations"][1]==[127,25463]
assert case_results[0]["factorizations"][2]==[1493,2137]
assert case_results[1]["factorizations"][3]==[607,4507]

# A structural-zero graph: an abstract chordless six-cycle.
# This checks why four-cycles cannot be assumed to generate an arbitrary allowed graph.
six=[(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)]
six_z=[1,-1,1,-1,1,-1]
B6=[[int(i==p) for p,q in six] for i in range(3)]+[
    [int(j==q) for p,q in six] for j in range(3)]
assert all(sum(row[j]*six_z[j] for j in range(6))==0 for row in B6)
assert rank(B6)==5
assert not any(all((p,q) in six for p in (i,j) for q in (r,s))
               for i in range(3) for j in range(i+1,3)
               for r in range(3) for s in range(r+1,3))
# No arithmetic-source claim is made about this abstract six-cycle.

# Same physical endpoints under four genuinely prime label refactorizations.
U,V=101*103*1009,107*109*1013
N_label=U+V
assert (U,V,N_label)==(10496627,11814619,22311246)
assert all(prime(v) for v in (101,103,1009,107,109,1013))
assert gcd(U,V)==1 and N_label<=3*U and 2*U<N_label
lx,ux=log_interval(F(2*N_label,3))
l101,u101=log_interval(F(101))
assert ux<l101*l101
labels=[]
for dl in (101,103):
    for el in (107,109):
        k,n=U//dl,V//el
        assert dl*k+el*n==N_label and len(factors(k))==len(factors(n))==2
        assert len(set(factors(k)))==len(set(factors(n)))==2
        assert min(factors(k)+factors(n)+[dl,el])>=101
        labels.append({"d":dl,"e":el,"k":k,"n":n,
                       "first_factors":factors(k),"terminal_factors":factors(n),
                       "weight_symbol":f"omega_{dl}_{el}"})
assert len(labels)==4
assert all(row["d"]*row["k"]==U and row["e"]*row["n"]==V for row in labels)
# Exact reindexing retains four distinct original weight symbols.
assert len({row["weight_symbol"] for row in labels})==4

out={
 "status":"PASS","round":31,"branch":"quaternion",
 "fixed_prime_slots":{"d":d,"e":e,"left":ps,"right":qs,"terminal_values":ns},
 "arithmetic_cycle_cases":case_results,
 "full_cycle_incidence_rank":rank(B),"full_cycle_kernel_vector":z,
 "abstract_six_cycle":{"arithmetic_source_claim":False,"incidence_rank":rank(B6),
                       "has_four_cycle":False,"kernel_vector":six_z},
 "label_refactorization":{"N":N_label,"U":U,"V":V,"labels":labels,
                          "original_weights_kept_symbolic":True,
                          "original_asymptotic_fine_box_example":False},
 "roughness_method":"Rational atanh intervals, strict log(x)<log(101)^2",
 "prior_sha256":PRIOR_HASH,"prior_hash_checked":True,
 "source_sha256":sha256((HERE/"quaternion_round31.md").read_bytes()).hexdigest(),
 "Goldbach_proved":False,"original_joint_positive_lower_bound_proved":False,
 "diagnostics_not_original_large_N_cover_supply":True
}
(HERE/"quaternion_round31_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","source_sha256":out["source_sha256"],
                  "arithmetic_cycle_cases":len(case_results),"legal_label_diagnostics":len(labels)},ensure_ascii=False))

