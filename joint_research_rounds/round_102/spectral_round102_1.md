# 102.1 Spectrum — induced-character conductor bands with explicit coprimality expansion

Date 2026-12-10. Parent bf8000b834467b5e09e3bae5b448c3062fdaf08b. NOT_PROVED. 60% research emphasis, not metered compute. Preserve original R32/R41/R42/R55–101 lambda_i, T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20, original p~H prime and nu_H, t=N/X, original counting ell4, SOURCE,Q/P4 (separate), final positivity and external inputs. R91/92, R94 and R101 intersection payments inherited only in their recorded scopes. Work on R101 extended second-side unit sector of actual first primitive center band a~Q, X^(.35-o(1))<=Q<=X^(1/2-eta). No new content mask, no alteration of first ray. Retain R101 xi=X delta, J=Q/K, cutoff |xi|<=X^zeta, |kappa|<<J X^(2zeta) and smooth separation with X^O(zeta) loss. All band payments below are for specified linear components, not the complete band.

## 1. Conductor-band projection and induced-character multiplicity

On (Z/a)^*, project the actual unit function U_a(j,xi,t) of R101 onto characters with exact conductor f~F, f|a, for a dyadic F>=1. Call the resulting function U_a,F. Projection onto exact f is sum_(h|f) mu(f/h) P_h where P_h averages over fibers of reduction to (Z/h)^*. Thus the full band projection has l-infinity norm <=sum_(f|a) tau(f)<<_eps X^eps. As R101, using the positive D2 residue count and original kappa support,
    sup_(a,j,xi,t) (|U_a,F|+|partial_t U_a,F|) << B X^(eps+O(zeta)).
This avoids the erroneous assumption that an arbitrary orthogonal projection is an l-infinity contraction.

For a separated smooth mode as justified in R101, let M(chi_a)=sum_n A(n) chi_a(n), A(n)=mu(n) times a fixed Fourier phase on n~M (absolute value <=1). The character chi_a is induced from unique primitive chi* of conductor f. Exact inclusion-exclusion yields
    M(chi_a)=sum_(v|a,(v,f)=1) mu(v) chi*(v) sum_m A(vm) chi*(m).
This holds because chi*(n) already vanishes when (n,f)>1; removing the remaining primes of a by inclusion-exclusion imposes precisely (n,a)=1. Cauchy in divisors costs at most tau(a)<<X^eps. For each fixed f,v with (f,v)=1, the number of a~Q divisible by both is O(Q/(fv)) when nonempty, because fv|a<=2Q. In particular v<=2Q/F. The smooth n weights A(vm) are independent of f and a for fixed v and separated mode. This is the required correction to the primitive-only R101 large sieve; it is not valid to directly count induced characters at their larger modulus as distinct primitive characters.

By the classical multiplicative large sieve at conductor <=2F, sum_(f~F) sum_(chi* primitive) |sum_m A(vm)chi*(m)|² << (F²+M/v) M/v (absolute constants, f=1 included). Thus
    sum_(a~Q) sum_(chi_a:cond~F) |M(chi_a)|²
      <<_eps X^eps (Q/F) sum_(v<=2Q/F) (1/v)(F²+M/v) M/v
      <<_eps X^eps (Q/F) (F²+M) M.                  (102.1)
The convergent sums of v^-2 and v^-3 prevent an extra factor Q/F. In the final bound the actual n weights have not been assumed multiplicatively independent of induced conductor; the exact expansion supplies their common sequence. For v with M/v small the standard sieve includes the length plus one; here v<=O(Q) and Q<X^1/2, so M/v>=c>0 and the displayed bound holds with adjusted constants.

## 2. Actual coefficient energy and fourth-norm payment

For the separated character expansion of the actual unit congruence jdn=kappa mod a, use |D(chi_a)|<<T L, |Kappa(chi_a)|<<J X^(2zeta), 1/phi(a)<<X^eps/Q, exactly as R101. Orthogonality over units j, (102.1), then the R101 absolutely summable smooth Fourier separation (including sup in xi,t and the first t derivative) give
    sum_(a,j units) sup_(xi,t)(|U_a,F|²+|partial_t U_a,F|²)
        << X^(eps+O(zeta)) Q² T² M (F+M/F).           (102.2)
