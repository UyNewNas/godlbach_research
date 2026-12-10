# 98.1 Spectrum — signed primitive-ray summation inside the actual nonzero determinant

Date 2026-12-10. Parent 81a31f513947d6a04cdc92c8baf87adc60ad8d84. NOT_PROVED. 60% research emphasis, not measured compute. Keep original R32/R41/R42/R55–97 canonical lambda_i, T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20, p~H prime, original nu_H(p)<<1/H, N~X, t=N/X, counting ell4 and original SOURCE, Q/P4 (separate), positivity and external inputs. R94 rank-one and R91/92 extension payments inherited in their scope only. Retain true nonzero determinant with V0=X^7/50<|v_i|<=V1=X^67/200, D_i=d_i n_i, v_i=r D_i mod p. Do not reopen those paid sectors or re-optimize generic CRT.

## 1. Primitive rays preserve the actual coupled determinant

For the first side write l=gcd(D,|v|), D=l a, v=l b with a>0, b!=0, gcd(a,b)=1. Since p is coprime to D, and 0<|v|<p, p is coprime to l,a,b. The row condition is r a=p j+b with integer j, gcd(j,a)=1. Thus alpha=j/a and r/p-alpha=b/(p a), with circular representatives; on the retained domain its size is O(X^(-99/100)). The actual phase r/p is unchanged. At fixed (p,r,a,b), the second side's nonzero determinant mask is exactly a v2 != b D2 (up to reversal of sign of Delta), INDEPENDENT of l. Hence summation along the first ray is valid even in the true nonzero determinant source: no need to discard the determinant mask or treat the two sides as independent. Do not impose separate R96 content-band masks during this signed summation; those masks can vary with l and the cancellation below does not assert their commutation.

## 2. Actual signed Möbius cancellation along a primitive ray

Fix eta>0 and a<=X^(1/2-eta). For each original d, let h=gcd(d,a), d'=d/h. Then d|l a iff l=d' z for an integer z, and n=(a/h)z. Thus exactly
    mu(n)=mu(a/h) mu(z) 1_(gcd(z,a/h)=1).
