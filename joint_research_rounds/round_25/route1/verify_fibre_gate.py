#!/usr/bin/env python3
"""Finite regression for the prime-tag fibre gate, not a Goldbach test.

No third-party dependencies. All predicates use exact integer arithmetic.
"""
from fractions import Fraction
from math import gcd
import json
from pathlib import Path


def main():
    stats = {"unimodular_frames": 0, "algebra_checks": 0,
             "prime_tag_fibres": 0, "nonempty_unit_fibres": 0,
             "degenerate_tag_instances": 0, "singleton_checks": 0}
    primes = [2, 3, 5, 7, 11, 13]
    frames = [(x,y,z,t) for x in range(-3,4) if x
              for y in range(-3,4) for z in range(-3,4)
              for t in range(-3,4) if x*t-y*z == 1]
    stats["unimodular_frames"] = len(frames)
    example = None
    for x,y,z,t in frames:
        for c in range(1,7):
            for d in range(-4,5):
                if gcd(c,d) != 1:
                    continue
                A1 = d*x-c*z
                B1 = c*x
                for k in [-2,-1,1,2]:
                    for a in range(abs(k)):
                        if gcd(a,k) != 1:
                            continue
                        q = a*x+k*y
                        A2 = a*A1+k*(d*y-c*t)
                        B2 = c*q
                        assert x*A2-q*A1 == -k*c
                        assert A1*B2-A2*B1 == k*c*c
                        for j in [-3,0,4]:
                            assert x*(A2-B2*j)-q*(A1-B1*j) == -k*c
                        stats["algebra_checks"] += 1
                for s in [1,2,3]:
                    for ell in primes:
                        if s % ell == 0:
                            continue
                        stats["prime_tag_fibres"] += 1
                        # All j in this finite check, independent of a physical window.
                        tag_j = [j for j in range(-24,25)
                                 if (s*(A1-B1*j)) % ell == 0]
                        if B1 % ell == 0:
                            if tag_j:
                                assert c % ell == 0 and x % ell == 0
                                assert A1 % ell == 0
                                stats["degenerate_tag_instances"] += 1
                            else:
                                assert A1 % ell != 0
                            continue
                        if tag_j:
                            stats["nonempty_unit_fibres"] += 1
                        residue = A1 * pow(B1,-1,ell) % ell
                        assert all(j % ell == residue for j in tag_j)
                        for B in [12,31,64]:
                            legal = [j for j in range(-24,25)
                                     if B <= s*(A1-B1*j) <= 2*B
                                     and (s*(A1-B1*j)) % ell == 0]
                            span = Fraction(B,s*abs(B1))
                            bound = 1 + span // ell
                            assert len(legal) <= bound
                            if span < ell:
                                assert len(legal) <= 1
                                stats["singleton_checks"] += 1
                                if legal and example is None:
                                    j=legal[0]
                                    example={"frame":[x,y,z,t],"c":c,"d":d,
                                             "content":s,"prime":ell,"B":B,
                                             "j":j,"denominator":s*(A1-B1*j),
                                             "span":str(span)}
    # Explicit non-shared, nonzero Möbius example for the first denominator.
    x,y,z,t,c,d,s,ell,B=3,2,1,1,5,2,1,13,50
    A1=d*x-c*z
    B1=c*x
    legal=[j for j in range(-100,101)
           if B<=s*(A1-B1*j)<=2*B and s*(A1-B1*j)%ell==0]
    assert legal==[-6]
    assert s*(A1-B1*legal[0]) == 91
    # F(j)=u_-(j)F(0), an integer left-unipotent orbit.
    for x,y,z,t in frames:
        for j in range(-10,11):
            zj,tj=z+x*j,t+y*j
            assert x*tj-y*zj == 1
    out={"status":"PASS","scope":"integer identities, CRT and interval gate only",
         "counts":stats,"one_example":example,
         "explicit_example":{"frame":[3,2,1,1],"c":5,"d":2,"content":1,
                             "prime":13,"B":50,"legal_j":[-6],"Dprime":91},
         "global_goldbach_proof":False,"asymptotic_weighted_cancellation_proved":False}
    target=Path(__file__).with_name("verification_results.json")
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(out,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
