#!/usr/bin/env python3
"""Independent exact normalization/wrap checks for spectral R35, not asymptotics."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json


def mul_conv(a, b, p):
    out = Counter()
    for x, ax in a.items():
        for y, by in b.items():
            out[(x*y) % p] += ax*by
    return out


def conv_power(a, k, p):
    out = Counter({1: 1})
    for _ in range(k):
        out = mul_conv(out, a, p)
    return out


def test(p, ds, ls, mmax):
    # Nonuniform finite positive h weights with both signs, all units.
    hb = Counter({1: 2, 2: 3, 7: 1, p-1: 2, p-2: 3, p-7: 1})
    dd = Counter(ds)
    pp = Counter()
    for l in ls:
        pp[l*l % p] += 1
    mm = Counter(range(1, mmax+1))
    row = Counter()
    for d, l, m in product(ds, ls, range(1,mmax+1)):
        den = d*l*l*m % p
        assert den != 0
        inv = pow(den,-1,p)
        for h, w in hb.items():
            row[h*inv % p] += w
    total = sum(row.values())
    mean = F(total,p-1)
    variance = sum((F(row.get(r,0))-mean)**2 for r in range(1,p))
    prod_group = mul_conv(mul_conv(mul_conv(dd,pp,p),mm,p),hb,p)
    all_character_second_moment = sum(v*v for v in prod_group.values())
    principal = F(total*total,p-1)
    assert variance == all_character_second_moment-principal
    d8 = sum(v*v for v in conv_power(dd,4,p).values())
    p8 = sum(v*v for v in conv_power(pp,4,p).values())
    h4 = sum(v*v for v in conv_power(hb,2,p).values())
    assert variance**4 <= mmax**8*d8*p8*h4**2
    # Separate integer-product grouping for P^4, with p-wrap and both signs present.
    integer_prod = Counter()
    for tup in product(ls,repeat=4):
        n = 1
        for l in tup:
            n *= l
        integer_prod[n] += 1
    assert max(integer_prod.values()) <= 24
    plus, minus, different_integer_plus = 0, 0, 0
    for a, ca in integer_prod.items():
        for b, cb in integer_prod.items():
            if (a-b)%p == 0:
                plus += ca*cb
                if a != b:
                    different_integer_plus += ca*cb
            if (a+b)%p == 0:
                minus += ca*cb
    assert p8 == plus+minus
    max_a = max(integer_prod)
    upper = 2*24*sum(integer_prod.values())*(1+max_a//p)
    assert p8 <= upper
    return {"p":p,"d_labels":ds,"square_prime_labels":ls,"mmax":mmax,
            "mean":str(mean),"exact_centered_variance":str(variance),
            "exact_principal_character_contribution":str(principal),
            "D8":d8,"P8":p8,"h4":h4,
            "positive_sign_collisions":plus,"negative_sign_collisions":minus,
            "genuine_wrap_collisions":different_integer_plus,
            "normalization_and_holder_integer_power":"PASS"}


def main():
    beta=F(41,200)
    assert F(13,20)-2*beta == F(6,25)
    assert 2-2*beta == F(159,100)
    assert F(8,5)-F(159,100) == F(1,100)
    assert F(159,100)>F(763,480)
    assert F(33,20)-F(3,50) == F(159,100)
    main_file=Path(__file__).parents[1]/"route1"/"spectral_round35.md"
    cases=[test(43,[3,5,7],[5,7,11,13],8),test(101,[5,7,11],[11,13,17,19],9)]
    assert any(c["genuine_wrap_collisions"] > 0 for c in cases)
    assert any(c["negative_sign_collisions"] > 0 for c in cases)
    out={"round":35,"reviewer_route":2,"reviewed_route":1,
         "reviewed_main_sha256":hashlib.sha256(main_file.read_bytes()).hexdigest(),
         "status":"PASS_FINITE_INDEPENDENT_CHECKS",
         "cases":cases,
         "exponents":{"beta":str(beta),"row_count":str(F(6,25)),
                      "hard_cost":str(F(159,100)),"strict_margin":str(F(1,100))},
         "limits":["Finite positive h weights are diagnostic, not the infinite Schwartz weight.",
                   "No actual-log weight or asymptotic estimate is proved by finite tests.",
                   "The GRH-dependent high-moment branch is not an unconditional result.",
                   "Historical source/ND/identity-part interfaces are inherited, not globally revalidated."]}
    dest=Path(__file__).with_suffix('.json')
    dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({"status":out["status"],"cases":len(out["cases"]),"output":dest.name}))


if __name__=='__main__':
    main()
