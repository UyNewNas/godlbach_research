# W15-D21 — finite-rank parity correction below the first-mark half-level
2026-12-12. DESIGN_INCOMPLETE. Continues D20 commit 0d3182f3a72a1bce0ac9cb9085f802db8978c77f and D17 fba2b295e9e167c5bf7b1071d0900e794f7d9c89; read D20 and frozen sibling argument.tex blob 90234d94460f1d7d59982635d7bf54c9b19250da, sieve-appendix.tex blob bf8bae30ff18f21d716138af0cc6d9fbb4a80747, analytic-appendix.tex blob 7cf3bbb16cd8924565eb439e474e0674f04631da. Original target every sufficiently large even N=p+rq, p,q prime, r=1 or prime, r²<=q unchanged. No Lean, no shared STATUS/sibling edits, no R09 credit. New explicit sufficient one-sided signed gate, unconditional rank-four correction bound, and classical first-mark modulus range. Not a proof of the signed gate.

## 1. Replace D20 full Bonferroni by finite-rank correction
Set X=N, alpha=2/9, z=X^alpha, l=27/100, h=11/40. Keep actual r prime in [X^l,X^h], q integer in [X/(2r),3X/(4r)), P^-(q)>=z, and actual p=X-rq prime. Retain all marks as distinct labels; repeated prime factors of rq are negligible O(X^(1-alpha)) in aggregate since every factor >=z and each n=rq has bounded number of possible r. In exact identities below repeated factors allowed and Omega counts multiplicities. For large X, r²<=q since r³<=X^(3h)=X^.825<X/2; q>r. Since q<=3X/(4r), four prime factors >=z would imply q>=X^(8/9)>X^(1-l), impossible. Thus Omega(q) in {1,2,3}.
Define T actual target prime-q marked count; E actual even Omega(q)=2 count; C actual Omega(q)=3 count. All retain the same r interval, prime p, q roughness and radial window. Set S=sum_(r,q) 1_P(X-rq)1_(P^-(q)>=z)lambda(q) on that support and A=T+E+C. Exact identity
 S=-T+E-C, T=(A-S)/2-C=E-C-S>=-S-C.
This removes the need to sift q all the way to q^(1/3): the remaining false positives under the odd parity projector form only a labelled rank-four family. No growing Bonferroni expansion or tail estimate is needed for this implication. It does NOT estimate the remaining rough signed statistic S. D20's detector at cutoff >=q^(1/3) was exact even on the lower r band (the unnecessary q<r³ condition should not be treated as a prerequisite for that detector); only the alternative cutoff r needs q<r³. D20's displayed switched m interval should have read rdm in [X/2,3X/4), or dm in I_r, not rdm in I_r. New exact definitions avoid this issue. T counts each valid rq once because q>r and both prime.

## 2. Unconditional labelled rank-four cost
For squarefree rq of rank four, r in the specified band, write q=b1 b2 b3 with true primes >=z. Count q once by dividing the ordered triple by 3!, not 4! since r is a selected mark; multiple eligible r counted as separate marks. The classical finite prime-convolution BV + dimension-one upper sieve of D17 applies to this nonnegative bounded-multiplicity marked product source. Relevant standard convolution source: https://link.springer.com/article/10.1007/s40993-017-0089-3 (section 3), https://www.cambridge.org/core/journals/mathematika/article/abs/on-a-theorem-of-bombierivinogradov-type/9AF7EF206FB361D0CA79007056BBA341. No beyond-half theorem needed. For completeness use nonnegative product-box outer covers with fixed relative mesh, retaining actual ordered marks. On every box convolution BV with exact coprime mean at fixed theta<.5; nonunit mass from polynomial-size prime factors has total divisor-weighted remainder O(X^(1-alpha+o(1))) as D17. Then upper linear sieve on X-rb1b2b3 at cutoff X^(theta/2) has asymptotic bound K(theta)=4/theta times C_N/log X times unsifted count. Let theta->.5 and refine cover after X->infinity. This supplies K=8 in limsup, uniformly in even N. Source product multiplicity <=4! and squareful exceptions as above. H_N=C_N X/log²X.
By PNT and fixed exponent/radial box integration, unsifted labelled mass is (X/(4 log X)) * J, where
 J=(1/6) int_l^h du/u int_(t1,t2>=alpha, t3=1-u-t1-t2>=alpha) dt1 dt2/(t1 t2 t3).
For fixed u, simplex area is (1-u-3alpha)^2/2, denominator >=alpha^3. Therefore
 limsup C/H_N <= 2J <= [(1-3alpha-l)^3-(1-3alpha-h)^3]/(18 l alpha^3)
 =1333/1280000=.00104140625.
No overlapping rank-three estimate or assumed independence of marked r. All upper costs use this actual labelled count, not unmarked R4. In particular can adopt strict upper budget .00105 H_N eventually.

## 3. A single sufficient signed estimate
If one proves uniformly for every sufficiently large even X
 S(X) <= -.0012 H_X,
