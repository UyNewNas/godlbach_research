#!/usr/bin/env python3
"""Exact rational regression for R25 exponent gates and the E25 quotation.

This verifies finite arithmetic consequences only, not PNT, sieve inputs,
Hölder in all dimensions, or the Goldbach conjecture.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def pos(x):
    return max(F(0),x)


def gate(k,l,u,v,g):
    return (g+g/(2*k*l)+(1-F(1,2*l))*u+(1-F(1,2*k))*v
            +(pos(k*u-g)+pos(l*v-g))/(2*k*l)+pos(1-u-v-g)/2)


def main():
    bad=[tuple(map(F,t)) for t in product(['.28','.285'],['.29','.295'],['.51','.55'])]
    checks=0
    for u,v,g in bad:
        best=g+u+F(3,4)*v
        assert best>=F(403,400)
        for k,l in product(range(1,33),repeat=2):
            val=gate(k,l,u,v,g)
            assert val>=best
            if k==2 and l==1:
                assert val==best
            checks+=1
    u0,u1,v0,v1=map(F,['.258','.260','.297','.299'])
    p0,p1,r0,r1=map(F,['.18','.182','.33','.332'])
    rho,eta=F(3,4000),F(1,4000)
    new_exp=[]
    old_exp=[]
    K_exp=[]
    for u,v,p,r in product([u0,u1],[v0,v1],[p0,p1],[r0,r1]):
        g=p+r
        assert u<v<r and p<u
        assert 1-u-v>r
        assert u+v>(1-p)/2
        assert 1-u-v>(1-p)/2
        assert 1-u-v<F('.4935')
        assert u+v+g>1
        assert 2*u>g and 2*v>g
        old_exp.append(gate(2,2,u,v,g))
        new_exp.append(gate(2,1,u,v,g)+2*rho+eta/2)
        K_exp.append(u+v+g+2*rho-1+eta)
    assert min(old_exp)==F(801,800)
    assert max(new_exp)==F(7999,8000)
    assert max(K_exp)==F(299,4000)<p0
    log_prod=(u1-u0)/u0*(v1-v0)/v0*(p1-p0)/p0*(r1-r0)/r0
    explicit_crude=log_prod/rho
    explicit_upper=(1/rho-F(200,89))*log_prod
    upper=(F(8000,7)-F(200,89))*log_prod
    lower_abs=log_prod/(1-u1-v1)
    price=F('.00000401')
    budget=F('.000195345')-price
    assert log_prod==F(1,284474025)
    assert explicit_crude==F(160,34136883)<F(".00000469")
    assert explicit_upper==F(14216,3038182587)<F(".00000469")
    assert upper==F(2584,644462973)<price
    assert lower_abs==F(40,5018121801)<price
    assert budget==F('.000191335')
    assert F(1000,441)<F(8000,7)-F(200,89)
    for m in range(2,34):
        rho_m=F(7,8000)*(1-F(1,m))
        eta_m=F(7,4000)-2*rho_m
        assert eta_m>0
        assert F(3993,4000)+2*rho_m+eta_m/2<1
        assert F('.073')+2*rho_m+eta_m<p0
    result={
        'status':'PASS',
        'finite_moment_corner_checks':checks,
        'all_integer_orders':'proved analytically in highmoment_audit.md; finite scan is regression only',
        'bad_box_best_gate_infimum':str(F(403,400)),
        'new_box_old_gate_infimum':str(min(old_exp)),
        'new_box_full_nonzero_gate_maximum':str(max(new_exp)),
        'new_box_K_exponent_maximum':str(max(K_exp)),
        'log_product_strict_upper':str(log_prod),
        'explicit_fixed_parameter_quotation_upper':str(explicit_upper),
        'optimized_positive_quotation_strict_upper':str(upper),
        'optimization_order':'fixed rho and eta, then limsup in N, then infimum over fixed rho; never N-dependent parameters',
        'negative_baseline_strict_upper':str(lower_abs),
        'chosen_quotation':str(price),
        'strict_price_margin':str(price-upper),
        'remaining_conditional_ledger_target':str(budget),
        'goldbach_proved':False,
        'scope':'exact rational exponents, source separation and quotation only'
    }
    Path(__file__).with_name('highmoment_audit_certificate.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
