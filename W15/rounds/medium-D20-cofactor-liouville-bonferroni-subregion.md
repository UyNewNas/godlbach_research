# W15-D20 — cofactor Liouville detector and finite Bonferroni route on a subregion
2026-12-12. DESIGN_INCOMPLETE. Parent D19 0ed7c727c0820b055876f776b7bfa8bbd900dd7a; D18 581b1c2aa25938e8ccd94da54e730d37f99725ef. Original target unchanged: every sufficiently large even N=p+rq, p,q prime, r=1 or prime, r²<=q. This is a new direct subregion architecture, not a proved lower bound. No Lean, no shared STATUS, no sibling edits, no R09 credit.

## 1. New exact cofactor detector: use lambda(q), not lambda(n)
Let X=N, n=N-p in [X/2,3X/4], and choose a prime r in
 X^(2/9+eps) < r <= X^(1/4-eta)
with fixed eps,eta>0. Put q=n/r when r|n. Then
 q <= 3X/(4r), and r^4 >= X^(1+4eps) > 3X/4 >= n
for large X. Hence q<r^3. Also r^3 <= X^(3/4-3eta) <= X/2 <= n, so r²<=q. Since q is much larger than r, if q is prime, r is the unique smaller prime factor of n and the representation is a valid target representation.

For any integer q in this range define z_r=(3X/(4r))^(1/3), so z_r>=q^(1/3). Let k=omega(q; z_r)=#{ell prime: ell<=z_r, ell|q}. If k=0, every prime factor of q exceeds q^(1/3), so Omega(q)<=2. Therefore:
- q prime: lambda(q)=-1;
- q composite: Omega(q)=2 and lambda(q)=+1 (including a prime square);
- q=1: lambda(q)=+1.
Thus the exact pointwise identity on k=0 is
 1_P(q)=(1-lambda(q))/2.
This avoids the D19 whole-n parity ambiguity: the sign is applied to the cofactor after selecting a target-scale prime r. It automatically removes the rank-three obstruction on this subregion.

## 2. Exact finite Bonferroni lower envelope
For odd J define
 B_J(q;z_r)=sum_(j=0)^J (-1)^j binom(omega(q;z_r),j).
For k=0, B_J=1. For k>=1,
 B_J=(-1)^J binom(k-1,J)<=0
(with binomial zero if J>=k). Since (1-lambda(q))/2 is either 0 or 1, and k=0 gives the exact prime detector above, we obtain the pointwise inequality
 1_P(q) >= (1-lambda(q))/2 * B_J(q;z_r)
for every q<=3X/(4r), every odd J. This is exact, no probabilistic approximation. The negative values when k>=1 are the Bonferroni correction; they cannot simply be discarded.

Define R_{eps,eta}(X)={r prime: X^(2/9+eps)<r<=X^(1/4-eta)} and I_r=[X/(2r),3X/(4r)]. Then
 T_{eps,eta}(N)=sum_(r in R) sum_(q in I_r) 1_P(N-rq) 1_P(q)
is a subcount of the desired representations, and
 T_{eps,eta}(N) >= 1/2 sum_(r in R,q in I_r) 1_P(N-rq)(1-lambda(q))B_J(q;z_r).
No duplicate target representations: if q is prime, q>r and r is the unique smaller factor. If q is composite, the parity projector vanishes on k=0 and the Bonferroni term is nonpositive on k>=1.

## 3. Positive geometric mass retained
The target small-factor exponent t=log_X r lies in [2/9,1/3]. This new branch keeps only [2/9+eps,1/4-eta]. Its reciprocal-exponent mass is
 I(eps,eta)=log( ((1/4-eta)/(3/4+eta)) / ((2/9+eps)/(7/9-eps)) ).
As eps,eta decrease to zero,
 I(eps,eta)->log(7/6)=0.154150679827258...
This is 27.55% of the full target exponent mass log(7/4); it is smaller than the [1/4,1/3] band but has a crucial modulus advantage. Under the standard prime-pair singular-series heuristic 2 C_N, the expected count is
 T_{eps,eta}(N) ~ (1/2) I(eps,eta) H_N,
so the limiting benchmark is 0.0770753399 H_N. This is only a heuristic main-term benchmark, not a theorem or proof credit.

The exponent of the largest first-level modulus r z_r is
 u+(1-u)/3=(1+2u)/3.
For u<=1/4-eta this is <=1/2-2eta/3. Thus choose total BV level D=X^(1/2-delta) with 0<delta<2eta/3: every first-level divisor modulus r ell, ell<=z_r, lies strictly below D. This is why the branch stops at 1/4; for u>1/4 even the first-level cutoff can cross the half-level.

## 4. What classical BV does and does not supply
Expand binom(k,j) over squarefree d|q with omega(d)=j and P^+(d)<=z_r. Since p=N-rq, the condition d|q is exactly p≡N (mod rd). For j=0,1, the total modulus rd<=D (with a strict power reserve); after grouping by m=rd, the multiplicity of r choices is <=omega(m)<=tau(m), so divisor-weighted Bombieri–Vinogradov plus Siegel–Walfisz handles the ordinary prime-counting component uniformly in the residue N. Terms with (N,rd)>1 vanish for p in this large interval. The endpoint interval is fixed [X/4,X/2], and prime powers are negligible after standard divisor-moment bounds.

