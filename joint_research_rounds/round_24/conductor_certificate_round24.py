#!/usr/bin/env python3
"""Exact finite checks for R24 conductor; no asymptotic theorem is computer-certified."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import math


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def dyadic_cover(left, right, size):
    assert size > 0 and size & (size - 1) == 0
    assert 0 <= left <= right <= size
    answer = []
    def visit(start, width):
        stop = start + width
        if stop <= left or right <= start:
            return
        if left <= start and stop <= right:
            answer.append((start, stop))
        else:
            assert width > 1
            visit(start, width // 2)
            visit(start + width // 2, width // 2)
    visit(0, size)
    return answer


def norm2(z):
    return z[0] * z[0] + z[1] * z[1]


def add(values):
    return (sum(v[0] for v in values), sum(v[1] for v in values))


def feature_checks():
    queries = levels = 0
    for length in (5, 9, 17, 25):
        coeffs = [((3*n*n+2*n+1) % 19 - 9,
                   (7*n*n+n+5) % 23 - 11) for n in range(length)]
        features = [[n % 7 for n in range(length)],
                    [(3*n+5) % 11 for n in range(length)],
                    [(n*n+2*n) % 13 for n in range(length)]]
        ranks = []
        sizes = []
        for values in features:
            ordered = {v:i for i,v in enumerate(sorted(set(values)))}
            ranks.append([ordered[v] for v in values])
            sizes.append(1 << (len(ordered)-1).bit_length())
        # Fixed multi-level cells partition the coefficient energy once.
        for widths in product(*(tuple(1 << k for k in range(s.bit_length()))
                                for s in sizes)):
            cells = defaultdict(list)
            for n in range(length):
                cells[tuple(ranks[j][n] // widths[j] for j in range(3))].append(n)
            assert sorted(n for cell in cells.values() for n in cell) == list(range(length))
            assert sum(sum(norm2(coeffs[n]) for n in cell)
                       for cell in cells.values()) == sum(map(norm2, coeffs))
            levels += 1
        # Fixed deterministic interval queries, including empty/full/tie cuts.
        for seed in range(1, 1001):
            bounds = []
            covers = []
            for j, size in enumerate(sizes):
                a = (seed*(2*j+3)+j) % (size+1)
                b = (seed*seed*(j+1)+5*j) % (size+1)
                lo, hi = sorted((a,b))
                bounds.append((lo,hi))
                cover = dyadic_cover(lo,hi,size)
                assert [k for a,b in cover for k in range(a,b)] == list(range(lo,hi))
                assert len(cover) <= 2 * size.bit_length()
                covers.append(cover)
            selected = [n for n in range(length)
                        if all(lo <= ranks[j][n] < hi
                               for j,(lo,hi) in enumerate(bounds))]
            blocks = []
            for box in product(*covers):
                cell = [n for n in range(length)
                        if all(lo <= ranks[j][n] < hi
                               for j,(lo,hi) in enumerate(box))]
                blocks.append(cell)
            assert sorted(n for cell in blocks for n in cell) == selected
            sums = [add([coeffs[n] for n in cell]) for cell in blocks]
            assert add(sums) == add([coeffs[n] for n in selected])
            assert norm2(add(sums)) <= len(sums) * sum(map(norm2,sums))
            queries += 1
    return {"arbitrary_feature_box_queries": queries,
            "multi_level_disjoint_energy_partitions": levels}


def interval(a, lo, hi, left_closed=False):
    return (a >= lo if left_closed else a > lo) and a <= hi


def geometric_source_checks():
    a0 = F(1,7)
    eps = F(1,10000)  # Models log_x(2), only for finite Boolean geometry checks.
    fixed = [a0] + list(map(F, [
        ".16",".168",".17",".172",".18",".199",".20",
        ".232",".234",".236",".24",".242",".245",".248",".249",
        ".25",".251",".252",".254",".255",".26",".28",".285",".29",
        ".295",".30",".33",".331",".335",".34",".345",".35",".40",
        ".41",".411",".4935",".498"
    ]))
    alphas = list(map(F, [".181",".185",".195",".199",".20"]))
    betas = list(map(F, [".331",".335",".345",".349",".35"]))
    checks2 = checks3 = 0
    all_masks = set()
    maximum_cut_counts = [0,0,0,0]
    for alpha,beta in product(alphas,betas):
        z = (1-alpha)/2
        assert beta < z
        values = sorted(set(fixed+[alpha,beta,z]))
        cut_lists = [
            set([beta,z,alpha]+list(map(F,[
                ".24",".245",".232",".234",".248",".249",".168",".172"]))),
            set([beta,z,alpha]+list(map(F,[
                ".16",".25",".255",".240",".242",".251",".252",".232",".236"]))),
            {beta,z},
            set([beta,z,alpha,F(".4935"),F(".498")]),
        ]
        maximum_cut_counts = [max(old,len(cuts))
                              for old,cuts in zip(maximum_cut_counts,cut_lists)]
        D = lambda s:s <= beta or s >= z
        for total in (F(1),F(1)-eps/2):
            for u in values:
                w = total-u
                if not u < w:
                    continue
                base = a0 <= u <= F(".498")
                gad = (beta < u < z) or (beta < w < z)
                window = interval(u,F(".4935"),F(".498")) or interval(w,F(".4935"),F(".498"))
                e17 = interval(u,F(".411"),F(".4935"))
                e2 = a0 <= u <= F(".17")
                raw = int(base and not gad and not window)-int(e17)-int(e2)
                assert raw in (0,1)
                active = u not in (alpha,beta) and w not in (alpha,beta)
                formula = interval(u,F(".17"),F(".411")) and D(u) and u not in (alpha,beta)
                assert int(raw and active) == int(formula)
                checks2 += 1
            for u,v in product(values,values):
                w = total-u-v
                if not a0 <= u < v < w:
                    continue
                b = u+v
                base = u <= F(".498")
                gad = any(beta < s < z for s in (u,v,w,b))
                window = any(interval(s,F(".4935"),F(".498")) for s in (u,v,w))
                c3 = v <= F(".16")
                c19 = (alpha <= F(".185") and beta <= F(".335") and
                       interval(u,F(".24"),F(".245")) and
                       interval(v,F(".25"),F(".255")))
                c20 = interval(u,F(".232"),F(".234")) and interval(v,F(".240"),F(".242"))
                c21 = interval(u,F(".248"),F(".249")) and interval(v,F(".251"),F(".252"))
                c23 = interval(u,F(".168"),F(".172")) and interval(v,F(".232"),F(".236")) and b >= z
                deleted = (c3,c19,c20,c21,c23)
                assert sum(deleted) <= 1
                raw = int(base and not gad and not window)-sum(deleted)
                assert raw in (0,1)
                active = all(s not in (alpha,beta) for s in (u,v,w))
                formula = (all(D(s) for s in (u,v,w,b)) and
                           not interval(w,F(".4935"),F(".498")) and
                           not any(deleted) and active)
                assert int(raw and active) == int(formula)
                assert v < F(3,7) and b < F(2,3)
                checks3 += 1
                all_masks.add(deleted)
    assert maximum_cut_counts == [11,12,2,5]
    cell_bound = math.prod(2*k+1 for k in maximum_cut_counts)
    assert cell_bound == 31625
    return {"two_prime_boolean_identity_cases":checks2,
            "three_prime_boolean_identity_cases":checks3,
            "maximum_axis_cut_counts":maximum_cut_counts,
            "disjoint_atomic_box_bound":cell_bound,
            "old_delete_overlap_max":1}


def exact_curve_checks():
    checks = 0
    for x,n,g,z in product((64,100,256,1024),range(1,41),(0,3,7,17),
                            (1,2,4,8,16,32,64,128)):
        column = list(range(z,2*z))
        upper = sum(n*m <= x for m in column)
        lower_raw = sum(2*n*m <= x or m <= g for m in column)
        lower = min(upper,lower_raw)
        prefix_difference = [int(j < upper)-int(j < lower)
                             for j in range(len(column))]
        direct = [int(x < 2*n*m <= 2*x and m > g) for m in column]
        assert prefix_difference == direct
        assert all(v in (0,1) for v in direct)
        checks += 1
    return {"exact_curved_sorted_row_prefix_cases":checks}


def character_correction_counts():
    checks = 0
    small_sets = [(),(2,),(3,),(5,),(2,3),(2,5),(3,5),(2,3,5)]
    for primes_e,ell in product(small_sets,(7,11,13)):
        e = math.prod(primes_e)
        phi_e = math.prod(p-1 for p in primes_e)
        phi_q = phi_e*(ell-1)
        count_missing = nonprincipal_missing = 0
        for powers in product(*(range(p-1) for p in primes_e),range(ell-1)):
            principal = all(a == 0 for a in powers)
            big_prime_in_conductor = powers[-1] != 0
            if not big_prime_in_conductor:
                count_missing += 1
                nonprincipal_missing += not principal
            # For an e-unit t divisible by ell, primitive and induced
            # characters differ only in the missing-ell case.
            primitive_is_zero = big_prime_in_conductor
            induced_is_zero = True
            assert (primitive_is_zero != induced_is_zero) == (powers[-1] == 0)
        assert count_missing == phi_e
        assert nonprincipal_missing+1 == phi_e
        assert F(nonprincipal_missing+1,phi_q) == F(1,ell-1)
        checks += 1
    return {"crt_character_conductor_count_families":checks}


def main():
    result = {
        "status":"PASS",
        "scope":"Finite exact arithmetic and Boolean geometry only; not a proof of analytic asymptotics.",
        "feature_maximal_checks":feature_checks(),
        "full_source_geometry":geometric_source_checks(),
        "exact_curve_checks":exact_curve_checks(),
        "nonunit_character_correction":character_correction_counts(),
    }
    phi_values = []
    for u,v,gamma in product((F(".28"),F(".285")),
                             (F(".29"),F(".295")),
                             (F(".51"),F(".55"))):
        assert 2*u > gamma and 2*v > gamma and u+v+gamma > 1
        psi = (F(9,8)*gamma+F(3,4)*(u+v)+
               (max(F(0),2*u-gamma)+max(F(0),2*v-gamma))/8+
               max(F(0),1-u-v-gamma)/2)
        assert psi == F(7,8)*gamma+u+v
        phi_values.append(psi)
    assert min(phi_values) == F(813,800)>1
    assert F(".42") > F(".41")
    assert F(".43") < F(".4935")
    assert F(".295") < F(".33")
    assert F(".57") > F(".41")
    bv_powers = [F(5,6),F(183,200),F(43,50)]
    assert all(v<1 for v in bv_powers)
    budget=F(".000195345")
    baseline_lower=F(5,12)*F(1,10)*F(2,35)
    assert baseline_lower==F(1,420)>12*budget
    result["exact_exponents_and_barriers"]={
        "large_conductor_fixed_powers":list(map(str,bv_powers)),
        "nonunit_correction_power_without_subpower":"41/50",
        "open_bad_box_minimum_zero_radius_power":str(min(phi_values)),
        "full_baseline_elementary_lower":str(baseline_lower),
        "unchanged_unproved_remaining_budget":str(budget),
        "baseline_lower_exceeds_twelve_budgets":True,
        "new_source_debit":0,
    }
    manuscript=HERE/"conductor_round24.md"
    result["manuscript_sha256"]=sha256(manuscript.read_bytes()).hexdigest()
    result["not_computer_certified"]=[
        "large sieve, SW, PNT, sieve fundamental lemma",
        "infinite-scale maximal distribution theorem",
        "joint positive lower approximation",
        "full Goldbach source or final budget",
    ]
    destination=HERE/"conductor_certificate_round24.json"
    destination.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()

