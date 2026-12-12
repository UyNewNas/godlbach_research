# W15-D20 — cofactor Liouville detector and finite Bonferroni route on the upper target band
2026-12-12. DESIGN_INCOMPLETE. Parent D19 0ed7c727c0820b055876f776b7bfa8bbd900dd7a; D18 581b1c2aa25938e8ccd94da54e730d37f99725ef. Original target unchanged: every sufficiently large even N=p+rq, p,q prime, r=1 or prime, r²<=q. This is a new exact subregion architecture, not a proved lower bound. No Lean, no shared STATUS, no sibling edits, no R09 credit.

## 1. Corrected exponent window and exact cofactor detector
Let X=N, n=N-p in [X/2,3X/4], and choose a prime r in
 X^(1/4+eps) < r <= X^(1/3-eta)
with fixed eps,eta>0. Put q=n/r when r|n. Then
 q <= 3X/(4r), and r^4 >= X^(1+4eps) > 3X/4 >= n
for large X, hence q<r^3. Also
 r^3 <= X^(1-3eta) <= X/2 <= n
for large X, hence r²<=q. Moreover q>=X/(2r)>>r, so if q is prime, r is the unique smaller factor and gives a valid target representation.

Define z_r=(3X/(4r))^(1/3), so z_r>=q^(1/3), and k=omega(q;z_r)=#{ell prime: ell<=z_r, ell|q}. If k=0, every prime factor of q exceeds q^(1/3), so Omega(q)<=2. Therefore on k=0:
- q prime: lambda(q)=-1;
- q composite (including a prime square): Omega(q)=2 and lambda(q)=+1;
- q=1: lambda(q)=+1.
Thus 1_P(q)=(1-lambda(q))/2 exactly on k=0. This applies Liouville to the cofactor after extracting a target-scale prime r, rather than to the full n as in D19; it removes the rank-three obstruction on this subregion.

## 2. Exact finite Bonferroni lower envelope
For odd J define
 B_J(q;z_r)=sum_(j=0)^J (-1)^j binom(omega(q;z_r),j).
For k=0, B_J=1. For k>=1,
 B_J=(-1)^J binom(k-1,J)<=0
(with binomial zero if J>=k). Since (1-lambda(q))/2 is either 0 or 1, and k=0 gives the exact prime detector above, we obtain
 1_P(q) >= (1-lambda(q))/2 * B_J(q;z_r)
for every q<=3X/(4r), every odd J. This is an exact pointwise inequality. The negative values when k>=1 are the Bonferroni correction; they cannot simply be discarded.

Let R_{eps,eta}(X)={r prime: X^(1/4+eps)<r<=X^(1/3-eta)} and I_r=[X/(2r),3X/(4r)]. Then
 T_{eps,eta}(N)=sum_(r in R) sum_(q in I_r) 1_P(N-rq)1_P(q)
is a subcount of the desired representations, and
 T_{eps,eta}(N) >= 1/2 sum_(r in R,q in I_r) 1_P(N-rq)(1-lambda(q))B_J(q;z_r).
No duplicate target representations: if q is prime, q>r and r is the unique smaller factor. If q is composite, the parity projector vanishes on k=0 and the Bonferroni term is nonpositive on k>=1.

## 3. Positive geometric mass retained
The full target small-factor exponent interval is [2/9,1/3]. This branch keeps [1/4+eps,1/3-eta]. Its reciprocal-exponent mass is
 I(eps,eta)=log( ((1/3-eta)/(2/3+eta)) / ((1/4+eps)/(3/4-eps)) ).
As eps,eta decrease to zero,
 I(eps,eta)->log(3/2)=0.405465108108164...
This is 72.45% of the full target exponent mass log(7/4). Under the standard prime-pair singular-series heuristic 2 C_N, the expected count is
 T_{eps,eta}(N) ~ (1/2) I(eps,eta) H_N,
so the limiting benchmark is 0.2027325541 H_N. This is only a heuristic main-term benchmark, not a theorem or proof credit.

## 4. The 5/9 exponent coincidence with the sibling high-level branch
Write u=log_X r. The largest first-level modulus is
 r z_r = X^(u+(1-u)/3+o(1)) = X^((1+2u)/3+o(1)).
On u<=1/3-eta this exponent is at most
 5/9 - 2eta/3 + o(1).
The sibling W15 high-level source records nu=249/448, and
 249/448 - 5/9 = 1/4032 > 0.
Thus its advertised exponent is numerically just above the 5/9 first-level threshold for this whole band. This is a striking exponent match and a worthwhile transfer target.

However, it is NOT an automatic transfer. The sibling supplier in W15.020 is for the two-prime product source Psi_N(ab) with a,b both prime and congruences on ab. Our current Bonferroni expansion requires distribution for the reflected prime p=N-rd m in residue classes modulo rd, with r prime, d smooth and m unrestricted/multiplicatively weighted; its signed part carries lambda(m). These are different coefficient families. The .55580357 source theorem cannot be cited as a generic prime AP theorem to moduli X^(5/9). First prove the exact source transfer, selected-complement square tests and coprimality main term for this r,d,m family. The exponent match motivates that audit; it does not pass it.