The z interval is comparable to B/(a d') >= c M/a >= c X^eta. The true n,d windows and D~B, and hard V0<|l b|<=V1, restrict to a comparable interval (possibly empty); no claim of relative saving in a very short intersection. At fixed d all original weights are kept:
    rho_i(d/T_i) eta_i((a/h) z/M_i) hat W_(i,l a,t)(K_i l b/p),
    W_(i,D,t)(u)=chi_i(u) f_i(D K_i u/(Xt)).
The sup norm and total variation in z over its comparable interval are
    O_D((1+X |r/p-alpha|)^(-D))
for any fixed decay order D, including a first t derivative. Indeed the scaled z derivatives of D and l b are bounded on this interval; derivatives of the Fourier transform cost at most powers of its argument, absorbed by increasing the Schwartz order. The hard v interval only imposes endpoints independent of t. Apply the uniform coprime Mertens estimate proved in R94 section 2 with q=a/h<=X^O(1) and polynomial-length z endpoints. By partial summation the actual z sum is
    O_(eta,A,D)((B/(a d')) L^-A (1+X |r/p-alpha|)^(-D))
for any A>0. Here L=log X. Uniformity in d,a,b,p follows from that coprime Mertens proof, not from a conjectural AP estimate.

Sum original Lambda(d) with 1/d': for prime powers d with base not dividing a, d'=d and Chebyshev gives O(1); for bases dividing a each has O(1) powers in the fixed comparable interval, with Lambda(d)/d'<=log(base), giving O(log a). Absorb this log loss by choosing A larger. The actual first-side signed ray coefficient before its K factor, and its t derivative, satisfy
    |T_(a,b;p,t)|+|partial_t T_(a,b;p,t)|
       <<_(eta,A,D) (B/a) L^-A (1+X |r/p-alpha|)^(-D).    (98.1)
This is cancellation of actual Lambda(d)mu(n) weights along nonzero determinant rays, not the R94 Delta=0 payment: a v2 != b D2 is preserved for all z. It is logarithmic, not power saving, and not uniform on a approaching X^1/2 without fixed eta.

## 3. Put this signed ray estimate into the original counting fourth norm

For a dyadic band a~Q<=X^(1/2-eta), let Z_Q be the actual retained nonzero determinant output restricted only on the first primitive denominator a. For each alpha=j/a reduced, the second side sum with a v2!=b D2 has absolute bound O(B L) including its K2 factor and first derivative, by the positive R62 smooth k residue count, also valid for this v subset. Multiplying (98.1) by K1 and the original prefactor nu_H(p)/(Np) gives cap O(B/(H² a) L^-A (1+X|r/p-alpha|)^-D) per alpha and row; K B~X. For fixed alpha and row b is unique, and circular row spacing >>H^-2 yields sum of that decay factor over rows O(1+H²/X)=O(H²/X). Demodulate exactly as R94:
    Z_Q(N)=sum_alpha b_alpha(N/X) e(N alpha),
    b_alpha(t)=sum_rows actual coefficient e(Xt(r/p-alpha)).
The extra derivative costs X|r/p-alpha|, absorbed by larger decay order. Thus
    |b_alpha|+|b'_alpha| <<_(eta,A) B/(X Q) L^-A.
R94's elementary full rational-family additive energy O(Q^4 log^16(2Q)) bounds the l2 energy of the pair-frequency coefficients of Z_Q^2 by O((B/X)^4 L^-A) (same for derivative), since each product of four coefficients has cap O((B/(XQ))^4 L^-A). Distinct pair frequencies have spacing >>Q^-4. Dual additive large sieve and the same slow FTC/Minkowski bridge give
    sum_(N~X) |Z_Q(N)|^4
        <<_(eta,A) X^(-13/10) (X+Q^4) L^-A.              (98.2)
Here the numerator families are actual signed coefficients; additive energy is used only as an upper bound. This estimate also holds after exchanging sides.

For any fixed kappa>0, Q<=X^(7/20-kappa) has arbitrarily strong power decay, because the nonzero numerator b gives X|r/p-alpha|>=c X/(H Q)>>X^kappa; the ungrouped polynomial number of terms is absorbed by Schwartz decay. The natural first nonnegligible band Q~X^7/20 gives exponent 1/10 in (98.2) (and arbitrary log savings); Q~X^2/5 gives 3/10. Both are still positive, not norm closure. Simultaneous primitive denominators a1,a2 <=X^(1/2-eta) cannot occur in the retained nonzero determinant for eta>1/200 and large X: the distinct reduced centers have separation >=1/(a1 a2)>=X^(-1+2eta), while each is within O(X^(-99/100)) of the same row. Thus the double small-ray signed argument cannot be used to obtain a product saving in this domain. At natural amplitude scale the separation restriction is even stronger, but do not optimize it as a surrogate for the true core.

## 4. Next signed obstacle and literature

The method is a primitive direction / dilation decomposition (geometry of numbers combined with multiplicative signed averaging). It exploits a true free variable that leaves the row and nonzero determinant intact. R97 active-prime payments retained only in original scope, not freely applied after an added ray mask. No additional original ell4 sector claimed paid by the positive exponent bounds. Need cancellation across DISTINCT primitive rays / their actual rational centers, rather than more coprime Mertens or denominator thresholds. The dominant region may have no polynomial-length dilation variable, so this one-variable method cannot pay it. Stop optimizing the ray cutoffs, rank-one, or generic additive energy. Reviewed publisher/arXiv abstracts on higher uniformity in short intervals (https://doi.org/10.1007/s00222-026-01408-6, https://arxiv.org/abs/2411.05770) and multiplicative functions in short APs (https://doi.org/10.1112/plms.12546); their almost-all interval/progression inputs and Gowers uniformity cannot be applied to a row-dependent inverse rational phase with all actual joint weights without a new transfer. No such external theorem admitted, no PDF analyzed.

NEW_ACTUAL_SIGNED_NONZERO_PRIMITIVE_RAY_ESTIMATE=1; NEW_ACTUAL_RAY_COUNTING_FOURTH_BUDGET=1; NEW_FULL_ORIGINAL_NORM_SECTORS=0. Strong Goldbach NOT_PROVED.
