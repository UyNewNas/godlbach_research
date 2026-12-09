#!/usr/bin/env python3
"""Exact finite diagnostics for R30 conductor results; not an asymptotic proof."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, prod, isqrt
from pathlib import Path
import json
import random

ROOT = Path(__file__).resolve().parent
MANUSCRIPT = ROOT / "conductor_round30.md"
EXPECTED_MANUSCRIPT_SHA256 = "77d561acf4295908341d4edd36f00ae1fbc61f4d49a681e715dd48ced4c7dc64"

def divisors(n):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d*d != n:
                out.append(n//d)
    return sorted(out)

def mobius(n):
    sign, p = 1, 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    return -sign if n > 1 else sign

def trim(p):
    while len(p)>1 and p[-1] == 0:
        p.pop()
    return p

def polydiv(p, d):
    p = p[:]
    q = [0] * max(1, len(p)-len(d)+1)
    while len(trim(p)) >= len(d) and p != [0]:
        shift = len(p)-len(d)
        assert p[-1] % d[-1] == 0
        coef = p[-1]//d[-1]
        q[shift] = coef
        for j, a in enumerate(d):
            p[shift+j] -= coef*a
        trim(p)
    return trim(q), trim(p)

PHI = {}
def cyclotomic(n):
    if n in PHI:
        return PHI[n]
    p = [-1] + [0]*(n-1) + [1]
    for d in divisors(n):
        if d == n:
            continue
        p, r = polydiv(p, cyclotomic(d))
        assert r == [0]
    PHI[n] = p
    return p

def congruence(a,b,c,q,x,y):
    assert gcd(a,b)==gcd(q,b)==1
    t = (a*pow(b,-1,q)) % q
    return ((x-c*t)*(y+c*t)-1) % (c*q) == 0

def classify_zero_points():
    zero_points = checks = accepted = nonsquarefree_checks = 0
    for b in range(1,19):
        sf = all(b % (p*p) for p in range(2,b+1))
        for a in range(-9,10):
            if gcd(a,b)!=1:
                continue
            for c in range(1,101):
                for D0 in divisors(b*b):
                    for D in [D0,-D0]:
                        E = b*b//D
                        if (D+c*a)%b or (E-c*a)%b:
                            continue
                        x,y = (D+c*a)//b,(E-c*a)//b
                        zero_points += 1
                        assert (b*x-c*a)*(b*y+c*a)==b*b
                        rhs = c%(b*b)==0 and any(
                            b*x==c*a+eps*b and b*y==-c*a+eps*b
                            for eps in [1,-1])
                        for q in range(2,32):
                            if gcd(q,b)!=1:
                                continue
                            got = congruence(a,b,c,q,x,y)
                            assert got == rhs,(a,b,c,q,x,y,got,rhs)
                            checks += 1
                            accepted += int(got)
                            nonsquarefree_checks += int(not sf)
    return dict(zero_points=zero_points,checks=checks,accepted=accepted,
                nonsquarefree_checks=nonsquarefree_checks)

def concentration():
    qs=[q for q in range(3,82,2)]
    assert all(congruence(1,2,8,q,5,-3) for q in qs)
    assert 4%8 and 6%8
    rng=random.Random(301208)
    count=hits=zeros=0
    for _ in range(12000):
        b=rng.randrange(2,25)
        a=rng.randrange(-50,51)
        if gcd(a,b)!=1:
            continue
        c=rng.randrange(1,b*b)
        x,y=rng.randrange(-40,41),rng.randrange(-40,41)
        F=(b*x-c*a)*(b*y+c*a)-b*b
        eligible=[q for q in range(2,52) if gcd(q,b)==1]
        got=[q for q in eligible if congruence(a,b,c,q,x,y)]
        if F:
            assert all(F%q==0 for q in got)
            assert len(got)<=len(divisors(abs(F)))
        else:
            assert got==[]
            zeros+=1
        count+=1
        hits+=len(got)
    return dict(nonresonant_configurations=count,full_congruence_hits=hits,
                integer_zero_no_hits=zeros,
                resonant_example=dict(a=1,b=2,c=8,x=5,y=-3,
                                      all_levels=qs,total=len(qs)))

def walks(A,B,k):
    n=2*k
    for row in product(A,repeat=n):
        if any(row[i]==row[(i+1)%n] for i in range(n)):
            continue
        steps=[Fraction(1,row[i])-Fraction(1,row[(i+1)%n]) for i in range(n)]
        for col in product(B,repeat=n):
            R=sum((steps[i]/col[i] for i in range(n)),Fraction())
            yield row,col,R

def denominator_and_deletion():
    A=[11,13,17];B=[43,47,53]
    configs=nonzero=phase_checks=bad_counts=0
    for kap in [1,-22,43,11*47,-2*11*43,prod(A+B)]:
        Ag=[p for p in A if kap%p];Bg=[p for p in B if kap%p]
        rA=len(A)-len(Ag);rB=len(B)-len(Bg)
        bad=sum(1 for s in A for t in B if kap%s==0 or kap%t==0)
        assert bad==rA*len(B)+(len(A)-rA)*rB
        bad_counts+=1
        for k in [1,2]:
            for row,col,R in walks(Ag,Bg,k):
                configs+=1
                if not R:
                    continue
                nonzero+=1
                assert R.denominator*(2*k)>=11*43
                assert gcd(kap,R.denominator)==1
                for D in [1,7,11,13]:
                    f=kap*R/D
                    assert f.denominator%R.denominator==0
                    for q in [35,95,101]:
                        if gcd(D*prod(row)*prod(col),q)!=1:
                            continue
                        phase=sum((pow(row[i],-1,q)-pow(row[(i+1)%(2*k)],-1,q))*
                                  pow(col[i],-1,q) for i in range(2*k))
                        actual=(kap*pow(D,-1,q)*phase)%q
                        rational=(f.numerator*pow(f.denominator,-1,q))%q
                        assert actual==rational
                        phase_checks+=1
    return dict(configurations=configs,nonzero=nonzero,
                original_modular_phase_checks=phase_checks,
                deletion_identities=bad_counts)

def primitive_moments():
    A=[11,13,17];B=[43,47,53]
    rows=[]
    for k in [1,2]:
        ws=list(walks(A,B,k))
        W=((len(A)-1)**(2*k)+len(A)-1)*len(B)**(2*k)
        assert len(ws)==W
        for c in [15,35,95,101]:
            count=Counter((R.numerator*pow(R.denominator,-1,c))%c for _,_,R in ws)
            Z={d:sum(n for z,n in count.items() if z%d==0) for d in divisors(c)}
            units=[u for u in range(1,c) if gcd(u,c)==1]
            unit_poly=[0]*c
            for u in units:
                for z,n in count.items():
                    unit_poly[u*z%c]+=n
            _,rem=polydiv(unit_poly,cyclotomic(c))
            numerator=sum(d*mobius(c//d)*Z[d] for d in divisors(c))
            assert rem==[numerator],(k,c,rem,numerator)
            assert numerator>=0
            assert Z[1]==W
            if c==101:
                assert numerator==c*Z[c]-W
            if c==35:
                assert numerator==35*Z[35]-5*Z[5]-7*Z[7]+W
            rows.append(dict(k=k,c=c,walks=W,rational_zero=sum(R==0 for _,_,R in ws),
                             divisor_zero_counts=Z,primitive_average=str(Fraction(numerator,len(units)))))
    return rows

def exponents():
    u,v,G=Fraction(57,200),Fraction(59,200),Fraction(11,20)
    w=u+v;norm=(G+w)/2
    direct=[norm+11*w/12,norm+7*w/8+Fraction(1,32),norm+Fraction(1,2)]
    assert direct==[Fraction(329,300),Fraction(883,800),Fraction(213,200)]
    assert max(direct)==Fraction(883,800)>1
    natural=G+3*(u+v)/4+u/20
    selected=natural+G/20
    assert natural==Fraction(3997,4000)
    assert selected==Fraction(4107,4000)>1
    assert G+v==Fraction(169,200)<1
    assert 2*(u+v)==Fraction(29,25)
    return dict(direct=[str(x) for x in direct],natural=str(natural),
                selected=str(selected),bad_label=str(G+v),denominator_square=str(2*w))

def main():
    digest=sha256(MANUSCRIPT.read_bytes()).hexdigest()
    assert digest==EXPECTED_MANUSCRIPT_SHA256,("manuscript_changed",digest)
    prior=ROOT/"prior_round29/conductor_round29.md"
    assert sha256(prior.read_bytes()).hexdigest()=="bd89fa933f38efcb6b790de200a9110c32f2edf57cf3d0ef80b13a64b1435aa8"
    out=dict(round=30,status="PASS",manuscript_sha256=digest,
             prior_sha256=sha256(prior.read_bytes()).hexdigest(),
             zero_exception_classification=classify_zero_points(),
             concentration=concentration(),
             denominator_reduction=denominator_and_deletion(),
             primitive_moments=primitive_moments(),exponents=exponents(),
             goldbach_proved=False,external_spectral_theorem_reproved=False,
             scope="Exact finite diagnostics only; general proofs are in the manuscript.")
    p=ROOT/"conductor_round30_certificate.json"
    p.write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":"PASS","zero_classification_checks":out["zero_exception_classification"]["checks"],
                      "finite_only":True,"goldbach_proved":False}))
if __name__=="__main__":
    main()

