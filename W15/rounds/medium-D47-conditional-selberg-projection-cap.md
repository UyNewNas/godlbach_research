# W15-D47 — conditional Selberg feature kernel, explicit extra projection, and local-probe improvement cap
2026-12-12. DESIGN_INCOMPLETE. Parent D46 69ca226f4b33f6e0b985bb46fa57ca8fbe99db3b and D31 (8366c3632ed6b87e8e82d8a774cd0663768c6bea, earlier fetched in conversation). Same X=N even, u=.272, R=X^u, m=.728, M=X^m, J=[.55M,.60M], L=log X, actual primes r in [R,1.1R] not dividing X, K(q)=sum_r 1_P(X-rq), q coprime X. Fixed D31 v=.112,Y=X^v, original W=L_Y² optimal Selberg square, mu0(q)=S_X(q) f(q), A0=||mu0||_W²+arbitrary-log error, B0=||mu0 1_{q prime}||_W², B0/A0->rho=v/m=2/13. Fixed Vaughan high residual J_H from D43. Original every sufficiently large even X=p+rq, p,q prime, r=1 or prime, r²<=q unchanged. New exact conditional local kernel, additional actual calibrated projection with explicit rational improvement to D31 positivity criterion, and rigorous upper cap on improvement from this class of local projections (even granting perfect orthogonality). No proof of required variance or high energy, no Lean, no STATUS/sibling/frozen manuscript edits, no independent full audit of parents.

## 1. Exact conditional Selberg kernel
Use D31 independent Bernoulli reference measure with A_p=1_(p|q), g(p)=w_p²/(p-1+w_p²), h(p)=g(p)/(1-g(p)), w_p=(p-1)/(p-2) for p odd not dividing X; exclude p|X. Multiplicatively extend g,h to squarefree integers. G(Y)=sum_{j<=Y,sf,(j,X)=1}h(j). Orthogonal features B_j=prod_{p|j}(A_p/g(p)-1) have mean zero except j=1 and E(B_j B_k)=1_(j=k)/h(j). Expand L_Y=sum_d lambda_d prod_{p|d}A_p=sum_j z_j B_j, z_j=sum_{d:j|d} lambda_d g(d). D31 optimal coefficients satisfy z_j=mu(j)h(j)/G(Y) for j<=Y and zero otherwise. Hence W expectation 1/G(Y).
For squarefree t coprime X, condition A_p=1 at all p|t (probability g(t)). On that event B_p=1/h(p), and B_j for (j,t)=1 remain orthogonal with the same norms. Regroup j e, e|t, to obtain
 L_Y | A_p=1(p|t) = (1/G(Y)) sum_{j<=Y,(j,tX)=1,sf} mu(j)h(j) B_j M_j(t),
 M_j(t)=sum_{e|t, j e<=Y} mu(e).
Therefore
 E(W 1_(t|q))=g(t)/G(Y)^2 * sum_{j<=Y,(j,tX)=1,sf} h(j) M_j(t)^2.       (1)
This is exact for any finite reference prime set containing all primes up to Y and all primes dividing t. No actual prime distribution claimed. For t=p,
 E(W 1_(p|q))=g(p)/G(Y)^2 [G_p(Y)-G_p(Y/p)],
 G_p excludes p in addition to X.
For t=p p' with distinct p<=p', the values of M_j are 0, -1, 0, +1 on successive intervals j<=Y/(pp'), (Y/(pp'),Y/p'], (Y/p',Y/p], (Y/p,Y]. Thus
 E(W 1_(pp'|q))=g(p)g(p')/G(Y)^2 [G_pp'(Y/p')-G_pp'(Y/(pp'))+G_pp'(Y)-G_pp'(Y/p)].
These formulas reveal boundary support after conditioning, not cancellation of an actual parity-sensitive sum.

## 2. Actual additional projection calibration
Choose b=7/2000=.0035, a=1/2000=.0005, T=X^b. Define
 psi(q)=sum_{X^a<p<=X^b,p not dividing X,p|q} log p/(b L).
