# W15 — exact additive conductor projection and determinant annulus for the second dispersion
2026-12-12. DESIGN_INCOMPLETE. Continues ca87842fe075bd332d8ef765384d147acd4ea640 (fetched full near-modulus-switch report) and 735a32e3be0dbd7a0ae0ac05262e3bb56b48e37c. X=N even. Original target every sufficiently large N=p+rq, r=1 or prime, r²<=q. No Lean, no shared STATUS or sibling edits, no new positive arithmetic credit. This round gives an exact additive projection with explicit reciprocal-prime coefficients, proves its proper-denominator error is power-small, and isolates a determinant annulus for the signed second synthesis. No bound on the annulus itself.

## 1. Settings and exact additive projection
Keep high D13 e=1, five distinct marked primes, q in [X^.525,X^.5387] up to fixed factors, (q,N)=1; every marked prime > X^.038, all smaller than either source coordinate. Bounded weights lambda(q) (including fixed bounded label multiplicity), may depend on N but not b. a actual primes on I_a, scale A=X^nu, nu in [.4795,.480], delete a|N as in 735a32e; P_A actual count. b integer in I_b scale B=X^(1-nu), AB~X. All subsequent bounds also on a fixed enlarged positive interval of length O(B) containing I_b; zero reflection cannot occur by deletion. Both original prime coordinate intervals inject mod each q at large X.
For each divisor f|q, including f=1, define periodic E_f(b)=sum_a 1_(ab=N mod f), mu_f(b)=P_A/phi(f)1_(b,f)=1, Z_f=E_f-mu_f. Then Z_1=0. For each reduced fraction j/f, (j,f)=1, f>1, define
 S_f(j)=sum_a e_f(-j N inv(a)) - P_A mu(f)/phi(f),
where mu(f) is the Möbius function. Exact additive Fourier expansion
 Z_q(b)=sum_(f|q,f>1) (1/q) sum_(j mod f)^* S_f(j)e_f(j b).
Indeed E_q coefficients are reciprocal exponential sums divided by q, and Fourier coefficients of mu_q are Ramanujan sums c_q(h) P_A/(q phi(q)); when h/q=j/f in lowest terms, squarefree q gives c_q(h)/phi(q)=mu(f)/phi(f). The constant coefficient vanishes. No Gauss phase left in these actual coefficients, and no coprimality filter on b outside the expansion. This projection differs from primitive multiplicative-character projection; do not identify them pointwise.

Define U_q(b)=(1/q)sum_(j mod q)^* S_q(j)e_q(j b). Equivalently by additive averaging and Möbius inversion,
 U_q(b)=sum_(f|q) mu(q/f)(f/q) Z_f(b).
Averaging Z_q on b residues mod f gives (f/q) Z_f; additive reduced denominator decomposition then proves the identity. In particular this is a finite signed projection on the actual partner function, not a newly postulated independence law.

## 2. Proper additive denominators: unconditional power-small L2
Group all proper additive components by denominator f, coefficient w_f=sum_(q:f|q, f<q) lambda(q)/q. |w_f|<<log X/f; f squarefree with at most four marked primes. Their exponents lie in [.038,.484361755486+o(1)], as in f67d23a. For each f, expand S_f(j) on the unit multiplicative group in characters. The principal term is exactly removed by the subtraction; multiplicative orthogonality gives
 sum_(j mod f)^* |S_f(j)|² = 1/phi(f) sum_(chi mod f nonprincipal) |tau_f(chi)|² |A(chi)|².
Here |tau_f(chi)|²=d if chi has conductor d|f (squarefree f; induced Gauss sum equals primitive Gauss sum times unit factor and mu(f/d)). All a are units, so A(chi) equals A of its primitive character. For f~F, d~D, number of possible f/d for fixed d is O(F/D). Using phi(f)~f and |w_f|<<log X/F, the weighted coefficient norm squared is bounded by
 log^C X * F^-2 sum_(d~D) sum_(chi mod d primitive) |A(chi)|².
Classical multiplicative LS bounds this by log^C X * F^-2 A(A+D²). Summing O(log X) d-dyads gives <<log^C X A(A+F²)/F². Dual additive LS over b interval length O(B) therefore gives
 ||L_F||² << log^C X A(A+F²)(B+F²)/F².
Relative to BA², terms are F^-2+B^-1+A^-1+F²/(AB). F>=X^.038, F<=X^.484362; thus after Minkowski over F the entire proper additive part L obeys ||L||²<< BA² X^(-.031+o(1)). This is independent of the previous multiplicative proper-conductor proof and permits working directly with actual reciprocal coefficients in the full additive part. No SW at small moduli needed because every nontrivial f contains a polynomial-sized mark. Standard additive LS background https://kskedlaya.org/ant/chap-largesieve.html ; weighted spacing discussion https://openmaths.org/courses/NT-DIRL/NT-DIRL-12.html.

## 3. Shared marked factors also negligible after additive projection
Need to verify this for U_q, not merely copy the raw Z_q overlap result. For fixed b, each a has O(1) possible f made of subsets of marked primes dividing nonzero N-ab. In U_q expansion put h=q/f. Absolute E_f part weighted by f/q=1/h. Summing over all q containing p: if p|f, then a b=N mod p, giving O(A/p+1) possible a, O(1) f per a, and harmonic h sum O(log X); if p|h, all a allowed but harmonic sum over multiples of p O(log X/p). These bound the E_f contribution by A X^o(1)/p since p<<A. The mu_f contribution is also <<A log^C X/p by f/phi(f)~1 and at most 2^5 divisors per q, summing 1/q over multiples of p. Thus
 sum_(q:p|q)|lambda(q) U_q(b)| << A X^o(1)/p,
 and sum_q |lambda U_q(b)|<<A X^o(1) by same argument without p.
