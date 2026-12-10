# 100.1 Spectrum — actual repeated primitive-denominator contractions

Date 2026-12-10. Parent fc82ffaed6a187525a2804c9855a8027ebef3208. NOT_PROVED. 60% research emphasis, not metered compute. Preserve R32/R41/R42/R55–99 actual lambda_i, T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, B_i~B=X^27/40, H=X^13/20, original prime weights nu_H, N~X, t=N/X, counting ell4; SOURCE, Q/P4 (separate), positivity and external inputs remain open. R91/92 dual truncation and R94 rank-one payments inherited in proved scopes only. Work on R98–99 actual first primitive center band a~Q<=X^(1/2-eta), eta fixed, nonzero determinant, no extra content masks. No reopening of old repeated prime p classes. Here denominators a are reduced primitive center denominators, not p.

## 1. Positive grouped squared energy with CRT fiber multiplicity

For the actual demodulated coefficients b_alpha(t) of R99, write L=log X, z_a(N;t)=sum_(j mod a,gcd(j,a)=1) b_(j/a)(t)e(Nj/a), Z_a(N)=z_a(N;N/X), Z_Q=sum_a Z_a. Let E_a(t)=sum_j (|b_(j/a)|²+|b'_(j/a)|²). R98/99 yield
    sum_a E_a <<_(eta,A,eps) X^eps Q^-2 L^-A,
    max_a E_a <<_(eta,A) X^(-13/20) Q^-1 L^-A.
All actual signs and second-side same-ray subtraction retained inside b.

For a,b~Q, period l=lcm(a,b)<=4Q²<X eventually. The map of full numerator pairs to a residue mod l is onto, with exactly gcd(a,b) preimages; restricting to reduced numerators only reduces multiplicity. By Parseval on one period and Cauchy on each fiber,
    sum_(N~X) |z_a(N;t)z_b(N;t)|²
      << X gcd(a,b) E_a(t) E_b(t).
This includes a=b and does not assume coprime denominators. The same estimate for the t derivative of the product follows by product rule. Apply the slow FTC/Minkowski bridge to the vector indexed by (N,a,b), including the derivative, to pass to t=N/X. Uniformly sum b using
    sum_(b~Q) gcd(a,b) <= sum_(d|a) phi(d) floor(2Q/d) << Q tau(a).
Consequently for the actual V(N)=sum_a |Z_a(N)|²,
    sum_(N~X) V(N)² <<_(eta,A,eps) X^(7/20+eps) Q^-2 L^-A.    (100.1)
This is a signed-coefficient positive group-energy bound, not a generic fourth-frequency count or an estimate for an arbitrary mask.

## 2. Pay every repeated primitive-denominator multiplicity class in the actual quartic expansion

R99 gives W4=sum_N|Z_Q|⁴ << X^(-13/20+eps)(X+Q⁴)Q^-2 L^-A. For Q>=X^.33, Q⁴>>X; put V4=sum_N V². We have V4=o(1) and V4 W4 << X^(-3/10+eps)L^-A (adjust eps/A). For Q<=X^.33 use R98 arbitrary power decay of the retained rows, or the same Schwartz argument with the absolute sum over all a. No new cutoff optimization.

Expand (sum_a Z_a)^2 (sum_b conj Z_b)^2, grouping the five denominator multiplicities. The 4 and 2+2 classes are bounded by a constant times V² pointwise. The 3+1 class is a finite sum of contractions of sum_a |Z_a|² Z_a against conj Z_Q (and its conjugate), subtracting the all-equal term; its pointwise absolute subtotal is <=O(V^(3/2)|Z_Q|+V²) since sum |Z_a|³<=V^(3/2). Hence its N sum is O(V4^(3/4) W4^(1/4)+V4)=o(1). For 2+1+1 with same-sign repeated factor, contract the distinct other two:
    sum_a Z_a² [(conj Z_Q-conj Z_a)² - sum_(b!=a) conj Z_b²].
The absolute subtotal is <=O(V |Z_Q|²+V²) by triangle and |Z_Q-Z_a|²<=2|Z_Q|²+2|Z_a|². For opposite-sign repeated factor use
    sum_a |Z_a|² [|Z_Q-Z_a|² - sum_(b!=a)|Z_b|²],
with the same bound. All placements contribute only fixed constants. Cauchy in N gives O((V4 W4)^(1/2)+V4)=o(1). The 3+1 estimate also tends to zero since V4^(3/4)W4^(1/4)=V4^(1/2)(V4 W4)^(1/4).
Thus within EACH actual small-primitive-denominator band
    sum_N |Z_Q(N)|⁴ =
    sum_N sum_(a1,a2,a3,a4 all distinct)
      Z_a1 Z_a2 conj Z_a3 conj Z_a4 + o(1),                 (100.2)
with power-saving bounds uniform over the stated nonnegligible bands for fixed eta. This concerns the signed subtotal of a quartic expansion, NOT the fourth norm of a linear row-subsource. No assertion of termwise absolute summability of four-distinct terms. No automatic claim for mixed Q bands or the larger primitive-denominator source. If the four-distinct subtotal can be paid uniformly by arbitrary log savings, summing bands via Minkowski would pay the small-denominator source; still not the whole original source.

## 3. Actual obstruction, applicability and stop

This contraction is analogous to removing repeated-index interactions in a fourth cumulant calculation; no independence or cumulant cancellation assumed. Four distinct primitive denominators can share prime divisors and their actual center coefficients are coupled by the original row and second-side arithmetic. No signed four-distinct estimate obtained. Examined retrieved abstracts on unbalanced convolution dispersion (https://arxiv.org/abs/1811.08672), improved Kloosterman fractions (https://arxiv.org/abs/2611.34917), partially fixed moduli (https://arxiv.org/abs/2604.25177), and publisher excerpt on non-Abelian amplification for composite moduli (https://link.springer.com/article/10.1007/s00039-026-00746-0). These do not supply a verified transfer of the actual four-distinct center coefficients; fixed-numerator/independent bilinear weights are not automatic here. No new theorem admitted for the signed core; no PDF analyzed. In particular the R99 X^.05 natural-scale upper budget is NOT improved for four distinct denominators. STOP repeated primitive denominators, single-ray refinements, and positive degree estimates; next target the actual four-distinct signed center subtotal in (100.2), or a genuine original dense consumer. NEW_ACTUAL_PRIMITIVE_DENOMINATOR_GROUP_ENERGY=1; PAID_REPEATED_PRIMITIVE_DENOMINATOR_QUARTIC_CLASSES=1 (within band only); NEW_FULL_ORIGINAL_NORM_SECTORS=0. Strong Goldbach NOT_PROVED.
