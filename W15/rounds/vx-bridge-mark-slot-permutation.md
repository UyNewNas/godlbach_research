# W15 — V_X bridge audit and source-dependent marked-slot improvement
Continuation of the 2026-12-12 research manuscript supplied by user. Parent STATUS blob b2c8589f1057003d499d71a750013017a1c7d19f, commit 5da9b640de1d50352bd659463ecc030d07e9d4c2. DESIGN_INCOMPLETE. Main target remains every sufficiently large even X=p+rq, p,q prime, r=1 or prime, r²<=q. User-selected V_X is unchanged (central [X/4,3X/4], y=.18, z=.17). This round independently runs the supplied directed arithmetic and improves the bridge's upper-sieve cost for T_{3,z}. Does not establish V_X pointwise lower or accept all analytical applications in the manuscript.

## 1. Source and actual numeric replay
Read the supplied full Chinese manuscript, sections 1–8, and the separately pasted Python functions global_gate, marked_row, published_comparison. Reconstructed the provided program in /tmp/w15_check.py with formatting only, ran it successfully. Output:
- ell_z lower 3.0084608491548606; U_y upper 3.50353687423951; common upper before rounding 3.4421405164505443.
- C3 upper .6510306383463029; C4+C5 upper .0660470796854885.
- threshold upper 1.9282603207282194; mean in [2.038213248583621,2.0382406609627624].
- marked row .403/.404 net lower .03023581986085892/.0086389582194926; row obstruction .029856064014043806.
- preprint margin 3.4392587283784573e-6, recovered fee 6.6778636283333335e-6, narrow-band residuals 1.067604078392993e-8 and 2.8234364698172735e-7.
Every assertion passed. The cited 12-month preprints' analytic claims and original supplementary program were NOT independently replayed in this round; this is actual arithmetic verification of the user's pasted program only.

## 2. Bridge and published interface audit
With R_z=D disjoint union B disjoint union T, P and S_y disjoint subsets of R_y, [P,D]>= [P,R_z]-[R_y,B]+[S_y,B]-[P,T] is exact algebra of nonnegative indicators. This is user's formula (2), not an independence assumption. In particular [R_y,B] is the upper cost to decrease; leave [P,R_z] and [P,T] unchanged. Read Lichtman arXiv:2309.08522v1 HTML Proposition 5.2 (lines 701–714) and Wu arXiv:0705.1652v1 PDF page 6 screenshot Lemma 2.2. Proposition 5.2 accepts independent bounded coefficients in the three modulus slots, uniform moving residue |a|<x^(1+eps), SW and rough alpha, and four strict gates. Wu's upper/lower weights are well-factorable order 1 at total sieve level D with cutoff <=sqrt D. These directly support the following modified allocation for a genuine shortest prime in T3. The original manuscript's HB decomposition of P and balanced B2, rough free-axis Type I/II transfer, all uniform remainder details, and later preprint applications still require complete independent audit. Do not count whole bridge as independently accepted solely from the numeric replay.

