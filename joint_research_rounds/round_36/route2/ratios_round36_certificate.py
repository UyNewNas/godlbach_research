#!/usr/bin/env python3
"""Exact finite R36 checks. Rational diagnostics are not the original log weights."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
LIMIT = 2400
IP = bytearray(b"\x01") * (LIMIT + 1)
IP[:2] = b"\x00\x00"
for i in range(2, isqrt(LIMIT) + 1):
    if IP[i]:
        IP[i*i:LIMIT+1:i] = b"\x00" * ((LIMIT-i*i)//i+1)
PRIMES = [i for i in range(2, LIMIT + 1) if IP[i]]


def factors(n):
    out = []
    for p in PRIMES:
        if p*p > n:
            break
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        if e:
            out.append((p, e))
    if n > 1:
        out.append((n, 1))
    return out


def sf(n):
    return all(e == 1 for p, e in factors(n))


def mu(n):
    return (-1)**len(factors(n)) if sf(n) else 0


def f1(n):
    ans = F(1)
    for p, e in factors(n):
        ans *= F(p-1, p)
    return ans


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def Dmax(n):
    lo, hi = 0, n+1
    while hi-lo > 1:
        md = (lo+hi)//2
        if md**3 <= n*n:
            lo = md
        else:
            hi = md
    return lo


def nu(n, c, d):
    assert sf(d)
    ans = 1
    for p, e in factors(d):
        ans *= 1 if n*c % p == 0 else 2
    return ans


def selberg():
    cases, roots = 0, 0
    examples = []
    for n in (120, 210, 1000, 2310):
        for c in range(3, min(45, Dmax(n))+1, 2):
            if gcd(c, n) != 1 or not sf(c):
                continue
            left, right = F(8*n, 27*c), F(19*n, 27*c)
            for z in (2, 3, 5, 7):
                if left <= z:
                    continue
                ds = [d for d in range(1, z+1) if sf(d)]
                g, gamma = {}, {}
                for d in ds:
                    g[d], gamma[d] = F(1), F(1)
                    for p, e in factors(d):
                        a = F(nu(n, c, p), p)
                        g[d] *= a/(1-a)
                        gamma[d] *= 1-a
                G = sum(g.values(), F(0))
                lam = {d: mu(d)*sum((g[b] for b in ds if b*d <= z and gcd(b,d)==1), F(0))/(gamma[d]*G) for d in ds}
                assert lam[1] == 1 and all(abs(v) <= 1 for v in lam.values())
                qform, err = F(0), F(0)
                for d, e in product(ds, ds):
                    l = d//gcd(d,e)*e
                    actual = sum(a*(n-c*a) % l == 0 for a in range(l))
                    assert actual == nu(n,c,l)
                    roots += 1
                    qform += lam[d]*lam[e]*F(actual,l)
                    err += abs(lam[d]*lam[e])*actual
                assert qform == 1/G
                total, pairs = F(0), 0
                for q in range(ceil(left), floor(right)+1):
                    s = sum((lam[d] for d in ds if q*(n-c*q) % d == 0), F(0))
                    total += s*s
                    if IP[q] and IP[n-c*q]:
                        pairs += 1
                        assert s == 1
                assert abs(total-(right-left)/G) <= err
                assert pairs <= total <= (right-left)/G+err
                assert err <= sum(d*e for d,e in product(ds,ds))
                cases += 1
                if len(examples) < 3 and pairs:
                    examples.append({"N":n,"c":c,"z":z,"G":str(G),"Q":str(qform),"prime_pairs":pairs,"sieve_sum":str(total),"error_budget":str(err)})
    return {"cases":cases,"exact_root_checks":roots,"all_exact_identities":True,"examples":examples}


def power_guard():
    out = {str(p):[sum(a*(100-3*a) % (p**j)==0 for a in range(p**j)) for j in range(1,top+1)] for p,top in ((2,4),(5,3))}
    assert out['2'][:2] == [1,2] and out['5'][:2] == [1,5]
    return {"N":100,"c":3,"nu_by_prime_power":out,"point":"nu(p)=1 is not asserted for higher powers"}


def deficit():
    count = 0
    for m,C,rho,sigma,eta,J,af,kf in product((F(1,2),F(1),F(2)),(F(1),F(3)),(F(1,3),F(2,3)),(F(2),F(3)),(F(1,4),F(1,2)),(3,6),(F(0),F(1,4),F(1,2),F(1)),(F(0),F(1,2),F(1))):
        a, d = C*m*af, sigma-C*eta
        assert d > 0
        for b in (F(0),eta*a/2,eta*a,sigma*m,2*sigma*m):
            lhs = rho*a*kf/J if b < eta*a else F(0)
            rhs = C/d**2*rho/(J*m)*max(sigma*m-b,F(0))**2
            assert lhs <= rhs
            count += 1
    return {"cases":count,"strict_bad_cut_zero_A_and_all_weights":True}


def incidences():
    rows, digest = [], sha256()
    for n,y in product((240,600,1200,2400),(2,3,5)):
        row = dict(N=n,y=y,D=Dmax(n),cores=0,nonempty=0,edges=0,diagonal=0,shared=0,disjoint=0)
        for c in range(2,row['D']+1):
            if gcd(c,n) != 1 or not sf(c):
                continue
            row['cores'] += 1
            x, fc, edges = F(n,c), f1(c), []
            for i,r in enumerate(PRIMES):
                if r <= y:
                    continue
                if 27*c*r*r > 19*n:
                    break
                for s in PRIMES[i+1:]:
                    m = c*r*s
                    if 27*m > 19*n:
                        break
                    if 27*m < 8*n or gcd(m,n)!=1 or gcd(c,r*s)!=1:
                        continue
                    p = n-m
                    if IP[p]:
                        w = F(p%13+1,13)*fc*F(r-1,r)*F(s-1,s)
                        assert 0 < w <= fc
                        edges.append(((r,s),w))
            row['nonempty'] += bool(edges)
            row['edges'] += len(edges)
            b = sum((w for e,w in edges),F(0))
            parts, counts, degree = [F(0)]*3, [0]*3, {}
            for e,w in edges:
                for r in e:
                    degree[r] = degree.get(r,0)+1
            for (e,w),(ep,wp) in product(edges,edges):
                overlap = len(set(e)&set(ep))
                j = 0 if e==ep else 1 if overlap==1 else 2
                assert overlap == (2,1,0)[j]
                parts[j] += w*wp
                counts[j] += 1
            d0,d1,t4 = parts
            assert b*b == d0+d1+t4
            assert counts[0] == len(edges)
            assert counts[1] == sum(a*(a-1) for a in degree.values())
            assert sum(counts) == len(edges)**2
            assert d0 <= fc*fc*F(19,27)*x
            assert d1 <= fc*fc*(F(19,27)*x)**2/y
            assert counts[1] <= (F(19,27)*x)**2/y
            k = sum(p>y for p,e in factors(c))
            J = (k+2)*(k+3)//2
            rho,sigma,mref = F(2,3),F(2)+F(c%3,3),fc*x*F(c+1,c+2)
            astar = rho/(J*mref)
            V = astar*(b-sigma*mref)**2
            R = astar*t4-2*rho*sigma*b/J+rho*sigma**2*mref/J
            assert V == astar*(d0+d1)+R
            assert R >= -astar*(d0+d1)
            for key,val in zip(('diagonal','shared','disjoint'),counts):
                row[key] += val
            digest.update(str((n,y,c,b,d0,d1,t4,V,R)).encode())
        rows.append(row)
    assert any(r['shared'] for r in rows) and any(r['disjoint'] for r in rows)
    return {"families":rows,"all_exact_identities_and_integer_bounds":True,"intermediate_sha256":digest.hexdigest(),"diagnostic_weights":"H(p)=((p mod 13)+1)/13; f_1(n)=prod_(q|n)(q-1)/q, not original delta/log weights","diagnostic_reference":"rho=2/3, sigma=2+(c mod 3)/3, m=f_1(c)*(N/c)*(c+1)/(c+2); finite algebra probe only"}


def main():
    obj = {"round":36,"route":"ratios","status":"PASS","arithmetic":"integers and Fraction only","scope":"new finite algebra and actual-prime incidence checks, not an asymptotic or a proof of Goldbach","baseline":"9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed","selberg":selberg(),"prime_power_guard":power_guard(),"lower_deficit":deficit(),"incidence":incidences(),"main_sha256":sha256((HERE/'ratios_round36.md').read_bytes()).hexdigest(),"script_sha256":sha256(Path(__file__).read_bytes()).hexdigest()}
    out = HERE/'ratios_round36_certificate.json'
    out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({"status":"PASS","selberg_cases":obj['selberg']['cases'],"deficit_cases":obj['lower_deficit']['cases'],"incidence_families":len(obj['incidence']['families']),"output":str(out)},ensure_ascii=False))


if __name__ == '__main__':
    main()
