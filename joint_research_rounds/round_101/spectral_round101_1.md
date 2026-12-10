# 101.1 Spectrum — primitive character projection on the actual off-ray second side

Date 2026-12-10. Parent d4c635c1f2cf3c8d7cacce0152b1f8f055cea4fd. NOT_PROVED. 60% research emphasis, not measured compute. Original R32/R41/R42/R55–100 source lambda_i, T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20, primes p~H and original nu_H, t=N/X, unnormalized counting ell4 unchanged. SOURCE,Q/P4 (separate), positivity and external inputs OPEN. Inherit R91/92 and R94 payments only within proved scopes. Work on R98/99 first primitive denominator band a~Q with X^(.35-o(1)) natural scale and Q<=X^(1/2-eta), eta fixed. No extra content mask. Below prove a payment for a specifically defined linear character component, not a full band or the R100 four-distinct subtotal.

## 1. Exact common off-ray coordinate

For a first primitive ray with center alpha=j/a reduced, r/p=alpha+delta (circular representative) and b=r a-p j, delta=b/(pa). In the second Poisson side write v2=p h+r D2, D2=d2 n2, and kappa=a h+j D2. Exactly
    a v2-b D2=p kappa,
    kappa=j D2 mod a,
    K2 v2/p=K2(kappa/a+delta D2).
The nonzero determinant condition is precisely kappa!=0. The second side's D2 congruence at fixed a,j,kappa does NOT depend on the original p. All p dependence now in delta (and original row prefactors/first side). This is distinct from applying a generic bilinear inverse-fraction bound.

First extend the second retained side to its entire Poisson series with kappa!=0; do not silently commute R91 truncation with the ray restriction. On the actual small first ray R98 gives |first side|+|derivative| << X/Q L^-A (1+X|delta|)^-D including K1. The omitted second small-v terms have positive bound X^.49 L by R91's elementary residue count even with the kappa!=0 restriction; large-v terms have arbitrary power decay. Grouping by alpha and summing original row spacing as R98 yields |error center coeff|+|derivative|<< X^(-.51) Q^-1 L^-A. R94 rational energy O(Q^4 log^16(2Q)) and pair-frequency large sieve give error fourth norm <<_eps X^(-2.04+eps)(X+Q^4)=o(1) uniformly Q<=X^(1/2-eta). This proves the specific intersection payment. The first side remains in its original retained window. No extension after arbitrary masks.

Choose small fixed zeta>0. Truncate |X delta|<=X^zeta and |kappa|<=J X^(2 zeta) times a fixed sufficiently large constant, J=Q/K. First-side Schwartz bounds and second-side Schwartz bounds respectively pay the complementary tails to arbitrary power (all outer counts polynomial, choose decay orders depending on zeta). Indeed |K2 delta D2|=O(X^zeta) while |K2 kappa/a|>>X^(2 zeta) beyond cutoff. One can use a smooth cutoff in kappa equal to one on that range and supported in twice that range; the difference is equally negligible. The delta cutoff is independent of t. The ensuing exact decomposition up to o(1) in counting ell4 is on this window.

## 2. Unit-sector multiplicative characters, with smooth weight separation

In the off-ray second side first separate gcd(kappa,a)=1. Since j is a unit, this is equivalent on the congruence to gcd(D2,a)=1. Denote the resulting second side by U_a(j,xi,t), where xi=X delta; its weights and Fourier transforms are the original ones with argument K2(kappa/a+xi D2/X), and original rho,eta,Lambda,mu. For each fixed xi,t project the function of j on (Z/a)^* onto characters of exact conductor a:
    U_a^prim = P_prim U_a,   P_prim = sum_(f|a) mu(a/f) P_f,
where P_f averages over the kernel of the reduction to (Z/f)^*. Reduction is surjective, so P_f is an l-infinity contraction and selects characters induced from f. This is a genuine orthogonal character projection. The complementary imprimitive and nonunit components are retained, not assumed small.

For |xi|<=X^zeta the absolute unit source bound is O(B X^(2 zeta) L), because each kappa fixes D2 modulo a, at most O(1+B/a) integers and sum_(d|D2)Lambda(d)=log D2. Same first t derivative bound. The projector l-infinity norm <=tau(a), giving
    sup_(j,xi,t)(|U_a^prim|+|partial_t U_a^prim|) <<_eps B X^(2 zeta+eps).
No cancellation of arbitrary projected weights assumed.

