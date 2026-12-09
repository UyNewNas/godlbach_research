#!/usr/bin/env python3
"""Exact actual-prime support, cross-kernel spectra and deletion-cut cost.
All examples are finite arithmetic diagnostics, NOT original asymptotic fine boxes.
Only Python standard library is required.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
from math import gcd, isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
MAIN_SHA="3fe215cde33c9c41db1ac468b6c9b7e066279a10ae4672188dcb8bd8e83c1279"
PRIOR=HERE.parent/"prior_round32"/"route3"/"quaternion_round32.md"
if not PRIOR.exists():
    PRIOR=HERE.parents[1]/"round32"/"route3"/"quaternion_round32.md"
PRIOR_SHA="624256dc096725ebe327deda0e14a2722f75a3ff59b8d2c7454880aa7a7054a3"
assert sha256((HERE/"quaternion_round33.md").read_bytes()).hexdigest()==MAIN_SHA
assert sha256(PRIOR.read_bytes()).hexdigest()==PRIOR_SHA


def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))


def squarefree(n):
    return n>=1 and all(n%(j*j) for j in range(2,isqrt(n)+1))


def poly_mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out


def charpoly(matrix):
    n=len(matrix)
    out=[F(0)]*(n+1)
    for perm in permutations(range(n)):
        inversions=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        term=[F((-1)**inversions)]
        for i,j in enumerate(perm):
            term=poly_mul(term,[-matrix[i][j],F(int(i==j))])
        for i,x in enumerate(term):out[i]+=x
    return out


def root_poly(roots):
    p=[F(1)]
    for root in roots:p=poly_mul(p,[-root,F(1)])
    return p


def nonzero_poly(p):
    p=p[:]
    while len(p)>1 and p[0]==0:p.pop(0)
    return p


def star_degrees(edges):
    vertices=sorted(set(v for edge in edges for v in edge))
    return {v:sum(v in edge for edge in edges) for v in vertices}


def edge_chain(edges):
    deg=star_degrees(edges)
    K=[[sum((F(1,2*deg[v]) for v in set(e)&set(f)),F(0))
        for f in edges] for e in edges]
    assert all(sum(row)==1 for row in K)
    assert all(K[i][j]==K[j][i] for i in range(len(edges)) for j in range(len(edges)))
    vertices=sorted(deg)
    # Rational matrix similar to (I+normalized adjacency)/2.
    T=[]
    for v in vertices:
        row=[]
        for u in vertices:
            adjacent=sum(v in e and u in e for e in edges) if v!=u else 0
            row.append(F(int(v==u),2)+F(adjacent,2*deg[v]))
        T.append(row)
    assert nonzero_poly(charpoly(K))==nonzero_poly(charpoly(T))
    return K,deg


def cut_flow(edges,selected):
    deg=star_degrees(edges)
    return sum((F(sum(v in e for e in selected)*sum(v in e for e in edges if e not in selected),
                  2*d) for v,d in deg.items()),F(0))


d,e=101,103
ps,qs=[2011,2213],[2221,2423]
assert all(prime(n) for n in (d,e,*ps,*qs))
edges0=[((0,p),(1,q)) for p,q in product(ps,qs)]
centers=[(828497160,[1,0,0,1],[F(1),F(1)]),
         (828606846,[1,1,1,0],[F(1),F(3,4),F(1,4)]),
         (828806220,[1,1,1,1],[F(1),F(1,2),F(1,2),F(0)])]
results=[];cut_checks=0;physical_checks=0
for N,expected_flags,roots in centers:
    ks=[]
    for (side,p),(side2,q) in edges0:
        assert side==0 and side2==1 and p<q
        assert (N-e*p*q)%d==0
        k=(N-e*p*q)//d
        assert k>0 and k%2 and squarefree(k) and squarefree(d*k)
        assert gcd(d*k,e*p*q)==1
        assert 3*d*k>=N and 2*d*k<N
        ks.append(k)
    flags=[int(prime(k)) for k in ks]
    assert flags==expected_flags
    edges=[ed for ed,flag in zip(edges0,flags) if flag]
    K,deg=edge_chain(edges)
    cp=charpoly(K)
    assert cp==root_poly(roots)
    removed=[ed for ed in edges0 if ed not in edges]
    D0=star_degrees(edges0)
    cuts=[]
    for mask in range(1<<len(edges)):
        selected=[ed for i,ed in enumerate(edges) if (mask>>i)&1]
        direct=sum((K[i][j] for i,ed in enumerate(edges) if ed in selected
                    for j,fd in enumerate(edges) if fd not in selected),F(0))
        actual=cut_flow(edges,selected)
        assert direct==actual
        expanded=cut_flow(edges0,selected)
        cost=F(0)
        for v,D in deg.items():
            a=sum(v in ed for ed in selected)
            r=sum(v in ed for ed in removed)
            cost+=F(a*a*r,2*D*D0[v])
        assert expanded-actual==cost and 0<=cost<=len(removed)
        cuts.append({"mask":mask,"actual":str(actual),"expanded":str(expanded),"cost":str(cost)})
        cut_checks+=1
    for i,ed in enumerate(edges):
        p,q=ed[0][1],ed[1][1]
        k=(N-e*p*q)//d
        for fd in edges[i+1:]:
            pp,qq=fd[0][1],fd[1][1]
            kk=(N-e*pp*qq)//d
            if q==qq:
                assert (pp-p)%(2*d)==0
                h=(pp-p)//(2*d)
                assert h and kk-k==-2*e*q*h
                assert d*(kk-k)==-e*q*(pp-p)!=0
                physical_checks+=1
            if p==pp:
                assert (qq-q)%(2*d)==0
                h=(qq-q)//(2*d)
                assert h and kk-k==-2*e*p*h
                assert d*(kk-k)==-e*p*(qq-q)!=0
                physical_checks+=1
    if N==828497160:
        assert cuts[1]["expanded"]==cuts[1]["cost"]=="1/2"
        assert cuts[1]["actual"]=="0"
        assert all(deg[v]==1 for v in deg) and len(deg)==4
    results.append({"N":N,"first_factors":ks,"prime_flags":flags,
                    "K":[[str(x) for x in row] for row in K],
                    "characteristic_polynomial_ascending":[str(x) for x in cp],
                    "eigenvalues":[str(x) for x in roots],"all_edge_cuts":cuts})

out={"status":"PASS","round":33,"branch":"Quaternion",
     "main_report_sha256":MAIN_SHA,"prior_report_sha256":PRIOR_SHA,
     "finite_centers":results,"exact_cut_checks":cut_checks,
     "nontrivial_physical_star_checks":physical_checks,
     "weights":"common original box coefficient cancels in normalized spectra; factored symbolically",
     "finite_examples_in_original_asymptotic_fine_windows":False,
     "finite_examples_validate_original_shallow_factor_ranges_and_all_masks":False,
     "original_joint_mass_lower_bound_proved":False,
     "original_cut_deletion_budget_proved":False,"Goldbach_proved":False}
(HERE/"quaternion_round33_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","exact_cut_checks":cut_checks,
                  "physical_checks":physical_checks,"main_report_sha256":MAIN_SHA}))