Nonnegative, bounded by log q/(b L) (hence fixed constant), zero for every target prime q in J for large X. More generally any fixed divisor-power bounded divisor polynomial eta(q)=sum_{t|q,t<=T} e_t on squarefree (t,X)=1 can be included in D31's mixed-moment calculation: W eta expands over squarefree l'<=Y² T=X^.2275, coefficient <=tau(l')^C L^C since representations by l,t divide l'. D31's singular-factor expansion and truncation at polylog auxiliary e, BV of actual prime X-rq in modulus r [l',e], now exponent .272+.2275=.4995<.5, still give
 <K,mu0 eta>_W=<mu0,mu0 eta>_W+O_A(R² M L^-A).
This is a reapplication of D31 proof with enlarged divisor support, not a new prime distribution theorem. Uniform fixed coefficient-power bounds suffice; no assertion of orthogonality uniformly over unbounded coefficients. In particular for eta=1 and psi the two actual calibration errors are arbitrary-log small. For model norms with psi², only INTEGER q counts needed; W psi² support <=Y² T²=X^.231, well below M. D31 section3 exact count/Rankin tail applies to fixed divisor-power coefficients at this enlarged support, giving
 <mu0,mu0 psi>_W = Ccal_X int_J f² * E(W psi)+O_A(R² M L^-A),
 ||mu0 psi||_W² = Ccal_X int_J f² * E(W psi²)+O_A(R² M L^-A).