then T/H_X >= .0012-.00104140625-o(1)=.00015859375-o(1), hence eventually T>=.00015 H_X. This is a sufficient new signed gate, not an assertion of its truth. Unlike D20, one does not need a separate lower bound for A or the unsigned Bonferroni main term. For comparison the direct marked lower sieve at z=X^alpha has residual parameter (.5-u)/alpha<=1.035<2, so cannot deliver a positive ordinary lower here.
The first modulus r ell with ell<=z stays below X^(h+alpha)=X^(179/360), strict half-level reserve 1/360. The ordinary j=0,1 expansion terms can therefore be handled by classical BV with total divisor multiplicity (exclude r|X, ell|X; actual prime p is much larger than either). This is just a first-level check; a full expansion of roughness would still contain higher terms. We intentionally do NOT expand S into a full Bonferroni series; the roughness is kept as an arithmetic coefficient. No claim of solving S using BV alone.
Equivalent actual gate with prime log weights: S_log=sum lambda(q) log(p) on same support. One may use signed estimates with additive error o(H_X log X) only after controlling absolute total A=O(H_X) by classical switched rank-two, rank-three, rank-four upper bounds with the marked geometry and fixed exponent floors. Since log(p)=log X+O(1), S_log=log X S+O(H_X). All bounds for A follow by same classical source upper for each finite rank and positive finite simplex integrals. Thus a sufficient log-weighted gate is S_log<=-.0012 H_X log X + o(H_X log X), with reserve as above.

## 4. Explicit heuristic sign benchmark, not a theorem
Under usual prime-pair singular-series heuristic for these labelled prime products, factor 2 C_N and radial length X/4 yield coefficient 1/2 times geometric measures. For rank one q the density kernel is 1/[u(1-u)]; for rank two q (ordered factors divided by 2) it is log((1-u-alpha)/alpha)/[u(1-u)]. Rank three q has negative sign in S, helping the proposed upper bound. Hence the model negative signed coefficient is at least
 (1/2) int_l^h [1-log((1-u-alpha)/alpha)]/[u(1-u)] du
 >= (h-l)[1-log((1-l-alpha)/alpha)]/[2h(1-h)]
 > .0021772.
This is a directed lower bound on a GEOMETRIC MODEL, not a lower bound on -S of actual primes. The model margin over the unconditional correction cap is >.0011357. The proposed -.0012 gate requires a sizeable portion of the expected signal, but no exact asymptotic or zero-mean conjecture. A possible research strategy is a one-sided comparison to this explicit signed model, with error <.00097 H_X; no such comparison established. D19 density-matched parity models demonstrate why unsigned divisor data cannot prove this gate: on even-Omega(n) model a_+, lambda(q)=-1 (r prime), whereas on odd-Omega(n) model a_-, lambda(q)=+1; both satisfy the unsigned distribution and classical switched cap, but the signed statistic can have opposite signs. Model a_- has positive mass from genuine marked rank-three n, by nonempty simplex and PNT, so the negative gate is not a consequence of those inputs. This is not an obstruction to all coupled proofs.

## 5. Frozen sibling audit
Frozen proposition current-medium in argument.tex estimates signed SUM OVER MODULI of discrepancy of alpha(n)beta(m) for nm congruent to a modulo ell, with three separate gamma_i factors, one-bounded rough SW alpha, divisor-bounded beta, and explicit length/factorization conditions. It is not an estimate for sum lambda(q) 1_P(X-rq) at a fixed additive target. Even if beta=lambda(q) satisfies divisor bounds, prime condition X-rq remains a separate shifted linear constraint, not a congruence discrepancy to a product modulus on the right side of that proposition. In the frozen paper a prime-source lower tree at nu=249/448 uses particular admitted coefficients (starting exponents 417/5000 and 19/125, first square automatic there, subsequent even cubes, selected-complement gates); not an arbitrary AP theorem at nu. Direct transfer to D20 high r band would require new realization and control of actual signed prime correlation. If treating r as the first unselected lower-tree slot, 2u<nu fails for u>=249/896, so cannot simply reuse the full old tree; this observation is specific to that attempted realization, not a universal necessary condition for marked-prefix methods. Stop direct black-box transfer. New narrow band first-level below .5 makes this high-level audit unnecessary for ordinary j=0,1.
Related technique literature checked abstracts: Ford–Maynard https://arxiv.org/abs/2407.14368 (Type I/II framework), Matomaki–Zuniga-Alterman https://arxiv.org/abs/2405.19063 (weighted switching). Neither abstract supplies this signed fixed-target statistic. No PDF analyzed.

## 6. Executed checks
Actual container Fraction script:
```python
from fractions import Fraction as F
a=F(2,9); l=F(27,100); h=F(11,40)
U=((1-3*a-l)**3-(1-3*a-h)**3)/(18*l*a**3)
x=(1-l-a)/a; z=(x-1)/(x+1); n=24
logup=2*sum(z**(2*j+1)/F(2*j+1) for j in range(n))+2*z**(2*n+1)/((2*n+1)*(1-z*z))
L=(h-l)*(1-logup)/(2*h*(1-h))
assert U==F(1333,1280000)
assert h+a==F(179,360)
assert U<F(12,10000) and L>F(2,1000) and L-U>F(8,10000)
print(U,float(U),float(L),float(L-U))
```
Output .00104140625, .002177228534844288, .0011358222848442882. Finite actual SymPy check for q<7^4 with least prime >=7, 639 cases (354 rank one,254 rank two,31 rank three), both exact prime identity and signed lower inequality passed. These validate combinatorial formulas only. Next research: direct S with actual rough coefficient via shifted convolution/Type II, or a genuinely coupled one-sided comparison; if cannot supply, retain this explicit conditional gate and return R09. No new unconditional final positivity, no Lean, no shared status edits. DESIGN_INCOMPLETE.
