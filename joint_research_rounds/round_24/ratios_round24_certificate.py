#!/usr/bin/env python3
"""Finite exact checks for R24 Ratios. Not a Goldbach/asymptotic proof."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import math


def prod(xs):
    out = F(1)
    for x in xs:
        out *= x
    return out


def g(k):
    return F(0) if k == 0 else F(k, 2 ** (k - 1))


def main():
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    cases = []
    total_states = 0
    planting_checks = 0
    for excluded in ((), (3,), (3, 7)):
        ps = tuple(p for p in primes if p not in excluded)
        # Positive exponent 1 or 2 makes every local f exactly rational.
        for delta in (1, 2):
            fs = {p: 1 - F(1, p**delta) for p in ps}
            c0 = {p: F(p-2, p-1) for p in ps}
            al = {p: fs[p] * F(p-1, p*(p-2)) for p in ps}
            qs = {p: al[p] / (1+al[p]) for p in ps}
            zn = prod(c0[p]*(1+al[p]) for p in ps)
            states = []
            for bits in product((0, 1), repeat=len(ps)):
                chosen = frozenset(p for p, bit in zip(ps, bits) if bit)
                weighted = prod(fs[p]/p if bit else c0[p]
                                for p, bit in zip(ps, bits))
                prob = prod(qs[p] if bit else 1-qs[p]
                            for p, bit in zip(ps, bits))
                assert weighted == zn*prob
                states.append((chosen, prob))
            assert sum(prob for _, prob in states) == 1
            # Four disjoint blocks, two independent groups of two blocks.
            blocks = tuple(tuple(ps[i::4]) for i in range(4))
            assert all(blocks)
            means = []
            for block in blocks:
                direct = sum(prob*g(len(chosen.intersection(block)))
                             for chosen, prob in states)
                formula = prod(1-qs[p]/2 for p in block) * sum(
                    qs[p]/(1-qs[p]/2) for p in block)
                assert direct == formula and direct > 0
                means.append(direct)
            ews = [F(0), F(0)]
            variances = [F(0), F(0)]
            cross = F(0)
            average_variance = F(0)
            for chosen, prob in states:
                ws = [prod(g(len(chosen.intersection(blocks[i])))/means[i]
                           for i in range(j*2, (j+1)*2)) for j in range(2)]
                for j in range(2):
                    ews[j] += prob*ws[j]
                    variances[j] += prob*(ws[j]-1)**2
                cross += prob*ws[0]*ws[1]
                average_variance += prob*((ws[0]+ws[1])/2-1)**2
                mu_m = F((-1)**len(chosen))
                f_m = prod(fs[p] for p in chosen)
                for j in range(2):
                    group = blocks[j*2:(j+1)*2]
                    options = [tuple(chosen.intersection(block)) for block in group]
                    expansion = F(0)
                    for selected in product(*options):
                        a = frozenset(selected)
                        assert len(a) == 2
                        b = chosen.difference(a)
                        expansion += (prod(fs[p] for p in a)
                                      * (-1)**len(b) * prod(fs[p] for p in b)
                                      * F(1, 2**sum(len(b.intersection(block))
                                                   for block in group)))
                    expansion *= F((-1)**2) / prod(means[j*2:(j+1)*2])
                    assert mu_m*f_m*ws[j] == expansion
                    planting_checks += 1
            assert ews == [1, 1]
            assert cross == 1
            assert average_variance == (variances[0]+variances[1])/4
            total_states += len(states)
            cases.append({"excluded_primes": excluded, "test_delta": delta,
                          "states": len(states), "mass_exact": str(zn),
                          "block_means_exact": list(map(str, means)),
                          "average_variance_exact": str(average_variance)})
    here = Path(__file__).resolve().parent
    manuscript = here / "ratios_round24.md"
    result = {
        "status": "PASS",
        "scope": "Finite exact product tilt, block means, independent-group variance, and selected-prime-factor identity only. No asymptotic or Goldbach claim.",
        "product_states_checked": total_states,
        "planting_identities_checked": planting_checks,
        "cases": cases,
        "manuscript_sha256": hashlib.sha256(manuscript.read_bytes()).hexdigest(),
    }
    target = here / "ratios_round24_certificate.json"
    target.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps({k: result[k] for k in ("status", "product_states_checked",
          "planting_identities_checked", "manuscript_sha256")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
