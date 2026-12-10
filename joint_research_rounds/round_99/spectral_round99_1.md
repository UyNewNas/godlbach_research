# 99.1 Spectrum — weighted center energy from the actual other Fourier side

Date 2026-12-10. Parent 1090acad563713c2bb7c8df57ca9b444970218e6. NOT_PROVED. 60% research emphasis, not measured compute. Preserve original R32/R41/R42/R55–98 canonical lambda_i, T_i~X^7/40,M_i~X^1/2,K_i~X^13/40,B_i~B=X^27/40,H=X^13/20, original primes p~H, nu_H(p)<<1/H, N~X, t=N/X, counting ell4, original SOURCE,Q/P4 (separate), positivity and external inputs. R91/92 truncation and R94 rank-one payments inherited in scope. Read R91 and R98 directly. Work on actual retained nonzero determinant with V0<|v_i|<=V1, first primitive denominator a~Q<=X^(1/2-eta), eta>0 fixed, as in R98. No extra content masks.

## 1. Retain actual second-side energy, including the deleted same-ray term

Let alpha=j/a be the reduced first primitive center, r/p-alpha=b/(pa) in circular representatives. For fixed row and alpha the primitive b is unique. Let w=(1+X||r/p-alpha||)^-D with sufficiently large fixed D. R98 signed first-side cap, INCLUDING its K factor, is O(X/Q * L^-A * w), L=log X, for any A, and likewise its t derivative. The original nonzero determinant restriction on second side is exactly deletion of the SAME primitive ray. Write U2_ret(p,r;t)-R2_alpha(p,r;t) for that side. Here U2_ret includes all retained dual variables of side 2 and R2_alpha is the retained same-ray part, zero if no such terms. This is exact even if first-side ray contributions cancel internally, because the nonzero determinant mask is independent of its dilation.

R91 gives sum_rows (|U2_ret|²+|partial_t U2_ret|²) <<_eps H² X^(1+eps), by complete common-source additive large sieve, small-dual cap, and R92 negligible high tail. No large sieve for a p-dependent arbitrary mask is assumed. For the same-ray term use the positive envelope from counting l~B/Q and sum_(d|D)Lambda(d)=log D, plus Schwartz weights, to get |R2_alpha|+|partial_t R2_alpha| << X L/Q * w. This does NOT assume cancellation or separately invoke R94 output norm.

Since centers with reduced denominator a~Q have spacing >>Q^-2 and Q²<<X, sum_alpha w << 1 uniformly at each row. Original distinct prime fractions have spacing >>H^-2, so sum_rows w << H²/X per center; these statements follow by summing a decreasing kernel over separated points on the circle. The number of centers is O(Q²). Therefore
  sum_(alpha,rows) w (|U2_ret-R2_alpha|²+|partial_t(U2_ret-R2_alpha)|²)
     <<_eps H² X^(1+eps).
Indeed the same-ray contribution is bounded by (X L/Q)² Q² H²/X, and the full retained side by its actual energy. This proves the required energy for the masked second side in this specific coupled sum.

Demodulate as R98 and write Z_Q(N)=sum_alpha b_alpha(t)e(N alpha). Apply weighted Cauchy row-by-row for a fixed alpha (original normalizer <=1/(XH²), actual first-side cap above), then sum alpha:
  sum_alpha (|b_alpha|²+|b'_alpha|²)
     <<_(eta,A,eps) Q^-2 X^eps L^-A.                 (99.1)
Explicit calculation: (H²/X)*(1/(H² Q))²*(H² X^(1+eps))=X^eps/Q². Differentiating demodulation costs X||r/p-alpha||, absorbed by larger Schwartz order. In addition R98's positive second-side uniform cap B L gives the same previously proved sup |b_alpha|+|b'_alpha| <<_(eta,A) B/(XQ) L^-A. Both bounds refer to the same actual Z_Q.

## 2. Fixed-vertex additive energy, rather than unweighted global collision count

For one fixed reduced alpha=j/a, a~Q, count ordered triples beta,gamma,delta of reduced rational centers of comparable denominators satisfying alpha+beta=gamma+delta modulo 1. For fixed other denominators b,c,d<=2Q, let l=lcm(b,c,d). Necessarily a|l. On allowing all numerator residues for the other three, the map (u,v,w)->(l/b)u-(l/c)v-(l/d)w mod l is onto since the three multipliers have gcd 1 with l. Thus at most bcd/l solutions (exactly so if a|l in the unrestricted numerator model). The number of denominator triples with given l is <=tau(l)^3. Summing
  degree(alpha) <= (2Q)^3 sum_(l<=(2Q)^3,a|l) tau(l)^3/l
      <<_eps Q^(2+eps).
Use standard divisor bound with arbitrarily small fixed exponent and the harmonic sum on multiples of a. The same degree holds fixing any vertex by signs/symmetry. For each collision use two sup coefficient bounds and |uv|<=(|u|²+|v|²)/2 for the other two. By (99.1), pair-sum coefficient energy
  sum_xi |sum_(alpha+beta=xi) b_alpha b_beta|²
      <<_(eta,A,eps) X^eps (B/X)^2 Q^-2 L^-A.
For first t derivative the identical bound follows by product rule, applying the two l-infinity bounds and the corresponding l2 bounds to the terms with a differentiated coefficient. Pair frequencies have spacing >>Q^-4. Dual additive large sieve on Z_Q² and slow FTC/Minkowski as in R94 now yield
  sum_(N~X) |Z_Q(N)|^4
     <<_(eta,A,eps) X^(-13/20+eps) (X+Q^4) Q^-2 L^-A.   (99.2)
Use min with R98 bound where better. For the natural scale Q~X^7/20, exponent improves from 1/10 to 1/20; Q~X^2/5 improves 3/10 to 3/20; Q~X^9/20 improves 1/2 to 1/4, provided within fixed eta range. This is actual weighted energy improvement, not a new o(1) sector or evidence of a lower bound. No claim about larger primitive denominators.

## 3. Applicability audit and stop

The remaining deficit at Q~X^.35 is still a positive power, so arbitrary log saving does not close it. Classical absolute pair collision estimates cannot be treated as signed cross-ray cancellation. Read web abstracts for sparse-modulus additive energy large sieve https://doi.org/10.1112/mtk.12140, Fouvry–Radziwill unbalanced convolution dispersion https://arxiv.org/abs/1811.08672, and smooth-number large-modulus dispersion https://doi.org/10.1112/S0010437X2500747X. The latter two have specific convolution/Siegel-Walfisz or smooth-number structures, and the sparse-modulus bound does not itself control our signed pair-frequency coefficients with actual prime row and ray-dependent deletion. No applicable new external theorem admitted. No PDF analyzed. Technique: weighted hypergraph degree/energy estimate instead of a uniform coefficient envelope, with exact treatment of the removed same-ray contribution. STOP optimizing individual ray or unweighted collision estimates; next needs genuine signed different-center pair-frequency correlations, or a different original four-distinct consumer with a demonstrated power saving. Original SOURCE/positivity remain open.

NEW_ACTUAL_WEIGHTED_CENTER_ENERGY=1; NEW_IMPROVED_ACTUAL_RAY_FOURTH_BUDGET=1; NEW_FULL_ORIGINAL_NORM_SECTORS=0. Strong Goldbach NOT_PROVED.
