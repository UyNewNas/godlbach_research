#!/usr/bin/env python3
"""R33 exact certificate: original parameters and a true reflected-prime fiber.

This certificate does not establish the asymptotic ABS target. It uses the
actual N-dependent delta/y formulas for its principal finite instance.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE/"ratios_round33.md"
EXPECTED_SHA256="7c460fe10d6e037ec300f913bcdeece06423f135c44d41c59d9b8203f149f9c2"
OUT=HERE/"ratios_round33_certificate.json"
SCALE=10**24


def small_log(x,terms=48):
    assert 1 <= x <= 2
    z=(x-1)/(x+1)
    power=z
    total=F(0)
    for j in range(terms):
        total += 2*power/(2*j+1)
        power *= z*z
    tail=2*power/((2*terms+1)*(1-z*z))
    return total,total+tail


LOG2=small_log(F(2))


def rounded(lo,hi):
    return (F((lo*SCALE).numerator//(lo*SCALE).denominator,SCALE),
            F(-((-hi*SCALE).numerator//(-hi*SCALE).denominator),SCALE))


def log_interval(x):
    x=F(x)
    assert x>0
    if x<1:
        lo,hi=log_interval(1/x)
        return -hi,-lo
    k=0
    while x>=2:
        x/=2
        k+=1
    lo,hi=small_log(x)
    return rounded(lo+k*LOG2[0],hi+k*LOG2[1])


def original_parameter_bounds(N):
    L0,L1=log_interval(N)
    lL0=log_interval(L0)[0]
    lL1=log_interval(L1)[1]
    t0,t1=16*lL0,16*lL1
    lt0=log_interval(t0)[0]
    lt1=log_interval(t1)[1]
    delta0,delta1=t0/L1,t1/L0
    ly0,ly1=rounded(4*L0*lt0/t1,4*L1*lt1/t0)
    assert log_interval(136)[1] < ly0 <= ly1 < log_interval(137)[0]
    assert delta0>1
    la=log_interval(F(8*N,27))
    lb=log_interval(F(19*N,27))
    assert la[0]>12 and lb[1]<14
    return dict(N=N,log_y_rational_interval=[str(ly0),str(ly1)],
                delta_rational_interval=[str(x) for x in rounded(delta0,delta1)],
                strict_y_bounds=[136,137],
                strict_delta_lower_bound=1,
                reflected_prime_log_bounds=[12,14])


def spf_table(limit):
    a=list(range(limit+1))
    for p in range(2,isqrt(limit)+1):
        if a[p]==p:
            for n in range(p*p,limit+1,p):
                if a[n]==n:
                    a[n]=p
    return a


def squarefree_factors(n,spf):
    fs=[]
    while n>1:
        p=spf[n]
        n//=p
        if n%p==0:
            return None
        fs.append(p)
    return fs


def actual_fiber(N):
    spf=spf_table(N)
    cells=Counter()
    ranks=Counter()
    points=[]
    examples={}
    for m in range((8*N+26)//27,19*N//27+1):
        if gcd(m,N)>1 or spf[N-m]!=N-m:
            continue
        fs=squarefree_factors(m,spf)
        if fs is None or [q for q in fs if q<=136] != [3]:
            continue
        rough=[q for q in fs if q>136]
        assert len(rough) in (1,2)
        key=(int(283 in rough),int(349 in rough))
        cells[key]+=1
        ranks[len(rough)]+=1
        points.append((m,N-m,rough))
        examples.setdefault(key,dict(m=m,p=N-m,rough=rough))
    assert len(points)==4131
    assert ranks=={1:3058,2:1073}
    assert [cells[s] for s in ((1,1),(1,0),(0,1),(0,0))]==[1,23,18,4089]
    assert (296337,703663,[98779]) in points
    assert (296301,703699,[283,349]) in points
    assert 137**3 > F(19*N,27*3)

    # Common f_delta(3) cancels in every conditional probability.
    lower=12*F(136,137)**2
    upper=F(14)
    numerator=cells[(1,1)]*cells[(0,0)]*lower**2-cells[(1,0)]*cells[(0,1)]*upper**2
    assert numerator>0
    covariance_lower=numerator/(len(points)*upper)**2
    distance_lower=min(ranks.values())*lower/(len(points)*upper)
    assert distance_lower>F(1,5)
    return points,dict(total_points=len(points),small_prime_fiber=[3],
                       all_other_primes_at_most_131_absent=True,
                       ranks={str(k):v for k,v in sorted(ranks.items())},
                       cells={str(k):cells[k] for k in ((1,1),(1,0),(0,1),(0,0))},
                       examples={str(k):examples[k] for k in examples},
                       original_weight_after_common_factor_bounds=[str(lower),str(upper)],
                       positive_covariance_lower=str(covariance_lower),
                       original_covariance_is_positive=True,
                       same_support_MCC_TV_lower=str(distance_lower),
                       same_support_MCC_TV_strictly_greater_than_one_fifth=True,
                       original_w_chi_activity_assumed=False)


def original_log_label_checks(N,points):
    lb0,lb1=log_interval(F(19*N,27))
    eps0=log_interval(F(19,8))[0]/lb1
    lc0,lc1=log_interval(3)
    rho0,rho1=1-lc1/lb0,1-lc0/lb1
    selected=[p for p in points if len(p[2])==2][::71]
    checks=0
    for m,p,rough in selected:
        assert m==3*rough[0]*rough[1]
        lm0,lm1=log_interval(m)
        lr0,lr1=log_interval(rough[0])
        ls0,ls1=log_interval(rough[1])
        theta0,theta1=(lr0+ls0)/lm1,(lr1+ls1)/lm0
        assert rho0-theta1>=0
        assert rho1-theta0<=eps0
        checks+=1
    return dict(original_source_pair_log_label_cases=checks,
                log_intervals_are_rational_and_outward=True)


def pair_coefficient_checks():
    # Formal independent log labels; no numerical prime-log approximation.
    count=0
    for k in range(2,15):
        pairs=list(combinations(range(k),2))
        j=F(k*(k+1),2)
        for mask in (pairs,pairs[::2],pairs[1::3]):
            coeff=[0]*k
            for i,r in mask:
                coeff[i]+=1
                coeff[r]+=1
            assert all(c<=k-1 for c in coeff)
            if mask==pairs:
                assert coeff==[k-1]*k
                assert F(len(pairs),1)/j==F(k-1,k+1)
                assert F(k-1,1)/j==F(2*(k-1),k*(k+1))
            assert F(2*(k-1),k*(k+1))<=F(2,k)
            count+=1
    # This is the exact covariance identity used by the antichain theorem,
    # checked separately on a non-uniform mixed-rank antichain.
    sets=[frozenset((0,1)),frozenset((0,2)),frozenset((0,3)),frozenset((1,2,3))]
    mass=[F(1,5),F(1,4),F(7,20),F(1,5)]
    assert sum(mass)==1
    assert all(not (s<t or t<s) for i,s in enumerate(sets) for t in sets[i+1:])
    mean=sum(w*len(s) for w,s in zip(mass,sets))
    var=sum(w*(len(s)-mean)**2 for w,s in zip(mass,sets))
    covs=[]
    for i in range(4):
        ex=sum(w for w,s in zip(mass,sets) if i in s)
        ekx=sum(w*len(s) for w,s in zip(mass,sets) if i in s)
        covs.append(ekx-mean*ex)
    assert sum(covs)==var>0 and any(c>0 for c in covs)
    return dict(formal_log_coefficient_cases=count,
                mixed_rank_antichain_variance=str(var),
                rank_coordinate_covariances=[str(c) for c in covs],
                scope="formal multiplicity and covariance algebra, not the general theorem proof")


def main():
    digest=sha256(SOURCE.read_bytes()).hexdigest()
    assert digest==EXPECTED_SHA256,(digest,EXPECTED_SHA256)
    N=10**6
    report=dict(status="PASS",main_sha256=digest,
                scope="exact finite original-parameter fiber and necessary algebra; ABS remains open")
    report["original_parameters"]=original_parameter_bounds(N)
    points,report["actual_original_fiber"]=actual_fiber(N)
    report["original_log_labels"]=original_log_label_checks(N,points)
    report["pair_and_antichain_algebra"]=pair_coefficient_checks()
    report["all_N_claims_certified_by_finite_data"]=False
    report["original_chi_or_w_positivity_assumed"]=False
    report["ABS_proved"]=False
    OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(report,ensure_ascii=False))


if __name__=="__main__":
    main()

