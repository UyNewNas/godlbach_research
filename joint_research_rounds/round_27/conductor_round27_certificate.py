#!/usr/bin/env python3
"""Finite exact checks only. The missing arithmetic moment is not verified here."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import sympy as sp

ROOT=Path(__file__).resolve().parent
t=sp.Symbol('t')
for m in range(2,21):
    rhs=(t-1)**2*sum((m-1-j)*t**j for j in range(m-1))
    assert sp.expand(t**m-1-m*(t-1)-rhs)==0

u,v,G=F(57,200),F(59,200),F(11,20)
convex={str(m):str(G+u/2+v+(2*u-v)/(2*m)) for m in range(2,16)}
centered={str(k):str(G+3*(u+v)/4+u/(4*k)) for k in range(1,13)}
assert convex['11']=='1' and convex['12']=='959/960'
assert centered['4']=='3209/3200' and centered['5']=='3997/4000'
assert G+6*u+5*v==F(747,200)
assert 20*(1-(u+v)/2-G)+G==F(15,4)
assert F(3997,4000)+F(2,8000)+F(1,16000)==F(15993,16000)
corner_gates=[]
for uu,vv,gg in product([F(28,100),u],[F(29,100),v],[F(51,100),G]):
    d=gg+6*uu+5*vv
    gate=(uu+vv)/2+F(19,20)*gg+d/20
    assert gate==gg+F(3,4)*(uu+vv)+uu/20
    assert gate<=F(3997,4000)
    corner_gates.append({'u':str(uu),'v':str(vv),'Gamma':str(gg),'d':str(d),'gate':str(gate)})

# Gauge randomization: any three distinct entries are exactly independent signs,
# yet every realization is rank one with a fixed Gram spectrum.
a,b=2,3
edges=list(product(range(a),range(b)))
samples=[]
for signs in product([-1,1],repeat=a+b):
    vals=tuple(signs[i]*signs[a+j] for i,j in edges)
    samples.append(vals)
    K=sp.Matrix(a,b,vals)
    Gram=K*K.T
    assert Gram*Gram==a*b*Gram
    assert sp.trace(Gram)==a*b and K.rank()==1
    assert vals[0]*vals[3]*vals[4]*vals[1]==1
independence_checks=0
for size in [1,2,3]:
    for ids in combinations(range(a*b),size):
        counts=Counter(tuple(x[i] for i in ids) for x in samples)
        assert len(counts)==2**size
        assert set(counts.values())=={2**(a+b-size)}
        independence_checks+=1

# Exact weighted Ihara-Bass polynomial in small genuinely complex examples.
z=sp.Symbol('z')
configs=[[[1,1],[1,-1]],[[1,sp.I,-1],[sp.I,1,-sp.I]],
         [[1,sp.I,-1],[1,-1,sp.I],[sp.I,1,1]]]
nb_checks=0
trace_checks=0
for rows in configs:
    K=sp.Matrix(rows);a,b=K.shape
    H=sp.zeros(a+b)
    H[:a,a:]=K;H[a:,:a]=K.conjugate().T
    directed=[(i,a+j) for i in range(a) for j in range(b)]
    directed += [(a+j,i) for i in range(a) for j in range(b)]
    B=sp.zeros(len(directed))
    for e,(i,j) in enumerate(directed):
        for f,(k,l) in enumerate(directed):
            if j==k and i!=l: B[e,f]=H[k,l]
    Gram=K*K.conjugate().T
    actual=B.charpoly(z).as_expr()
    expected=(z*z-1)**(a*b-a-b)*(z*z+a-1)**(b-a)*(
        ((z*z+a-1)*(z*z+b-1))*sp.eye(a)-z*z*Gram).det()
    assert sp.expand(actual-expected)==0
    nb_checks+=1
    E=Gram-b*sp.eye(a)
    assert all(E[i,i]==0 for i in range(a))
    for k in range(1,6):
        value=sp.expand(sp.trace(E**(2*k)))
        assert value.is_Integer and value>=0
        # Binomial subtraction independently checks all coefficients/signs.
        expanded=sum(sp.binomial(2*k,j)*(-b)**(2*k-j)*sp.trace(Gram**j)
                     for j in range(2*k+1))
        assert sp.expand(value-expanded)==0
        trace_checks+=1

report={
    'status':'PASS','round':27,'goldbach_proved':False,'new_source_paid':False,
    'scope':'Exact finite polynomial, gauge-law and matrix checks; no arithmetic high-moment upper bound.',
    'convex_factorizations':19,'gauge_samples':len(samples),
    'one_to_three_entry_independence_checks':independence_checks,
    'weighted_ihara_bass_characteristic_polynomials':nb_checks,
    'centered_trace_expansions':trace_checks,'convex_upper_corner_gates':convex,
    'centered_upper_corner_gates':centered,'all_box_corners':corner_gates,
    'candidate_upper_bound_proved':False,'remaining_target':'0.000191335',
    'manuscript_sha256':sha256((ROOT/'conductor_round27.md').read_bytes()).hexdigest(),
}
(ROOT/'conductor_round27_certificate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'PASS','exact_polynomials':19,'gauge_checks':independence_checks,
                  'ihara_bass_polynomials':nb_checks,'goldbach_proved':False}))
