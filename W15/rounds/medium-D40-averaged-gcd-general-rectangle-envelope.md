# W15-D40 — averaged numerator gcd and a general rectangle frequency envelope
2026-12-12. DESIGN_INCOMPLETE. Parent D39 bb6e5c079a2d93c0713b80aeb15f29fd1f40f72b fetched on W15. Same X=N even, L=log X, u=.272, R=X^u, m=.728, M=X^m, actual distinct prime marks r,s in [R,1.1R] not dividing X, q in J=[.55M,.60M], p_r=X-rq. Original target every sufficiently large even X=p+rq, p,q prime, r=1 or prime and r²<=q unchanged. Keep original Selberg W(q)=sum_{l|q}c_l, l squarefree coprime X, l<=X^.224, |c_l|<=3^omega(l); adaptive alpha_l(a)=sum_{dc=a,d>X^.225/l,c>X^.001}mu(d)Lambda(c). New general rectangular cancellation criterion extending D39, using only finite orthogonality and classical prime distribution for the zero mode. Inherits D31–D39 design, not a complete independent audit. No Lean, no shared STATUS/sibling modifications, no final positivity.

## 1. Work on actual divisor rectangles, not modeled weights
Take fixed dyadic original divisor boxes a~A0box,b~B0box, denote exponents alpha=log_X A0box,beta=log_X B0box, sort alpha<=beta. To avoid moving cutoff a<=p_r,b<=p_s in this deduction, assume alpha,beta<=.9, so both automatically hold for sufficiently large X; all newly admitted boxes in fact satisfy beta<.5. All constants in dyadic bounds may be absorbed by X^o(1). The symbol A0 in the inherited positivity ledger is NOT A0box. Keep D39 q smoothing with kappa=.001 and large g=gcd(a,b)>X^kappa and t|X,t>X^kappa deletions, with errors O(R²M X^(-kappa+o(1))) plus endpoint terms. These errors apply to each original rectangle, not to an isolated frequency summand. Retain (ab,Xl)=1 throughout coprimality expansion even if t=1. Keep only own-modulus mark unit conditions as D39. 
For retained g, split [a,b]=A1 A2 by D38 highest-prime-power assignment, coprime A1,A2. Write a=A1 a0,b=A2 b0, a0,b0|g. Fix (g,a0,b0), with <=X^(kappa+o(1)) choices. Now A1~P=A0box/a0 and A2~Q=B0box/b0 are dyadic; sort P<=Q by exchanging all slot labels when necessary. x=log_X P,y=log_X Q. Before sorting, x,y differ from original exponents by at most kappa, so sorted exponents satisfy alpha-kappa<=x<=alpha, beta-kappa<=y<=beta (up to O(1/log X) rounding). Write z=((u-x)_+ +(u-y)_+)/2. This controls mark collisions when a modulus is shorter than R.
D38 reduced frequency j/l=n/k, gcd(n,k)=1,n!=0,k<=X^v with v=.224, l=dk, j=dn. Exact C_{a,b}(k)=sum_{d k<=X^v,(dk,Xab)=1}c_{dk}alpha_{dk}(a)alpha_{dk}(b)/d is X^o(1); no assumption of cancellation. The factor outside mark sums is C_{a,b}(k) mu(t)/(kt A1 A2) and the common q Fourier phase. For each k~K=X^theta, truncate at |n|<=O(K X^H), where H=x+y-m+3kappa (two smoothing powers and t<=X^kappa). Use J=floor(const K X^H); if J=0 there are no nonzero modes. In a nonempty block J<=O(K X^H) and theta+H>=-O(1/log X). All original gcd, cutoff and unit masks retained as pair-domain restrictions. The q integrand is chi(q)e(-nq/(kt A1 A2)) times the two independent mark weights w_r(q)=1/log(X-rq), w_s(q). Split mark pairs by common residue u0 modulo g and subtract r=s. No prime-slot replacement.

## 2. Average the gcd of n and the modulus rather than maximizing it
For n!=0 and B>=1, use gcd(n,h)=sum_{d|n,d|h}phi(d). For d<=2B with any multiple h~B, #multiples <= B/d+1 <=3B/d. Thus
 sum_{h~B} gcd(n,h) <=3B tau(|n|),
 sum_{h~B} gcd(n,h)/h <=3 tau(|n|).
Uniform for all polynomially bounded nonzero n, this is B X^o(1) and X^o(1) respectively. No distribution assumption. 
D39 exact nonunit Parseval, for mark weights bounded by 1 and own-modulus units, gives at fixed A1,
 sum_{A2~Q,u0}|S1|² << R (A1+Q)(1+R gcd(n,A1)/A1).
