# W15 — integrated spectral polynomial and capacity-weighted marked overlap
2026-12-12. Parent STATUS blob 09e77cff15f7eaeeb9d39232bcd7f8f1985ec0c5, status commit 3887c3e3bd841335a8854012a340cc3d7b6f89e7. Locked arithmetic target every sufficiently large even N=p+rq, p,q primes, r=1 or prime, r²<=q. DESIGN_INCOMPLETE. Read frozen sibling analytic-appendix.tex lines 660–940, blob 7cf3bbb16cd8924565eb439e474e0674f04631da at 3ffa2d159c9974e2ca6d5f930c0f2c16baa0135e, and W15 latest STATUS. Directly reopened Pascadi v3 https://arxiv.org/html/2404.04239v3 Lemma D (3.19)–(3.21), Lemma H, Theorem A (1.4)–(1.5), Theorem J (3.34)–(3.35), Prop E (3.24). Published inputs match previously stated test functions, positive norms and weight ranges. This is not a claim of full independently accepted analytic supplier.

## 1. Integrated returned-polynomial algebra
With Bessel parameter Y0=4pi sqrt(|a|PY)/(C sqrt Z), T=|a|PY/C², P0=PC⁴Z/(|a|PY+C²Z)=C²P Z/(Z+T), packet length L=Y/nu, fixed-level regular norm and level Cauchy give the prior regular squared bound P0 (|a|nu)^vartheta (L+Z+T)(P+Z+T) B_nu², with 16pi² in Y0² absorbed as a fixed constant. At real height zero use continuity of Bessel transform (not a separate exceptional atom). Adaptive exceptional split from prior round yields P0 (C²Z)^vartheta (Y+Z)^(1-vartheta)(P+Z)^(1-2vartheta) B² plus regular term. Restore D²/C² from Poisson. Exact identity
 (L+Z)(P+Z)+ZT - Z(L+Z+T)(P+Z+T)/(Z+T)=LPT/(Z+T)>=0.
Thus regular multiplier after restoration <=D²P[(L+Z)(P+Z)+ZT]. For P<=C/D this <=C(L+Z)(C+DZ)+|a|YZ, because D² P T=|a|Y(DP/C)²<=|a|Y. For exceptional multiplier,
 (D²/C²)P0 (C²Z)^vartheta (P+Z)^(1-2vartheta)
 <= D²P(C²Z)^vartheta(P+Z)^(1-2vartheta)
 <= C(CD sqrt Z)^(2vartheta)(C+DZ)^(1-2vartheta).
All exponents nonnegative. Actual P<=x^eps C/D adds selectable power loss since all factors monotone and homogeneous in P with bounded exponents; no nonexistent dyad is introduced. Poisson zero frequency <=x^eps D sqrt(YZ) B by Ramanujan gcd sum and Cauchy. Hence returned polynomial follows algebraically from the audited local spectral interface. This explicitly closes the return algebra, not the underlying entire spectral proof.
On the original W4 scales D=UR, C=URS, Z=S², Y=UR²S³/V, we have Y/Z=U²R²S/x=D0<1, DZ>=C, D²<x. Regular term simplifies to O((C D Z+|a|Y)Z) with packet norms bounded by (HS)²F/nu, and exceptional term to O(C^(1+2vartheta)D Z^(2-2vartheta)) since Y+Z<=2Z and C+DZ<=2DZ. Multiplying by Q/(U³V²) gives exactly D1, (|a|/x)D1, D2 and D²YZ Q/(U³V²)=(D²/(x |a|^vartheta))D1<=D1. All prior E1/E2 endpoint savings retained; no improved spectral level inferred. Prior spectral and variance audits include modified arguments that have not received independent external review. Keep analytical supplier conditional pending independent integrated proof check (especially basis and normalization).

## 2. New unconditional pointwise capacity lemma (independent of spectral input)
On the same actual source band nu=log_X a in [.334,.444], eta X<=m=X-ab<=(1-eta)X, let t=.499/3, beta=.1, U=.2. A_r denotes actual marked counts with r|m, P^-(m)>=X^beta. O_r is the same count with one extra old mark ell (beta<=log_X ell<t), multiplicity retained. For each m and r, 1-K_m<=1_(K_m=0), where K_m counts distinct old marks. Thus weighted sum over r of w(log_X r)(A_r-O_r) is <= weighted count of pairs with P^-(m)>=X^t. Every such m with a new r mark is composite because m>=eta X>r. Let c=1-5t=101/600=.168333... . Choose
 w(u)=1/6 for t<=u<c, and 1/5 for c<=u<=U.