This includes primitive and imprimitive characters, with the conductor repeated across all original a counted in (102.1). For F~Q it recovers R101. No cancellation for the principal character or low conductors claimed.

Define Z_Q,F by inserting U_a,F into the actual first-ray output (all original first-side arithmetic, original row weights, delta and phases retained). Its demodulated coefficient beta_alpha,F is bounded by X^eps/(XQ) times the supremum of U_a,F and its derivative by R101's row-spacing summation. Thus
    sum_alpha (|beta|²+|beta'|²) << X^(-23/20+eps+O(zeta))(F+M/F),
    max_alpha (|beta|+|beta'|) << X^(-13/40+eps+O(zeta))/Q.
Use R99's fixed-vertex collision degree O(Q^(2+eps)) with two sup caps and two squared-energy factors via |uv|<=(|u|²+|v|²)/2. Pair-frequency large sieve with spacing >>Q^-4 and slow FTC/Minkowski then gives
    sum_(N~X) |Z_Q,F(N)|⁴
       << X^(-9/5+eps+O(zeta))(F+M/F)(X+Q⁴).         (102.3)
At Q=X^q, F=X^f and q>=.35-o(1), the exponent is 4q-1.8+max(f,.5-f). Consequently for any fixed margin kappa0>0, all conductor bands satisfying
    4q-1.3+kappa0 <= f <= 1.8-4q-kappa0,  0<=f<=q+o(1)
are paid by a power saving when eps,zeta sufficiently small relative to the margin. At natural q=.35 this includes EVERY dyadic unit conductor band X^(.1+kappa0)<=F<=O(Q) provided 0<kappa0<.05 (and large X). In particular at q=.35, f=.15 gives exponent -.05, f=.25 gives -.15, and f=.35 gives -.05. At q=.355 the lower cutoff is .12+margin; the upper endpoint is .38-margin and must still be intersected with f<=q. Sum the O(log X) paid bands by ell4 Minkowski, keeping a fixed margin. This is a genuine extension to many imprimitive unit components, not a claim that the whole unit source is paid. It requires the R101 separation and actual first-ray assumptions and does not cover larger primitive-center bands indiscriminately.

## 3. Remaining low-conductor and nonunit arithmetic

At F=1 the bound (102.3) at natural q=.35 has positive exponent .1; classical low-conductor coprime Mertens/Siegel-Walfisz log saving alone does not turn this into o(1). Nonunit terms have g=gcd(kappa,a)=gcd(D2,a)>1. Exact congruence after dividing by g is j(D2/g)=kappa/g mod a/g, both right factors units modulo a/g. However D2=d2 n2 is now restricted by gcd(d2 n2,a)=g. A complete transfer of (102.2) requires correctly splitting g between actual d2,n2, and retaining both g-dependent lengths and multiplicity of lifted centers a; simply replacing a with a/g loses the first-ray center geometry. No nonunit norm claim this round.

Literature actually retrieved: classical multiplicative large sieve and primitive inclusion-exclusion (https://openmaths.org/courses/NT-DIRL/NT-DIRL-13.html), Kedlaya notes https://kskedlaya.org/ant/chapter-18.html, and large-modulus smooth-number dispersion https://www.cambridge.org/core/journals/compositio-mathematica/article/smooth-numbers-in-arithmetic-progressions-to-large-moduli/D8E4EE07BDAA6D41CCD8C5455D81CD7A (search excerpts). Only classical multiplicative large sieve used, no new distribution theorem admitted. No PDF analyzed. Method: multilevel harmonic projection and multiplicity-aware operator bound. STOP further optimization of paid conductor bands: next attack actual low-conductor coefficient (including principal) and nonunit sector, or other remaining larger-center/four-distinct signed source. NEW_ACTUAL_INDUCED_CONDUCTOR_BAND_ENERGY=1; NEW_HIGH_CONDUCTOR_UNIT_COMPONENT_NORM_PAID=1 (specified Q,F ranges only); NEW_FULL_UNIT_SECTOR_CLOSED=0; NEW_FULL_ORIGINAL_NORM_CLOSED=0. Strong Goldbach NOT_PROVED.
