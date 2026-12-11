# W15 — adaptive source-band levels .580/.566/.555 and capped residual sieve
2026-12-12. DESIGN_INCOMPLETE. Parent W15 independent reports 5671f87, 39abadd, 65880d41, 3ab1928, 04c4ad1, 66a5201. Live STATUS blob 50bfcbbeda60272e20d9289516ffdb7d0732dd94. Re-read restricted-source-medium-0555-overlap.md in full. Original uniform (1+1.5) target and R09 unchanged; no new unconditional positivity credited. This report strengthens the CONDITIONAL local high-composite bound on the SAME source band, not an additive gain. Frozen current-medium Proposition remains the analytic supplier under audit.

## 1. Actual source and uniform auxiliary SW
Use alpha_n=1_prime(n)1_{n in I_a}, beta_m=1_prime(m)1_{m in I_b}, independent intervals in [U,2U],[V,2V], U~X^nu, UV~X, a,b prime, nu in [.334,.444]. No Mobius or prime-factor expansion of alpha needed. Alpha one-bounded and z-rough since U polynomial and z=x^{1/(loglog x)^3}. For small q<=log^B x, ordinary Siegel-Walfisz applied at both interval endpoints gives arbitrary log saving relative to U (log U comparable to log x), uniformly in endpoints; removing primes dividing k changes discrepancy by <=2 omega(k)<=2 tau(k). For q>log^B x, trivial bound U/q+1+O(U/phi(q)), with phi(q)>>sqrt(q), suffices for any A by choosing B>2A+2. As U>=x^c, the unit term and omega(k) cost are <=U tau(k)/log^A x for large x. Thus fixed C0=1 suffices uniformly even for arbitrary auxiliary k. Classical SW reference https://kskedlaya.org/ant/chapter-11.html ; also https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/arithmetic-ramsey-theory-over-the-primes/68A1E45E0D4034A52B30B508E2D17B99 . This validates the restricted source hypothesis directly, NOT the sibling's general rough Mobius application.

## 2. Adaptive level and residual cap (new construction)
Keep t=.499/3, beta=.1, marked exponents u in (t,.2), v in [.1,t), central source ab and reflected m=X-ab. Split source into disjoint bands [.334,.419), [.419,.433), [.433,.444] with upper modulus caps theta=.580,.566,.555 respectively. On each of a fixed 256x256 grid of mark cells [u_l,u_h]x[v_l,v_h], choose the rough upper Rosser residual level X^rho, rho=min(theta-u_h-v_h,.3). Thus total marked rough level <=X^theta and 1<rho/beta<=3 on every cell; never use F(s)=2 exp(gamma)/s outside its validity interval. Reference Terry Tao linear sieve notes https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/ ; explicit function range https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C . The upper polynomial is applied separately on each mark cell; mark cell boundaries can be assigned half-open, no duplicated counts. As before split small prime alphabet p<X^delta and rough remainder X^delta<=p<X^.1, take small upper support <=X^e with e=1e-5, delta sufficiently small for arbitrarily small fixed density error. Product upper pointwise valid since both polynomials nonnegative and each majorizes its respective indicator. For g(p)=1/(p-1) on p not dividing X, p>=3, dimension-one product upper follows from Mertens and convergent correction prod(1+O(p^-2)); deleting primes only decreases inverse product. Uniform in even X, fixed marks >=X^.1 (endpoint primes negligible or exclude marks); exact mean for source prime factors, both larger than every modulus prime. Do not use theta to compute F(s) directly when rho capped. Fixed finite cell construction makes analytic uniformity simpler.

## 3. Factorization power gates
Original report greedy construction works with upper cap theta for each band (not equality). Define theta_c=theta+2e, A=nu-e, C=theta_c-A-u. Endpoint mark/source exponents and full squares protected by fixed e reserve. If C>=0 reserve largest mark u in group2; remaining sorted slots pack greedily into capacities A,C by selected-complement squares (first slot selected, so all remaining square gates are full gates). If C<0 pack all into A,theta_c-A by full squares, group3 rough unit. Append small factor of exponent <=e to group3. Initial squares 2u<=.4 and u+2v<=.2+2t<.555<=theta. Odd residual Rosser cubes at rho imply full squares for odd and following even positions, since rho+u+v<=theta. On admitted endpoint boxes group choice independent of coefficients. In either case b1<=nu-e, and the same algebra as 5671f87 yields
2nu+b2+2b3 <= max(2theta-t+8e,nu+theta+5e);
vartheta+nu+b1+5b2+2b3 <= vartheta+2theta+3U_mark+7e;
(1+2vartheta)nu+b1+(5-2vartheta)b2+(2+2vartheta)b3 <= (2+2vartheta)theta+(3-4vartheta)U_mark+(7+8vartheta)e.
Here U_mark=.2, vartheta=7/32. At largest theta=.580 first alternative = .99374666..., second max across bands=.99905; second gate <=1.97882; third <=1.8388375 (check formulas exactly in script). All strict for sigma=1e-7. Endpoint/dyadic constants absorbed, x~X and residue X so kappa=0 with fixed constants if upper condition |a|<=x literally fails: choose any fixed kappa<=sigma/100 positive, since X/x bounded, then |a|<=x^(1+kappa) for sufficiently large X. No need to assert kappa=0. Extra margins remain. Small-prime support and endpoint reserve included; no arbitrary modulus coefficient import.

