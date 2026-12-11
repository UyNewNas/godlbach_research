# W15 — clean high-mark extraction and a sub-two-thirds signed-sieve gate
Date 2026-12-12. Parent STATUS commit 9549a9551ffbb55f31388cc2b07eb53cb54c9e7e. DESIGN_INCOMPLETE. Locked target every sufficiently large even N=p+rq, p,q prime, r=1 or prime, r²<=q. Two alternative sufficient gates, not additive to R08/R09 or each other. New unconditional marked rank4 upper, conditional positive margin. No proof of the needed signed distribution.

## 1. Zero-contamination high-mark gate
On central prime p and n=N-p rough at h=.24, take J'=[.29,.33]. Even Omega(n) is 2 or4; rank4 forces every factor exponent <=1-3h=.28, hence no J' mark. Rank2 J' mark unique, legal since 3*.33<1 (fixed central constants absorbed as X grows). Thus G_J'=(U_J'+L_J')/2+o(H_X), with the U,L definitions in the previous report, and any fixed strictly positive lower for U_J'+L_J' suffices. Repeated primes cost o(H_X). This removes the entire prior four-factor payment, at the cost of a smaller mark domain; no assertion that the new lower is easier. High cutoff signed/unsigned supplier remains unavailable.

## 2. New small-mark residual family
X=N even, central p in I=[.01X,.99X], n=X-p. Let a=1/10000,b=1/5000, r prime in [X^a,X^b] coprime X, u=log_X r. Set h=3167/10000=.3167, theta=651/1000=.651. Define E as count of actual pairs (p,r) with r|n, P^-(n/r)>=X^h, lambda(n)=+1. It is an even-sign nonnegative selection. Since r<X^h, r is unique in such n. Since 4h>1-a, n/r has at most three prime factors counting multiplicity; lambda(n)=+1 forces the quotient's Omega odd, thus 1 or3. If quotient prime q, r²<=q since h>2b. Let G be these rank2 pairs; C be the marked rank4 pairs. Exactly E=G+C (the unit quotient cannot have odd Omega; central n excludes it anyway). No arbitrary large rank contamination.

## 3. Actual unconditional marked rank4 cost
For C, discard n with repeated prime factor >=X^a at O(X^(1-a+o(1))) even with bounded mark multiplicity. Write n=r t1 t2 q, X^h<=t1<t2<q, q largest residual prime, fix A=r t1 t2, Y=X/A. Then Y>=X^((1-u)/3+o(1)), polynomial. If gcd(A,X)>1, central prime p=X-Aq would equal a factor of A, impossible (each factor <=X^(1-h-a)<<X). For coprime A, sieve prime q for X-Aq prime in [.01Y,.99Y], at level Y^.49, cutoff Y^.2. Ordinary prime BV uniform in residue, interval and A, dimension-one upper F(2.45)=2exp(gamma)/2.45, Mertens factor S(AX)=(1+o(1))S(X) (extra primes >=X^a). Primes dividing X or A can be omitted as in previous report. Per tuple count <=(4.1+o(1)) S(X)Y/log²Y. Errors summed by sum Y=O(X) for fixed exponent ranges. Actual count divided by H_X=S(X)X/(2log²X) is bounded by
  8.2 int_a^b du/u int_{h<=t1<=t2<=v, v=1-u-t1-t2} dt1 dt2/(t1 t2 v²)+o(1).
Here the variable names t1,t2 now denote log exponents. Fixed central endpoint constants and prime ordering yield o(1) boundary contributions. Sorted residual simplex area=(1-u-3h)^2/12, since labelled area is slack²/2 and permutations divide by 3! (Jacobian one). v>=(1-u)/3, t1,t2>=h. Therefore
  C/H_X <= B log(b/a)+o(1),
  B=8.2*9*(1-a-3h)^2/[12 h²(1-b)²].
This is actual classical switching upper, not independent-profile estimate. It specializes previous general upper to the marked narrow residual rank3 region and retains r harmonic mass exactly. Does not require any signed theorem.

## 4. Precise sufficient single weighted discrepancy
Let M=Li(.99X)-Li(.01X). For each r use standard dimension-one Rosser lower coefficient rho_r^-(d) on squarefree d<=X^theta/r, primes<X^h, coprime rX, with local g_X(l)=1/(l-1) on allowed primes. Removing r from the sieve causes no discrepancy for squarefree n; n divisible by r² negligible even for the weighted divisor sum by divisor bound X^o(1). For d coprime rX put
  A_rd = #{p prime in I:p=N mod rd},
  L_rd = sum_{p prime in I,p=N mod rd} lambda(N-p),
  R = (1/2) sum_r sum_d rho_r^-(d) [ A_rd-M/phi(rd)+L_rd ].
