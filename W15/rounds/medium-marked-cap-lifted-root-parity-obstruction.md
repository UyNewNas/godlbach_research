# W15 — placement-independent marked cap and lifted root parity obstruction
2026-12-12. DESIGN_INCOMPLETE. Parent 4bded41d37dc3d6b2a25619fbf7ed07013bc5d85, fetched W15/rounds/medium-W2-switch-cost-audit-one-layer-restart.md; also fetched density-matched-parity-and-odd-composite.md (820f4f74...). Target unchanged: every sufficiently large even X=N=p+rq, r=1 or prime, p,q prime, r²<=q. No Lean, no new actual arithmetic gain, no sibling or shared STATUS edits. This round gives a stronger obstruction for the direct marked sieve and a root-specific countermodel to inference from divisor marginals alone. It is not a counterexample on the actual ab source.

## 1. Placement-independent direct marked level cap
Let w=log_X U be the exponent of ANY single SW medium sequence, including a shorter Heath-Brown slot or a longer grouped sequence if it satisfies the hypotheses. Set b_i=log_X Q_i>=0, theta_sw=b1+b2+b3. In the complete-product scale x~X, the frozen current-medium Proposition implies in limiting exponents b1<=w, 2w+b2+2b3<=1, 7/32+w+b1+5b2+2b3<=2. In particular theta_sw<=1-w-b3.
If the modulus contains a prime a with exponent nu in [.4795,.480], that prime must divide one of the three group factors. Group1 implies w>=b1>=nu and hence theta_sw<=1-nu; group3 implies b3>=nu and the same conclusion. Group2 is impossible because b2<=(2-7/32)/5=.35625<nu. Strict margins only strengthen these inequalities. This is independent of the choice of medium slot and actual packing.
Thus residual level after marking a is <=1-2nu<=.041. The elementary marked ordinary-upper-sieve template, with normalized cost 4/I int dnu/[nu(theta_sw(nu)-nu)] and I=int dnu/[nu(1-nu)], has optimistic cost >=min_nu 4(1-nu)/(1-2nu)=2082/41>50.78. This corrects the previous merely optimistic cap 153/256 and cost 17.62. The comparison concerns the standard linear-sieve upper envelope, not a lower bound on actual switched counts or a theorem ruling out non-marked approaches, new distribution estimates or signed cancellation. Merely changing the HB slot while retaining the same four medium inequalities cannot rescue this particular approach.

## 2. Lift a density-matched parity model to the physical root scale
Keep the precise one-layer root of 4bded41: source nu in [.4795,.480], u in [.1736,.1737], theta=.519, L=theta-u, v in [L/3.2,L/2]. Let B=rs with exponent b=u+v, R=theta-b. Root physical quotient n=m/B is on central scale X/B. For every such root, even the largest possible limiting direct-prime source level is <=theta_max=.5205=1-.4795. Use D=X^(theta_max-b), Y=D^(1+eps) with eps=1/1000. Fix eta in (0,1/4), and consider q in [Y/2,Y]. For each q choose all primes P in [eta X/(Bq),(1-eta)X/(Bq)]. Uniformly on root rectangle,
 log_X Y=(1+eps)(.5205-b), log_X P=1-b-log_X Y+O(1/log X),
 P>Y>D, and P is larger than r,s for large X. The exponent inequalities have strict margins, checked at vertices since affine in u,v. We use one root at a time. The integer n=qP has unique decomposition since P is its largest prime and P>Y. It lies in the exact physical central interval for n. For each d<=D, d|n iff d|q.
Let A=NB, w_A(q)=1_(q,A)=1 prod_(p|q)(p-1)/(p-2) (A even), M_A=prod_(p|A)(1-1/p) prod_(p not|A)(1+1/[p(p-2)])=1/S(A), lambda(q)=(-1)^Omega(q). W_B is any positive specified root mass, for comparison take W_B=W/phi(B), W~(1-2eta)I X/log X. Assign total mass
 T(q)=2 W_B/(Y M_A) w_A(q)(1-lambda(q))
to n=qP, split equally among the admissible P. The prime count in that interval is asymptotic to (1-2eta)X/(Bq log(X/(Bq))) by uniform PNT at polynomial scales; primes dividing A are absent eventually since P>r,s and finitely many prime divisors of X can be excluded at negligible relative cost. If necessary explicitly exclude P|A. All weights nonnegative. Total mass W_B(1+O_A0(log^-A0 X)) for every fixed A0, and can renormalize by 1+O(log^-A0 X) to exactly W_B. Weights are O_eta,I((loglog X)^2), from S(A) and w_A(q); they are NOT asserted <=1. The construction is root-specific, and does not realize a single unlabelled source consistent across all possible prefixes. It is a countermodel only to reasoning from nonnegative root divisor marginals, not to every stronger source axiom.

## 3. Exact root divisor marginal theorem
For every fixed C>0, uniformly in root B,
 sum_(d<=D, squarefree) | sum_(d|n) T_lift(n) - W_B g_A(d) | <<_C W_B/log^C X,
 where g_A(d)=1_(d,A)=1 prod_(p|d)1/(p-1).
