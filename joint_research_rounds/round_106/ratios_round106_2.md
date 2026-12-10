# 106.2 Ratios — shorter-factor dispersion with the actual diagonal paid and affine Mobius core
Date 2026-12-10. Parent a806bdfabf446f07aa2d2180c71a531ddde35d65. NOT_PROVED. 40% research emphasis, not metered compute.
Preserve fixed sufficiently large even N, original R28–29/R36/R53–105 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories, ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), stronger rates. Work only on actual unselected R100/R101 transferred family C=Arq<=N^9/20, multiplicity<=2, C coprime N, original exact interval in b and (b,N)=1, f_delta(C), mu(b)F_C^+(b), F_C^+=sum_(e|b,e<=E=N^1/40)lambda_C,e^+, |lambda|<=1. T_N=delta N N/phi(N), delta=16loglog N/log N. Inherit R100 transfer and R101 Vaughan Type-I payments within recorded scopes. Use COMPLETE R101 Type-II before any prime-part/gcd deletion, retaining potential cancellations among residual sectors. This is an alternative sufficient consumer to R105 Fourier residual, not assumed equivalent after Cauchy.

## 1. Orient the shorter reflected factor before dispersion
Expand sieve e squarefree, b=e n, mu(b)=mu(e)mu(n)1_(n,e)=1, n in original interval I_(C,e), (n,eN)=1. For fixed C,e set A=Ce, Z=N/A>=N^(21/40), and denote R101 Type-II inner sum
    T_(C,e)=sum_(A n+d k=N,d,k>U=N^.1) mu(n)mu(d) beta(k)
with beta(k)=sum_(l|k,l>U)Lambda(l) in [0,log k]. Keep all original intervals and masks, e coprime N. Split into disjoint dyadic bands d~D,k~K0 (different K0 from spectrum K), D K0~N on nonempty bands. Choose s the shorter-scale factor (d if D<=K0, otherwise k), t0 the other factor, write scales S,T with S<=T and S<<sqrt(N). Let a_s=mu(s), b_t=beta(t) if s=d; a_s=beta(s), b_t=mu(t) otherwise. These are the actual coefficients, not arbitrary replacement. Define H(s,t)=1 if A n+s t=N with integer n in original interval and (n,eN)=1 and original factor cutoffs; otherwise zero. On valid support n=(N-st)/A and gcd(st,A N)=1 (follows from (A,N)=1,(n,N)=1). Then the band sum is exactly
    T_band=sum_s a_s sum_t b_t mu((N-st)/A) H(s,t).
Terms with H=0 interpreted as zero without evaluating mu at a noninteger.
Cauchy on the shorter s variable gives
    |T_band|² <= O(S L²) [D_diag+O_off],
 L=log N, where D_diag=sum_(s,t)|b_t|² mu(n)^2 H(s,t),
 O_off=sum_s sum_(t1!=t2) b_t1 b_t2 mu(n1)mu(n2) H(s,t1)H(s,t2).
All coefficients are real. The bracket is nonnegative as an exact squared norm, but O_off can have either sign. Do not take termwise absolute value in its definition. No averaging N, no independent signs.

## 2. Actual diagonal costs a uniform power on original scale
For each allowed n, P=N-A n~N fixes st; number of (s,t) choices in a band is <=tau(P), and |b_t|<=L, |mu(n)|<=1. There are O(Z) candidate n, thus
    D_diag <<_eps Z N^eps
with log factors absorbed. The diagonal part of the Cauchy bound contributes O_eps(N^eps sqrt(S Z)). Since Z>=N^.525 and S<<N^.5, sqrt(S/Z)<<N^-1/80. Hence summed over all actual C,e and O(L²) dyadic bands, with |lambda|, f_delta(C)<=1 and <=2 labels per C,
    sum_(C,e,bands) f_delta(C)|lambda_C,e^+| O_eps(N^eps sqrt(SZ))
       <<_eps N^(1-1/80+eps) = o(T_N)               (106.4)
for sufficiently small fixed eps, using sum_(C,e) Z<=O(N L²). This is a uniform diagonal payment in a genuine Type-II Cauchy consumer including the near-balanced d,k range; not just a zero-shift heuristic or a norm bound for the full signed sum. It does not require the direct incidence graph to have a spectral gap (R102 obstruction). Both orientations necessary to ensure the power saving uniformly. No new threshold in d,k beyond original Vaughan cutoff.

It follows from R101, triangle, and sqrt(D_diag+O_off)<=sqrt(D_diag)+sqrt([O_off]_+) that
    sum_C |S_C| <= O(L sum_(C,e,bands) f_delta(C)|lambda_C,e^+|
                            sqrt(S [O_off]_+)) + o(T_N).        (106.5)
A sufficient remaining target is the displayed nonnegative consumer o(T_N), but it may be stronger than the original signed fiber target; Cauchy has removed a_s and triangle has removed cancellations between e and bands. If too strong, return to R101/R105, not assume necessity.

## 3. Identify the actual affine pair and its growth
For distinct longer factors t1,t2 sharing s in the offdiagonal, gcd(s,A)=1 and s t_i=N mod A imply t1=t2 mod A. Both t_i units mod A. Fix t1,t2 in the real band with this condition. The shorter factor is s=s0+A j with s0 one reduced residue N inverse(t1) mod A. Put n_i0=(N-s0 t_i)/A integer, then n_i=n_i0-t_i j. All s and both n interval restrictions become an intersection of intervals in j (possibly empty), with the exact unit/coprime masks on n_i retained. Both Mobius arguments vary with j; b_t1 b_t2 are fixed at these two longer factors. The determinant of their affine forms has absolute value
    |t1 n20-t2 n10| = N |t1-t2|/A >= N.             (106.6)
The j interval length is O(1+S/A). In particular when A near its permitted N^.475 and S near N^.5, it can be only O(N^.025); if S<A it can have O(1) terms. There is no legitimate pointwise uniform application of fixed-affine-form Chowla at such growing coefficients/determinants. The next problem is a weighted average over actual longer pairs, with original b_t weights and varying intervals and congruence, or a direct alternative avoiding stronger consumer (106.5). Do not turn (106.6) into an independence hypothesis.

## 4. Literature and stop
Actual web search examined Lichtman arXiv:2611.28392 https://arxiv.org/abs/2611.28392 (binary Chowla, graph expansion), ordinary fixed-affine two-point correlations https://mathcommunity.github.io/oai-math-revised/papers/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/ (summary, fixed forms), and short-interval higher uniformity https://doi.org/10.1007/s00222-026-01408-6 plus https://arxiv.org/abs/2411.05770 (abstracts on almost all intervals/averages). No verified estimate for (106.5) with its growing determinant and real longer-pair weights. No new nonclassical theorem admitted, no PDF analyzed. Cross-domain: dispersion/Gram expansion oriented by shorter dimension, pays actual diagonal using divisor counts; identifies the true offdiagonal two-point correlation, not a generic graph expander. STOP optimizing diagonal estimates or Cauchy thresholds. Next attack the actual averaged affine Mobius offdiagonal or return to exact signed (101.3)/(105.6) if stronger consumer is unsuitable. Original fixed selectors ABS,V^-,T4^sep and signed energy remain OPEN. NEW_ACTUAL_TYPEII_SHORTER_FACTOR_DIAGONAL_PAID=1 (Cauchy consumer only); NEW_ACTUAL_AFFINE_PAIR_OFFDIAGONAL=1; NEW_FULL_TYPEII_SIGNED_CANCELLATION=0; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0.