The same estimate applies to S2 after swapping sides. For each A1 the unit multiplier is X inv(kt) mod A1, and sampling inverse A2 is a permutation of unit classes with repetition <=1+O(Q/A1). Own-modulus mark sets only depend on A1,a0,g,u0, so can enlarge the nonnegative sum over A2 to all allowed unit A2~Q. The coefficients/oscillatory Fourier phase depending on both moduli are bounded only after summing mark slots. Summing A1 and using the averaged gcd bound yields
 sum_{A1,A2,u0}|S1|² << R (P+Q)(P+R) X^o(1),
 sum_{A1,A2,u0}|S2|² << R (P+Q)(Q+R) X^o(1).
Cauchy on the original pair/u0 domain and division by A1 A2~PQ give
 (1/PQ) sum_{A1,A2} |sum_{u0}S1 S2| << R X^((y-x)/2+z+o(1)).
The excluded diagonal costs O(R) per pair, covered by this upper bound. This is valid even when P<R or Q<R, since D39 counts congruent marks rather than assuming injective residues.

## 3. Two alternative bounds for the SAME dyadic k block
Method O (opposite-modulus): at fixed n,k,t,q use section2; then sum <=O(KJ) numerator/denominator pairs with weight 1/k. This costs <=O(J)=X^(theta+H+o(1)) for a nonempty block, NOT X^(2theta+H). After q integration and t harmonic sum and (g,a0,b0) cost, the block bound is
 R M X^(kappa+ E_O +o(1)), E_O=z+(y-x)/2+theta+H.
Method F (reduced-frequency collision): D38 lemma gives max number of reduced n/k per residue z0 mod modulus B <= O(1+KJ/B). For general mark size (not necessarily <B), Parseval gives sum_{z0 mod B}|sum_r w_r e_B(z0 C inv(r))|² <= B R(1+O(R/B)), since collisions r=s mod B. Here C is a unit (X inv(t opposite modulus)), and numerator n need not be a unit. Thus for two mark slots, Cauchy and common-residue sum bound numerator/denominator average by
 R sqrt((P+KJ)(Q+KJ)(1+R/P)(1+R/Q)).
Subtract diagonal <=R KJ, also covered. Divide by K, then normalize by PQ and sum O(PQ) modulus pairs. After q integration, t harmonic sum, and (g,a0,b0) cost, the bound is
 R M X^(kappa+E_F+o(1)),
 E_F=z+ [max(x-theta,theta+H)+max(y-theta,theta+H)]/2.
Both estimates allow the actual n cutoff and original signed C_{a,b}(k) by bounding them AFTER mark sums. For method O masks on A1,A2 can be dropped in nonnegative energy; for F masks on n,k can be dropped in nonnegative energy. No assertion that the two estimates bound an expression with different coprimality conditions. Choose the better bound in each block.

## 4. Exact envelope across all reduced denominators
Let theta0=(x-H)/2. For theta<=theta0, E_O<=z+(y+H)/2. For theta>=theta0, x-theta<=theta+H, hence
 E_F=z+max((y+H)/2,theta+H).
Therefore for all theta in [0,v],
 min(E_O,E_F)<= z+max((y+H)/2,v+H).
The proof does not require theta0 inside [0,v]; if outside, the appropriate single branch works. For empty blocks no estimate needed. The O(L) dyadic k count absorbed into X^o(1). Relate x,y to original alpha,beta; z<=z_orig+kappa, z_orig=((u-alpha)_+ +(u-beta)_+)/2, and H<=alpha+beta-m+3kappa. Including the triple cost kappa, we obtain a convenient conservative sufficient exponent cost
 E(alpha,beta)= z_orig + max((alpha+2 beta-m)/2, v+alpha+beta-m) + 5 kappa,
 with alpha<=beta and kappa=.001.
Indeed kappa+z+max((y+H)/2,v+H)<= E. Thus if E(alpha,beta)<=u-delta for a fixed delta>0, ALL retained nonzero Poisson modes in the dyadic original rectangle are O(R² M X^(-delta+o(1))). If alpha+beta+v+3kappa<m with fixed reserve, all nonzero modes vanish from the retained cutoff even without this criterion. Conditions are sufficient only, not necessary. For original boxes whose exponents depend on X, require a uniform fixed reserve; this lets one sum O(L²) dyadic boxes. Tail errors from g,t and smoothing separately paid and may cap full error savings at kappa+o(1). No claim of delta for whole original sum including tails.

## 5. Explicit covered region and boundary
For alpha,beta>=u, z_orig=0. With kappa=.001 the criterion E<u is exactly
 alpha+2 beta<1.262, alpha+beta<.771.
For alpha<u<=beta it becomes
 beta<.495, alpha/2+beta<.635.
For alpha,beta<=u the full formula applies; short-product gate can also be used. These inequalities require a fixed interior margin for uniform cancellation across variable dyadic rectangles. Examples (alpha,beta), conservative E, margin u-E:
 (.364,.364): .229, .043;
 (.20,.48): .257, .015;
 (.30,.46): .261, .011;
 (.38,.38): .261, .011;
 (.10,.49): .267, .005.
