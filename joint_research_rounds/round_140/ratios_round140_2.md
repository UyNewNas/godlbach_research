# 140.2 Ratios — relaxed all-conductor ultra-close branch and expanded active-coordinate influence criterion
Date 2026-12-10. Parent faca44266d9e29c354c6987df90dde44bc034a89. NOT_PROVED.
Preserve fixed even N and original R28–29/R36/R53–139 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories,ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), all stronger rates. R139.2 directly read; inherit R28/R29/R36/R131/R132/R133/R134 actual positive normalization, reference envelope, rough count concentration, TV and edge comparison in recorded scopes; not independently recertified. No alteration to original weights, masks or D. L=log N,t=16log L,delta=t/L,v=4log t,y=exp(v/delta),u=t/v,ell=log u,eta=ell^-A0. Z_N comparable to delta N S2(N), g(c)=mu²(c)1_(c,N)=1 f_delta(c)S2(cN)/S2(N), sum_(c<=D)g(c)/c<<t. This is a conditional branch improvement, not existence of exceptional zeros or unconditional contradiction.

## 1. Quantified rarity under weaker exception hypothesis
Suppose actual primitive quadratic psi of conductor f|N has real zero beta_ex=1-1/(eta_ex log f) with lambda_ex=(1-beta_ex)L<=L^-K0, for any FIXED K0>4. Then eta_ex>=L^K0. Re-read the full published HTML Proposition 3.5 (3.22),(3.23) of Tao–Teravainen, https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12663 , lines 594–611; both formulas and their uniformity in integer m verified, no PDF analyzed. Fix eps>0 small with eps<.2 and K0>4(1+eps), set a_*=(1+eps)/2. For p* with psi(p*) != -1, harmonic mass above f^a_* up to N is <<_eps lambda_ex by (3.22); lower consecutive bands from f^(a_*/m) to f^(a_*/(m-1)) cost <<_eps m eta_ex^-1/m for all integers m>=2 by (3.23).
Take m0=max(1,ceil(a_* log f/log y))<=a_* t/(4log t)+1. Summing bands as R139 gives
 H_plus=sum_(y<p<=N,psi(p)=+1)1/p
 <<_eps lambda_ex + m0² eta_ex^-1/m0
 <= t^(2-K0/(4a_*)+o(1))
 = t^(2-K0/(2(1+eps))+o(1)).
For m0=1 use only (3.22); all positive primes are exceptional. Since eps may be chosen sufficiently small depending on fixed K0 and desired rate, for every fixed 0<B0<K0/2-2 we get H_plus=O(t^(-B0-margin)) for some fixed margin>0, hence H_plus=o(t^-B0). This improves R139's K0>=8 restriction. No claim for boundary K0=4 (fixed eps proof gives no positive power there). 
NEW split cutoff N^(3/10), instead of R139 N^(1/5): since a_*/2<.3 and f<=N, only m=2 and the high band suffice for all positive primes >N^.3. Hence
 H_high <<_eps lambda_ex+eta_ex^-1/2 << L^-K0/2.
For actual Omega_N bad mass E_high when psi(P)=+1 or some positive rough prime factor of m exceeds N^.3, P~N>.3 power, exact count <=N H_high for positive P and <=N/p for each divisibility mark, omega_m<=L:
 E_high/Z_N << L^(2-K0/2)/t = o(t^-B)
for every fixed B, since K0>4. This uses crude counting only for high primes.

## 2. Actual low contamination envelopes and original ABS
Every actual A label q>=alpha N^(1/3)>N^.3. For actual B label {r,s} with positive low r in (y,N^.3], put auxiliary d=cr<=N^(2/3+.3)=N^(29/30), so N/d>=N^(1/30). R139 extension of finite R36 two-prime Selberg envelope applies on this new range: log(N/d)>=L/30, use same root counts and z=floor((N/d)^1/8), absorb O((N/d)^.5) counting error into main upper O((N/d)/log²(N/d)); retain exact actual two prime conditions and squarefree coprime d. This is only auxiliary grouping, no increase of original D. Thus A'_d << f_delta(d) S2(dN) N/(d L). Multiplicativity g(cr)=g(c)g(r) on actual r not dividing c and sum g(c)/c<<t yield
 (1/Z_N) sum_(c<=D,r not dividing c) A'_(cr) <<1/r.
All actual low positive marks in B are bounded by O(Z_N H_plus), by positivity (double counting harmless). Actual A labels with psi(-c)=-1 must have positive P or positive q (high); B labels with psi(-c)=+1 must have positive P,r,or s. Thus exactly as R139
 sum_(psi(-c)=-1) A_c <=u E_high,
 sum_(psi(-c)=+1) B_c <<u² E_high+Z_N H_plus.
For selected mass S_sel=sum A_c^kappa/J_c and original G_bad, actual nonnegative selection:
 0<= S_sel-G_bad <= sum_(psi(-c)=-1) A_c +eta^-1 sum_(psi(-c)=+1) B_c.
Hence (S_sel-G_bad)/Z_N=o(t^-B0) for every fixed 0<B0<K0/2-2 (choose eps/margin larger than B0 to absorb all ell^A0). R132 exact identity and true rough concentration reattach
 BOX ell² G_bad/Z_N=2 M_w+o(1)