All p divisibility masks are included and signs of Selberg coefficients retained. Use W>=0 in energy/projection only after regrouping.
Uniform G_{p,p'} asymptotics: D31 convolution proof applies with excluded integer X pp' of polynomial size and argument Y/(pp')>=X^(.105), as well as all other endpoints. Removing p,p' multiplies Euler constant A_X by (1+h(p))^-1(1+h(p'))^-1=1+O(X^-a), uniformly on band, and each log endpoint is a positive fixed power scale. Thus for p,p' in band not dividing X, x=log p/L, y=log p'/L,
 E(W 1_(p|q))/E(W)=(1+o(1)) g(p) x/v,
 E(W 1_(pp'|q))/E(W)=(1+o(1)) g(p)g(p') 2 min(x,y)/v.
Relative uniform error follows because x,y>=a fixed positive; no tiny interval issue. g(p)~1/p uniformly. Excluded p|X number O(1/a), their reciprocal mass power-small.
By PNT/Mertens and partial summation, for smooth functions on fixed [a,b], sum_{X^a<p<=X^b} f0(log p/L)/p -> int_a^b f0(x) dx/x; double sums over distinct p,p' likewise (diagonal power-small). Since psi uses weight x/b, define B1=<mu0,mu0 psi>_W/A0, B2=||mu0 psi||_W²/A0. Then
 B1 -> beta1=(b²-a²)/(2 b v)=3/196,
 B2 -> beta2=(b³-2 b a²+a³)/(b² v)=165/5488.
Derivation B2 diagonal integral (b³-a³)/(3 b² v); offdiag 4/(b² v) int_a^b x(b-x) dx, since pair kernel 2 min(x,y)/v and two orderings. Sum gives formula. Hence beta1²/beta2=3/385. This is an actual model-weighted moment asymptotic plus actual mixed calibration, not a bound on the unknown two-prime variance.

## 3. Improved actual sufficient positivity gate
Let P=mu0 1_{q prime}, D=K-mu0; V=||D||_W². D31 has V=D_W-A0+O_A(R² M L^-A). Let psi_0=mu0 psi-(<mu0,mu0 psi>/||mu0||²)mu0. Exact orthogonality to mu0, and ||psi_0||²/A0->beta2-beta1²>0. Since psi=0 on prime q, <P,mu0>=B0 and <P,psi_0>=-(B1+o(1)) B0. With Pi orthogonal projection on span{mu0,mu0 psi}, 
 ||Pi P||²/A0 -> rho² beta2/(beta2-beta1²)=rho²/(1-3/385).
Thus ||P-Pi P||²/A0 -> rho - rho²/(1-3/385)>0. Actual two calibrated mixed moments give <D,Pi P>=o(A0); coefficients of the projection stay bounded because limiting Gram determinant positive. Therefore
 <K,P>_W >= B0 - sqrt(V)*||P-Pi P||_W - o(A0).
If V<=delta A0 uniformly, with fixed delta < rho/[1-rho/(1-3/385)] = 191/1049 = .182078169685... , positivity follows, and quantitative T=sum_{q prime}K(q)>>delta X/L³ with constant depending on fixed reserve (using D31 uniform mu0 on prime q). This improves original sharp two-moment threshold 2/11=.18181818...; absolute gain .00025999... only. One concrete strictly larger sufficient budget is delta=91/500=.182, since 2/11<91/500<191/1049. No assertion of original .0008 constant at this near-threshold budget; would require recomputing reserve. Existing safe D43 A0/7 gate and .0008 implication unchanged. Via inherited D43 relation V=E_W(J_H)+arbitrary-log errors, strict reserve suffices for the high-energy gate as well. Neither variance bound is proved here. This is a modest actual improvement to sufficient criterion, not payment of any unknown high-high contribution.

## 4. Uniform actual-vs-reference norm comparison for arbitrary local coefficients
Need a genuine cap, not a restriction to probes with small coefficients. Let S=YT=X^.1155. For ANY real squarefree divisor polynomial F(q)=sum_{d|q,d<=S,(d,X)=1} b_d, let Q(F)=E(F²) in D31 local product measure. If Q=0 then all b_d=0 by positive definite feature basis. Write z_j=sum_{d:j|d} b_d g(d), Q=sum_j z_j²/h(j). Invert by Mobius:
 b_d g(d)=sum_{j:d|j,j<=S} mu(j/d) z_j.
Cauchy gives |b_d|<=sqrt(Q)*sqrt(sum_{j:d|j}h(j))/g(d) <=sqrt(Q)*sqrt(h(d)G(S))/g(d). Since g(p)>=1/p and (1-g(p))^-1<=3 (for odd p), h(d)/g(d)^2<=d 3^omega(d), G(S)<<L^C. Hence sum_d |b_d| <= S^(3/2+o(1)) sqrt(Q), uniformly even for unbounded coefficients.
On q coprime X, S_X(q)^2=(2C_X)^2 sum_{e|q} c(e), where c squarefree nonnegative, c(p)=w_p²-1=O(1/p), as D31. Count q in any subinterval of J with [d1,d2,e]|q, coprime X, using density phi(X)/(X [d1,d2,e]) and error O(tau(X)); e<=.60M. Total interval discrepancy <=(2C_X)^2 Q S^(3+o(1)), since sum_e c(e)<<L^C. Extend main e sum to infinity; absolute normalized density tail <=(2C_X)^2 (sum|b_d|)^2 sum_{e>.60M}c(e)/e <= (2C_X)^2 Q S^(3+o(1)) M^(-1/2) by Rankin. The complete Euler main is Ccal_X Q times interval length, exactly D31 local density. Ccal_X/(2C_X)^2=A_X>>L^-C. Hence for entire J,
 sum_q S_X(q)^2 F(q)^2 = (1+o(1)) |J| Ccal_X Q(F)
uniformly ALL real b_d, since 3*.1155=.3465<.364=m/2, fixed margin .0175. Likewise with f(q)^2 inserted: either partial summation or f(q)=(1+o(1)) m_R/L uniformly and F²>=0, so
 sum_q mu0(q)^2 F(q)^2=(1+o(1)) Ccal_X int_J f² Q(F).
This is a uniform norm comparison, not an application of mixed prime BV to arbitrary coefficient size. No arbitrary-coefficient log errors swallowed.

## 5. Cap on the local-projection strategy
Let Vloc be the actual finite-dimensional subspace of the W-inner-product space consisting of mu0 eta(q), with eta any real squarefree divisor polynomial of support t<=T coprime X. On target prime q, eta(q)=e_1, so <P,mu0 eta>=B0 e_1. If e_1=0 this inner product zero. Otherwise normalize e_1=1. Then L_Y eta is a squarefree divisor polynomial of support lcm(d,t)<=YT=S with constant coefficient 1 (unique contribution d=t=1). By D31's exact Selberg minimization at S, Q(L_Y eta)>=1/G(S). Use section4 uniform norm comparison:
 ||mu0 eta||_W²=sum_q mu0² (L_Y eta)² >=(1-o(1)) Ccal_X int f² /G(S)=(v/(v+b)-o(1)) A0.
The last ratio uses uniform G(S)~A_X(v+b)L and D31 G(Y)~A_X vL. Thus actual orthogonal projection Pi_loc onto Vloc satisfies
 ||Pi_loc P||² = sup_{V in Vloc,V!=0} |<P,V>|²/||V||² <=(1+o(1)) B0²/A0 *(v+b)/v.
This is a rigorous bound on the actual projection even if its optimizer has huge coefficients, by section4. It does not require any claim that D is orthogonal to all such unbounded probes. Even GRANTING exact orthogonality of D to the entire Vloc, the usual Cauchy projection threshold for V/A0 cannot exceed
 rho/[1-(v+b)/m]=v/(m-v-b)=32/175=.182857142857...
in the asymptotic limit. Here 'cannot exceed' concerns the guarantee from this Hilbert-space projection and only the variance and orthogonality information, NOT all positivity methods or all possible constraints on actual K. In an abstract unrestricted real Hilbert space the adversarial residual along P-Pi_loc P attains the Cauchy bound; we do not assert it is nonnegative or arises from actual K. Nonnegative constraints, other weights, nonlocal probes, true prime arithmetic, Type II information may change the result. The cap is for fixed W and divisor probes up to T=X^.0035, within this chosen fixed BV reserve. Even the limiting b->.004 from this fixed-W half-level budget would give cap .112/(.728-.112-.004)=.1830065..., only marginally larger. This quantitatively rules out a substantial improvement by merely adding more of these local divisor projections. No general parity no-go theorem.
Next prioritize direct one-sided target-subset high residual or genuinely new two-point supplier instead of optimizing local probe weights: from D36 double-I calibration and D46 mixed I calibration one has ||T I-mu0||_W²=o(A0) (diagonal negligible); D43 ||T J_L||²=o(A0). Therefore <K,P>_W=B0+<T J_H,P>_W+o(A0). A sufficient one-sided gate is <T J_H,P>_W>=-(1-eps)B0 for fixed eps>0. This reduces required output to an average only on true prime q, but is essentially the original prime-count difficulty, not a new bound; cannot claim progress merely for restating it. D46 rough compensation angle and original high-high gate remain open.

## 6. Actual execution and literature
Ran /tmp/w15_d47.py in container this turn, Python standard library Fraction, exact finite Bernoulli measures on four prime sets and seven Y values: 840 general conditional identities (1), 364 individual single/pair boundary identities, 112 product-support Selberg minimum checks; all passed. Fraction verified beta1=3/196, beta2=165/5488, beta1²/beta2=3/385, threshold 191/1049, cap 32/175, BV exponent 999/2000. These tests are finite local-model algebra only, not an experiment on actual prime pairs or a formal proof. Literature search checked Ford–Maynard On the theory of prime-producing sieves https://arxiv.org/abs/2407.14368 and classical quadratic Selberg minimization; no new theorem imported beyond the classical PNT/BV and inherited D31 norm computation; no PDF opened or analyzed. No Lean, no final positivity. DESIGN_INCOMPLETE.
