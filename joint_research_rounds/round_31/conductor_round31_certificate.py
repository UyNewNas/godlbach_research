#!/usr/bin/env python3
"""Exact finite diagnostics for R31 conductor claims; not a Goldbach proof."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
EXPECTED_MANUSCRIPT_SHA256 = "3abdaeb8d97a4ea1c13602c96f73b10b1df1b5428388267ab8b5f5fbe5d20b67"
PRIOR_SHA256 = "77d561acf4295908341d4edd36f00ae1fbc61f4d49a681e715dd48ced4c7dc64"

def divisors(n):
    ans = []
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            ans.append(d)
            if d*d != n:
                ans.append(n//d)
    return sorted(ans)

def trim(p):
    while len(p)>1 and p[-1]==0:
        p.pop()
    return p

def polydiv(p, d):
    p = p[:]
    q = [0]*max(1,len(p)-len(d)+1)
    while len(trim(p))>=len(d) and p!=[0]:
        k = len(p)-len(d)
        assert p[-1]%d[-1]==0
        v = p[-1]//d[-1]
        q[k] = v
        for j,a in enumerate(d):
            p[k+j]-=v*a
        trim(p)
    return trim(q),trim(p)

PHI = {}
def cyclotomic(n):
    if n not in PHI:
        p = [-1]+[0]*(n-1)+[1]
        for d in divisors(n):
            if d<n:
                p,r = polydiv(p,cyclotomic(d))
                assert r==[0]
        PHI[n]=p
    return PHI[n]

def walks(A,B,k):
    n = 2*k
    for row in product(A,repeat=n):
        if any(row[i]==row[(i+1)%n] for i in range(n)):
            continue
        delta=[F(1,row[i])-F(1,row[(i+1)%n]) for i in range(n)]
        for col in product(B,repeat=n):
            r=sum((delta[i]/col[i] for i in range(n)),F())
            if r:
                yield row,col,r

def positive_aggregation():
    A,B=[11,13,17],[43,47,53]
    records=[]
    modular_checks=collision_cells=weighted_tests=divisor_implications=0
    for k,kap,D in product([1,2],[1,-2,-10],[1,7]):
        raw=list(walks(A,B,k))
        fs=[kap*r/D for _,_,r in raw]
        qs=[q for q in [15,35,95,101] if gcd(q,D*prod(A+B))==1]
        w=Counter()
        manual=Counter()
        for q in qs:
            for (row,col,r),f in zip(raw,fs):
                t=f.numerator*pow(f.denominator,-1,q)%q
                w[q,t]+=1
                direct=sum((pow(row[j],-1,q)-pow(row[(j+1)%(2*k)],-1,q))*
                           pow(col[j],-1,q) for j in range(2*k))
                direct=kap*pow(D,-1,q)*direct%q
                manual[q,direct]+=1
                assert t==direct
                modular_checks+=1
        assert w==manual
        assert sum(w.values())==len(qs)*len(raw)
        collision_cells+=sum(v>1 for v in w.values())
        assert all(f.denominator*2*k>=min(A)*min(B) for f in fs)
        # Deliberately q-dependent nonnegative weights, including deleted levels.
        subset=fs[:24]
        lam={(i,q):F((i+2*q)%7,5) for i in range(len(subset)) for q in qs}
        ww=Counter()
        for (i,q),v in lam.items():
            f=subset[i]
            ww[q,f.numerator*pow(f.denominator,-1,q)%q]+=v
        mass=sum(lam.values(),F())
        assert sum(ww.values(),F())==mass
        dmass=sum((max(lam[i,q] for q in qs) for i in range(len(subset))),F())
        assert mass<=len(qs)*dmass
        for c,z1,z2 in product([1,2,7,11],[-7,-1,0,1,6],[-5,-1,0,1,9]):
            assert c<min(f.denominator*f.denominator for f in subset)
            got=sum((v for (q,t),v in ww.items()
                     if ((z1-c*t)*(z2+c*t)-1)%(c*q)==0),F())
            rhs=F()
            for i,f in enumerate(subset):
                a,b=f.numerator,f.denominator
                poly=(b*z1-c*a)*(b*z2+c*a)-b*b
                hits=[]
                for q in qs:
                    t=a*pow(b,-1,q)%q
                    hit=((z1-c*t)*(z2+c*t)-1)%(c*q)==0
                    if hit:
                        assert poly and poly%q==0
                        divisor_implications+=1
                        hits.append(q)
                selected_divisors=sum(poly%q==0 for q in qs) if poly else 0
                assert len(hits)<=selected_divisors
                rhs+=max(lam[i,q] for q in qs)*selected_divisors
            assert got<=rhs
            weighted_tests+=1
        records.append(dict(k=k,kappa=kap,D0=D,levels=qs,nonzero_walks=len(raw),
                            mass=sum(w.values()),weighted_mass=str(mass),D_mass=str(dmass)))
    return dict(configurations=records,modular_phase_checks=modular_checks,
                collision_cells=collision_cells,weighted_concentration_tests=weighted_tests,
                modular_divisor_implications=divisor_implications)

def unbalanced_optimization():
    theta=F(7,64)
    lines=[
        ("numerator",F(1),F(0)),
        ("M2/L",F(116,100),F(-1)),
        ("M3/2A/sqrtL",F(87,100),F(-1,2)),
        ("MN/L3/2",F(113,100),F(-3,2)),
    ]
    for i,j in product([0,1],repeat=2):
        lines.append((f"K{i}{j}",F(825,1000)+i*F(109,800)+j*theta*F(64,100),
                      F(2)-i-j*7*theta))
    candidates={F()}
    for _,a,b in lines:
        for _,aa,bb in lines:
            if b!=bb and (x:=(aa-a)/(b-bb))>=0:
                candidates.add(x)
    value=lambda x:max(a+b*x for _,a,b in lines)
    optimum=min((value(x),x) for x in candidates)
    assert optimum==(F(1697,1600),F(159,1600)),optimum
    val,ell=optimum
    assert (F(116,100)+F(96125,100000))/2==val
    assert F(116,100)-ell==F(96125,100000)+ell==val
    total=F(113,200)+val/2
    assert total==F(701,640)>1
    # Alternative (4.12): the new positive part is inactive at the same optimum.
    alt=F(825,1000)+2*ell+max(F(),F(109,100)-8*ell,F(128,100)-14*ell)/8
    assert alt==val
    assert F(128,100)-14*ell<0
    assert (1+F(57,100)+F(51,100))/2==F(26,25)
    assert F(883,800)>total
    return dict(amplifier_exponent=str(ell),square_factor_exponent=str(val),
                total_exponent=str(total),line_values={n:str(a+b*ell) for n,a,b in lines},
                lower_boundary_constant_floor=str(F(26,25)),
                note="Strictly greater than 26/25 inside the open lower corner; displayed bound, not actual-sum lower bound.")

def completion_identity():
    checks=nonunit_rows=nonunit_numerators=0
    records=[]
    for c in [5,7,9,15,21,35]:
        units=[a for a in range(c) if gcd(a,c)==1]
        inv={a:pow(a,-1,c) for a in units}
        nums=sorted({0,1,2,c//3,c-1})
        local=0
        for nu in nums:
            for s,t in product(range(c),repeat=2):
                # Unnormalized exact identity: J S_nu E* = c H_nu.
                coeff=[0]*c
                if s in inv:
                    for z in units:
                        base=nu*inv[s]*z
                        for n in range(c):
                            coeff[(base+n*(inv[z]-t))%c]+=1
                if s in inv and t in inv:
                    coeff[nu*inv[s]*inv[t]%c]-=c
                _,r=polydiv(coeff,cyclotomic(c))
                assert r==[0],(c,nu,s,t,r)
                checks+=1;local+=1
                nonunit_rows+=int(s not in inv)
                nonunit_numerators+=int(gcd(nu,c)>1)
        records.append(dict(modulus=c,numerators=nums,entries_checked=local))
    return dict(records=records,entry_identities=checks,nonunit_row_checks=nonunit_rows,
                nonunit_numerator_checks=nonunit_numerators,
                arithmetic="integer coefficients reduced modulo the exact cyclotomic polynomial")

def leakage_and_W_stop():
    checks=0
    for c in [5,9,15,35,101]:
        for h in range(c):
            exact=F(c-h,c)
            assert exact==1-F(h,c)>0
            checks+=1
    qs=[q for q in range(3,52) if q%2]
    tests=hits=0
    for c,z1,z2 in product(range(1,13),range(-8,9),range(-8,9)):
        if (z1-1)%c==0 or (z1+1)%c==0:
            continue
        poly=z1*z2-1
        assert poly!=0
        contributing=[q for q in qs if poly%(c*q)==0]
        assert all(poly%q==0 for q in contributing)
        assert len(contributing)<=len(divisors(abs(poly)))
        tests+=1;hits+=len(contributing)
    assert F(-1,2)+F(11,12)+F(1,2)==F(11,12)
    assert F(-1,2)+F(11,12)+F(1,4)==F(2,3)>F(1,2)
    return dict(single_atom_leakage_tests=checks,W_only_tests=tests,W_only_hits=hits,
                W_only_first_coefficient=len(qs),W_only_mass=len(qs),
                all_blocks_exponent=str(F(11,12)),one_left_block_exponent=str(F(2,3)),
                scope="The t=0 concentration countermodel is not an original large-denominator closed-walk family.")

def main():
    manuscript=ROOT/"conductor_round31.md"
    digest=sha256(manuscript.read_bytes()).hexdigest()
    assert digest==EXPECTED_MANUSCRIPT_SHA256,("manuscript_changed",digest)
    prior=ROOT/"prior_round30/conductor_round30.md"
    assert sha256(prior.read_bytes()).hexdigest()==PRIOR_SHA256
    out=dict(round=31,status="PASS",manuscript_sha256=digest,prior_sha256=PRIOR_SHA256,
             positive_aggregation=positive_aggregation(),
             unbalanced_optimization=unbalanced_optimization(),
             exact_completion=completion_identity(),leakage_and_W_stop=leakage_and_W_stop(),
             goldbach_proved=False,asymptotic_claims_proved_by_finite_tests=False,
             external_theorems_reproved=False,lean_kernel_run=False)
    target=ROOT/"conductor_round31_certificate.json"
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(out,ensure_ascii=False))

if __name__=="__main__":
    main()