## 3. New allocation on the marked lower sieve inside the R_y,B upper bound
For B3=T_{3,z}, let sigma=log_X of the smallest prime a in abc, t=log_X of the reflected least-prime mark l. Original manuscript uses d0(t)=(1-t)/2 for residual sieve level exponent and q2=t; q1=sigma-2eps, q3=d-sigma+2eps. It is a sufficient allocation, not forced. Denote theta=7/32. Gates for exponent triple b1,b2,b3 (residue X comparable to analytic scale) are b1<sigma, 2sigma+b2+2b3<1, theta+sigma+b1+5b2+2b3<2, (1+2theta)sigma+b1+(5-2theta)b2+(2+2theta)b3<2, with strict reserves.
Option III: b3=t (the marked prime), b1=sigma-g, b2=d-sigma+g. The three nontrivial left sides are sigma+d+2t+g; theta+5d-3sigma+2t+4g; (5-2theta)d-(3-4theta)sigma+(2+2theta)t+(4-2theta)g. Choose g=.0001, reserve m=.0001. Require d>=sigma on whole box.
Option I: b1=t (the marked prime), b2=b, b3=d-b. Require t<sigma-m, b>=0, b<=d. Choose b=max(0,2 sigma_hi+2d-1+m). Remaining two gates are theta+sigma+t+2d+3b<2; (1+2theta)sigma+t+(2+2theta)d+(3-4theta)b<2. The formulae below solve these linear constraints with conservative margins. In both cases split the same Wu well-factorable weight at the two residual factors. The marked prime's coefficient stays alone in its own slot; do not assume the combined marked coefficient is threefold well-factorable. On every dyadic short-prime box sigma is fixed before choosing split; dyadic changes and X~x fixed factors absorbed by epsilon sufficiently small relative to m,g. Smallest prime alpha is a genuine independent prime interval satisfying auxiliary SW and roughness. Long beta is product of two primes with independent interval restrictions; use ordered whole boxes and bounded multiplicity as in manuscript sections 2–3; ties and thin boundary handled before estimating discrepancies. Each box, factorization, and sieve weight chosen independently of residues. With squarefree alphabet restrict factors individually and remove cross gcd by Mobius: large c>L^C squared divisor costs O(X log^K X/L^C+X^.6 log^K X), small c fixed shifts factor scales with no new power loss. All new moduli below X^.6 (d<=4t and first/other gates; on these actual boxes d+t<.6, can also use universal dual ceiling). Retain exact coprime mean and nonprimitive exclusions; same treatment as original section 2. Number of coarse boxes fixed, arbitrary fine dyadic/endpoint partitions polylogarithmic; SW and Proposition 5.2 precision absorb these losses. This is a local extension on real prime-triple bottom sequences, not on the HB free axes.

## 4. Oriented certified gain
For the [R_y,B3] upper sieve, initial small cutoff h0<.12 unchanged, Buchstab subtracts lower marked sieve at t. Improved d>d0 increases the subtracted e^-gamma f(d/t)/t², so decreases the upper cost (right sign). Use only sigma in [.17,1/3] and t in [.12,.18]. On each sigma cell [a,A], the true B3 density coefficient has lower
 ds * log((1-2A)/A)/(A(1-A)), since numerator decreases and denominator increases; comes from sorted b,c integration. For each t cell [t,T], keep d constant strictly larger than d0(t) (maximum on cell). Cap d<=4t and check d0(t)/T>2 (indeed entire base range s>2). Let smax=d/t. Then phi(s)=e^-gamma f(s)=2 log(s-1)/s has positive decreasing derivative on [2,4]: phi'(s)=2(s/(s-1)-log(s-1))/s². A directed lower bound is obtained by using upper log at smax-1. Consequently cell gain at least
 ds*log((1-2A)/A)/(A(1-A)) * dt * phi'(smax) * (d-d0(t))/T³.
This compares both levels at the same physical cutoff, does not lower the whole parent density or replace actual V_X. All cells disjoint, improvements only once on B3.

Executed exact Fraction program (/tmp/w15_slot_gain.py, reproduced below). 60x60 grid, 1315 nonzero improved cells (97 mark slot I, 1218 mark slot III). Four corners checked on each cell. Minimum reserves [0.0001,0.0001,0.0001,0.12876967631944444]. Certified total gain 6898357784291 / 10^15 = .006898357784291; slot I contribution .000680078893544, slot III .006218278890747. These are main-term savings from existing published distribution input, subject to standard box/weight interfaces above, not new lower estimates for V_X.

