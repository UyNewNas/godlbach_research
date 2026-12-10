# 131.2 Ratios — original selected ABS under exceptional sign locking, and original regression impact criterion
Date 2026-12-10. Parent 75a2450f2e5eaf1680375eb303bcc4fbe7b7a8c7. NOT_PROVED.
Preserve fixed sufficiently large even N and original R28–29/R36/R53–130 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories,ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), stronger rates. Read R28 and R36 original route2 reports directly at parent (correct path round_36/route2/ratios_round36.md; initial guessed root file returned 404), R130.2 directly. Do NOT change original w or chi, enlarge D, impose regularity or choose new weights. R36 original definitions: alpha=8/27,beta=19/27,L=log N,t=16log L,delta=t/L,v=4log t,y=exp(v/delta),u=L/log y,ell=log u,eta=ell^-A0. Omega_N actual squarefree m coprime N with P=N-m true central prime; omega_m=log P f_delta(m), Z_N=sum omega_m>=c delta N as inherited. A_c actual q>y prime labels cq=m, B_c unordered r<s, r,s>y primes crs=m, A_c^kappa includes original nonnegative w_N(P)(log q/log m)chi_N(P,c,q), J_c=(k_c+2)(k_c+3)/2. Original ABS G_bad=sum_(B_c<eta A_c) A_c^kappa/J_c=o(Z_N/ell²), not the R130 unselected absolute fibers. This round is a conditional theorem about this exact selection and the original signed regression, not a proof of failure absent a mass lower bound.

## 1. Actual exceptional bad mass on the FULL original source
Take actual primitive quadratic psi of conductor f|N, f<=y, real zero beta_ex=1-1/(eta_ex log f), lambda_ex=(1-beta_ex)L<=L^-8. Distinguish eta_ex from original bad core eta and lambda_ex from active factor mean lambda_N. R130's application of Tao–Teravainen published Proposition 3.5 (3.22) rechecked in full HTML https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12663 : epsilon=1 gives H_+=sum_(y<p<=N,psi(p)=+1)1/p<<lambda_ex. All original m,P,c,q units mod N, so induced and primitive character values agree. Original central P~N>y. Let E be exact omega_m mass of m in Omega_N on which psi(P)=+1 or m has ANY psi-positive rough prime factor p>y. Number of positive reflected primes <=N H_+, and number of m divisible by p <=N/p. Because omega_m<=L, without any label divisor loss,
 E<< N L H_+ << N L lambda_ex.
In particular E/Z_N<<L² lambda_ex/t<=L^-6/t. For every fixed B0,C0 this is o(t^-B0 ell^-C0). No claim this exceptional branch occurs; no condition that f<=y follows from Page existence. This direct weighted bad-mass estimate uses all actual Omega_N, not a transferred unselected subfamily.

## 2. Exact original selected ABS mass is almost entirely on bad cores
On any good m (outside E), all rough prime factors are psi-negative and psi(P)=-1. Since P=-m mod f, for a label cq=m with q>y prime,
 psi(P)=psi(-c)psi(q)=-psi(-c); hence psi(-c)=+1.
For a label crs=m with r,s>y prime,
 psi(P)=psi(-c)psi(r)psi(s)=psi(-c); hence psi(-c)=-1.
Thus the actual A and B positive supplies occupy opposite core character classes except labels arising from E. Every original m has <=u rough prime factors, hence at most u A labels and u² B labels (original restrictions only decrease these counts, no divisor moment required). Consequently
 sum_(c:psi(-c)=-1) A_c <=u E,
 sum_(c:psi(-c)=+1) B_c <=u² E.
All labels respect D, exact true prime support and squarefree m. Set S_sel=sum_(c in original cores) A_c^kappa/J_c. Then original selected complement of G_bad satisfies
 0<=S_sel-G_bad
 =sum_(B_c>=eta A_c) A_c^kappa/J_c
 <=sum_(psi(-c)=-1) A_c + eta^-1 sum_(psi(-c)=+1) B_c
 <=(u+eta^-1 u²) E.
Indeed A_c^kappa/J_c<=A_c, and on good core B_c>=eta A_c. Since u,eta^-1=t^O(1) or smaller, derive
 G_bad = S_sel + o(Z_N/t^B0) for every fixed B0>0.
