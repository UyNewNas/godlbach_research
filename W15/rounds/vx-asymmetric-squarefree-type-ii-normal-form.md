# W15 — asymmetric Vaughan splitting and squarefree Type II normal form
2026-12-13. Parent STATUS blob 461f3412ff4b5c20206ec0d7b189b786fb7ae4ba, commit 3a593db54db44bd5dcc6544c1c87381c011ba317. DESIGN_INCOMPLETE. Primary V_X four/five-prime criterion and global target every sufficiently large even X=p+rq, p,q prime, r=1 or prime, r²<=q unchanged. Read actual current STATUS and inherit exact .495 Rosser upper polynomial U(n)=sum_{d|n}rho(d) from vx-half-level-adaptive-vaughan-type-i-removal.md, actual B bad semiprimes plus three distinct primes >=X^.17, I=[X/4,3X/4], H=S(X)|I|/log²X. Previous gate W_*>=-.12-o(1) remains an alternative to V_X. No new positivity, original manuscript root/tail analytical inputs remain pending independent audit. This round proves a new normal form, including squarefree Type I removal; not a new Type II estimate.

## 1. Asymmetric cutoffs
Set T1(d)=floor(X^.497/d), T2=floor(X^.001). For d<=X^.495, T1>>X^.002,T2>>X^.001, dT1T2<=X^.498, and k=n/d>T1,T2 on I. Exact convolution identity (also Green–Tao, Quadratic uniformity of the Mobius function, Lemma 4.1, https://www.numdam.org/article/AIF_2008__58_6_1863_0.pdf#page=15) gives
 mu(k)=-sum_{a<=T1,b<=T2,ab|k}mu(a)mu(b)+sum_{a>T1,b>T2,ab|k}mu(a)mu(b).
Indeed (mu-M1)*(mu-M2)*1=mu-M1-M2+M1*M2*1, where Mi=mu restricted to the short ranges. No assertion that the actual B sequence is a nilsequence. The preceding unrestricted Type I proof applies to unequal cutoffs since both are polynomially long and modulus products obey the same bound. The d-dependence of beta disappears: beta(s)=sum_{b|s,b>T2}mu(b), and a>T1(d) iff da>X^.497.

## 2. Exact squarefree projection before the Vaughan split
Original unnormalized W_* H=sum_{n in I}mu(n)U(n)B(X-n) is supported on squarefree n EXACTLY, not by a density approximation. Insert mu²(n) before expanding. Then in Type I with n=dab h, d,a,b are squarefree and pairwise coprime, L=dab squarefree, h must be squarefree and (h,L)=1. Define I_sf as the sum with those constraints, rho(d)mu(d)mu(a)mu(b), a<=T1(d),b<=T2. We independently prove I_sf=o(H); the unrestricted prior Type I bound by itself would not justify restriction to squarefree n.

Use
 1_{(h,L)=1}mu²(h)=sum_{g|L,g|h}mu(g) sum_{j²|h,(j,L)=1}mu(j).
The restriction (j,L)=1 is legitimate because the first sum is zero unless h coprime L. Truncate g,j<=X^.0002. Every discarded term has n divisible by g² or j² with g or j>X^.0002 (for g, use g|L and h); the number of such n is O(X^.9998), and all expanded tuple multiplicities are bounded by fixed powers of tau(n). Cauchy and fixed divisor moments yield O(X^.9999 log^C X)=o(H). New modulus L g j²<=X^.4986< X^.499, and g,j coprime. Grouping by this modulus costs fixed divisor powers, no dependence on m; hence weighted classical convolution BV on actual B (as proved in previous report) applies with strict margin. Nonprimitive moduli can only count m sharing with X a prime >=X^.17, giving power-small weighted error by same divisor-moment argument. Replace coprime principal mass by |B| with the previous X^.83 harmonic correction. For squarefree L, g|L,(j,L)=1, phi(L g j²)=phi(L)g phi(j²).
Restore g,j sums IN PRINCIPAL ONLY. g tail <=tau(L)X^-.0002; j tail sum_{j>J}|mu(j)|/phi(j²)<<J^(-1+epsilon) by inverse-totient bound. Sum all remaining weights using divisor harmonic means and 1/phi(L), so tails times |B| are power-small. Then
 sum_{g|L}mu(g)/g=phi(L)/L,
 sum_{(j,LX)=1}mu(j)/phi(j²)=kappa_X h(L),
 kappa_X=prod_{p not dividing X}(1-1/[p(p-1)]),
 h(p)=(1-1/[p(p-1)])^-1 for p not dividing X, h extended multiplicatively to squarefree arguments.
X even, all p in products >=3; kappa_X bounded above and below, h(p)=1+O(p^-2), h(L) bounded. We have therefore proved
 I_sf=|B| kappa_X sum_{d}rho(d)mu(d) h(d)/d * J_{dX}(T1(d),T2)+o(H),
 J_M(U,V)=sum_{a<=U,b<=V,(ab,M)=1,(a,b)=1} mu(a)mu(b) h(a)h(b)/(ab).
Here h(p) for p not dividing M is the same local function above; excluded factors absent. All prime labels in B remain genuine.

## 3. Uniform two-variable harmonic cancellation for squarefree projection
For p not dividing M, J_M has local factor 1-h(p)(x+y)/p, x=p^-s,y=p^-t. For p dividing M factor is 1. Divide by (1-x/p)(1-y/p). Resulting coefficients on p^i,p^j are, for p not dividing M,
 p^(-i-j)[1-h(p)(1_{i>=1}+1_{j>=1})],
 and p^(-i-j) otherwise. For i=j=0 coefficient 1. Single-axis nonexcluded excess is O(p^-i-2), both positive axes O(p^-i-j); thus absolute Euler product converges uniformly away from excluded primes. For M<=X², absolute norm O(log^C X), fixed fractional moment (kl)^1/8 has norm X^o(1), by splitting excluded primes at log X and sum_{p|M}log p<=2log X, exactly as prior unrestricted lemma. Convolve with mu(a)/a and mu(b)/b; for k<=sqrt U,l<=sqrt V, both inner harmonic partial sums have arbitrary log savings by ordinary zeta zero-free/PNT. Tails bounded using fractional moment and harmonic logs. Therefore J_M(U,V)<<_A log^-A X uniformly for both U,V>=X^delta, fixed delta>0, U,V<=X. Sum d with 1/d and h(d) bounded, deduce I_sf=o(H). No new distribution theorem, no RH. This is independent of enhanced root/tail sieve audit.

## 4. Single clean bilinear normal form
On squarefree n=d a s, d,a,s squarefree and pairwise coprime. Group Q=da. The moving cutoff becomes Q>X^.497 and beta(s) fixed. For any squarefree Q,s coprime,
 sum_{d|Q}rho(d)mu(d)mu(Q/d)=mu(Q)U(Q).
This is exact, all support restrictions on d contained in rho; U(Q)>=0. Hence
 W_* H = S_clean(X)+o(H),
 S_clean=sum_{Q>X^.497,s>T2, Qs in I, (Q,s)=1}
       mu(Q) U(Q) mu²(s) beta(s) B(X-Qs).
No d-dependent truncation, no extra factorization count, all true B labels retained. Two fixed single-variable coefficients alpha(Q)=mu(Q)U(Q), gamma(s)=mu²(s)beta(s), both divisor-bounded, and only coprimality plus product-window restrictions remain. Ranges Q>X^.497,s>X^.001 (up to floor convention), Q<=X^(.999+o(1)), s<=X^.503. This is a real exact reduction, not a bound. On s>T2>1, beta(s)=-sum_{b|s,b<=T2}mu(b); that may help coefficient analysis, but does not imply a fixed sign. A sufficient gate S_clean>=(-.12-o(1))H still unproved; if established, previous .00557705H margin conditional on original root/tail. Squarefree projection is not an assumption that nonsquarefree integers are negligible; their total number is order X and only the original mu vanishes.

Optional separated common-gcd expansion: use 1_(Q,s)=1=sum_{c|Q,c|s}mu(c). Terms with c>X^.0005 have c²|n and total O(X^.99975 log^C X)=o(H) by divisor multiplicity and Cauchy. For squarefree c, Q=c v,s=c w, gcd(v,c)=gcd(w,c)=1, mu(Q)=mu(c)mu(v), mu²(s)=mu²(w), coefficient mu(c) outside from inversion cancels mu(c) from mu(Q). Thus
 S_clean=sum_{c<=X^.0005,mu²(c)=1} sum_{cv>X^.497,cw>T2,c²vw in I}
 [mu(v) U(cv)1_(v,c)=1] [mu²(w) beta(cw)1_(w,c)=1] B(X-c²vw)+o(H).
All coefficients independent between v and w, v>X^.4965,w>X^.0005, and c²<=X^.001. This is a family of mixed affine bilinear correlations at small square modulus. Cannot bound correction c>1 by treating all c>1 as rare: small square divisors are not negligible. No cancellation established here.

For completeness the earlier attempted unrestricted grouping gives exact mu(Q)U(Q/gcd(Q,s)) beta(s) before squarefree projection; after common gcd t and inclusion-exclusion e, combined c=te coefficient is mu(v)sum_{e|c}mu(c/e)U(ev)=mu(v)sum_{f|v}rho(cf), NOT mu(c)mu(v)sum U(ev). Initial test of the latter wrong positive formula failed at n=90,C=12,T=2; corrected and reran successfully. This is why the squarefree projection proof is preferable. Do not hide the failed sign attempt or infer positivity of unrestricted c corrections.

## 5. Actual finite checks and literature boundary
Actual container /mnt/data/w15/asymmetric_type_ii_checks.py ran successfully after correction: 19086 asymmetric convolution identities, 72000 grouped coefficient identities using genuine order-2 upper Bonferroni polynomials, 6972 gcd expansions, 4329 unrestricted combined square-modulus identities, 4206 signed sieve coefficient identities, 6600 squarefree projection identities, 44 exact density identities, 686 local Euler quotient coefficients, 3177 squarefree final regroupings. These are exact integer/Fraction finite checks; they supplement, not replace, the asymptotic proof. No claim tests used actual Rosser weights; they verify universal algebra for test upper polynomials.
Actually searched Green–Tao Lemma 4.1 and Lichtman https://arxiv.org/abs/2009.08969 (shift-averaged Mobius at primes); neither provides the remaining fixed-target B correlation. Hughes https://arxiv.org/abs/2612.15815 abstract has fixed affine forms, and its stated logarithmic savings do not directly cover c,v,w varying with X and actual sieve-weighted prime-product B. No full evaluation of that preprint or its hypotheses this round. Next pursue actual mixed bilinear sum with c² small and true B=uv or uvw; determinant lattice or spectral method must handle actual alpha and gamma, not arbitrary independent signs or shift averages. No repeated Type I work. Primary V_X still open; no Lean, no sibling edits, no unconditional global positivity. DESIGN_INCOMPLETE.
