#!/usr/bin/env python3
"""Independent short exact checks for the R25 Ratios review.

Uses polynomial integration, not the author's Beta formula implementation.
The general asymptotic arguments are audited in the accompanying review.
"""
from fractions import Fraction as F
from math import comb
from itertools import product
from pathlib import Path
import hashlib
import json


def integral_poly(a,b):
    # Integral_0^1 s^a (1-s)^b ds, by exact binomial expansion.
    return sum((F((-1)**j*comb(b,j),a+j+1) for j in range(b+1)),F(0))


def main():
    count=0
    for K in range(1,7):
        for n in range(K,45):
            density=K*comb(n,K)
            assert density*integral_poly(n-K,K-1)==1
            assert density*integral_poly(n-K,K)==F(K,n+1)
            assert K*integral_poly(n-K,K-1)==F(1,comb(n,K))
            count+=1
    qs=(F(1,3),F(2,5),F(1,7),F(3,8))
    probs={bits:__import__('functools').reduce(lambda a,b:a*b,
              (q if bit else 1-q for bit,q in zip(bits,qs)),F(1))
           for bits in product((0,1),repeat=len(qs))}
    variances=[]
    for K in range(1,5):
        good=[b for b in probs if sum(b)>=K]
        p=sum(probs[b] for b in good)
        W={b:(1/p if b in good else F(0)) for b in probs}
        assert sum(probs[b]*W[b] for b in probs)==1
        variance=sum(probs[b]*(W[b]-1)**2 for b in probs)
        assert variance==(1-p)/p
        # A nonconstant mean-zero supported perturbation verifies the
        # Hilbert-space Pythagoras identity independently of Cauchy.
        Z={b:F(0) for b in probs}
        if len(good)>1:
            a,b=good[:2]
            Z[a],Z[b]=probs[b],-probs[a]
        assert sum(probs[b]*Z[b] for b in probs)==0
        lhs=sum(probs[b]*(W[b]+Z[b]-1)**2 for b in probs)
        rhs=variance+sum(probs[b]*Z[b]**2 for b in probs)
        assert lhs==rhs
        variances.append({'K':K,'p':str(p),'variance':str(variance),
                          'pythagoras_identity':True})
    source=Path(__file__).resolve().parents[1] / 'route2' / 'ratios_round25.md'
    out={'status':'PASS_INDEPENDENT_FINITE_CHECKS','beta_density_and_moment_cases':count,
         'support_weight_cases':variances,'reviewed_file':'route2/ratios_round25.md',
         'reviewed_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'scope':'finite rational checks; general proofs in review, R24 input inherited',
         'goldbach_proved':False}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
