# 134.2 Ratios — uniform logarithmic-core interval mass envelope
Date 2026-12-10. Parent 815f4371112b17300e001ea4348b61d14d44f298. NOT_PROVED.
Preserve original fixed even N and R28–29/R36/R53–133 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories,ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), all stronger rates. R133.2 directly read; R28/R36 original definitions retrieved in previous round. L=log N,t=16log L,delta=t/L,v=4log t,y=exp(v/delta),u=t/v,ell=log u. Original Z_N~(11/27)delta N S2(N) and A_c<=C_E m_c, m_c=(11/27) f_delta(c) S2(cN) (N/c)/log(N/c), inherited, not independently recertified. No change to original fixed w,chi,D. Work with actual selected positive mass M_w=E_P[w kappa], assigning label contribution c exactly as original. R133 conditional reference-loss obstruction stays in its stated exception branch; this round's positive upper bound requires no exceptional hypothesis.

## 1. Improve the R133 harmonic envelope using the log derivative of a squarefree multiplicative weight
For fixed N,delta define nonnegative multiplicative g with g(1)=1, g(p)=0 if p|N, and g(p)=(1-p^-delta)(p-1)/(p-2) otherwise (N even so p>=3), g(p^k)=0 for k>=2. This is exactly mu²(c)1_(c,N)=1 f_delta(c) S2(cN)/S2(N). On actual cores this equality preserves all positive factors. For all x>=2,
 P(x)=prod_(p<=x)(1+g(p)/p)<<1+delta log x
as in R133: log product <=sum_(p<=x)(1-p^-delta)/p+O(1), split at exp(1/delta), weighted Mertens and reciprocal Mertens. Uniform constant. Also if delta log x<=1, sharper direct log P(x)<<delta sum_(p<=x)log p/p<<delta log x. Therefore P(x)-1<<delta log x in BOTH regimes (small by exp and large by P). This removes empty core c=1, which is not in original label set.
Thus already sum_(1<c<=R) g(c)/c<<delta log R, and M_{w,<=R}<<log R/L using R36 envelope. This improves R133's O(1/t+log R/L) by eliminating the 1/t term.

NEW stronger local version: exact identity
 g(n) log n = sum_(p|n, p not dividing n/p) g(p)g(n/p) log p
for every n>=2, since g vanishes off squarefree and units; identity also holds at n=1. For x>=4, n in (x/2,x], log n>>log x. Drop positive masks and extend sum:
 sum_(x/2<n<=x) g(n) <=O(1/log x) sum_(d<=x) g(d) sum_(p<=x/d)g(p)log p.
Since g(p)<=2 min(1,delta log p) and Chebyshev sum_(p<=z)log p<<z, inner sum <=C(x/d) min(1,delta log x). Also sum_(d<=x)g(d)/d<=P(x). So
 sum_(x/2<n<=x)g(n)
 << (x/log x) min(1,delta log x)(1+delta log x)
 << delta x.
For 2<=x<4, nonempty c>1 only finitely many primes and direct g(c)<<delta, same bound with enlarged absolute constant. The c=1 atom is excluded throughout. Hence for all x>=2,
 sum_(x/2<c<=x,c>1) g(c)/c << delta.
This uses Chebyshev and Mertens only, references https://openmaths.org/courses/NT-ZETA/NT-ZETA-02.html and https://zteitler.github.io/analytic-number-theory-notes/sec-mertens.html . No PNT in growing progression or independence model for actual source. All estimates uniform for original delta and N.

## 2. Actual selected core mass on arbitrary log intervals
For 1<=R<=S<=D, cover (R,S] by O(1+log(S/R)) multiplicative dyadic intervals (or intersect with c>1). Positive upper bound:
 sum_(R<c<=S) g(c)/c << delta (1+log(S/R)).
From R36 A_c^kappa<=A_c<=C_E m_c, log(N/c)>=L/3, Z_N>>delta N S2(N), it follows for original label contributions in (R,S]
 M_{w,(R,S]}=Z_N^-1 sum_(R<c<=S) A_c^kappa
 << (1+log(S/R))/L.
No additional label duplication because this sum equals actual w kappa portion by its definition. For interval c<=R we have sharper endpoint form log R/L from section 1, valid even R=2 or fixed. For fixed 0<=alpha<=beta<=2/3, mass on N^alpha<c<=N^beta <=C(beta-alpha+1/L). More generally union of k intervals obeys C[(sum log(S_i/R_i))+k]/L by subadditivity. Therefore the family of original selected log-core measures (pushforward under log c/L) has any weak limit absolutely continuous with bounded density: for open intervals use Portmanteau (mu(I)<=liminf mu_N(I)<=C length I), then arbitrary open sets by disjoint intervals, regularity gives domination. Total mass<=1, compact support [0,2/3], endpoint atoms excluded by interval bounds (use neighborhoods in relative topology). This is a precise positive localization result, not an assertion of asymptotic distribution or selected lower mass. If original selector support is confined to a union of log-scale intervals with total width o(L) and k=o(L), then actual M_w=o(1), with no alteration of original selector. No such confinement verified for original w/chi, only 0<=w,chi<=1 known. If support width+k=o(L/(t^B ell²)), then M_w=o(1/(t^B ell²)); by J>=1, original G_bad<=S_sel<=Z_N M_w gives original stronger ABS o(Z_N/(t^B ell²)) on that support. Do not claim full fixed D polynomial satisfies these conditions. R132 qualitative concentration bridge gives ABS and fixed-weight low influence if actual M_w=o(1), latter via R28 TV continuity, no signed conclusion if mass remains positive.

## 3. Decision
The old small-core estimate now has no artificial 1/t floor. Original large-core mass remains open: upper bound density cannot force vanishing on full interval of fixed positive length, and arbitrary admissible w/chi may even vanish. Do not infer positive supply from reference measure or infer M_w=o(1) from absence of atoms. Retain R133 conditional obstruction to V^- for actual ultra-close exception with D>=N^a and R131/R132 conditional criteria, not re-proved here. STOP tuning reference loss in that branch or using further cutoff alone as full solution. Next actual weight/selector regularity or positivity consumer with signed full macro core mass, odd exceptional and high conductor cases. Executed 1196 finite weighted log identity tests n=2..300, delta=.001,.01,.1,.4, example even N with only 2 excluded, all passed tolerance 1e-10. These test algebra, not asymptotic prime distribution or actual original source. No actual exceptional zero computation, independent inherited analytic audit, Lean/peer review, or full proof. NEW_UNIFORM_LOCAL_CORE_MASS_ENVELOPE=1 (given inherited R36); NEW_SELECTED_LOG_CORE_NO_ATOMS=1; NEW_GENERAL_ORIGINAL_ABS_PAID=0; NEW_FULL_SIGNED_CORRELATION=0. Strong Goldbach NOT_PROVED.