Proof: d|n iff d|q; reduce to density-matched parity report 820f4f74 at scale Y and subtract endpoints Y and Y/2. For completeness, for d coprime A expand w_A(dk)=c(d) sum_(e|k) h(e) sum_(ell|gcd(k,rad A)) mu(ell), c(d)=prod_(p|d)(p-1)/(p-2), h(e)=mu²(e)1_(e,dA)=1 prod_(p|e)1/(p-2). The floor sum gives main Y M_A g_A(d) (or Y/2 for the interval). The lambda-weighted sum uses the same expansion and lambda(d e ell) times partial sums of lambda, which have arbitrary logarithmic decay by classical PNT for Mobius and square convolution. Since Y/d>=D^eps is a fixed positive power of X uniformly here, split e ell<=sqrt(Y/d) and its complement: first has polynomially long inner length, use log saving (floor errors <=sqrt(Y/d) times logarithmic factor); tail <=(Y/d)^(-1/4) sum_e h(e)/sqrt(e) sum_(ell|rad A)1/sqrt(ell)=X^(-c+o(1)). Uniform because A=NB polynomially bounded. Sum over d using c(d)<<loglog X and harmonic divisor sum, absorb log factors. If d shares a prime with A both sides vanish. Scale by 2 W_B/(Y M_A). This proves all root squarefree divisor marginals with arbitrary log savings, even to the optimistic higher level .5205, not only the common .519. Fixed divisor-power weights may also be absorbed by Cauchy and higher moments or ordinary uniform bound with sum tau(d)^k/d. No claim of actual product-fibre or joint SW property. References: classical linear-sieve parity optimality https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/ ; Friedlander–Iwaniec extra bilinear axiom https://arxiv.org/abs/math/9811186 ; Granville https://dms.umontreal.ca/~andrew/PDF/Sieve.Remark.20.09.26.pdf (search excerpt, not PDF page audit).

## 4. The desired W2 upper defect is false on this model
Root comparison cutoff z=X^(R/S), S=11/5. The filler P>Y>z. Because 3R/S>log_X Y uniformly, a q in [Y/2,Y] with P^-(q)>=z and lambda(q)=-1 must be prime: odd Omega>=3 would give q>=z^3>Y. Conversely every prime q in the interval exceeds z. Hence the sifted lifted mass is exactly the prime-q mass, asymptotic to 2 W_B S(A)/log Y. The ordinary root normalization is Theta_B=2 W_B S(A)/(R log X); using S(N) instead changes 1+o(1) because r,s polynomially large. Therefore
 Phi_S/Theta_B = R/[(1+eps)(R+.0015)]+o(1)
 >= (3453/20000)/[(1001/1000)(3453/20000+.0015)]+o(1)
 =1151000/1162161+o(1)>.9903963+o(1).
Minimum R=(theta-.1737)/2. Desired J=.0184 would require Phi_S/Theta_B<=.9816+o(1), false. At the original common level only, using Y=(X^R)^(1+eps) would give ratio 1000/1001; the stronger version above even matches the optimistic higher level. This construction preserves central support and exact root divisor marginals, but not the actual ab source, not one-boundedness, and not all cross-prefix compatibility simultaneously. The explicit extra conditions are essential; do not claim an impossibility for actual W15 or arbitrary bounded one-weight sequences.

## 5. Forced W2 switched cost in model
The pointwise 21-term W2 inequality in frozen sibling sieve-appendix.tex applies to these nonnegative root weights. Remove square factors above any fixed positive exponent at power-small weighted cost using the polylog weight bound, or note the relevant sifted terms exclude small primes. Ordinary upper/lower terms are supplied by the root divisor marginal theorem and standard sieve; their modulus support is <=X^R relative to quotient, and the inherited conservative ordinary net B_ord>=.232770296734 (from 4bded41) applies. No new integration of B_ord this round. Hence total positive switched terms in the model necessarily satisfy
 sum_(9..21) Gamma_i /Theta_B >= B_ord -5(1-Phi_S/Theta_B)+o(1)
 >=.1847519929017+o(1).
The previous sufficient gate 7 M/4 with M<=.080355741296 would demand <=.140622547268+o(1), impossible on this model. Thus direct same-source multi-mark upper bounds inferred ONLY from these divisor marginals cannot establish that aggregate gate for all nonnegative root sequences. This does not say the gate fails for actual prime products. Any successful argument must use another real input, e.g. conditional distribution within actual product fibres, linked two-variable divisor correlations or a genuine new switched estimate. The actual W2 ordinary terms still conditional on current-medium. No new unconditional credit.

## 6. Actual executed exact check
Container Python Fraction:
```python
from fractions import Fraction as F
nu=F('.4795'); theta=F('.519'); um=F('.1737'); Rmin=(theta-um)/2
cap=1-nu; eps=F(1,1000)
ratio=Rmin/((1+eps)*(Rmin+cap-theta))
J=F('.0184'); B=F('.232770296734'); M=F('.080355741296')
cost=F(7,4)*M; forced=B-5*(1-ratio); K=4*(1-nu)/(1-2*nu)
assert ratio>1-J and forced>cost and K>50
for u in [F('.1736'),F('.1737')]:
 for v in [(theta-u)/F('3.2'),(theta-u)/2]:
  b=u+v; d=cap-b; y=(1+eps)*d; p=1-b-y
  assert p>y and p>u and y>v
  assert F('2.2')*y<3*(theta-b)
print(ratio,float(ratio),float(forced),float(cost),K,float(K))
```
Output 1151000/1162161, .9903963392335485, .18475199290174268, .140622547268, 2082/41, 50.78048780487805. Exact rational inequalities, not a numerical test of actual prime correlations. The affine vertex check covers the whole root quadrilateral. R09 target 5.86 unchanged, ordinary joint certificate 2.7868 conditional. No new positive arithmetic credit. Stop routine root divisor-only W2 reweighting and direct marked switching under unchanged medium gates. Restart with actual source coupling or distinct parity-sensitive bilinear theorem. DESIGN_INCOMPLETE.
