# 105.1 Spectrum — actual Burgess gain in the intermediate conductor range
Date 2026-12-10; parent f6a04e0dbf98f44af5ec2b9d8622ef20627f89ea; NOT_PROVED. 60% research emphasis, not metered compute.
Preserve R32/R41/R42/R55–104 actual lambda_i, T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20, original primes p~H and nu_H, t=N/X, unnormalized counting ell4, SOURCE,Q/P4 (separate), positivity and external inputs. Work on R104 natural small first-ray bands a~Q, X^(.35-o(1))<=Q<=X^.36, fixed eta in R98 first-ray lemma; actual extended off-ray second side with R101 negligible xi/kappa cutoffs and smooth separation. Inherit R91/92,R94,R101–104 only in their proved scopes. No extra content masks. Principal and fixed-polylog conductors already paid by complete comb R103/104, not re-proved here.

## 1. Use a genuinely short character variable, not the Mobius variable
Set J=Q/K, xi=X delta. R104 decomposes by g=gcd(D2,a)=gcd(kappa,a), m=a/g, kappa=g k !=0, h=gcd(d,g), d=h d', n=(g/h)z. Thus j d'z=k mod m with (d'z,m)=(k,m)=1, (d',g/h)=1. True ranges d'~T/h,z~Mh/g, 0<|k|<<J X^(2zeta)/g. The actual Lambda(hd'), mu((g/h)z), windows, g,h restrictions, lift phi(a)/phi(m)<=g stay unchanged. In the R104 separated Fourier modes, k has only a linear Fourier phase with scale L_g=J X^(2zeta)/g, and the conductor-f character chi_m induced from primitive chi* modulo f. For a nonempty sector L_g>=c>0. The d',z sequences retain their original arithmetic weights; no Burgess estimate applied to them.

For f>1, exact coprime inclusion-exclusion:
 sum_(k in I,k!=0) chi_m(k) e(w k/L_g)
 = sum_(v|m,(v,f)=1) mu(v) chi*(v)
     sum_(l:v l in I,l!=0) chi*(l) e(w v l/L_g).
Separate positive/negative k intervals if needed. Any nonempty interval on one side has |l|<=O(L_g/v), hence v<=O(L_g); endpoint rounding costs O(1) absorbed by the length cap there. Classical Burgess r=2 for arbitrary primitive conductor f (no cube-free requirement at r=2) gives interval partial sums O_eps(H0^1/2 f^(3/16+eps)) at integer length H0. Partial summation with the Fourier phase costs O(1+|w|); this factor is absorbed by using at least one additional integration-by-parts order in the R104 absolutely summable Fourier series, with X^O(zeta) cost. Sum v^-1/2<=tau(m) and use the ordinary trivial k count as an alternative. Uniform per-mode k cap (mode dependence absorbed as above):
 |Kappa(chi_m)| << X^(eps+O(zeta)) min(J/g,(J/g)^1/2 F^(3/16)),
 for f~F>1.                                          (105.1)
The use of Burgess is only on a plain induced character with a smooth linear phase after valid separation, NOT on a product with Lambda or mu, or on a row-dependent hard mask. Both signs of k kept.

## 2. Use pointwise divisor multiplicity to avoid loss when summing nonunit lifts
The squared cap (105.1) multiplies R104's g,h energy bound (104.1) by at most
 R_g=min(1,g F^(3/8)/J)
(up to X^(eps+O(zeta))). The derivation of (104.1) uses actual z-sequence induced-character large sieve, d' absolute cap, character orthogonality and lift phi(a)/phi(m); none changed. It follows that for fixed g,h
 sum_(a~Q,g|a,j units) sup_(xi,t)(|U_a,g,h,F|²+|partial_t U|²)
 << X^(eps+O(zeta)) Q²T²M/(g² h) (F+Mh/(gF)) R_g.
Use pointwise Cauchy at each actual a: the number of g|a,h|g is <=tau(a)^2, absorbed in X^eps. Take sup after this inequality, then sum a,j and g,h. This is better here than summing square roots over all g before using the support g|a. For R=F^(3/8)/J,
 sum_g sum_(h|g) (F+Mh/(gF))/(g²h) min(1,g R)
 << X^eps (F+M/F) min(1,R).
Indeed for R<1 use min(1,gR)<=gR and the divisor-harmonic sums sum_(g<=2Q)tau(g)/g=O(log^2 X), sum_g tau(g)/g² finite; for R>=1 use the convergent g^-2 and g^-3 sums. All actual g satisfying the cutoffs retained. This proves a new all-g second-side energy bound
 E_U << X^(eps+O(zeta)) Q²T²M (F+M/F) min(1,F^(3/8)/J).    (105.2)
The actual projection sup cap from R104, B X^(eps+O(zeta)), is unchanged. There is no assertion of a Burgess gain in that sup cap across all characters.

Insert into original first-ray output, same row weights, actual delta and phase; R101 signed first-ray cap/row-spacing demodulation gives center energy
 << X^(-23/20+eps+O(zeta))(F+M/F) min(1,F^(3/8)/J).
R99 fixed-vertex rational collisions (two unchanged sup caps and two l2 factors) and pair-frequency large sieve, with slow FTC/Minkowski derivative bridge, yield
 sum_(N~X)|Z_Q,F^all(N)|⁴
 << X^(-9/5+eps+O(zeta)) (F+M/F)(X+Q⁴) min(1,F^(3/8)/J).   (105.3)
The first t derivative admits identical bounds by R101/R104 smooth separation and larger Fourier decay orders. This is a genuine improvement of the original projected all-g band upper budget, not a full norm payment.

## 3. What the gain does and does not achieve
At Q=X^.35, J=X^.025, F=X^gamma with 0<gamma<.1:
 R104 exponent .1-gamma;
 R105 exponent .1-gamma+min(0,3gamma/8-.025).
Thus for 0<gamma<1/15 the exponent is .075-5gamma/8, strictly better than R104, but still positive on that whole interval. For 1/15<=gamma<.1 the estimate gives no improvement. For example gamma=.02: .08 -> .0625; gamma=.04: .06 -> .05; gamma=.06: .04 -> .0375. Fixed eps,zeta small relative to strict gain. No new intermediate conductor band has o(1) proved here. The high and fixed-polylog conductor payments of R104 are not affected, and larger first rays remain open. At gamma approaching zero with X one cannot infer a uniform power improvement or closure from the fixed-parameter bounds.

Literature actually consulted this round: Theorem 5.9 r=2 all-conductor Burgess, https://openmaths.org/courses/NT-DIRL/NT-DIRL-04.html (HTML, explicit statement); short AP mean/variance https://arxiv.org/abs/1909.12280 and higher uniformity https://link.springer.com/article/10.1007/s00222-026-01408-6 (abstracts/excerpts). The latter are not a verified power-saving transfer for the actual mu-weighted growing conductor core. Only classical Burgess and inherited classical large sieves used in the new estimate. No PDF analyzed. Cross-domain technique: blockwise support-aware energy estimate instead of summing norms without support, plus incomplete character sum cancellation. STOP treating short k Burgess refinements alone as proof of the remaining gap; the exponent arithmetic shows insufficiency of this bound. Next seek real joint cancellation of character-weighted Lambda/Mobius factors or original cross-center source, including larger first rays. NEW_ACTUAL_INTERMEDIATE_CONDUCTOR_POWER_BUDGET_IMPROVEMENT=1; NEW_FULL_INTERMEDIATE_BAND_NORM_PAID=0; NEW_FULL_ORIGINAL_NORM_CLOSED=0.
