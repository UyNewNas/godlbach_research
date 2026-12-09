#!/usr/bin/env python3
"""Independent finite algebra audit of ../route2/ratios_round26.md."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
import json
import random

HERE=Path(__file__).resolve().parent
TARGET=HERE.parent/"route2"/"ratios_round26.md"
EXPECTED="80a57e05f83ec80fee1c1d25deb4767cded01bb50a2432fc8ff23663d97205d3"


def prod(xs):
    result=1
    for x in xs:
        result*=x
    return result


def bernoulli(qs):
    return {bits:prod(q if b else 1-q for q,b in zip(qs,bits))
            for bits in product([0,1],repeat=len(qs))}


def tv(p,q):
    return sum(abs(p.get(x,0)-q.get(x,0)) for x in set(p)|set(q))/2


def condition(p,event):
    mass=sum(p[x] for x in event)
    assert mass>0
    return {x:p[x]/mass for x in event}


def main():
    digest=sha256(TARGET.read_bytes()).hexdigest()
    assert digest==EXPECTED, "Re-review changed manuscript before updating expected hash."
    qs=[F(3,5),F(2,3),F(4,7),F(5,8)]
    q=bernoulli(qs)
    atom=(0,0,0,0)
    eps=F(1,13)
    p={x:(1-eps)*mass+eps*(x==atom) for x,mass in q.items()}
    h=F(11,27)
    l1_checks=0
    for k in range(1,5):
        event={x for x in q if sum(x)>=k}
        pq=sum(q[x] for x in event)
        if pq<F(1,2):
            continue
        rq=1-pq
        w={x:F(x in event)/pq for x in q}
        assert sum(q[x]*abs(w[x]-1) for x in q)==2*rq
        actual_l1=h*sum(p[x]*abs(w[x]-1) for x in p)
        assert abs(actual_l1-2*h*rq)<=2*h*tv(p,q)
        for shift in range(7):
            j={x:F((sum((i+2)*b for i,b in enumerate(x))+shift)%9-4,4)
               for x in p}
            error=h*sum(p[x]*j[x]*(w[x]-1) for x in p)
            assert abs(error)<=actual_l1
            l1_checks+=1

    rng=random.Random(262603)
    conditioning_checks=0
    for _ in range(250):
        aa=[rng.randint(1,40) for _ in range(8)]
        bb=[rng.randint(1,40) for _ in range(8)]
        pp={i:F(a,sum(aa)) for i,a in enumerate(aa)}
        qq={i:F(b,sum(bb)) for i,b in enumerate(bb)}
        event={i for i in range(8) if rng.getrandbits(1)}
        if not event:
            event={0}
        qe=sum(qq[x] for x in event)
        assert tv(condition(pp,event),condition(qq,event))<=2*tv(pp,qq)/qe
        conditioning_checks+=1

    primes=[3,5,7,11,13]
    local_weight={p:F(p,p+1) for p in primes}
    factor_checks=0
    pq=F(3,5)
    for bits in product([0,1],repeat=5):
        factors=[p for p,b in zip(primes,bits) if b]
        active=[p for p,b in zip(primes[:4],bits[:4]) if b]
        n=len(active)
        m=prod(factors)
        # External weights intentionally do not factor through selected a and b.
        external=F(m%13,13)*F((100001-m)%17,17)
        f_m=prod(local_weight[p] for p in factors)
        for k in range(1,7):
            lhs=external*((-1)**len(factors))*f_m*F(n>=k)/pq
            rhs=F()
            if n>=k:
                for selected in combinations(active,k):
                    remaining=[p for p in factors if p not in selected]
                    fa=prod(local_weight[p] for p in selected)
                    fb=prod(local_weight[p] for p in remaining)
                    rhs+=external*((-1)**k)/pq*fa*((-1)**len(remaining))*fb/comb(n,k)
            assert lhs==rhs
            factor_checks+=1

    beta_checks=0
    for n in range(1,10):
        for k in range(1,n+1):
            for j in range(6):
                exact=F(k*comb(n,k))*sum(
                    F((-1)**r*comb(n-k,r),k+j+r) for r in range(n-k+1))
                expected=F(prod(range(k,k+j)),prod(range(n+1,n+j+1)))
                assert exact==expected
                beta_checks+=1

    subset_checks=0
    for n in range(1,7):
        for k in range(1,n+1):
            counts={a:0 for a in combinations(range(n),k)}
            for order in permutations(range(n)):
                counts[tuple(sorted(order[:k]))]+=1
            assert set(counts.values())=={factorial(k)*factorial(n-k)}
            subset_checks+=1

    lam=F(7,3)
    density_checks=0
    for k in range(1,9):
        for r in range(8):
            n=k+r
            for j in range(r+1):
                # Coefficient of z^(K-1+j) after Poisson mass * Beta density * dz/lambda.
                lhs=lam**n/F(factorial(n))*k*comb(n,k)* \
                    F((-1)**j*comb(r,j),1)/lam**(k+j)
                rhs=F((-1)**j*comb(r,j),factorial(k-1)*factorial(r))*lam**(r-j)
                assert lhs==rhs
                density_checks+=1

    drift_checks=0
    for i,qi in enumerate(qs):
        groups={}
        for bits,prob in q.items():
            key=(bits[:i]+bits[i+1:],(-1)**sum(bits))
            groups.setdefault(key,[]).append((bits[i],prob))
        drift=F()
        for entries in groups.values():
            assert len({b for b,_ in entries})==1
            mass=sum(prob for _,prob in entries)
            conditional=sum((b-qi)*prob for b,prob in entries)/mass
            drift+=mass*abs(conditional)
        assert drift==2*qi*(1-qi)
        drift_checks+=1
    assert sum(prob*((-1)**sum(bits))**2 for bits,prob in q.items())==1

    report={
        "status":"PASS: independent finite algebra checks; analytic audit in review_ratios_round26.md",
        "target":"../route2/ratios_round26.md",
        "target_sha256":digest,
        "l1_and_external_signed_weight_checks":l1_checks,
        "conditional_tv_rational_checks":conditioning_checks,
        "exact_factor_reconstruction_checks":factor_checks,
        "beta_moment_checks":beta_checks,
        "uniform_selected_subset_counts":subset_checks,
        "poisson_beta_density_coefficient_checks":density_checks,
        "conditional_drift_countermodel_checks":drift_checks,
        "remaining_gap":"Original rough-factor/kappa conditional covariance (26.R22) is not supplied.",
        "scope":"Retains R24 uniform small-factor input; not a re-proof of all prior number theory or Goldbach."
    }
    (HERE/"review_ratios_round26_certificate.json").write_text(
        json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__=="__main__":
    main()
