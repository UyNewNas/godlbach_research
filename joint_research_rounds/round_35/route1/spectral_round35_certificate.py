#!/usr/bin/env python3
"""Exact finite diagnostics for spectral R35; no asymptotic proof is inferred."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def conv(a, b, p):
    c = Counter()
    for x, u in a.items():
        for y, v in b.items():
            c[(x*y) % p] += u*v
    return c

def power(a, k, p):
    c = Counter({1: 1})
    for _ in range(k):
        c = conv(c, a, p)
    return c

def norm_sq(a):
    return sum(v*v for v in a.values())

def moment(a, k, p):
    # Character orthogonality identifies E_chi |sum a(r) chi(r)|^(2k).
    return norm_sq(power(a, k, p))

def product_hist(labels, weights, k):
    out = Counter()
    for indices in product(range(len(labels)), repeat=k):
        a = w = 1
        for i in indices:
            a *= labels[i]
            w *= weights[i]
        out[a] += w
    return out

moment_cases = []
wrap_examples = {}
for p in (29, 43, 67, 101, 149):
    for labels in ([2, 3, 5], [3, 5, 7], [5, 7, 11], [2, 3, 5, 7]):
        labels = [q for q in labels if q < p]
        weights = [i + 1 for i in range(len(labels))]
        raw = product_hist(labels, weights, 4)
        max_coeff = 24*max(weights)**4
        assert max(raw.values()) <= max_coeff
        D = Counter(dict(zip(labels, weights)))
        residue = Counter()
        for a, w in raw.items():
            residue[a % p] += w
        exact = moment(D, 4, p)
        assert exact == norm_sq(residue)
        bound = sum(raw.values())*max_coeff*(1+max(labels)**4//p)
        assert exact <= bound
        positive_wrap = next(((a, b) for a in raw for b in raw
                              if a != b and (a-b) % p == 0), None)
        if positive_wrap and "ordinary" not in wrap_examples:
            wrap_examples["ordinary"] = dict(p=p, A=positive_wrap[0], B=positive_wrap[1])

        raw_p = product_hist(labels, [1]*len(labels), 4)
        P = Counter(q*q % p for q in labels)
        residue_p = Counter()
        for a, w in raw_p.items():
            residue_p[a*a % p] += w
        exact_p = moment(P, 4, p)
        assert exact_p == norm_sq(residue_p)
        for a in raw_p:
            for b in raw_p:
                assert ((a*a-b*b) % p == 0) == (((a-b) % p == 0) or ((a+b) % p == 0))
        bound_p = sum(raw_p.values())*24*2*(1+max(labels)**4//p)
        assert exact_p <= bound_p
        negative_wrap = next(((a,b) for a in raw_p for b in raw_p
                              if (a+b) % p == 0 and (a-b) % p != 0), None)
        if negative_wrap and "square_minus" not in wrap_examples:
            wrap_examples["square_minus"] = dict(p=p, A=negative_wrap[0], B=negative_wrap[1])
        moment_cases.append(dict(p=p, labels=labels, D8=exact, D8_bound=bound,
                                 P8=exact_p, P8_bound=bound_p))
assert len(wrap_examples) == 2

variance_cases = []
for p in (29, 43, 67, 101):
    for L in (2, 4, 6):
        D = Counter({2: 1, 3: 2, 5: 3})
        P = Counter(q*q % p for q in (2, 3, 5))
        M = Counter({1: 1, 2: 1, 3: 1})
        Hweight = Counter()
        for h in range(-L, L+1):
            if h % p:
                Hweight[h % p] += L+1-abs(h)
        Cdp = conv(D, P, p)
        Cden = conv(Cdp, M, p)
        rows = Counter()
        for a, wa in Cden.items():
            for h, wh in Hweight.items():
                rows[h*pow(a, -1, p) % p] += wa*wh
        row_sum = sum(rows.values())
        mass = sum(D.values())*sum(P.values())*sum(M.values())*sum(Hweight.values())
        assert row_sum == mass
        mean = F(mass, p-1)
        variance = sum((F(rows[r])-mean)**2 for r in range(1, p))
        assert variance == norm_sq(rows)-F(mass*mass, p-1)
        assert variance >= 0

        # H is real, so replacing by its inverse in convolution preserves
        # character absolute values and hence all mixed even moments.
        Hinv = Counter({pow(h, -1, p): w for h, w in Hweight.items()})
        full_mix = norm_sq(conv(Cdp, Hinv, p))
        d8 = moment(D, 4, p)
        p8 = moment(P, 4, p)
        h4 = moment(Hinv, 2, p)
        assert full_mix**4 <= d8*p8*h4*h4
        # The M factor can be bounded in L-infinity by its total mass.
        assert norm_sq(rows) <= sum(M.values())**2 * full_mix
        variance_cases.append(dict(p=p,L=L,mean=str(mean),variance=str(variance),
                                   mixed_second=full_mix,
                                   holder_fourth_lhs=full_mix**4,
                                   holder_fourth_rhs=d8*p8*h4*h4))

# Sparse low-mode bound for the same original Z; arbitrary fixed hard masks.
lowmode_cases = []
for Fvals in ([F(1),F(2),F(3)], [F(1,7),F(11,3),F(5),F(9)],
              [F(9,2),F(2,3),F(7,5),F(1),F(12)]):
    Z = sum(1/x for x in Fvals)
    for keep in range(1, len(Fvals)):
        I = list(range(keep))
        J = list(range(len(Fvals)))
        for seed in range(4):
            exact = F(0)
            for r in I:
                for s in J:
                    mask = ((r+2*s+seed)%3 != 0)
                    t = Fvals[r]*F((r+seed)%3-1,2)
                    m = Fvals[s]*F((s+1+seed)%3-1,2)
                    exact += F(mask)*t*m/(Z*Fvals[r]*Fvals[s])
            assert abs(exact) <= F(len(I)*len(J), 1)/Z
            lowmode_cases.append(dict(rows=len(Fvals),I=keep,seed=seed,Z=str(Z),value=str(exact)))

beta_new = F(41,200)
beta_old = F(49,200)
row_new = F(13,20)-2*beta_new
price_new = F(27,20)+row_new
assert row_new == F(6,25)
assert price_new == F(159,100)
assert F(8,5)-price_new == F(1,100)
assert F(763,480) < price_new
assert F(13,80) < F(1,5) < beta_new < beta_old < F(1,4)
assert 2-2*F(1,5) == F(8,5)
assert F(39,40)-3*beta_new == F(9,25)
assert F(27,20)+F(39,40)-3*beta_new == F(171,100)
beta_cond = F(3,50)
assert F(3,10)-beta_cond == F(6,25)
assert F(33,20)-beta_cond == F(159,100)
assert beta_cond > F(1,20)
assert beta_new < F(13,60)
assert 3*F(7,40) < F(13,20)

# Hard-mask positivity: all four cross determinants are large, the diagonal is zero.
p = 101
alpha = [(26,26),(51,-50)]  # (D,h), D=2*13,3*17, row 1
beta = [(35,-31),(77,53)]   # D=5*7,7*11, row 2
assert all(h*pow(d,-1,p)%p == 1 for d,h in alpha)
assert all(h*pow(d,-1,p)%p == 2 for d,h in beta)
cross = [h*dd-hh*d for d,h in alpha for dd,hh in beta]
assert min(map(abs,cross)) > p
assert all(prime(d) for d in (2,3,5,7,13,17,11))
# Uniform F=1 gives Q=[[1/2,-1/2],[-1/2,1/2]].
# Off-diagonal hard mask has determinant -1/4 and forms of both signs.
assert F(0)*F(0)-F(-1,2)**2 == F(-1,4)

main_path = HERE/"spectral_round35.md"
out = {
    "round":35,
    "status":"FINITE_CHECKS_PASS_NOT_GOLDBACH_PROOF",
    "main_sha256":hashlib.sha256(main_path.read_bytes()).hexdigest(),
    "parent_commit":"ec256c41eb9e0136901d3029aa2e7b66d47bccbe",
    "checks":{"wrapped_eighth_moments":len(moment_cases),
              "factorized_variance_and_holder":len(variance_cases),
              "same_Z_lowmode":len(lowmode_cases),
              "hard_mask_psd_obstruction":1},
    "wrap_examples":wrap_examples,
    "unconditional":{"beta":str(beta_new),"bad_row_exponent":str(row_new),
                     "hard_price_exponent":str(price_new),"margin":str(F(8,5)-price_new)},
    "conditional_only":{"supplier":"Dirichlet_GRH_and_Szabo_Theorem_3",
                        "beta":str(beta_cond),"price":"159/100",
                        "not_counted_in_unconditional_result":True},
    "hard_mask_example":{"p":p,"alpha_D_h":alpha,"beta_D_h":beta,
                         "cross_determinants":cross,"masked_determinant":"-1/4"},
    "moment_cases":moment_cases,
    "variance_cases":variance_cases,
    "lowmode_cases":lowmode_cases,
    "boundary":"Exact finite identities and inequalities only. General estimates are proved in the manuscript; no Lean or infinite-parameter theorem was machine-verified."
}
out_path=HERE/"spectral_round35_certificate.json"
out_path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"status":out["status"],"checks":out["checks"],
                  "main_sha256":out["main_sha256"]},ensure_ascii=False))

