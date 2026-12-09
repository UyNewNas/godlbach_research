#!/usr/bin/env python3
"""Independent exact checks for P7 R25; analytic proof is in review_p7_round25.md."""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import hashlib
import json

TYPES=[(i,j) for i in range(3) for j in range(3)]


def nc(a,b):
    return a[0]!=b[0] and a[1]!=b[1]


def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]


def reduced(word):
    last={}
    for h,v in enumerate(word):
        if v in last and not any(nc(v,w) for w in word[last[v]+1:h]):
            return False
        last[v]=h
    return True


def random_word(n,seed):
    rng=Random(seed)
    word=[]
    for _ in range(n):
        options=[v for v in TYPES if reduced(word+[v])]
        word.append(rng.choice(options))
    return word


def verify_word(word):
    assert reduced(word)
    n=len(word); d=6+n
    # Direct Laurent monomials in six original coordinates and n parameter magnitudes.
    monos=[]
    for i in range(6):
        e=[0]*d;e[i]=1;monos.append(e)
    # Independent formal gaps: eight beta variables plus n parameter logs.
    first=word[0]; others=[v for v in TYPES if v!=first]
    fdim=8+n
    gaps={}
    substitutions=[]
    i,j=first
    for w in others:
        k,l=w;e=[0]*d
        if k==i:
            for ii in range(3):
                if ii!=i:e[ii]+=1
            e[3+l]-=1
        elif l==j:
            for jj in range(3):
                if jj!=j:e[3+jj]+=1
            e[k]-=1
        else:
            for ii in range(3):
                if ii!=i:e[ii]+=1
            for jj in range(3):
                if jj!=j:e[3+jj]+=1
            e[k]-=1;e[3+l]-=1
        substitutions.append(e)
    for h in range(n):
        e=[0]*d;e[6+h]=1;substitutions.append(e)
    checked=0
    for h,v in enumerate(word):
        i,j=v
        ea=[0]*d;eb=[0]*d
        ea[6+h]=eb[6+h]=1
        for jj in range(3):
            if jj!=j:ea=add(ea,monos[3+jj])
        for ii in range(3):
            if ii!=i:eb=add(eb,monos[ii])
        ra=sub(ea,monos[i]);rb=sub(eb,monos[3+j])
        if h==0:
            for w in TYPES:
                e=[0]*fdim
                if w==first:e[8]=-1
                else:
                    e[others.index(w)]=1
                    if nc(first,w):e[8]=1
                gaps[w]=e
        else:
            s=list(gaps[v]);s[8+h]+=1
            assert all(x>=0 for x in s), (word,h,s)
            assert sum(s[:8])>=1, (word,h,s)
            assert s[8+h]==1
            expanded=[sum(c*b[k] for c,b in zip(s,substitutions)) for k in range(d)]
            assert ra==rb==expanded, (word,h)
            for w in TYPES:
                if w==v:
                    gaps[w]=[0]*fdim;gaps[w][8+h]=-1
                elif nc(w,v):gaps[w]=add(gaps[w],s)
            checked+=1
        monos[i]=ea;monos[3+j]=eb
        assert add(add(monos[0],monos[1]),monos[2])==add(add(monos[3],monos[4]),monos[5])
    return checked


def main():
    words=[]
    for length in [16,32,64,128]:
        words.extend(random_word(length,1000*length+s) for s in range(16))
    for pat in [[(0,0),(1,1)],[(0,0),(1,1),(2,2)],
                [(0,0),(1,1),(2,2),(0,1),(1,2),(2,0)]]:
        words.append((pat*50)[:128])
    steps=sum(verify_word(w) for w in words)
    windows={
        'P7':([F('0.380'),F('0.220'),F('0.308')],
              [F('0.382'),F('0.310'),F('0.398')],
              [F('0.480'),F('0.15585'),F('0.348065')],
              [F('0.4805'),F('0.1716'),F('0.364')]),
        'P5':([F('0.3554'),F('0.1945'),F('0.3221')],
              [F('0.3556'),F('0.3223'),F('0.4499')],
              [F('0.3550'),F('0.19505'),F('0.44935')],
              [F('0.3553'),F('0.19535'),F('0.44995')])}
    margins={}
    for name,(la,ua,lb,ub) in windows.items():
        margin=min([sum(la[k] for k in range(3) if k!=i)-ub[j] for i,j in TYPES]+
                   [sum(lb[l] for l in range(3) if l!=j)-ua[i] for i,j in TYPES])
        assert margin==({'P7':F(19,400),'P5':F(1333,20000)}[name])
        margins[name]=str(margin)
    b=0
    for h in range(1,51):
        b=2*b+1
        assert b==2**h-1
        assert 1+3*(2**(h-1)-1)==3*2**(h-1)-2
    source=Path(__file__).resolve().parents[1] / 'route3' / 'p7_round25.md'
    result={
        'status':'PASS_INDEPENDENT_EXACT_FINITE_CHECKS',
        'reviewed_source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'reduced_word_samples':len(words),
        'max_length':max(map(len,words)),
        'formal_positive_increment_and_direct_monomial_checks':steps,
        'exact_cross_side_exponent_margins':margins,
        'B_exponent_recurrence_checks':50,
        'warning':'Samples do not establish arbitrary word length; the independent analytic induction is in the review.'}
    Path(__file__).with_name('review_p7_round25_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
