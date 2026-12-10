# 139.2 Ratios — all-conductor ultra-close exception: actual B contamination via marked sieve envelopes
Date 2026-12-10. Parent 8719db26ad68660f2a541e38e2d7b6848bf3c3a4. NOT_PROVED.
Preserve fixed even N, original R28–29/R36/R53–138 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories,ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), all stronger rates. R138.2,R29,R131.2,R133.2 read at parent; retain R36/R132/R134 original definitions and inherited positive bounds in their recorded scopes. No change to original selector or core cutoff. L=log N,t=16log L,delta=t/L,v=4log t,y=exp(v/delta),u=t/v,ell=log u,eta=ell^-A0. Z_N comparable to delta N S2(N), g(c)=mu²(c)1_(c,N)=1 f_delta(c)S2(cN)/S2(N), sum_(c<=D) g(c)/c<<t by R134. These inherited inputs are not independently recertified. We extend a CONDITIONAL obstruction/criterion, not prove existence of a Siegel zero or disprove Goldbach.

## 1. New actual exception input covering ALL f|N
Let psi be an actual primitive quadratic character of conductor f|N, with real zero beta_ex=1-1/(eta_ex log f) and lambda_ex=(1-beta_ex)L<=L^-8. Thus eta_ex=L/(lambda_ex log f)>=L^8, since 2<=f<=N. No assumption f<=y. Directly retrieved full statement of Tao–Teravainen JLMS 2022 Proposition 3.5, BOTH (3.22) and (3.23), publisher HTML search result https://doi.org/10.1112/jlms.12663 . The direct publisher find/open failed, but full formula reproduced in publisher-indexed HTML result, no PDF analysis. Fix epsilon=1/10, a_*=(1+epsilon)/2=11/20. Formula (3.22) bounds sum_(f^a_*<p*<=N) 1/p* <<_eps lambda_ex; (3.23) bounds sum_(f^(a_*/m)<p*<=f^(a_*/(m-1)))1/p* <<_eps m eta_ex^(-1/m) for integer m>=2. p* denotes psi(p*) != -1, so these positive bounds include all psi-positive primes.
Define m0=max(1,ceil(a_* log f/log y)). Then f^(a_*/m0)<=y, and m0<=.55u+1=(11/5)(log L/log t)+1. Sum the contiguous bands m=2..m0 plus (3.22); if m0=1 only (3.22) is required. For actual positive rough-prime harmonic mass H+=sum_(y<p<=N,psi(p)=+1,p not dividing N)1/p,
 H+ << lambda_ex + m0² eta_ex^(-1/m0)
 << t^(2-40/11+o(1)) = O(t^-3/2).
Indeed log eta_ex>=8 log L, log eta_ex/m0>=(40/11+o(1))log t, and m0²=O(t²). Fixed eps, uniform all f|N. This is much weaker than R131 H+<<lambda_ex on f<=y, but sufficient after using actual marked envelopes rather than paying all integers with log N.
For positive primes p>N^(1/5), a_*/3=11/60<1/5, so (3.22) and only m=2,3 cover the full high range regardless of f<=N. Hence H_high << lambda_ex+eta_ex^-1/3 << L^-8/3. Let E_high be true omega_m mass of actual m in Omega_N with psi(P)=+1 or ANY positive rough prime factor >N^(1/5), P=N-m. P~N>N^(1/5) and all units. Count m divisible by a given prime at most N/p, and possible positive P at most N H_high. Since omega_m<=L,
 E_high << N L H_high, hence E_high/Z_N << L^-2/3/t.
This is o(t^-B) for every fixed B. The crude integer bound is used ONLY on high primes, not on the full H+.

## 2. Actual low-positive-mark B supply: auxiliary larger modulus envelope
For fixed positive prime r with y<r<=N^(1/5), any original B_c label {r,s} has r not dividing c (squarefree m), and m=crs, P true prime. Write auxiliary d=cr<=N^(2/3+1/5)=N^(13/15), not necessarily <=original D. This is ONLY a grouping of original labels for a positive upper bound, not a new admitted original core. Let A'_d be the actual auxiliary prime s weighted count with ds in Omega_N and s>y, all other genuine conditions. R36 finite Selberg proof (36.5)-(36.8) applies with x=N/d>=N^(2/15), same root counts and z=floor(x^1/8), since log x>=2L/15; its error x^.5 is absorbed into x/log² x uniformly. Thus
 A'_d << f_delta(d) S2(dN) N/(d L).
This extension is explicitly only an upper bound for two genuine prime forms s and N-ds; no new lower supply or change to D. Because d=cr squarefree coprime N, g(cr)=g(c)g(r). Therefore
 (1/Z_N) sum_(c<=D,r not dividing c) A'_(cr) << (g(r)/(t r)) sum_(c<=D)g(c)/c << 1/r.
The count of original unordered B labels containing ANY low positive r is bounded by summing these marks (double counts only increase a positive upper bound). Total <=C Z_N H+ = O(Z_N t^-3/2). Unlike a crude integer count this retains the rare tilted normalization and pays the small positive primes without log-N loss.

For actual A_c labels, q>=alpha N^(1/3)>N^(1/5). If psi(-c)=-1, at least one of psi(P),psi(q) is positive, by psi(P)=psi(-c)psi(q). Hence
 sum_(psi(-c)=-1) A_c <= u E_high.
For B_c labels with psi(-c)=+1, at least one of psi(P),psi(r),psi(s) is positive. Use the high bad mass with at most u² labels per actual m, plus the low mark bound:
 BOX sum_(psi(-c)=+1) B_c << u² E_high+Z_N t^-3/2.
These are the ORIGINAL unselected A and B sources, not an independence model or altered masks. No positive supply inferred from the reference envelope.

