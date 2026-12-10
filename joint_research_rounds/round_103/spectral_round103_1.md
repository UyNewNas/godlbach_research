# 103.1 Spectrum — full principal-character cancellation by compact-support Poisson

Date 2026-12-10. Parent fc34d8b1e478a3ea71c332ad571aade19484182d. NOT_PROVED. 60% research emphasis, not measured compute. Preserve R32/R41/R42/R55–102 actual lambda_i, T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, B_i~B=X^27/40, H=X^13/20, original prime p~H and nu_H, t=N/X, original counting ell4, SOURCE,Q/P4 (separate), positivity and external inputs. Retain actual first primitive ray a~Q<=X^(1/2-eta), eta>0 fixed, as R98–101; nonzero determinant, no extra content mask. R91/92, R94 and R101 second-side extension intersection payment inherited only within their proved scopes. Here use the ENTIRE extended second Poisson side, before the R101 xi/kappa cutoffs, with kappa!=0. No hard kappa mask may be silently retained in the following Poisson cancellation. The negligible extension error has the R101 section 1 proof; this round does not independently recertify it.

## 1. A uniform zero-integral comb estimate for the actual smooth Fourier kernel

For any one of the actual W_(d,n,t)(s)=chi_2(s) f_2(d n K_2 s/(Xt)), W and its first t derivative are smooth, supported on a fixed compact interval of positive s, bounded uniformly and identically zero in a neighborhood of 0. This is the original positive k window, not an imposed cancellation assumption. For A>0 and arbitrary real B0, Poisson gives
    sum_(m integer) hat W(A m+B0)
      = A^-1 sum_(h integer) W(h/A) e(-B0 h/A)
(up to a harmless Fourier sign convention; absolute bounds do not depend on it).
Since W(0)=0, if A is smaller than a fixed positive constant depending on the support, every summand on the right vanishes. Otherwise the number of nonzero samples is O(A) (including the O(1) endpoint count, absorbed since A is bounded below). Therefore
    |sum_m hat W(A m+B0)| + |sum_m partial_t hat W(A m+B0)| << 1
uniformly in A,B0 and all original d,n,t. The same estimate for the first t derivative is at fixed B0; in the application B0=K_2 delta D with delta fixed by the original row and center and thus independent of t. Absolute convergence follows from Schwartz decay for each A>0. This is not the trivial absolute-value sum of the original Fourier samples (which may be O(1/A)); the compact support away from zero creates genuine cancellation.

For m0>=2, apply exact coprime inclusion-exclusion:
    sum_(k integer,(k,m0)=1) hat W(A k+B0)
       = sum_(v|m0) mu(v) sum_(l integer) hat W(A v l+B0).
The k=0 term is automatically excluded for m0>=2. The absolute value and first t derivative are O(tau(m0)), uniformly, by the preceding comb estimate. For m0=1 with k!=0 explicitly, the same bound O(1) follows by subtracting hat W(B0) from the full comb. No estimate for a sharply truncated comb is claimed.

## 2. Full principal projection, including nonunit contributions

Use R101 exact coordinate kappa=a h+j D2, D2=d2 n2 and K2 v2/p=K2(kappa/a+delta D2). For fixed a and delta (viewed as a free real argument of the second-side function), the actual extended off-ray second side is
    U_a(j,delta,t)=K2 sum_(d,n) Lambda(d)mu(n)rho_2(d/T2)eta_2(n/M2)
                    sum_(kappa!=0,kappa=jD mod a) hat W_(d,n,t)(K2 kappa/a+K2 delta D).
Define P0 U_a = phi(a)^-1 sum_(j mod a,(j,a)=1) U_a(j,delta,t), as a function of a,delta,t. This is the principal-character projection on the true j unit group. The projection is applied at fixed delta, BEFORE evaluating at the actual row delta=r/p-j/a; no claim that actual row deltas are constant as j varies.

For each D put g=gcd(D,a), m0=a/g. Reduction of units mod a onto units mod m0 is surjective with constant fibers phi(a)/phi(m0). Multiplying by D/g permutes those units. Thus averaging the inner kappa congruence over j gives exactly
    (1/phi(m0)) sum_(k!=0,(k,m0)=1) hat W(K2 k/m0+K2 delta D).
For m0=1 all integer k!=0 are allowed. For g=1 this is the unit principal part; for g>1 it is the principal part of the actual nonunit sector. This identity includes all kappa, with the original off-ray exclusion kappa=0. Apply section 1 at A=K2/m0. Its cap is O(tau(m0)/phi(m0)), including the first t derivative.

For each g|a the sum of absolute outside d,n coefficients with gcd(D,a)=g is << (B/g) log X by grouping D and sum_(d|D) Lambda(d)=log D; B/g is large in the stated a range. Hence
    |P0 U_a|+|partial_t P0 U_a|
       << K2 B log X sum_(g|a) tau(a/g)/(g phi(a/g))
       <= C X log X tau(a)^3/a.                    (103.1)