The following energy estimate uses classical multiplicative large sieve on primitive Dirichlet characters. Here Q is in a fixed polynomial range near or above X^.35 so J grows polynomially. The smooth weights can be separated by a Fourier series on fixed boxes in d/T2,n/M2,kappa/(J X^(2 zeta)),xi/X^zeta,t (including original support cutoffs, and a smooth extension of t from [1,2]). The a/Q dependence remains in Fourier coefficients, not n weights. To justify this uniformly, all mixed derivatives of any fixed order of the rescaled smooth compact function are bounded by X^(C zeta) for a fixed C depending on that order, because D2 K2/X is bounded and scaled Fourier argument and its derivatives are O(X^(2 zeta)). Use smooth cutoff functions identically one on the original support and integration by parts twice in each coordinate, bounding absolute Fourier coefficients by X^(C zeta) prod_i(1+|m_i|)^-2. The first t derivative may be expanded separately with the same argument. The Fourier phases in n use the common M2, not a or the original row. Thus the l1 summation of modes, with uniform envelopes in a, costs X^(O(zeta)), including when taking the supremum in xi,t separately for every a,j (triangle inequality in l2 over a,j after bounding each mode's absolute value; xi,t factors have modulus <=1). This is why the smooth extension and explicit tail payment were needed; an arbitrary hard six-factor mask would not have this separation.

For one separated mode the exact unit congruence jdn=kappa mod a yields a character expansion with coefficients
    K2/phi(a) * D(chi) M(chi) conj-like Kappa(chi),
where D is a Lambda-weighted sum on d~T2, M is a mu-weighted sum on n~M2, Kappa is a signed-kappa interval sum on |kappa|<<J X^(2 zeta); Fourier phase weights modulus <=1, character orientations may be inverted consistently. Orthogonality in j and the elementary caps |D|<<T L, |Kappa|<<J X^(2 zeta) give after summing a~Q and projecting to primitive characters
    sum_(a,j units) sup_(xi,t)(|U_a^prim|²+|partial_t U_a^prim|²)
        <<_eps X^(eps+O(zeta)) (K² T² J²/Q) (Q²+M) M.
Indeed 1/phi(a)<<Q^(-1+eps) and the classical multiplicative large sieve sum_(a<=2Q) a/phi(a) sum_(chi primitive mod a)|sum_n mu(n)e(mode*n/M2)chi(n)|² << (Q²+M) M. The Fourier weight is fixed for each mode, independent of a. For Q²>=M and K J=Q this becomes
        << X^(17/20+eps+O(zeta)) Q³.                  (101.1)
No such estimate is asserted for imprimitive characters: repeated small conductors in the sum prevent this argument.

## 3. Actual projected first-ray output norm

Define Z_Q^prim by inserting U_a^prim instead of the off-ray second side in the exact R98 demodulated sum, keeping the true first ray, original row weights, actual delta and phase. This is a component of the actual extended source, not an arbitrary Fourier mask; the remainder is the nonunit plus imprimitive character source. Let beta_alpha(t) be its demodulated center coefficients. For fixed alpha, sum original row weights w=(1+X|delta|)^-D, bounded by O(H²/X) as before, and use the actual first-ray cap. Then
    |beta_alpha|+|beta'_alpha|
        << X^eps L^-A/(X Q) sup_(xi,t)(|U_a^prim|+|partial_t U_a^prim|),
with the demodulation derivative cost absorbed by increasing first-side decay. Therefore by (101.1)
    sum_alpha (|beta_alpha|²+|beta'_alpha|²)
        << X^(-23/20+eps+O(zeta)) Q,
    sup_alpha (|beta_alpha|+|beta'_alpha|)
        << X^(-13/40+eps+O(zeta))/Q.
Use R99 fixed-vertex additive collision degree O(Q^(2+eps)), two sup caps and the improved squared coefficient energy. Pair-frequency energy and derivative energy are << X^(-9/5+eps+O(zeta)) Q. Dual additive large sieve at spacing >>Q^-4 plus slow FTC/Minkowski gives
    sum_(N~X) |Z_Q^prim(N)|⁴
        << X^(-9/5+eps+O(zeta)) Q (X+Q⁴).            (101.2)
In particular Q~X^7/20 gives exponent -1/20 (choose zeta,eps sufficiently small). For every fixed kappa0>0 with nonempty range X^(.35-o(1))<=Q<=X^(9/25-kappa0), the projected primitive unit component is o(1) in counting ell4 with a power saving. This is an actual linear component payment in that range, not closure of the complete Q band or an improvement of the all-character R99 bound. By Minkowski the remaining norm problem for those bands is equivalent to the sum of the imprimitive unit and nonunit components (up to the paid errors). They may cancel each other; do not demand separately as necessary conditions.

## 4. Stop and literature

This uses harmonic projection onto exact conductor, the classical multiplicative large sieve, smooth low-rank weight separation and original signed first-side Möbius cancellation. Retrieved Pascadi abstract https://arxiv.org/abs/2611.34917 and Bettin–Chandee https://arxiv.org/abs/1502.00769; their Kloosterman results do not automatically treat the imprimitive/nonunit components with actual coupled weights. No new external nonclassical theorem admitted. No PDF analyzed. Do not optimize the primitive-component threshold further; next investigate small-conductor/imprimitive and nonunit actual second-side arithmetic (potentially the principal character can dominate a positive energy bound), or actual four-distinct signed subtotal outside paid range. SOURCE and final positivity still OPEN. NEW_ACTUAL_OFF_RAY_COMMON_COORDINATE=1; NEW_ACTUAL_PRIMITIVE_UNIT_CHARACTER_COMPONENT_NORM_PAID=1 (specified bands only); NEW_FULL_ORIGINAL_Q_BAND_CLOSED=0; NEW_FULL_ORIGINAL_NORM_CLOSED=0. Strong Goldbach NOT_PROVED.