It follows exactly as in 735a32e that all shared-mark pairs in a bounded nonnegative weighted b variance contribute absolutely <<BA² X^(-.038+o(1)). This includes q=r. No assertion that the prior near-q raw deletion automatically holds for each projected U_q; not needed here.

## 4. Smooth variance and determinant frequencies
For sufficient (not necessary) upper control, split q into dyads Q<=q<2Q. By Minkowski it suffices to prove each dyad variance with arbitrary log savings. Choose fixed nonnegative C-infinity compactly supported function w of b/B, equal to at least 1 on scaled I_b, supported in fixed positive enlarged interval; fixed derivatives independent of X. Its existence elementary. Then sharp norm squared <= sum_b w(b/B)|sum_q lambda U_q(b)|². Set c(q,j)=lambda(q) S_q(j)/q on unit j. Norm of coefficients on dyad:
 sum_(q,j)^* |c(q,j)|² << A X^o(1).
Indeed injection a mod q and finite Parseval give sum_j all |sum_a e_q(-j N inv(a))|²=q P_A; subtracting the principal component on unit j is an orthogonal centering (or use triangle and bound principal term). Per q coefficient norm <<A/q. No unproved prime reciprocal estimate used.
Poisson summation: Gram kernel G_B(t)=sum_b w(b/B)e(bt) obeys for any K,
 |G_B(t)|<<_K B (1+B||t||)^(-K).
For distinct coprime q,r and unit j,k define m to be representative of jr-kq mod qr in (-qr/2,qr/2]. It is nonzero and gcd(m,qr)=1. Then ||j/q-k/r||=|m|/(qr). Near frequency determinant cutoff M0=X^.469 (integer rounding harmless).
For fixed (q,j) and integer m, condition jr=m mod q determines r uniquely mod q; in dyad [Q,2Q) there are at most 2 choices. For each r the determinant congruence determines k uniquely mod r. Hence row and column degrees of graph |m|<=M0 at most O(1+M0), even without primality or marked restrictions. Schur/Cauchy gives
 |sum_(|m|<=M0) c(q,j) conj(c(r,k)) G_B(j/q-k/r)| << B (1+M0) sum |c|²
 << BA² X^(-.0105+o(1))
since A>=X^.4795. It covers any subset of those edges, with no sign assumption. Diagonal also allowed, or removed separately as in section3.
For |m|>M1=4 Q² B^-1 X^.001, decay gives |G_B|<<_K B X^(-.001K). Number of distinct frequency nodes O(Q²), so total absolute contribution <=B X^(-.001K) O(Q²) sum|c|², arbitrarily power-small choosing fixed K large enough. Thus only coprime pairs with
 X^.469 < |m| <=4 Q² B^-1 X^.001
need new estimates for the sufficient smooth variance. Uniform upper exponent is .5584+o(1), using Q<=X^.5387 and B>=X^.520. This is an additive spectral annulus, not the previous short-quotient variable. It contains the essential intermediate near-coherence frequencies, not just extremely close rational pairs.
The exact remaining signed sum on each dyad is sum over those q,r,j,k of c(q,j)conj(c(r,k))G_B(j/q-k/r). A bound O_L(BA²/log^L X) for every fixed L suffices, via sections 2–4 and Minkowski, for the original high D13 partner covariance at e=1. No assertion of equivalence of sharp and smooth cutoffs; this is a sufficient stronger gate. Cannot remove raw close-q or close-a constraints from this projected spectral expression without a separate argument. For coprime q,r,m, frequencies are uniquely j=m inv(r) mod q and k=-m inv(q) mod r. Consequently it is a single determinant sum with two actual prime reciprocal coefficients and a smooth kernel. Signs must be retained.

## 5. External technique audit and next step
Search returned Fouvry–Radziwill Level of distribution of unbalanced convolutions https://smf.emath.fr/node/3600148 (abstract reports two-prime AP consequences of trilinear Kloosterman-fraction dispersion), Drappeau Sums of Kloosterman sums in arithmetic progressions and the error term in dispersion method https://doi.org/10.1112/plms.12022 (abstract describes quintilinear Kloosterman estimates), Pascadi smooth numbers https://arxiv.org/abs/2304.11696. These are relevant technique references; no direct theorem transfer on the actual determinant annulus with N moving and five-mark weights was established. No PDF contents analyzed this turn. Next investigate determinant-sum rearrangement preserving the reciprocal coefficient phases, e.g. group by common factors of q and r separately and use trilinear Kloosterman-fraction estimates. Not another generic LS improvement. Previous primitive energy saturation explains why only the signed annulus remains promising.

## 6. Executed checks
Container Python /tmp/w15_detband.py actually ran: 2160 exact Fraction additive projection identities (conditional residue averages compared to divisor Möbius inversion, q=15,35,105,385, primitive N), 9424 finite cyclic determinant degree tests (Q=11,17,24,40 and M=1,2,4,7). All passed. Exact exponent differences nu_min-.469=21/2000=.0105; 2*.5387-.520+.001=349/625=.5584. Finite tests validate algebra and counting only, not asymptotic annulus cancellation.
R09=5.86 H_N, prior 2.7868 conditional unchanged. Still requires the actual signed annulus bound, extension beyond high e=1 D13, other switch terms and quantitative W2 budget, plus prior medium analytic verification for ordinary lower. No new unconditional lower positivity. DESIGN_INCOMPLETE.
