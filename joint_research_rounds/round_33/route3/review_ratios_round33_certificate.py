#!/usr/bin/env python3
"""Independent R33 Ratios review: generate the fiber by prime products.
The author enumerates/refactors all central m; this review instead generates
3*q and 3*r*s. The rational parameter enclosure is audited in the review text.
This finite certificate cannot establish an asymptotic or chi-activity claim.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/"route2"/"ratios_round33.md"
EXPECTED="7c460fe10d6e037ec300f913bcdeece06423f135c44d41c59d9b8203f149f9c2"
assert sha256(SOURCE.read_bytes()).hexdigest()==EXPECTED
author=json.loads(SOURCE.with_name("ratios_round33_certificate.json").read_text())
assert author["status"]=="PASS" and author["main_sha256"]==EXPECTED
assert author["original_parameters"]["strict_y_bounds"]==[136,137]
assert author["original_parameters"]["strict_delta_lower_bound"]==1

N=10**6
isprime=bytearray(b"\1")*(N+1)
isprime[:2]=b"\0\0"
for p in range(2,isqrt(N)+1):
    if isprime[p]:
        isprime[p*p:N+1:p]=b"\0"*((N-p*p)//p+1)
rough_primes=[p for p in range(137,N+1) if isprime[p]]
low=(8*N+26)//27
high=19*N//27
assert 3*137**3>high
points=[]
for q in rough_primes[bisect_left(rough_primes,(low+2)//3):bisect_right(rough_primes,high//3)]:
    m=3*q
    if isprime[N-m]:points.append((m,(q,)))
for r in rough_primes:
    if 3*r*r>high:break
    lo=max(r+1,(low+3*r-1)//(3*r))
    hi=high//(3*r)
    for s in rough_primes[bisect_left(rough_primes,lo):bisect_right(rough_primes,hi)]:
        m=3*r*s
        if isprime[N-m]:points.append((m,(r,s)))
assert len(set(m for m,_ in points))==len(points)
ranks=Counter(len(fs) for _,fs in points)
cells=Counter((int(283 in fs),int(349 in fs)) for _,fs in points)
assert ranks=={1:3058,2:1073} and len(points)==4131
assert [cells[key] for key in ((1,1),(1,0),(0,1),(0,0))]==[1,23,18,4089]
assert (296337,(98779,)) in points and (296301,(283,349)) in points

# These are bounds on the actual nonuniform weights after their common
# f_delta(3) factor, not a replacement by a uniform probability law.
A=12*F(136,137)**2
B=F(14)
det_lower=cells[(1,1)]*cells[(0,0)]*A*A-cells[(1,0)]*cells[(0,1)]*B*B
cov_lower=det_lower/(len(points)*B)**2
tv_lower=min(ranks.values())*A/(len(points)*B)
assert det_lower>0 and cov_lower>0 and tv_lower>F(1,5)
assert str(cov_lower)==author["actual_original_fiber"]["positive_covariance_lower"]
assert str(tv_lower)==author["actual_original_fiber"]["same_support_MCC_TV_lower"]

out={"status":"PASS","reviewed_main_sha256":EXPECTED,
     "method":"independent prime-product generation of 3q and 3rs, not author SPF enumeration",
     "original_parameter_enclosure":"rational series implementation audited in review; author enclosure hard-bound to main version",
     "fiber_size":len(points),"rank_counts":dict(sorted(ranks.items())),
     "cells_11_10_01_00":[cells[key] for key in ((1,1),(1,0),(0,1),(0,0))],
     "actual_weight_covariance_lower":str(cov_lower),
     "same_support_MCC_TV_lower":str(tv_lower),
     "actual_w_chi_positivity_assumed":False,
     "finite_data_proves_all_N_theorem":False,
     "ABS_proved":False,"Goldbach_proved":False}
(HERE/"review_ratios_round33_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"status":"PASS","fiber_size":len(points),
                  "reviewed_main_sha256":EXPECTED},ensure_ascii=False))
