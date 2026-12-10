# R202.3 Conductor — full Pascadi theorem audit at the original large-multiplier scale
Parent R202.2 commit 2b9393159ef2e54f6bea28387d5b7076c6d302e3. FROZEN_NO_ADMITTED_RESTART / NOT_PROVED.
Read the unchanged R37.3 target and its exact stopping JSON. Preserve fixed N, x=2N/3, m=st, c=pr, the original true-prime roles, windows, units, h masks (which may depend on c), common large multiplier, endpoint difference and cross-source recombination. The original kernel is
K_c(h;m)=e(-N h inverse(m mod c)/c) [e(hx/(cm))-e(hx/(2cm))].
Original scale parameters are M~x^b, C~x^Gamma, H=CM/x, with b in (.57,.58], Gamma in (.51,.55], and h_* = log H/log x = b+Gamma-1 in (.08,.13]. The original restart gate remains E_F<<x^(2-Gamma-2omega-eta), with the recombination loss omega retained, or a strict actual o(x) consumer with every cost paid.

## 1. New source access: the complete Theorem 3.10 right-hand side
The full PDF of Alexandru Pascadi, “Sums of Kloosterman fractions and applications”, arXiv:2611.34917v1, is now accessible and Theorem 3.10 was read in full. It bounds, for arbitrary separate sequences alpha_m, beta_n, nu_a and (m,n)=1,
sum_{m~M,n~N} sum_{a~A} alpha_m beta_n nu_a e(theta a inverse(m mod n)/n)
by
(MN)^(o(1)) ||alpha|| ||beta|| ||nu|| sqrt(MNA)
times
( |theta|A/(MN)
 + (M+N)^(3/5)(N+A^2)^(3/5)/(M^(2/5)N^(9/10)A^(3/5))
 + N^(3/8)/(M^(1/2)A^(1/4))
 + N^(3/4)/M )^(1/2).
This is Theorem 3.10, pp. 30–32 of the preprint. Theorem 4.7 gives a related squared estimate whose first term is |theta|A^2. These are unconditional Kloosterman-fraction bounds, but their coefficients are separately indexed by m,n,a.

## 2. Exact original-scale substitution: the leading term is constant
For the most favorable direct identification take theorem variables
M_P=M, N_P=C, A_P=H, theta_P=-N.
Then the leading bracket term is
|theta_P| A_P/(M_P N_P)
 = N H/(M C)
 = N/x
 = 3/2
up to the fixed dyadic scale constants, since H=CM/x and x=2N/3.
Thus the square-root bracket is bounded below by a positive constant at the level of the theorem's stated upper bound. With bounded coefficients, ||alpha||<=sqrt(M), ||beta||<=sqrt(C), ||nu||<=sqrt(H), so the prefactor is at most the trivial scale M C H. The theorem gives no power saving over that trivial scale on the original critical dyadic block. The other three bracket terms may be smaller, but they cannot remove the first term. This is a precise failure of this direct substitution, not a lower bound for the actual arithmetic sum and not a disproof of Pascadi's theorem.

The same obstruction is visible in Theorem 4.7: after comparing its |theta|A^2 term with the square of the trivial M C H scale, the normalized ratio is |theta|H/(MC)~1. Choosing a shorter h dyadic block A_h<<H can make the first term small there, but the top block h~H remains and its endpoint factor is not small: Nh/(MC)~1. The lower-h blocks do not pay the full original source.

## 3. Structural mismatch remains even before the exponent obstruction
The theorem requires a product coefficient alpha_m beta_c nu_h. In the original kernel the admissible h set can depend on c, so the actual mask is a matrix M(c,h), not a single sequence nu_h. The endpoint factor is also a joint function of h/(cm):
F(h/(cm))=e(xh/(cm))-e(xh/(2cm)).
A Mellin decomposition could separate a smooth F into factors h^s c^(-s)m^(-s), but the full Mellin norm and the c-dependent mask's projective tensor/nuclear norm would have to be paid. No such low-rank or bounded-projective-norm representation has been proved for the original mask. Even granting perfect separability for free does not fix the constant leading term in section 2.

The additive reciprocity identity changes the inverse phase to the swapped modulus, but the residual smooth phase still has scale Nh/(cm)~1 on the top h block. The same normalized large-multiplier obstruction therefore persists under the direct swapped identification.

## 4. Exact stop and possible restart
This audit closes the previously missing full-RHS check for the direct Theorem 3.10/4.7 substitution. STOP re-optimizing these same parameter substitutions, taking absolute values over a fixed factor, or claiming that the new automorphic large sieve alone pays the original conductor term.
A future restart requires at least one genuinely new ingredient:
- a transformed original phase with normalized multiplier |theta|A/(MC)<=X^(-epsilon) on the entire non-negligible h support, with the residual endpoint factor and every change-of-variables cost paid; or
- an estimate that uses the actual joint c,h mask and produces a power saving despite the constant large-multiplier term; or
- a proved low-complexity decomposition of the mask and a new bilinear theorem whose leading multiplier term is smaller on the original top block.
Any restart must still meet the original E_F exponent and pay omega; none is met in R202.

The theorem source is https://borowiecki.dev/pdf/2611.34917, Theorem 3.10 and Theorem 4.7. R37.3 remains FROZEN_NO_ADMITTED_RESTART. No new original four-distinct signed estimate, no conductor-energy payment, no change to R37 gates. Strong Goldbach NOT_PROVED.