```python
from fractions import Fraction as Q
from collections import Counter
th=Q(7,32); m=Q('.0001'); gap=Q('.0001'); unit=10**8
def logs(x):
    assert x>=1
    r=(x-1)/(x+1); p=r; s=Q(0)
    for i in range(24):
        s+=2*p/(2*i+1); p*=r*r
    return s,s+2*p/(49*(1-r*r))
def fl(x,S=10**15): return x.numerator*S//x.denominator
n=k=60
s0=Q('.17');s1=Q(1,3);t0=Q('.12');t1=Q('.18')
ds=(s1-s0)/n;dt=(t1-t0)/k
G=0; count=Counter(); by=Counter();mins=[Q(10)]*4
for i in range(n):
    a=s0+i*ds; A=a+ds
    dens=ds*logs((1-2*A)/A)[0]/(A*(1-A))
    if dens==0: continue
    for j in range(k):
        t=t0+j*dt; T=t+dt; base=(1-t)/2
        d3=min(1-A-2*T-gap-m,
               (2-th+3*a-2*T-4*gap-m)/5,
               (2+(3-4*th)*a-(2+2*th)*T-(4-2*th)*gap-m)/(5-2*th),4*t)
        d3=Q(fl(d3,unit),unit)
        if d3<A:d3=Q(0)
        d1=Q(0)
        if T<a-m:
            d1=min(1-2*A-m,(5-th-7*A-T-4*m)/8,
              (5-4*th-(7-6*th)*A-T-(4-4*th)*m)/(8-6*th),
              (2-th-A-T-m)/2,(2-(1+2*th)*A-T-m)/(2+2*th),4*t)
            d1=Q(fl(d1,unit),unit)
        d=max(d1,d3)
        if d<=base:continue
        slot=1 if d1>=d3 else 3
        b=max(Q(0),2*A+2*d-1+m)
        if slot==1:assert b<=d
        for sig in (a,A):
            for mark in (t,T):
                q1,q2,q3=(mark,b,d-b) if slot==1 else (sig-gap,d-sig+gap,mark)
                vals=[sig-q1,1-2*sig-q2-2*q3,
                    2-th-sig-q1-5*q2-2*q3,
                    2-(1+2*th)*sig-q1-(5-2*th)*q2-(2+2*th)*q3]
                assert min(vals)>0
                mins=[min(v,w) for v,w in zip(vals,mins)]
        smax=d/t
        assert 2<base/T<=smax<=4
        deriv=2*(smax/(smax-1)-logs(smax-1)[1])/smax**2
        assert deriv>0
        val=fl(dens*dt*deriv*(d-base)/T**3)
        G+=val;by[slot]+=val;count[slot]+=1
assert G==6898357784291
print(G,count,by,mins)
```

## 5. Updated sufficient target (conditional on the remaining bridge input)
The old numerical fee upper from actual replay minus new certified gain is 1.9213619629439285 (also tested exact Fraction inequality <1.92137). Therefore if the original manuscript's remaining analytic input is valid and the local modified marked-sieve interface above is accepted, then
 [P,D]_X >= V_X/H_X - 1.92137 - o(1).
Safe alternative fixed-target sufficient bound V_X >= (1.922-o(1)) H_X (strict gap .00063). Original 1.929 criterion remains valid under its bridge, no change in V_X definition. Relative requirement using original mean lower is <.942983, i.e. retain 94.3% instead of 94.7%. The previous selected subfamily C_sel>=2.02652133173732 (from prior report, not newly replayed here) then admits joint residual bound >=-.104 H_X+o(H_X), leaving >.00115 H_X under new bridge (exact arithmetic checked). No absolute residual bound proved here. Do not change global goal or count this fee saving as actual V_X gain. Do not combine overlapping old narrow-window contributions.

## 6. Next priorities
(a) Complete independent review of original root [P,R_z] and B2 upper: actual Heath-Brown decomposition, two free axes with roughness and moving residue, factorized weight and all log losses. (b) Continue fixed-target V_X lower, especially balanced triple residual; alternatively exploit new weaker budget. This is a local bridge cost improvement, not a proof of 1+1.5, no Lean and no changes to frozen sibling. DESIGN_INCOMPLETE.