Use m/phi(m)<=tau(m) and tau(m)<=tau(a) for m|a. The bound is uniform in real delta and t and has only divisor weights, not X^eps or X^O(zeta) losses. It also holds for each restricted set of g divisors if desired. No pointwise signed mu cancellation on the second side was assumed. The first side's actual signed ray estimate is still essential below. For arbitrary t-dependent a/delta no derivative assertion is made.

## 3. Fourth-norm payment without losing divisor powers

Insert P0 U_a into the true first-ray output, preserving original p,r,nu_H, original retained first ray, actual delta and phases. Let Z_Q^0 be this linear component. Demodulate as R98–101 into sum_alpha c_alpha(t)e(N alpha), alpha=j/a reduced, a~Q. The R98 first-side signed bound with K1 included is X/Q L^-A (1+X|delta|)^-D, L=log X, for any A and D (fixed eta). The row normalizer is O(1/(X H²)); sum_(rows) (1+X|delta|)^-D << H²/X per alpha by original row spacing. For the t derivative of the demodulation, X|delta| is absorbed by increasing the decay order. Thus from (103.1),
    |c_alpha|+|c'_alpha| <<_(eta,A) tau(a)^3/(Q² L^A).
In contrast to a uniform X^eps divisor bound, the exact divisor weight can be paid logarithmically in additive energy.

For four denominators a_i~Q and l=lcm(a1,a2,a3,a4), the homomorphism from full numerator residue groups to Z/l is onto; the exact number of zero-sum signed numerator tuples is product a_i/l. Restricting to reduced numerators only decreases this. At fixed l there are at most tau(l)^4 denominator tuples, and product_i tau(a_i)^3<=tau(l)^12. Therefore the weighted additive collision count is <=C Q^4 sum_(l<=16Q^4) tau(l)^16/l << Q^4 log^C(2Q), by the standard fixed divisor moment bound. This is why X^eps losses can be avoided on the critical exponent line. Applying the same weighted bound to the pair-frequency coefficients of (Z_Q^0)^2 and their first t derivatives, we get squared energy << Q^-4 L^-A for arbitrary A. Distinct pair frequencies have spacing >>Q^-4. Dual additive large sieve and the R94 slow FTC/Minkowski argument now give
    sum_(N~X) |Z_Q^0(N)|^4 <<_(eta,A) (X+Q^4) Q^-4 L^-A.       (103.2)
For the natural nonnegligible bands Q>=X^.33 (or any fixed exponent >1/4) this is O_A(L^-A), hence o(1). For Q<=X^.33 the actual first ray has X|delta|>=c X/(H Q)>>X^.02 (its primitive b is nonzero); R98 Schwartz estimate makes the absolute first-side sum arbitrarily power small even with the principal projection cap (103.1). Sum all O(log X) small-center dyadic bands by ell4 Minkowski, with arbitrary log savings. This pays the ENTIRE principal-character component of the extended off-ray second side on the R98 polynomial-length first-ray range a<=X^(1/2-eta), including both unit and nonunit pieces, in the original counting ell4. It does NOT pay nonprincipal low-conductor or nonunit nonprincipal components, larger first rays, or the full original norm. For the extended source the character decomposition is linear, so Minkowski shows an equivalent remaining norm problem with this actual principal projection removed. R102 high-conductor proof involved separate negligible xi/kappa truncations and cannot be arbitrarily applied to new hard masks; on the natural bands it remains available for the unit nonprincipal high-conductor components in its recorded scope.

## 4. Stop and literature

The useful technique is exact spectral projection followed by a signed comb/alias cancellation from support away from zero, as in sampling theory. We did not use a random-phase assumption or merely sharpen an absolute lattice count. Literature actually searched: character Poisson summation https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-DIRL/NT-DIRL-04.html, and periodic arithmetic Poisson formulas https://arxiv.org/abs/2610.36606 (abstract). Only ordinary Poisson, exact finite inclusion-exclusion, classical large sieve and inherited R98 first-ray result used here; no new external nonclassical theorem or PDF analysis. STOP principal or high-conductor threshold optimization; next handle the actual nonprincipal low-conductor and nonunit components (including the character-twisted comb, where the principal zero-frequency argument alone is insufficient) and larger primitive denominators or the remaining original signed consumer. NEW_FULL_SMALL_RAY_PRINCIPAL_COMPONENT_NORM_PAID=1 (specified fixed-eta range, including nonunit principal); NEW_FULL_UNIT_SECTOR_CLOSED=0; NEW_FULL_NONUNIT_SECTOR_CLOSED=0; NEW_FULL_ORIGINAL_NORM_CLOSED=0. Strong Goldbach NOT_PROVED.
