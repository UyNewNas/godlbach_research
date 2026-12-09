#!/usr/bin/env python3
"""Exact finite audits. Does not verify any arithmetic high-moment bound."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd,isqrt
from pathlib import Path
import json
import sympy as sp
ROOT=Path(__file__).resolve().parent

def hadamard(n):
    H=sp.Matrix([[1]])
    while H.rows<n:
        H=H.row_join(H).col_join(H.row_join(-H))
    assert H.rows==n
    return H

models=[]
for a,M in product([2,4,8,16],[1,2,5]):
    ell=isqrt(M*a);b=M*a+ell
    H=hadamard(a)
    K=sp.Matrix.hstack(*([H]*M+[sp.ones(a,1)]*ell))
    G=K*K.T;E=G-b*sp.eye(a)
    assert all(abs(z)==1 for z in K)
    assert E==ell*(sp.ones(a)-sp.eye(a))
    moments=[]
    for k in range(1,6):
        actual=sp.trace(E**(2*k))
        expected=((a-1)**(2*k)+a-1)*ell**(2*k)
        assert actual==expected
        moments.append(int(actual))
    models.append({'a':a,'b':b,'M':M,'ell':ell,
                   'even_moments_2_to_10':moments,
                   'max_gram_eigenvalue':b+(a-1)*ell,
                   'tenth_to_natural_scale':str(F(moments[-1],a**6*b**5))})
u,v,Gamma=F(57,200),F(59,200),F(11,20)
assert Gamma+u+F(3,4)*v==F(169,160)
assert F(51,100)+F(28,100)+F(3,4)*F(29,100)==F(403,400)
assert 2-2*Gamma-u-v==F(8,25)
assert Gamma+u/2+v==F(79,80)
assert Gamma+F(3,4)*(u+v)+u/20==F(3997,4000)

# Use exact residue histograms for the change of variables in the double Fourier sum.
double_checks=0
for c in [5,7,15,21,35]:
    U=[t for t in range(c) if gcd(t,c)==1]
    inv={t:pow(t,-1,c) for t in U}
    for nu in U[:2]:
        for aa,bb in product(U[:4],repeat=2):
            lhs=Counter((nu*inv[s]*inv[t]+aa*s+bb*t)%c for s,t in product(U,repeat=2))
            rhs=Counter((x+y+nu*aa*bb*inv[x]*inv[y])%c for x,y in product(U,repeat=2))
            assert lhs==rhs
            double_checks+=1

# Exact cyclotomic reduction verifies the complete product Fourier expansion.
z=sp.Symbol('z')
single_checks=0
for c in [5,7,15,21,35]:
    U=[t for t in range(c) if gcd(t,c)==1]
    inv={t:pow(t,-1,c) for t in U}
    cyclo=sp.Poly(sp.cyclotomic_poly(c,z),z)
    for nu in U[:2]:
        for s,t in product(U[:4],repeat=2):
            coeff=Counter((k*(zz-s*t)+nu*inv[zz])%c for zz in U for k in range(c))
            coeff[nu*inv[s]*inv[t]%c]-=c
            pol=sp.Poly.from_dict({(j,):v for j,v in coeff.items() if v},z)
            assert sp.rem(pol,cyclo).is_zero
            single_checks+=1

report={
 'round':28,'status':'PASS','goldbach_proved':False,'new_source_paid':False,
 'scope':'Exact finite unit-modulus countermodels and finite Fourier identities; no actual inverse-prime high-moment upper bound.',
 'unit_modulus_models':models,'even_moment_identities':5*len(models),
 'double_fourier_histogram_checks':double_checks,
 'single_fourier_cyclotomic_checks':single_checks,
 'gates':{'coherence_lower_corner':'403/400','coherence_upper_corner':'169/160',
          'flat_kappa_upper_corner_threshold':'8/25',
          'first_term_upper_corner':'79/80','conditional_tenth_moment':'3997/4000'},
 'original_tenth_moment_proved':False,
 'remaining_target':'0.000191335',
 'manuscript_sha256':sha256((ROOT/'conductor_round28.md').read_bytes()).hexdigest()
}
(ROOT/'conductor_round28_certificate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'PASS','models':len(models),'even_moments':5*len(models),
                  'double_fourier':double_checks,'product_fourier':single_checks,
                  'arithmetic_upper_bound_proved':False}))

