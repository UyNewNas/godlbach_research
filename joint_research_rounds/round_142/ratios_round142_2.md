# 142.2 Ratios — original label normalization removes high-event multiplicity; near-critical exceptional reference-loss obstruction
Date 2026-12-10. Parent 7eaf696211d389cf5a72a2795265bbef616388fe. NOT_PROVED.
Preserve fixed even N, R28–29/R36/R53–141 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories,ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), all stronger rates. Directly read R141.2,R131.2,R29,R36 at parent; inherit R132 exact mass bridge, R133/R141 reference product, R134 and R140 auxiliary upper sieve and actual positive normalization only in their recorded scopes; not independently recertified. Original D,w,chi,eta unchanged. L=log N,t=16log L,delta=t/L,v=4log t,y=exp(v/delta),u=t/v,ell=log u,eta=ell^-A0. Z_N comparable to delta N S2(N), g(c)=mu²(c)1_(c,N)=1 f_delta(c)S2(cN)/S2(N), sum g(c)/c<<t. Conditional analysis, no existence of exceptional zeros or unconditional ABS failure/Goldbach proof.

## 1. High-event bound with variable closeness
Let actual primitive real quadratic psi conductor f|N have real zero beta_ex, lambda_ex=(1-beta_ex)L, eta_ex=L/(lambda_ex log f). Rechecked Tao–Teravainen Proposition 3.5 full indexed publisher formulas (3.22),(3.23) https://doi.org/10.1112/jlms.12663 (direct find failed; indexed result displays both formulas and uniform integer m). Fix small eps>0 with a_*=(1+eps)/2<.6. Their high prime harmonic bound above f^a_* up to N is O_eps(lambda_ex), and next band above f^(a_*/2) costs O_eps(eta_ex^-1/2). Since f<=N, positive primes in (N^.3,N^.9] have reciprocal sum O(sqrt(lambda_ex)) when lambda_ex<=1, and positive primes >N^.9 up to N have sum O(lambda_ex). As R141 let E_high be actual omega_m mass of m in Omega_N for which psi(P)=+1 or a psi-positive prime r>N^.3 divides m (P=N-m). For r<=N^.9, Brun–Titchmarsh on actual P congruent N mod r and coprime r gives count O(N/(r L)), weight <=L; for r>N^.9 or positive P use crude count as R141. Therefore
 e_h:=E_high/Z_N << (L sqrt(lambda_ex)+L² lambda_ex)/t.
No new lower sieve. Reference: https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem .
NEW consider the larger closeness regime
 BOX L² lambda_ex = o(t/ell).