This is an actual ORIGINAL selection result in stated conditional branch; no assuming arbitrary mask inherits unselected parity. In particular original ABS holds on this branch iff S_sel=o(Z_N/ell²). Likewise for the stronger rate Z_N/(t^B ell²), with sufficiently high B0. No lower bound for S_sel proved or inferred from R89 B-only lower supply; selector might vanish. If one can independently show S_sel comparable to Z_N/ell² or larger on a subsequence of this branch, ABS fails there. This is an exact necessary balance criterion, not unconditional failure of ABS or Goldbach. R129 even-character direct conditional Goldbach branch retained; odd parity not solved. No change to V^- or T4^sep.

## 3. Original fixed w,kappa regression: additional active-coordinate stop criterion
Use original R28 true P_N=omega_m/Z_N, small-factor vector x=(1_(ell|m))_(ell<=y,ell not dividing N), A(x)=prod ell^x, B_y(m)=m/A(x), original U=w_N(P)kappa_N(m)mu(B_y(m)), F(x)=E_P[U|x]. Let K(x)=E_P[w_N(P)kappa_N(m)|x], 0<=K<=1; define both as zero on empty fibers. On good m,
 mu(B_y)=psi(B_y)= -psi(-1)psi(A(x)),
 because squarefree rough b has only negative primes and psi(P)=-1. Therefore F is close to F0(x)=-psi(-1)psi(A(x))K(x):
 E_pi |F-F0|<=2E/Z_N=o(1).
Original frozen TV d_TV(pi,Q)=e_N=o(1) implies E_Q |F-F0|=o(1), bounded by 2. R28.R6 gives I_Q(F-F0)=o(lambda_N). No uniformity over new weights needed. Now impose the ADDITIONAL f<=exp(1/delta), so all active primes in R28 P_C=(exp(1/delta),exp(C_N/delta)] are >f. Prop 3.5 with epsilon=1 controls their psi-positive reciprocal mass up to y<=N (active coordinates are within small-factor set). Since q_i<=O(1/i), sum_(active psi(i)=+1) q_i<<lambda_ex; max_i q_i=o(1), sum_active q_i=lambda_N->infty by original R28. Therefore W_-=sum_(active psi(i)=-1) q_i(1-q_i)=(1-o(1))lambda_N.
For each such negative coordinate, actual F0 difference has magnitude K(x_-i,1)+K(x_-i,0), since psi(A) flips sign exactly. Product edge energy and Jensen give
 I_Q(F0)>= sum_(i negative) q_i(1-q_i) (E_(Q_-i)[K_1+K_0])²
 >= W_- (E_Q K)²,
because K>=0 and q_i-weighted mean of K_1,K_0 <= their sum. Original total mass M_w=E_P[w_N kappa_N], with E_Q K=M_w+O(e_N). Dirichlet seminorm triangle yields
 sqrt(I_Q(F)/lambda_N) >= (1-o(1)) M_w-o(1).
Conversely if M_w=o(1), |F|<=K, E_Q |F|²<=E_Q K=o(1), R28.R6 implies I_Q(F)=o(lambda_N). Thus on stated narrower actual exception branch, original FIXED-weight low-influence target iff original nonnegative selected mass M_w=o(1). No positive mass lower asserted. This uses exact signed regression and original TV, not an independence model for actual prime tuples. The converse uses only original TV, independent of exception. Does not prove M_w=o(1) sufficient for any other target or imply S_sel has same rate.

## 4. Diagnostics / stop
2366 exact finite nonnegative label bound tests A,B in 0..12, integer W<=A, two core signs, illustrative eta=1/4; all passed. No actual zero computed, no test of asymptotic support or TV. Cross-domain: binary classification of real-character core labels plus original product Dirichlet energy; no external concentration or independence assumption. Full publisher HTML Prop 3.5 rechecked; R28/R36 original selector and regression read. STOP insisting on unselected absolute smallness in this branch, and do not try to prove uniform selected low impact without auditing M_w. Next actual original selected mass S_sel and M_w on odd exceptional branch, or general high-conductor/normal signed source. No new proof of positive mass or vanishing, no independent audit of inherited Z_N/TV/Dirichlet estimates, no Lean/peer review. NEW_ORIGINAL_ABS_CONDITIONAL_MASS_EQUIVALENCE=1; NEW_FIXED_WEIGHT_IMPACT_CONDITIONAL_CRITERION=1; NEW_ORIGINAL_ABS_PAID=0; NEW_FULL_SIGNED_CORRELATION=0. Strong Goldbach NOT_PROVED.
