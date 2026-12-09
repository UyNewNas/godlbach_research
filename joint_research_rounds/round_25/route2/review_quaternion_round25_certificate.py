#!/usr/bin/env python3
"""Independent finite CRT/Fourier/Jacobi checks; no claim to certify Weil by samples."""
import collections
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

def pf(n):
    out=[]
    for p in range(2,math.isqrt(n)+1):
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            out.append((p,e))
    if n>1:out.append((n,1))
    return out

def leg(x,p):
    x%=p
    if x==0:return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1

def vec(t,ps,cs):
    return tuple(math.prod(leg(-1-(t+c)**2,p) for p in ps) for c in cs)

def main():
    crt_checks=fourier_checks=0
    records=[]
    for k in range(1,5):
        cs=list(range(k));delta=2
        for i in range(k):
            for j in range(i):
                h=cs[i]-cs[j];delta*=h*(h*h+4)
        for n in [11,13,17,19,143,187,209,221,247,323]:
            if math.gcd(n,delta)>1:continue
            ps=[p for p,e in pf(n)]
            counts=collections.Counter(vec(t,ps,cs) for t in range(n))
            coeff=[]
            for mask in range(1<<k):
                selected=[i for i in range(k) if mask>>i&1]
                c=sum(Q(v,n)*math.prod(z[i] for i in selected) for z,v in counts.items() if 0 not in z)
                local=[]
                for p in ps:
                    vals=[]
                    for t in range(p):
                        z=vec(t,[p],cs)
                        if 0 not in z:vals.append(math.prod(z[i] for i in selected))
                    local.append(Q(sum(vals),p))
                assert c==math.prod(local)
                crt_checks+=1;coeff.append(c)
            for sig in itertools.product([-1,1],repeat=k):
                inverse=sum(c*math.prod(sig[i] for i in range(k) if mask>>i&1) for mask,c in enumerate(coeff))/2**k
                assert inverse==Q(counts[sig],n)
                fourier_checks+=1
            zero=sum(Q(v,n) for z,v in counts.items() if 0 in z)
            tv=(sum(abs(Q(counts[sig],n)-Q(1,2**k)) for sig in itertools.product([-1,1],repeat=k))+zero)/2
            upper=2*k*sum(Q(1,p) for p in ps)+sum(abs(c) for c in coeff[1:])/2
            assert tv<=upper
            records.append({'k':k,'n':n,'TV':str(tv)})
    sum_checks=0
    for n in range(3,600,2):
        fac=pf(n)
        if any(e!=1 for p,e in fac):continue
        ps=[p for p,e in fac]
        actual=sum(vec(t,ps,[0])[0] for t in range(n))
        expected=(-1)**len(ps)*math.prod(leg(-1,p) for p in ps)
        assert actual==expected
        sum_checks+=1
    src=Path(__file__).resolve().parents[1] / 'route3' / 'quaternion_round25.md'
    r={'status':'PASS_INDEPENDENT_FINITE_IDENTITIES',
       'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
       'CRT_checks':crt_checks,'Fourier_checks':fourier_checks,
       'complete_Jacobi_sum_checks':sum_checks,'cases':records,
       'scope':'Finite exact identities only; general joint bound uses the proved discriminant conditions and Weil bound.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='cases'},indent=2))

if __name__=='__main__':main()
