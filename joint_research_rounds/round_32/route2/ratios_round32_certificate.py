#!/usr/bin/env python3
"""R32 exact finite checks. Diagnostic y/weights are not original asymptotic ones."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
MAIN=HERE/'ratios_round32.md'
OUT=HERE/'ratios_round32_certificate.json'
EXPECTED_SHA256='0403edfcb30dcec29e70a3fdf17f21d867ef711ef4b37b8aca78232b8057cd8d'

def sieve(limit):
    spf=list(range(limit+1))
    for q in range(2,isqrt(limit)+1):
        if spf[q]==q:
            for n in range(q*q,limit+1,q):
                if spf[n]==n:spf[n]=q
    return spf

def factors(n,spf):
    a=[]
    while n>1:
        a.append(spf[n]);n//=spf[n]
    return a

def cube_floor(n):
    lo,hi=0,1
    while hi**3<=n:hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**3<=n:lo=mid
        else:hi=mid
    return lo

def source(N,y,spf):
    rows=[]
    for p in range((8*N+26)//27,19*N//27+1):
        if spf[p]!=p:continue
        m=N-p
        if gcd(m,N)!=1:continue
        fs=factors(m,spf)
        if len(fs)!=len(set(fs)):continue
        rough=[q for q in fs if q>y]
        rows.append((m,p,rough))
    return rows

def counts(rows):
    A=defaultdict(int);B=defaultdict(int);C=defaultdict(int)
    for m,p,rough in rows:
        for q in rough:A[m//q]+=1
        for q,r in combinations(rough,2):B[m//(q*r)]+=1
        for q,r,s in combinations(rough,3):C[m//(q*r*s)]+=1
    return dict(A),dict(B),dict(C)

def upward(A,y,spf):
    out=defaultdict(int)
    for d,value in A.items():
        for r in factors(d,spf):
            if r>y:out[d//r]+=value
    return dict(out)

def check_case(N,y,spf):
    rows=source(N,y,spf);A,B,C=counts(rows)
    first=upward(A,y,spf);second=upward(first,y,spf)
    assert first=={c:2*v for c,v in B.items()}
    assert second=={c:6*v for c,v in C.items()}
    D=cube_floor(N*N)
    effective=[c for c in A if 1<c<=D]
    def Jc(c):
        k=sum(q>y for q in factors(c,spf))
        return (k+2)*(k+3)//2
    G=sum((F(A[c],Jc(c)) for c in effective),F(0))
    G0=sum((F(A[c],Jc(c)) for c in effective if B.get(c,0)==0),F(0))
    Gh=sum((F(A[c],Jc(c)) for c in effective if 2*B.get(c,0)<A[c]),F(0))
    witness=None
    direct=F(0);reverse=F(0);directbad=F(0);reversebad=F(0)
    tags=0
    for m,p,rough in rows:
        selected=[q for q in rough if 1<m//q<=D]
        if not selected:continue
        k=len(rough);Jm=(k+1)*(k+2)//2
        omega=F(1+m%17,19);wp=F(1+p%13,14)
        a=F(0);abad=F(0)
        for q in selected:
            c=m//q
            assert Jc(c)==Jm
            # Arbitrary bounded rational marks; algebra is labelwise, not logarithm approximation.
            mark=wp*F(q,sum(selected))*F(1+(p+c+q)%5,6)
            a+=mark
            direct+=omega*mark/Jc(c)
            if B.get(c,0)==0:
                abad+=mark;directbad+=omega*mark/Jc(c)
            tags+=1
        assert 0<=abad<=a<=1
        reverse+=omega*a/Jm;reversebad+=omega*abad/Jm
        for q,r in combinations(rough,2):
            c=m//(q*r)
            if 1<c<=D and c*q>D and witness is None:
                witness=dict(N=N,m=m,reflected_prime=p,parent_core=c,
                             inserted_prime=q,child_core=c*q,remaining_prime=r,D=D)
    assert direct==reverse and directbad==reversebad
    return dict(N=N,diagnostic_y=y,D=D,source_points=len(rows),
                effective_cores=len(effective),zero_supply_cores=sum(B.get(c,0)==0 for c in effective),
                diagnostic_G=str(G),diagnostic_G_zero=str(G0),
                zero_mass_fraction_exact=str(G0/G),zero_mass_fraction_display=float(G0/G),
                half_threshold_mass_fraction_exact=str(Gh/G),
                core_shadow_first_entries=len(first),core_shadow_second_entries=len(second),
                exact_tag_reordering_checks=tags,child_core_beyond_D=witness)

def actual_zero_example(spf):
    N,c,y=10**6,8999,3
    lo=(8*N+27*c-1)//(27*c);hi=19*N//(27*c)
    candidates1=[];candidates2=[];actual1=[];actual2=[]
    assert spf[c]==c and gcd(c,N)==1 and c<=cube_floor(N*N)
    for v in range(lo,hi+1):
        fs=factors(v,spf)
        if len(fs)!=len(set(fs)) or min(fs)<=y or gcd(v,c*N)!=1:continue
        p=N-c*v
        if len(fs)==1:
            candidates1.append(v)
            if spf[p]==p:actual1.append((v,p))
        if len(fs)==2:
            candidates2.append((v,fs,p))
            if spf[p]==p:actual2.append((v,p))
    assert actual1==[(73,343073)] and candidates2==[(77,[7,11],307077)] and not actual2
    assert 307077==3*102359
    return dict(N=N,diagnostic_y=y,c=c,cofactor_interval=[lo,hi],
                bare_prime_candidates=candidates1,actual_prime_endpoints=actual1,
                all_bare_semiprime_candidates=candidates2,actual_semiprime_endpoints=actual2,
                no_claim_about_original_chi=True,no_claim_about_original_y_N=True)

def local_root_checks():
    tests=0
    for N in (10,30,42,100):
        for c in range(2,19):
            if gcd(N,c)!=1:continue
            for p in (2,3,5,7,11,13):
                first=sum((N-c*q)%p!=0 for q in range(1,p))
                second=sum((N-c*r*s)%p!=0 for r in range(1,p) for s in range(1,p))
                expected=F(1) if c*N%p==0 else F(p-2,p-1)
                assert F(first,p-1)==F(second,(p-1)**2)==expected
                tests+=1
    return tests

def small_log(x,terms=48):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    power=z;total=F(0)
    for j in range(terms):
        total+=2*power/(2*j+1)
        power*=z*z
    tail=2*power/((2*terms+1)*(1-z*z))
    return total,total+tail

LOG2=small_log(F(2))

def log_interval(x):
    x=F(x);assert x>0
    if x<1:
        lo,hi=log_interval(1/x)
        return -hi,-lo
    k=0
    while x>=2:x/=2;k+=1
    lo,hi=small_log(x)
    return lo+k*LOG2[0],hi+k*LOG2[1]

def entropy_checks():
    out=[]
    for vals in ([F(1),F(3)],[F(0),F(2)]):
        mean=sum(vals)/2
        for k in (2,4,8,16):
            tau=F(1,2**k)
            law=[F(1,2)]*2
            tilted=[law[i]*(vals[i]+tau)/(mean+tau) for i in range(2)]
            assert sum(tilted)==1
            dl=F(0);du=F(0)
            for a,b in zip(law,tilted):
                ll,lh=log_interval(a/b)
                dl+=a*ll;du+=a*lh
            bad=sum(law[i] for i in range(2) if vals[i]<tau)
            el,eu=log_interval((mean+tau)/(2*tau))
            assert el>0
            # Strict rational enclosures certify the claimed finite inequality.
            assert bad*eu <= dl+LOG2[0]
            assert dl>=0
            out.append(dict(r=[str(x) for x in vals],tau=str(tau),bad_mass=str(bad),
                            KL_lower_display=float(dl),KL_upper_display=float(du),
                            rational_interval_decision=True))
    assert sum(x*x for x in (F(0),F(2)))/2==2
    return out

def main():
    digest=sha256(MAIN.read_bytes()).hexdigest()
    assert digest==EXPECTED_SHA256
    spf=sieve(10**6)
    cases=[check_case(N,3,spf) for N in (10000,100000,1000000)]
    assert any(c['child_core_beyond_D'] is not None for c in cases)
    report=dict(status='PASS',main_sha256=digest,
                scope='exact finite actual support and algebra; diagnostic y and weights are declared',
                cases=cases,actual_zero_supply_example=actual_zero_example(spf),
                local_root_count_checks=local_root_checks(),entropy_checks=entropy_checks(),
                original_signed_or_core_supply_asymptotic_proved=False,
                ordinary_PNT_Mertens_uniformity_checked_in_prose=True)
    OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',main_sha256=digest,
         actual_source_points=sum(x['source_points'] for x in cases),
         exact_count_shadow_entries=sum(x['core_shadow_first_entries']+x['core_shadow_second_entries'] for x in cases),
         exact_tag_checks=sum(x['exact_tag_reordering_checks'] for x in cases),
         local_root_checks=report['local_root_count_checks'],entropy_cases=len(report['entropy_checks'])),ensure_ascii=False))

if __name__=='__main__':main()

