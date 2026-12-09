#!/usr/bin/env python3
"""Exact physical-endpoint shear, collision-cost and local-root diagnostics.
The finite arithmetic examples are not claimed to meet the original large-N fine boxes.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import ceil, floor, gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "prior_round31" / "route3" / "quaternion_round31.md"
if not PRIOR.exists():
    PRIOR = HERE.parents[1] / "round31" / "route3" / "quaternion_round31.md"
PRIOR_SHA = "062d1f0bd32d54a384dde210c9515722861be2cae9753cd7c389693cd6ee49fd"
assert PRIOR.exists() and sha256(PRIOR.read_bytes()).hexdigest() == PRIOR_SHA


def factors(n):
    assert n >= 1
    out, q = [], 2
    while q*q <= n:
        while n % q == 0:
            out.append(q)
            n //= q
        q += 1
    if n > 1:
        out.append(n)
    return out


def prime(n):
    return n >= 2 and all(n % j for j in range(2,isqrt(n)+1))


def sf(n):
    fs = factors(n)
    return len(fs) == len(set(fs))


def log_interval(x, count=40):
    x, k = F(x), 0
    while x >= 2:
        x /= 2
        k += 1
    assert 1 <= x < 2
    def reduced(v):
        z = (v-1)/(v+1)
        lower = 2*sum((z**(2*j+1)/(2*j+1) for j in range(count)),F(0))
        tail = 2*z**(2*count+1)/((2*count+1)*(1-z*z))
        return lower, lower+tail
    l2,u2 = reduced(F(2))
    lx,ux = reduced(x)
    return k*l2+lx, k*u2+ux


def interval_integers(lo, hi, lower_closed=True, upper_closed=True):
    lo,hi = F(lo),F(hi)
    L,H = ceil(lo),floor(hi)
    if not lower_closed and lo.denominator == 1:
        L += 1
    if not upper_closed and hi.denominator == 1:
        H -= 1
    return list(range(L,H+1))


def shear(A,B,p,s,h):
    return p+2*B*h, s-2*A*h


def roots(A,B,p,s,ell):
    assert prime(ell)
    return [h for h in range(ell) if ((p+2*B*h)*(s-2*A*h)) % ell == 0]


A,B,s = 101,103*2221,2011
assert (A,B) == (101,228763)
assert all(prime(w) for w in (101,103,2221,s))
cases = [
    (828806220,3651127,3193601,True),
    (828497160,3648067,3190541,False),
]
records, root_records = [], []
small_primes = [q for q in range(2,114) if prime(q)]
tested_primes = small_primes+[2221]
for N,p,pnew,valid in cases:
    assert A*p+B*s == N and gcd(A*p,B*s) == 1
    assert prime(p) and sf(A*p) and sf(B*s)
    pp,ss = shear(A,B,p,s,-1)
    assert (pp,ss) == (pnew,2213)
    assert A*pp+B*ss == N
    assert A*pp-A*p == -2*A*B == -46210126
    assert prime(ss) and prime(pp) is valid
    if not valid:
        assert factors(pp) == [1493,2137]
    for pt,st in ((p,s),(pp,ss)):
        assert N <= 3*A*pt and 2*A*pt < N
        assert gcd(A*pt,B*st) == 1 and sf(A*pt) and sf(B*st)
        assert min(factors(pt)) > 101 and st > 101
    _,ux = log_interval(F(2*N,3))
    l101,_ = log_interval(F(101))
    assert ux < l101*l101  # exact proof exp(sqrt(log(2N/3))) < 101
    assert gcd(N,A*B) == gcd(A,B) == 1
    local = []
    for ell in tested_primes:
        rr = roots(A,B,p,s,ell)
        expected = 0 if ell == 2 else 1 if A*B*N % ell == 0 else 2
        assert len(rr) == expected
        local.append({"prime":ell,"root_count":len(rr),"divides_ABN":A*B*N%ell==0})
    # A finite partial product checks the coefficient 4 and all tested Euler factors.
    prod_actual, prod_formula = F(1), F(4)
    for ell in tested_primes:
        nu = len(roots(A,B,p,s,ell))
        prod_actual *= F(ell*(ell-nu),(ell-1)**2)
        if ell > 2:
            prod_formula *= F(ell*(ell-2),(ell-1)**2)
            if A*B*N % ell == 0:
                prod_formula *= F(ell-1,ell-2)
    assert prod_actual == prod_formula > 0
    records.append({"N":N,"A":A,"B":B,"p":p,"s":s,"h":-1,
                    "new_p":pp,"new_s":ss,"physical_change":-2*A*B,
                    "both_moving_primes":valid,"first_target_factors":factors(pp),
                    "half_central_primitive_squarefree":True,"Y_less_than_101_exact":True})
    root_records.append({"N":N,"local_checks":local,
                         "partial_singular_product":str(prod_actual)})

# Exact diagnostic windows. Closed endpoints retain h=-1,0. Removing the lower
# first-factor endpoint removes h=-1. These are diagnostic windows, not old boxes.
N,p = cases[0][0],cases[0][1]
pnew,snew = shear(A,B,p,s,-1)
hp = interval_integers(F(pnew-p,2*B),F(p-p,2*B))
hs = interval_integers(F(s-snew,2*A),F(s-s,2*A))
hu = interval_integers(F(F(N,3)-A*p,2*A*B),F(F(N,2)-A*p,2*A*B),True,False)
allowed = sorted(set(hp)&set(hs)&set(hu))
assert allowed == [-1,0]
hp_open = interval_integers(F(pnew-p,2*B),0,False,True)
assert sorted(set(hp_open)&set(hs)&set(hu)) == [0]
assert F(p-pnew,2*B) == F(snew-s,2*A) == 1
assert len(allowed) <= 1+min(F(p-pnew,2*B),F(snew-s,2*A),F(N,12*A*B))

# Independently exercise each of the three collision mechanisms. These small
# cases test the algebraic bound only; they are not rough/fine-box source points.
collision_specs = [(3,5,13,7,-1,"first square"),
                   (3,5,7,11,1,"second square"),
                   (3,5,11,43,2,"common moving prime")]
collision_results = []
for aa,bb,pp,ss,h0,kind in collision_specs:
    assert sf(aa) and sf(bb) and gcd(aa*pp,bb*ss) == 1
    assert sf(aa*pp) and sf(bb*ss) and prime(pp) and prime(ss)
    bound = len(set(factors(aa)))+len(set(factors(bb)))+1
    exceptional = set()
    for ell in set(factors(aa)):
        z = F(ell-pp,2*bb)
        if z.denominator == 1:
            exceptional.add(int(z))
    for ell in set(factors(bb)):
        z = F(ss-ell,2*aa)
        if z.denominator == 1:
            exceptional.add(int(z))
    z = F(ss-pp,2*(aa+bb))
    if z.denominator == 1:
        exceptional.add(int(z))
    assert len(exceptional) <= bound
    actual = []
    for h in range(-50,51):
        x,y = shear(aa,bb,pp,ss,h)
        if not(prime(x) and prime(y)):
            continue
        assert gcd(x,bb) == gcd(y,aa) == 1
        bad = not(sf(aa*x) and sf(bb*y) and gcd(aa*x,bb*y)==1)
        assert bad == (h in exceptional)
        if bad:
            actual.append(h)
    assert h0 in actual
    x,y = shear(aa,bb,pp,ss,h0)
    if kind == "first square":
        assert x == aa and not sf(aa*x)
    elif kind == "second square":
        assert y == bb and not sf(bb*y)
    else:
        assert x == y and gcd(aa*x,bb*y)>1
    collision_results.append({"A":aa,"B":bb,"p":pp,"s":ss,"mechanism":kind,
                              "exceptional_integer_parameters":sorted(exceptional),
                              "observed_prime_pair_collisions":actual,"bound":bound})

# The matching obstruction is a logical counting statement, not an arithmetic
# construction of all flag patterns as primes.
matching = []
for K in range(1,6):
    max_without_pair = 0
    for flags in product((0,1),repeat=2*K):
        has_pair = any(flags[2*i] and flags[2*i+1] for i in range(K))
        if not has_pair:
            max_without_pair = max(max_without_pair,sum(flags))
        if sum(flags)>K:
            assert has_pair
    assert max_without_pair == K
    matching.append({"prescribed_pairs":K,"largest_no_pair_selection":max_without_pair})

out = {
 "status":"PASS","round":32,"branch":"quaternion physical shear",
 "main_report_sha256":sha256((HERE/"quaternion_round32.md").read_bytes()).hexdigest(),
 "prior_report_sha256":PRIOR_SHA,
 "finite_examples_in_original_asymptotic_fine_windows":False,
 "Goldbach_proved":False,"original_joint_mass_lower_bound_proved":False,
 "physical_shear_examples":records,"local_root_and_partial_product_checks":root_records,
 "diagnostic_window":{"closed_candidates":allowed,"open_lower_candidates":[0]},
 "collision_cost_checks":collision_results,"matching_logical_checks":matching,
 "matching_flags_are_not_claimed_arithmetic_prime_patterns":True,
}
(HERE/"quaternion_round32_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":out["status"],"shear_examples":len(records),
                  "root_checks":len(cases)*len(tested_primes),
                  "collision_mechanisms":len(collision_results),
                  "main_report_sha256":out["main_report_sha256"]},ensure_ascii=False))