If m contains >=7 distinct marked primes then m>=X^(7t)>X impossible. If exactly 6 distinct marked primes and any has u>=c then m>=X^(c+5t)=X impossible. Thus with six all weights are 1/6; with <=5 each weight <=1/5. Consequently sum_marked w(u)<=1 pointwise. Repeated primes cause no issue because marks are distinct prime values and product of distinct factors divides m. The same proof does not require squarefree m. Therefore
 C_high(restricted band) >= sum_r w(log_X r)(A_r-O_r).
No extra level or analytic distribution required for the combinatorial inequality. This is a capacity certificate, not an independence model. For the two mark subintervals, apply precisely the existing conditional A lower at .499 and O upper at .555 separately with same physical cutoffs; split the mark interval at c before atomization, or omit boundary cells using previous estimates. All coefficient/support and four exponent gates remain unchanged. Replacing 1/6 by w improves the pointwise bound and, by numerical certificate below, the conditional integrated gain. No summing with previous .0176 on overlapping configurations.

## 3. Exact directed numerical certificate (actually executed)
A kernel a(u)=log((.499-u)/.1-1)/(u(.499-u)); O kernel o(u,v)=1/[uv(.555-u-v)]. a decreases on [t,.2] since numerator decreases, denominator increases (u<.499/2). On each rectangle O upper via u_lo v_lo (.555-u_hi-v_hi). Use two 256-cell outer intervals [t,c], [c,.2] and 256 inner cells [.1,t], rational atanh log lower using 24 terms, outward rounding at 10^14 per contribution. Code:
```python
from fractions import Fraction as F
T=F(499,1000); t=T/3; b=F(1,10); U=F(1,5); L=F(111,200)
lo=F(167,500); hi=F(111,250); n=256; Q=10**14; c=1-5*t
assert t<c<U and 7*t>1 and c+5*t==1
def logs(x):
    assert x>=1
    r=(x-1)/(x+1); p=r; s=F(0)
    for j in range(24):
        s+=2*p/(2*j+1); p*=r*r
    return s
def fl(x): return x.numerator*Q//x.denominator
def ce(x): return -fl(-x)
I=logs(hi*(1-lo)/(lo*(1-hi)))
parts=[]
for left,right,w in [(t,c,F(1,6)),(c,U,F(1,5))]:
    wu=(right-left)/n; wv=(t-b)/n
    A=0; O=0
    for i in range(n):
        ul=left+i*wu; ur=ul+wu
        A+=fl(wu*logs((T-ur)/b-1)/(ur*(T-ur)))
        for j in range(n):
            vl=b+j*wv; vr=vl+wv
            O+=ce(wu*wv/(ul*vl*(L-ur-vr)))
    parts.append((A,O,w))
gain=4*I*sum(F(A-O,Q)*w for A,O,w in parts)
assert gain>F(197,10000)
print(fl(gain))
```
Actual output: A_low>=.03027489251406, O_low<=.02380658653017, gap>=.00646830598389; A_high>=.41818596239714, O_high<=.36773175428436, gap>=.05045420811278; I>=.465204945745331 (display rounded, exact rational retained); floor(gain*10^14)=2078329634105, so gain>=.02078329634105>.0207. The actual executed assertion was weaker (.0197), exact output verifies stronger .0207 with strict reserve for fixed small-prime sieve density tolerance. 512 outer cells and 131072 inner cells evaluated; no floating approximation used for directed certificate. The earlier exploratory SciPy quadrature was only diagnostic. Safe replacement conditional C_high>=.0207(1-2eta)H_X-o(H_X), with density tolerance chosen inside strict reserve. Gain increase 17.61% over old conservative .0176; not additive or global R09 closure.

## 4. Restart
The new combinatorial bound is proved without spectral assumptions; the numerical gain remains conditional on the actual .555 signed distribution and all sieve density/atom interfaces. Do not mark R09 or current-medium accepted, do not modify sibling sources. Continue integrated supplier check and sieve density tolerance; afterward seek larger disjoint gains rather than tiny reoptimization of the same narrow band. Original Richert residual and inherited R09 budgets unchanged. No Lean. DESIGN_INCOMPLETE.