Unadmitted examples (.26,.50) E=.277, (.40,.40) E=.301, (.60,.60) E=.701. Not lower bounds on sums. The new box criterion extends D39's specific rectangle, including strongly unequal moduli and cases where one is shorter than R. At balance the cap beta<.3855 (with fixed margin), not all balanced exponent configurations. We have not optimized kappa or changed original Selberg support. 
The general envelope is an elementary minimax choice between two sampling directions, analogous to choosing the cheaper time-domain/frequency-domain representation of a bilinear operator. No generic operator-norm cancellation beyond the proved finite sums is assumed.

## 6. Zero mode for these rectangles
D39 section5 extends to TWO possibly different sharp a and b intervals below X^.9: the q integrand is independent of a,b and separable in marks. The original integer-sum tail deletions and the separate formal zero-mode gcd tail are handled as in D39. Specifically sum_{a,b:gcd=g} |alpha_l(a)alpha_l(b)|/[a,b] << tau(g)^C L^C/g (uniform fixed divisor-power moment), and the formal extra 1/phi(g) gives summable tail beyond polylog g. The zero-mode actual mark count for g>L^D uses O(R²/g+R) (r!=s, so g<=O(R)); small g via SW and removal of O(1) marks dividing Xab. Thus extend the formal averaged kernel to all g before factorizing. Restore full t sum with tau(X)X^-kappa power tail times polylogs. These steps give arbitrary log saving using precisely the harmonic bounds in D39, not by claiming generic X^o(1)L^-A suffices.
The Gram kernel is now bilinear rather than necessarily a square:
 sum_{a in box1,b in box2} alpha_l(a)alpha_l(b)/([a,b]phi(g))
 =sum_{h squarefree} (1/phi(h)) T_{l,h}(box1) T_{l,h}(box2),
 T_{l,h}(I)=sum_{a in I,h|a,(a,Xl)=1} alpha_l(a)/a.
Both features satisfy D37/D39 excluded-prime Mertens bound O_A(L^-A/h) for h<=X^.0005, by opening c=p^j and h_p|d, lower cutoff U_l/h_p>=X^.0005. Intersecting d interval with the sharp divisor interval causes no derivative or cutoff loss. Large h tails bounded by tau(h)^C L^C/h on each feature and convergent harmonic tail. Sum |c_l|/l << L^C. Thus zero mode o(A0) for any such dyadic box, uniformly with arbitrary log saving relative to R² M. This includes short-product boxes as well. 
Consequently for every fixed-reserve admitted family of dyadic divisor boxes below X^.9, the original signed double Type II contribution is o(A0), after all inherited tail deletions. This relies on D36 exact identity and D39 zero-mode method, not an independent audit of the whole D31–D39 argument. No requirement of GRH. No double counting: use a disjoint dyadic partition, not overlapping rectangles.

## 7. Remaining gate and next objective
D31/D36 sufficient condition still C(J,J)<=A0/7 uniformly in every large even X, implying conditional D_(1/2)(X)>=.0008 X/L³. New rectangular region is paid at o(A0), not a bound on its complement. True high-factor region includes a,b as large as .45X with moving p_r support; no inference that free-factor switching eliminates it. In particular a,b~X^.6 are far beyond this elementary envelope. Next attack: retain c=p^j, d with mu(d), and the complementary free variable x_i=p_i/a_i rather than compressing both into long alpha_l(a). Investigate switching to the short free variables for high a,b, with actual Möbius signs and mark coupling. A general spectral theorem must preserve the q| conditions and genuine coefficients; do not optimize already paid region unless a specific remaining obstruction is addressed.
Literature checked: Montgomery–Vaughan, Multiplicative Number Theory II ch.19 (https://doi.org/10.1017/9781009445030.005); Bettin–Chandee https://arxiv.org/abs/1502.00769; Pascadi https://arxiv.org/abs/2611.34917; Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions https://arxiv.org/abs/2604.25177 (abstract). These are relevant mean-square/reciprocal-sum tools; no theorem transfer needed for current finite orthogonality. No PDF analyzed. 

## 8. Actual checks
Ran Python standard library in container in current turn. 6600 exact tests of sum_{m=A}^{2A-1}gcd(n,m)<=3 A # {d|n,d<=2A}, A=1..44,n=1..150, all passed. 298350 exact Fraction tests of min(E_O,E_F)<=z+max((y+H)/2,v+H), x,y on .02 grid from 0 to 1 with x<=y, theta=.000..224, all passed. Exact costs/margins for eight examples printed and checked by Fraction. Finite grid verifies parameter arithmetic only; analytic envelope proved above. No numerical prime-distribution experiment, no Lean, no new proof of complementary region or final positivity. DESIGN_INCOMPLETE.