## 5. What classical BV and higher-level dispersion do and do not supply
Expand binom(k,j) over squarefree d|q with omega(d)=j and P^+(d)<=z_r. Since p=N-rq, d|q is exactly p≡N (mod rd). For j=0,1 the largest modulus is rd<=X^(5/9-2eta/3+o(1)); this is above the classical half-level for most of the band. Thus classical BV alone does NOT evaluate even all first-level terms. A valid supplier must be the sibling-specific nu=249/448 theorem only after its source family is shown to match, or a new reflected-prime dispersion theorem.
For j>=2,
 log_X(r z_r^j) <= u+j(1-u)/3;
at j=2 this is (2+u)/3, which is >=3/4 at u=1/4 and approaches 7/9 at u=1/3. These terms lie far beyond 5/9 and cannot be estimated one modulus at a time by the sibling first-level result either. The Bonferroni tail needs a divisor-square mean/exponential-moment supplier, not a generic BV assertion.
The signed component is not a zero-mean Liouville sum:
 lambda(q)=lambda(d)lambda(q/d), so it requires a coupled estimate for lambda(m) against primes N-rd m, with moving coefficient rd and moving intercept N. The signed model main term may be nonzero; it must be evaluated, not assumed to cancel.

A precise missing input is a *uniform moving reflected-prime transfer* for
 E_N(J,D)=sum_(r in R) sum_(j<=J)
   sum_(d squarefree, omega(d)=j, P^+(d)<=z_r, rd<=D)
     mu(d)lambda(d)
     sum_(m: rdm in I_r} Lambda_P(N-rd m)lambda(m),
where Lambda_P(x)=log(x)1_{x prime}. The coefficient mu(d)=(-1)^j is the Bonferroni sign; do not insert a second (-1)^j. Need compare E_N with an explicitly evaluated Cramer/presieved model main term, uniformly for every even N, and control omitted d>D/r terms with divisor-square means and exponential moments. A zero-main-term cancellation assertion is not justified. A successful proof needs the combined ordinary-minus-signed main to be strictly positive.

## 6. Transfer audit: relevant recent methods, no direct theorem import
- Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, arXiv:2612.15815 (2026-12-09), Theorem 3 and Corollary 10: for each fixed nonzero shift nu, prime sums of f(p+nu) are compared to a Cramer presieved model, and lambda(p+nu) has cancellation; rough shifted values split by Mobius sign. This is highly relevant methodology. It does NOT directly cover N-rq: the prime is N-rq, the multiplicative argument q has reflected slope, r grows like X^u, the modulus rd grows with X, and the desired estimate is uniform for every moving even N. The paper explicitly treats fixed nu; its Theorem 12 is an almost-all cofactor result, not a fixed-every-N theorem. Do not substitute it for E_N.
- Arneth–Borros, *Finite Bonferroni–Liouville Transfer...* (Zenodo 23560521, 2026-10-22) describes an architecture combining a nonnegative parity projector, odd shifted Bonferroni truncation, divisor-square means and exponential moments, and a coupled Liouville progression estimate. Its abstract explicitly leaves the coupled estimate and one-sided comparison with the actual prime sequence as remaining inputs. It is an architecture to adapt to the marked r-source, not a theorem for this source. Detailed lemma transfer not verified in this round.
- Ford's sieve notes give the standard Selberg parity model: even/odd Liouville classes can have essentially identical divisor data even at level x^(1-o(1)), while rough counts differ. Bilinear-form hypotheses are additional inputs needed to distinguish primes from semiprimes.
- Chen switching supplies a precedent for changing the sieved variable and estimating switched product sources. Our cofactor parity projector is a target-specific variant; its new moving signed estimate remains open.

## 7. Exact next gates / stop signals
A. Prove the odd-Bonferroni tail for k=omega(q;z_r) with a growing J, uniformly after summing over r and p, including all d>D/r. The trivial pointwise bound is insufficient; adapt divisor-square mean and exponential moments to this r-dependent cutoff.
B. Audit whether the sibling nu=249/448 product-source theorem can be extended from Psi_N(ab) to the actual r,d,m reflected-prime family, including selected-complement square tests and exact coprime main term. The 5/9 match alone is not evidence of transfer.
C. Establish the coupled reflected-prime transfer E_N(J,D) with its actual Cramer main term for every even N. A fixed-shift theorem or an almost-all-N mean square is not enough.
D. Evaluate the ordinary finite model and show ordinary-minus-signed main >= c(eps,eta) X/log X before division by log X. If the signed main cannot be evaluated, stop; do not assume cancellation.
E. If A or B fails, return to direct Type-II for the two-prime source Psi_N(ab), not another lower-only W1 round.
F. Keep the complementary target exponent band [2/9,1/4] separate; it has mass log(7/6) but does not satisfy q<r^3, so the cofactor parity detector above is not exact there.

## 8. Checks and state
Exact rational checks: for odd J=1,3,5,7,9 and every k=0,...,99, B_J(k)<=1_(k=0). Exponent identity
 (1/2-delta-u)-(1-u)/3=(1-4u)/6-delta
shows the classical half-level fails once u>1/4; this is why the sibling 5/9-level transfer is needed. The modulus exponent identity (1+2u)/3 and exact gap 249/448-5/9=1/4032 were checked symbolically. The limiting integral is log(3/2)=0.4054651081081644; retained fraction log(3/2)/log(7/4)=0.724541939040064.
No analytic signed estimate proved; no Bonferroni tail proved; no high-level transfer accepted; no Lean; no new positive theorem credit. Corrected D20 archive. DESIGN_INCOMPLETE.