For j>=2, d can be as large as z_r^j and
 log_X(r z_r^j) <= u+j(1-u)/3.
At j=2 this is (2+u)/3>=2/3, far above 1/2. Thus classical BV cannot evaluate the full higher Bonferroni terms one modulus at a time. Also the signed component is not a BV remainder:
 lambda(q)=lambda(d)lambda(q/d), so it requires a coupled estimate for lambda(m) against primes N-rd m, with the moving coefficient rd and moving intercept N. Do not call it zero by Liouville PNT.

A useful precise missing input is a *uniform moving reflected-prime transfer* for the truncated signed sum
 E_N(J,D)=sum_(r in R) sum_(j<=J) (-1)^j
   sum_(d squarefree, omega(d)=j, P^+(d)<=z_r, rd<=D)
     mu(d)lambda(d)
     sum_(m: rd m in I_r} Lambda_P(N-rd m) lambda(m),
where Lambda_P(x)=log(x)1_{x prime}. Need compare E_N with an explicitly evaluated Cramer/presieved model main term, uniformly for every even N, and control the omitted d>D/r tail with a divisor-square mean/exponential moment. A zero-main-term cancellation assertion is not justified: the model signed term may contain the prime-vs-semiprime main contribution. A successful proof needs the combined ordinary-minus-signed main to be strictly positive.

## 5. Transfer audit: useful new literature, but no direct theorem import
- Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, arXiv:2612.15815 (2026-12-09), Theorem 3 and Corollary 10: for each fixed nonzero shift nu, prime sums of f(p+nu) are compared to a Cramer presieved model, and lambda(p+nu) has cancellation; rough shifted values split by Mobius sign. This is highly relevant methodology. It does NOT directly cover N-rq: here the prime is N-rq, the multiplicative argument q has reflected slope, r grows like X^u, the modulus rd grows with X, and the desired estimate is uniform for every moving even N. The paper explicitly treats fixed nu; its Theorem 12 is an almost-all cofactor result, not a fixed-every-N theorem. Do not substitute it for E_N.
- Arneth–Borros, *Finite Bonferroni–Liouville Transfer...* (Zenodo 23560521, 2026-10-22) describes an architecture combining a nonnegative parity projector, odd shifted Bonferroni truncation, divisor-square means and exponential moments, and a coupled Liouville progression estimate. Its abstract explicitly leaves the coupled estimate and one-sided comparison with the actual prime sequence as remaining inputs. It is an architecture to adapt to the marked r-source, not a theorem for this source. Detailed lemma transfer not verified in this round.
- Ford's sieve notes give the standard Selberg parity model: even/odd Liouville classes can have essentially identical divisor data even at level x^(1-o(1)), while rough counts differ. The notes explicitly say bilinear-form hypotheses are additional inputs needed to distinguish primes from semiprimes. This independently supports D19's stop condition.
- Chen switching: the standard strategy first gets a lower bound for a P3-type source, then switches and sieves the prime variable to remove triple products. Our cofactor parity projector is a target-specific alternative; it still needs the new moving signed estimate.

## 6. Exact next gates / stop signals
A. Prove the odd-Bonferroni tail for k=omega(q;z_r) with a growing J, uniformly after summing over r and p, including all d>D/r. The trivial pointwise bound is insufficient; use divisor-square mean and exponential moments, as in the Gold43 architecture, but prove them for this r-dependent cutoff.
B. Establish the coupled reflected-prime transfer E_N(J,D) with its actual Cramer main term for every even N. A fixed-shift theorem or an almost-all-N mean square is not enough.
C. Evaluate the ordinary finite model and show ordinary-minus-signed main >= c(eps,eta) X/log X before division by log X. If the signed main cannot be evaluated, stop; do not assume cancellation.
D. If A or B fails, return to direct Type-II for the two-prime source Psi_N(ab), not another lower-only W1 round.
E. Keep the complementary target exponent band [1/4,1/3] separate; it has mass log(3/2) but the first-level modulus crosses the classical half-level. Do not mix constants across bands.

## 7. Checks and state
Exact rational checks: for odd J=1,3,5,7,9 and every k=0,...,99, B_J(k)<=1_(k=0). Exponent identity
 (1/2-delta-u)-(1-u)/3=(1-4u)/6-delta
is positive throughout u<=1/4-eta if delta<2eta/3. For eps=eta=1/1000 and delta=1/10000, the minimum reserve is 0.000566666... in the exponent. The limiting integral is log(7/6)=0.15415067982725827; retained fraction of full target mass is log(7/6)/log(7/4)=0.275458... (approx).
No analytic signed estimate proved; no Bonferroni tail proved; no Lean; no new positive theorem credit. GitHub archive only. DESIGN_INCOMPLETE.