Use nonnegative (1+lambda(n))/2 before applying lower sieve. Then
  E >= (1/2) M sum_r 1/phi(r) sum_d rho_r^-(d)/phi(d)+ R - o(H_X).
The lower coefficient main term is the ordinary linear-sieve f(s) asymptotic with s=(theta-u)/h in (2,3); dimension condition uniform, Mertens V_X(X^h)~exp(-gamma)S(X)/(h log X) excluding r only changes factor 1+o(1). This density calculation is independent of any analytic distribution claim. Therefore
  E/H_X >= integral_a^b [2*.98/(theta-u)] log((theta-u)/h-1) du/u + R/H_X - o(1).
The exact weighted discrepancy R contains BOTH unsigned distribution error and signed prime-complement sum; no claim that signed cancellation alone suffices at level .651. Only a single one-sided estimate is required for these particular coefficients and mark domain, not all moduli up to theta. A signed absolute BV plus ordinary BV at .651 would be sufficient but much stronger than necessary. Standard prime BV stops at .5; cannot apply it at .651. No reset of the physical level; residual support X^theta/r.

## 5. Directed rational certificate and final conditional gate
Use x=(theta-b)/h-1=3341/3167. Lower log x>=2(x-1)/(x+1), lower reciprocal 1/(theta-a). Executed container Fraction:
from fractions import Fraction as F
T,h,a,b,c=map(F,['.651','.3167','.0001','.0002','.01'])
x=(T-b)/h-1
A=2*(1-2*c)/(T-a)*2*(x-1)/(x+1)
B=F('8.2')*9*(1-a-3*h)**2/(12*h*h*(1-b)**2)
margin=(A-B)*F(2,3)
assert 2<(T-b)/h<(T-a)/h<3
assert 4*h>1-a and h>2*b
assert A>F('.1610') and B<F('.1522') and margin>F('.0059')
Actual exact outputs A=1705200/10590143, B=38130615000000/250646936139889, margin=15729659985195815200/2654386896233292514127. Since b/a=2 and log2>2/3 by atanh, G/H_X>=.0059+R/H_X-o(1). Hence R>=(-.005-o(1))H_X suffices, yielding G>= (.0009-o(1))H_X. This is a conditional direct W15 theorem at theta=.651, strictly below the zero-rank4 threshold 2/3 approached for tiny marks; buying the small rank4 volume permits reducing distribution level below 2/3. Not a lower bound on the optimal achievable theta; no claim the target is proved. Mark r much smaller than h, not same as earlier high mark J'.

## 6. Audit of candidate external signed distribution
Actually opened Aquila, Möbius and Liouville on prime complements in arithmetic progressions, 2026-12-10, https://hexagonmath.org/pdf/2612.00985v1, pp1–2 screenshot and text. Theorem A(J) for q_k=1 controls log-prime-weighted absolute sums on eligible squarefree k<=X^theta by X(log X)^(-c) sum_k 1/phi(k)+X(log X)^(-A), conditional H2' and zero-free input, with c<.1 or c<.5 for stronger affine input. On central interval partial summation gives unweighted X(log X)^(-1-c) sum 1/phi(k)+X(log X)^(-A). A full dyad has harmonic mass O(1), still too weak by a log power for o(H_X), which needs saving >1 in that generic bound. For all r,d in our lower coefficient, sum 1/phi(rd)=O(log X) by harmonic prime-mark mass O(1); even assuming Theorem A the direct absolute estimate is O(X(log X)^(-c)), not o(H_X). Generic full-support absolute method would need c>2, or a stronger estimate using coefficient cancellation or much smaller effective harmonic mass. This is a limitation of applying the displayed bound as-is, not a proof that the actual R is large or that every use of the paper fails. Ordinary discrepancy at .651 remains independent. The conditional inputs of Theorem A are not independently validated. Also retrieved Matomaki-Zuniga-Alterman Weighted sieves with switching (published), https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philological-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C ; switching weights are a useful technique but no moving-residue signed supplier extracted. No new sibling theorem audited this round.

## 7. Restart
Attack R directly by keeping the signed/unsigned combination and real Rosser coefficients, with common Q; do not claim .651 ordinary BV or use Aquila J bound at the wrong scale. The alternative original R08/R09 and .30 replacement route remain open. No Lean verification. DESIGN_INCOMPLETE.