Then e_h=o(1/ell), since ell/t->0. Includes K0=2, and even lambda_ex<=L^-2 t/ell^(1+epsilon0) for fixed epsilon0>0. In this regime eta_ex>=L²/t eventually. For sufficiently large fixed C_y, TT consecutive bands from y'=y^C_y give positive-prime reciprocal sum above y' of o(1): m0<=a_* t/(4 C_y log t)+1, log eta_ex >= (2-o(1))log L, choose C_y with 2 C_y/(4a_*)>3. Mertens on (y,y'] gives H_plus=sum_(y<p<=N,psi(p)=+1)1/p=O(1). No H_plus=o(1) for general f|N claimed. Low positive B marks (r<=N^.3) still have total unnormalized weight O(Z_N H_plus) by R140/R141 grouping d=cr<=N^29/30, upper sieve and multiplicativity, no expansion of original D.

## 2. Exact ORIGINAL normalization eliminates event-label multiplicity
For each actual m let R=# rough prime factors p>y. All original A labels (c,q) have k_c=R-1, J_c=(R+1)(R+2)/2 and at most R such labels (in fact <=3 by q>=alpha N^1/3). All original B labels (c,{r,s}) have k_c=R-2, J_c=R(R+1)/2 and at most binom(R,2) labels. Thus, for ANY event E of actual m, by counting with true omega_m and all masks,
 sum_c A_c(E)/J_c <= sum_(m in E) omega_m,
 sum_c B_c(E)/J_c <= sum_(m in E) omega_m.
No upper bound u or u² is needed, even for atypically many factors. These are weighted actual incidence estimates, not assumptions about prime independence. For empty label sets use zero, formulas only on R>=1 or R>=2 respectively. Selected A^kappa has the same or smaller bound. On E_high complement A in psi(-c)=-1 is absent since q>=alpha N^1/3 and P high; B in psi(-c)=+1 must have at least one low positive label prime. Therefore
 sum_(psi(-c)=-1) A_c/J_c <= E_high,
 sum_(psi(-c)=+1) B_c(high)/J_c <= E_high.
This corrects the overly costly unnormalized multiplicity consumer in R141, without modifying the original J_c.

## 3. Conditional V^- obstruction at and beyond K0=2
Assume original D>=N^a fixed a>0. R141's deterministic reference product parity balance and concentration in ell/2<=k_c<=2ell need only H_plus=O(1), so retain its original Cplus reference subset, psi(-c)=+1, and T0_plus=sum rho_c sigma_c² m_c/J_c >>_a Z_N. All original core conditions unchanged. On this subset sigma_c~ell, J_c~ell², rho_c<=1. Apply (x-B)_+²>=x²-2xB as R133:
 V^- >= T0_plus -2 sum_(Cplus) rho_c sigma_c B_c/J_c
 >= T0_plus - O(ell E_high + Z_N H_plus/ell).
Indeed high-event B paid by section 2 times O(ell); remaining wrong-class B must contain a low positive label, for which sigma_c/J_c<<1/ell and aggregate low marked weight O(Z_N H_plus). Under L² lambda_ex=o(t/ell), e_h=o(1/ell) and H_plus=O(1), hence
 BOX V^- >>_a Z_N.
This is a conditional obstruction to stronger R36 sufficient target V^-=o(Z_N), now including K0=2 and stated logarithmically weaker closeness. It is not an original ABS failure absent selected retention, not Goldbach false. No uniform claim outside this branch.

## 4. Refined original ABS contamination with typical rough count
Use R29 true P_N=omega_m/Z_N tail P_N(R<=ell/2)<<u^-I(1/2), I(s)=1-s+s log s. For wrong-class B with a low positive label, split R<=ell/2 and R>ell/2. First by exact normalized incidence costs O(Z_N u^-I(1/2)) even if all labels marked; second J_c=R(R+1)/2 >>ell², and low mark envelope costs O(Z_N H_plus/ell²). On original good cores B_c>=eta A_c, A_c^kappa<=A_c, so exact complement estimate with J kept gives
 (S_sel-G_bad)/Z_N
 <= Z_N^-1[sum_(psi(-c)=-1) A_c/J_c +eta^-1 sum_(psi(-c)=+1) B_c/J_c]
 << (1+eta^-1)e_h + eta^-1[H_plus/ell²+u^-I(1/2)].
Hence a sufficient conditional criterion for original qualitative ABS iff M_w=o(1) is ell²(1+eta^-1)e_h=o(1) and eta^-1 H_plus=o(1), using R132 ell² S_sel/Z_N=2 M_w+o(1); tail times any fixed ell power is o(1). This does NOT follow from the broader V^- branch alone.
For an explicit new boundary example fix 0<epsilon0<1 and assume lambda_ex<=L^-2 t^(1-epsilon0) and f<=N^theta for fixed 0<theta<1/2. Then e_h=O(t^-epsilon0); eta_ex>=L²/t and TT bands from original y yield H_plus=o(t^-B) for every fixed B<1/theta-2 by choosing eps small with strict margin. Thus ell²(S_sel-G_bad)/Z_N=o(t^-B) for every fixed 0<B<min(epsilon0,I(1/2),1/theta-2), and original qualitative ABS iff M_w=o(1) on this branch including K0=2. Stronger normalized difference not the entire stronger ABS; R132 mass bridge is qualitative. Original actual selected mass M_w/selector retention remains undetermined; odd-exception positivity and normal/high-conductor signed consumer open. No claim of full all-conductor ABS equivalence at this closeness, no new influence equivalence.

## 5. Diagnostics and stop
Executed 200 finite checks R=1..200 of exact normalized A and B label multiplicity upper bounds; passed. This is algebra, not actual prime distribution or zero verification. Cross-domain: charge each label to its generating source point with the original normalization; weighted incidence instead of raw degree. TT indexed publisher full proposition and classical BT scope checked, no PDF analyzed. No independent full inherited analytic audit, Lean/peer review, actual exceptional zero calculation, effective threshold or full proof. STOP uniform V^- smallness on stated conditional branch and do not conflate V^- with original ABS. Need actual selected retention or signed odd/general positivity consumer. NEW_NORMALIZED_ACTUAL_LABEL_EVENT_BOUND=1; NEW_NEAR_CRITICAL_CONDITIONAL_VMINUS_OBSTRUCTION=1; NEW_BOUNDARY_RESTRICTED_CONDUCTOR_ABS_CRITERION=1; NEW_ORIGINAL_ABS_PAID_GENERAL=0; NEW_FULL_SIGNED_CORRELATION=0. Strong Goldbach NOT_PROVED.