## 3. Exact selected ABS equivalence for all f|N
Use original S_sel=sum A_c^kappa/J_c and G_bad=sum_(B_c<eta A_c) A_c^kappa/J_c. Exact R131 complement estimate from nonnegativity and B_c>=eta A_c on good cores:
 0<= S_sel-G_bad <= sum_(psi(-c)=-1) A_c + eta^-1 sum_(psi(-c)=+1) B_c.
Consequently
 (S_sel-G_bad)/Z_N << (u+eta^-1 u²) E_high/Z_N + eta^-1 t^-3/2
 = o(ell^-2).
Reattach R132 exact mass identity and rough count concentration, ell² S_sel/Z_N=2 M_w+o(1), M_w=E_P[w_N kappa_N], preserving original selectors. Obtain
 BOX ell² G_bad/Z_N=2 M_w+o(1)
on EVERY actual primitive f|N with lambda_ex<=L^-8, regardless of f/y. Thus original qualitative ABS iff M_w=o(1) on this branch. Not proof M_w vanishes or positive. R137/R138 actual unmasked positive measure and unknown rejection retained; no specific extra regularity recovered. Original stronger rates remain required: the new difference is o(Z_N/t^B) for fixed B<3/2, not every B. More generally if lambda_ex<=L^-K0 with fixed K0>=8, same proof yields H+<<t^(2-5K0/11+o(1)), H_high<<L^(-K0/3), and difference o(Z_N/t^B) if B<5K0/11-2. Does not upgrade R132 relative selected-mass bridge or prove original stronger ABS.

## 4. Original V^- obstruction also extends to all f|N
Retain original D>=N^a for a>0 fixed (no enlargement), R133 reference weights and its finite Euler product on p<=D^kappa, p not dividing N. Its proof of positive mass of reference cores with psi(-c)=+1, c<=D, c>1,k_c<=32ell used only H+=o(1) to show sum_(y<p<=D^kappa,psi(p)=-1) (1-p^-delta)/p=ell+O(1)+o(1); this remains true by section 1. R133 exact reference-product sign expectation, Markov cutoffs and positive lower T0_plus>>_a Z_N thus still apply. On these actual original reference cores,
 V^- >= T0_plus - 2 sum rho_c sigma_c B_c/J_c
 >= T0_plus - O(ell (u² E_high+Z_N t^-3/2)).
Error is o(Z_N). Therefore V^- >>_a Z_N on the extended actual branch. This is a failure of a stronger sufficient target under explicit zero hypotheses, independent of M_w, not an unconditional counterexample to original ABS or Goldbach.

## 5. Selected regression sign approximation, actual active-coordinate criterion
For actual low positive rough prime r<=N^(1/5), every admissible selected q>=alpha N^(1/3) is different from r; hence r divides original c. R36 positive envelope gives sum_(c<=D:r|c) A_c^kappa/Z_N << (g(r)/(tr)) sum_(b<=D/r)g(b)/b <<1/r. Summing r and high bad event (w kappa<=1), actual selected mass of m with psi(P)=+1 or a positive rough factor is O(t^-3/2)+O(E_high/Z_N)=o(1). On complementary actual source mu(B_y)=psi(B_y)=-psi(-1)psi(A(Xsmall)), so original F_N and F0=-psi(-1)psi(A(Xsmall))K(Xsmall), K=E_P[w kappa|Xsmall], differ by o(1) in true L1. By inherited R28 TV and continuity, I_Q(F-F0)=o(lambda_N); R29 edge comparison valid for original bounded regression.
Let W_- be sum of q_i(1-q_i) over original active negative-character primes. At each such coordinate F0 flips sign, so product Dirichlet energy >= W_- (E_Q K)^2 by nonnegativity and Jensen, as R131. Thus
 sqrt(D_pi(F_N)/lambda_N) >= sqrt(W_-/lambda_N) M_w-o(1).
No general positive lower bound for W_-/lambda_N established when f is large. The low-influence iff M_w=o(1) criterion extends when actual W_-/lambda_N is bounded below, and previous small conductor branch remains. Do NOT claim all-conductor full influence equivalence or odd-character Goldbach positivity. R129 conditional even-character theorem has separate conductor restrictions and is unchanged.

## 6. Checks, literature, stop
700 finite threshold-band arithmetic checks for u in {1,2,5,10,20,50,100}, log f/log y in 100 fractions of u: (11/20) log f/(m0 log y)<=1; all passed. These are interval coverage checks only, not zero computation or proof of the asymptotic estimates. Retrieved full TT Proposition 3.5 formulas in publisher-indexed search text; no PDF analyzed. R28/R29,R36,R131,R133 positive normalizations/edge comparisons and R132 mass identity inherited, no independent full audit. No actual exceptional zero verified, Lean/peer review, effective threshold or proof of full target.
STOP uniformly forcing V^- small in ANY actual f|N ultra-close exception branch with polynomial D; do not use H+ crude integer envelope at low primes. Original selected ABS and signed targets unchanged; need actual retention M_w, active negative mass or signed general/odd-exception consumer. NEW_ALL_CONDUCTOR_EXCEPTION_HARMONIC_ENVELOPE=1; NEW_ALL_CONDUCTOR_CONDITIONAL_ABS_MASS_EQUIVALENCE=1; NEW_ALL_CONDUCTOR_CONDITIONAL_VMINUS_OBSTRUCTION=1; NEW_SELECTED_SIGN_LOCK_WITH_ACTUAL_ACTIVE_MASS_CRITERION=1; NEW_ORIGINAL_ABS_PAID=0; NEW_FULL_SIGNED_CORRELATION=0. Strong Goldbach NOT_PROVED.