for ALL actual f|N on this weaker K0>4 branch. Original qualitative ABS iff M_w=o(1). No selected mass vanishing or positivity proved. No arbitrary stronger-rate equivalence; the displayed difference has stated finite rate range, and R132 mass bridge qualitative only.
For original D>=N^a fixed a>0, R133 deterministic reference parity balance needs only H_plus=o(1), so its T0_plus>>_a Z_N remains. Error O(ell(u² E_high+Z_N H_plus))=o(Z_N) and original V^- >>_a Z_N. This conditionally obstructs the stronger sufficient target V^-=o(Z_N), not an unconditional counterexample or failure of ABS absent mass retention. No change to odd exceptional positivity or R129 even-character conditional proof scope.

## 3. Recover almost all active negative mass for substantially larger conductors
R139 proved selected sign approximation from high bad E_high and low positive rough primes r dividing original core (q high), using R36:
 sum_(c<=D:r|c) A_c^kappa/Z_N <<1/r.
Thus with new H_plus=o(1), actual selected bad mass is o(1). For original regression F_N=E_P[w kappa mu(B_y)|Xsmall], K(Xsmall)=E_P[w kappa|Xsmall], F0=-psi(-1)psi(A(Xsmall)) K(Xsmall), actual L1(F-F0)=o(1), by sign identity on complement. R28 TV/energy continuity and R29 edge comparison yield R139 inequality
 sqrt(D_pi(F_N)/lambda_N) >= sqrt(W_-/lambda_N) M_w-o(1),
 W_-=sum_(active i:psi(i)=-1) q_i(1-q_i), active primes e^(1/delta)<i<=e^(C_N/delta), C_N->infinity,C_N<=v, q_i original product probabilities, lambda_N=sum q_i->infinity. No full W_- estimate for arbitrary f|N.
NEW impose f<=N^(C/log t) for any fixed C>0, a strictly larger allowed asymptotic range than previous f<=exp(1/delta)=N^(1/t). Choose FIXED C0>1 such that K0 C0/(16 a_* C)>4 (e.g. C0=1+64 a_* C/K0). Eventually C_N>C0 and v>C0. Apply same TT band sum starting at y0=exp(C0/delta) (which lies inside active interval), not y. m0'=max(1,ceil(a_* log f/log y0))<=a_* C t/(C0 log t)+1. As log eta_ex>=K0 log L=K0 t/16,
 sum_(y0<p<=N,psi(p)=+1)1/p << lambda_ex+(m0')² exp(-log eta_ex/m0')=o(1),
since liminf log eta_ex/(m0' log t)>=K0 C0/(16 a_* C)>4. For m0'=1 only high bound. This controls positive active primes above y0 by q_i<=O(1/i). Below y0 but above e^(1/delta), reciprocal Mertens gives sum q_i=O(1+log C0)=O_C(1). All active primes i do not divide N so psi(i) is ±1, and max q_i=o(1). Consequently W_-=(1-o(1))lambda_N on this larger conductor range. Hence
 BOX sqrt(D_pi(F_N)/lambda_N) >= (1-o(1)) M_w-o(1).
Conversely original F obeys |F|<=K, E_Q K=M_w+o(1) by original TV, so M_w=o(1) implies I_Q(F)=o(lambda_N) by R28 bounded continuity and D_pi(F)=o(lambda_N) by R29. Together with section 2 obtain ORIGINAL qualitative equivalence of three goals
 ABS iff M_w=o(1) iff D_pi(F_N)=o(lambda_N)
under actual K0>4, f|N, f<=N^(C/log t). No general influence equivalence claimed for larger f, no selector regularity assumed. The original selected mass/rejection question remains open, including R138 positive unmasked band versus unknown actual retention.

## 4. Diagnostics and stops
32 parameter checks for K0 in {4.01,4.1,4.5,5,6,8,12,20}, eps=min(.1,(K0-4)/8), C in {.1,1,10,100}, verified a_*/2<.3<1/3, K0/(4a_*)>2, K0/2>2 and C0=1+64 a_* C/K0 satisfies required active cutoff. All passed; algebraic inequalities given in text valid continuously, not actual zero computation or asymptotic proof check. Full publisher HTML theorem statement checked, no PDF analyzed. Cross-domain idea: change contamination cutoff to optimize competing envelope/rarity costs, then localize active coordinate mass in log scales; no independence assumption about actual prime source. STOP uniform V^- smallness on entire stated exception branch for polynomial original D. STOP equating selected mass with unmasked positive mass without actual retained-weight proof. Need actual original selector retention or genuine signed odd-exception/general consumer, and for arbitrary f the active negative mass criterion. No independent full inherited audit, Lean/peer review, actual zero verification, effective threshold or full proof.
NEW_RELAXED_ALL_CONDUCTOR_EXCEPTION_THRESHOLD=1 (fixed K0>4); NEW_EXTENDED_CONDITIONAL_ABS_AND_VMINUS_CRITERIA=1; NEW_EXPANDED_ACTIVE_NEGATIVE_MASS_EQUIVALENCE=1 (f<=N^(C/log t)); NEW_ORIGINAL_ABS_PAID_GENERAL=0; NEW_FULL_SIGNED_CORRELATION=0. Strong Goldbach NOT_PROVED.