## 4. Boundary and tensor audit
Partition source a,b into individual intervals of relative mesh log^-B X; any rectangle crossing ab central walls lies in product strips width O(X log^-B X). For source exponent wall a fixed threshold, intersecting cells lie in a strips width O(U log^-B X); summing integer pairs (a,b) gives O(X log^-B X+V), V<=X^.666+o(1). In either case distinct positive source products (ordered prime factors) have multiplicity <=1. After collapsing all modulus tuples, absolute discrepancy weight at product v=ab in central band is bounded by tau(|X-v|)^K for fixed K (rank fixed by delta); X-v bounded below eta X>0. Cauchy with ordinary fixed divisor moments over v~X gives arbitrary log savings by choosing B sufficiently large. Principal weights similarly bounded by reciprocal divisor sums times number of omitted pairs. Source rectangle endpoints need not be independent of X, only fixed before modulus sums. Sum polylog many rectangles with arbitrary log saving medium error.
For coefficient boundaries, fixed ordered rough rank and prime labels; cells that cross a nontrivial affine exponent wall imply one polynomially large prime in relative width O(log^-B X) after fixing other primes. Sum reciprocals of that slot <=O(log^-B X+X^-delta); all other slot harmonic sums <=log^O(1) X, including small factor. Actual source count in a progression mod L at most O(X/L+1) since product unique; principal <=O(X/phi(L)), with 1/phi(L)<<log^C X/L. Total unit terms bounded by X^(theta+e+o(1)) using divisor tuple multiplicities, even with fixed labels/rank. Collisions of rough primes p>=X^delta cost O(X^(1-delta+o(1))+X^(theta+e+o(1))) by sum_{p>=X^delta}1/p², harmonic other variables. All o(H_X). On full interior cells labels ordered, sign fixed; group coefficient convolution over identical labels has factorial normalization, bounded constants for fixed rank; disjoint prime alphabets for small factor ensure unique attachment. Coprimality to X imposed separately on each factor, not by a coupled coefficient. This gives a constructive conditional application to the same actual source, not a proof of the full sibling prime-products theorem.

## 5. Executed directed rational certificate
Used container Python Fraction, 256² mark cells per band, 24 positive atanh log terms as lower bounds; round every A/O contribution outward at 1e12. Source mass integral I_band = log(hi(1-lo)/(lo(1-hi))). A0 common >= .448431990100. O0 is the sum of cell bounds area/(u_l v_l rho). No F(s) extrapolation. Actual output:
band [.334,.419) theta .580 O<=.354608453917 I>=.363268840633 gap>=.093823536183 gain>=.022722111475
band [.419,.433) theta .566 O<=.374266484587 I>=.057258261204 gap>=.074165505513 gain>=.002831058591
band [.433,.444] theta .555 O<=.391566857831 I>=.044677843906 gap>=.056865132269 gain>=.001693741002
Total 4/6 sum I_band(A0-O_band) >=.027246911069. Thus safe conditional local high-composite lower >=.0272(1-2eta)H_X-o(H_X), choosing sufficiently small fixed density tolerance using .0000469 strict reserve. Previous .0176 bound superseded, not added. Actual exact script:
```python
from fractions import Fraction as F
T=F(499,1000); t=T/3; b=F(1,10); U=F(1,5); e=F(1,100000); sig=F(1,10000000); vs=F(7,32); n=256; Q=10**12
def logs(x):
 assert x>=1
 r=(x-1)/(x+1); p=r;s=F(0)
 for j in range(24):s+=2*p/(2*j+1);p*=r*r
 return s
def fl(x):return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
wu=(U-t)/n;wv=(t-b)/n
A=sum(fl(wu*logs((T-(t+(i+1)*wu))/b-1)/((t+(i+1)*wu)*(T-(t+(i+1)*wu)))) for i in range(n))
bands=[(F('.334'),F('.419'),F('.580')),(F('.419'),F('.433'),F('.566')),(F('.433'),F('.444'),F('.555'))]
sumgain=F(0)
for lo,hi,theta in bands:
 assert hi+theta+5*e<1-8*sig
 assert 2*theta-t+8*e<1-8*sig
 assert 2*theta+3*U+vs+7*e<2-15*sig
 assert (2+2*vs)*theta+(3-4*vs)*U+(7+8*vs)*e<2-15*sig
 assert U+2*t<theta and 2*U<theta
 O=0
 for i in range(n):
  ul=t+i*wu;ur=ul+wu
  for j in range(n):
   vl=b+j*wv;vr=vl+wv
   residual=min(theta-ur-vr,F(3,10))
   assert residual>b and residual<=3*b
   O+=ce(wu*wv/(ul*vl*residual))
 I=logs(hi*(1-lo)/(lo*(1-hi)))
 gap=F(A-O,Q);gain=F(4,6)*I*gap
 print('band',float(lo),float(hi),'theta',float(theta),'A',A,'O',O,'I floor',fl(I),'gap',float(gap),'gain floor',fl(gain))
 assert gap>0
 sumgain+=gain
print('gain total floor',fl(sumgain),float(sumgain))
assert sumgain>F('.023')
```
Output total floor 27246911069. Numerical proof uses Fraction; float print diagnostic only. Actual script last assertion .023 weaker than reported bound, floor proves .0272 with reserve.

## 6. Boundary of result
This is an improved conditional construction based on frozen current-medium, not an unconditional new theorem. The actual W15 local source SW hypothesis and adaptive factorization geometry have been independently checked. Need end-to-end review of reciprocal spectral kernel normalization and return, especially regular Bessel shell uniformity, then exact classical .499 lower supplier and common density calibration if not already accepted. No final R09 gain credit; .0272 replaces .0176 only for same configurations. Do not subtract from .325739 unless verified disjoint from already counted high term and supplier established. No Lean, no shared STATUS edit. DESIGN_INCOMPLETE.
