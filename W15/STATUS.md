# W15 — (1+1.5) research checkpoint

Status: DESIGN_INCOMPLETE. This is a recovery/index checkpoint, not a full historical archive or proof. Created on 2026-12-12 (China time). The W15 branch is separate from the complete Goldbach five-route research branches.

## Locked arithmetic target
For every sufficiently large even N, N=p+rq with p,q prime, r=1 or prime, r^2<=q. Do not substitute an almost-all or averaged result. No unproved input may be counted as unconditional closure.

## Recovered historical checkpoints
- W15.019 (full text recovered from conversation library): R07 C_BB-C_UU >= -0.002 H_N; R08 B_2<=1.95 H_N; R09 C_bad>=5.86 H_N for beta=0.1. Conditional budget 1.9728-7.798+5.86=0.0348. Analytic providers of the inherited numerical bounds still require audit.
- W15.025 (partial conversation recovery): safe classical seed J0=2.24; required additional G>=3.62 H_N. W15-D125 rules out the indicated fixed-a,p,r sieve window; D126/127 seed and overlap identities reported proved; D129 two-variable switching candidate only. W1/W2 and R12 open.
- W15.026 (partial conversation recovery, not full text): T_I>=M_I^2/(M_I+2M_II); pointwise 1_{x>0} >= (2jx-x(x-1))/(j(j+1)), j>=1; T_new/H_N>=max_j [2j(L-V+delta)-2U]/[j(j+1)]; b_j=2/(j+1). D130-D134 reported proved. Latest recoverable numbered checkpoint in this specific December thread, not a claim that no later rounds exist. Historical numbering collisions possible; restore original reports before assigning a new number.
- Independent current-chat audit: for fixed total sieve level theta and fixed real source, U(u)=K F(theta/u)/u, K=2 exp(-gamma) log 2. Standard differential equation (sF(s))'=f(s-1) gives U(u)-U(v)=K integral_u^v f((theta-w)/w)/w^2 dw. Buchstab identity gives E(v)=E(u)+Delta(u,v), where E=U-S/H_N, Delta=C(u,v)/H_N-(U(u)-U(v)). This is a budget identity, not an analytic saving.

## New unnumbered checkpoint: local incidence-moment bound
Let X be the actual finite candidate family with nonnegative weights w, E_i the real mark events, k(x)=sum_i 1_Ei(x), T=sum_{k>0} w. Put m_i=sum_{E_i} w, d_i=sum_{E_i} w k. Then exactly T=sum_i sum_{E_i} w/k. Cauchy-Schwarz gives T>=sum_{i:d_i>0} m_i^2/d_i. Grouping indices into bins B yields T>=sum_B M_B^2/D_B, where M_B=sum_{i in B}m_i and D_B=sum_{i in B}d_i (zero bins omitted). This dominates the globally pooled M^2/D by Cauchy-Schwarz. The exact gain is sum_B D_B (M_B/D_B-M/D)^2. The improvement requires genuine nonuniformity in the real incidence ratios, not merely a heuristic model. d_i includes all other marks, even outside its bin; omitting cross-bin overlap is invalid.
For integer k, the inherited two-moment certificate has optimum j=max(1,ceil(2M_II/M_I)) when M_I>0 (ties at integral 2M_II/M_I); adjacent bound difference 2(2M_II-j M_I)/(j(j+1)(j+2)). Thus more parameter scans alone cannot improve the same two-moment certificate.
Analytic next gate: lower bounds on actual binwise first moments and upper bounds on actual full overlap denominators, uniform in each even N; prove enough aggregate gain to meet the inherited R09 or R12 budget. Do not use model moments as actual estimates. No new analytic theorem established, no Lean acceptance, no proof of the target.
References for technique comparison: https://www.sciencedirect.com/science/article/pii/S0012365X99002460 (union bounds); https://arxiv.org/abs/2405.19063 (weighted sieves with switching, does not establish the needed W15 estimate).

## Archive convention
Use W15/STATUS.md as latest entry point. Store verified round reports separately under W15/rounds/ with original IDs; update STATUS.md only after corresponding report is committed. Keep full-Goldbach routes separate. This first checkpoint is intentionally partial; missing full round sources must be recovered, not reconstructed as if original.

## Latest continuation: positive-kernel obstruction (2026-12-12 China time)
Report: [positive-kernel-obstruction.md](rounds/positive-kernel-obstruction.md), commit 218aa75cd0165a240530fb380b6a009ccbdb1bca.
- PROVED (analytic budget only): U(u,v)=1/[uv(theta-u-v)] is positive semidefinite on [beta,h], h<theta/2. For every separable w in [0,1], the inherited first/pair-moment Bonferroni objective is globally maximized by w=1_[beta,theta/3], yielding ~2.241106479. Do not repeat separable parameter scans under unchanged envelopes.
- COMPUTED (floating point): 18 nonseparable finite LP instances also failed to exceed the seed; this does not establish a global nonseparable impossibility theorem.
- NEW RESTART: for cross overlap between [beta,t] and (t,.2], a uniform improvement >12.25% is needed for any positive additional budget; 37.37% for positive full-weight increment. Even complete elimination of that cross overlap gives at most ~.887887 H_N in this restricted family. Next seek genuinely improved arithmetic inputs, e.g. conditional two-divisor dispersion or joint switching, not another weight scan. R09 requires ~3.62 H_N beyond the classical seed; do not count local model gains as actual arithmetic mass.
- Remaining: audit inherited distribution providers, prove actual uniform overlap/first-moment gains or higher-order estimates, close R09/R12. No Lean acceptance. Overall DESIGN_INCOMPLETE. Historical numbering remains unresolved.

## Latest continuation: convolution BV and moving-residue gate
Report: [convolution-bv-moving-residue.md](rounds/convolution-bv-moving-residue.md), commit 6007c28283b22d47381ed0adb688b4b678bc2cde.
- Literature candidate: Yang arXiv:2608.13299 Thm 1.2 / section 3.7. Fixed-residue error constant does NOT establish moving residue N uniformity. Need audit of gcd, coefficient support, weights, source and lengths. No new unconditional distribution input.
- Conditional pair-level transfer: R1=max(.499-u-v,min(.3,.599-1.2(u+v))) on eligible source nu>u+v. Candidate cross overlap drops 16.4641%, exceeding 12.25% local threshold; optimized restricted seed 2.472670846, vs 2.241106479. Entire separable certificate on [.1,.2] capped at 2.750281141 under candidate pair envelope alone. Numbers floating point, conditional only.
- Independent parent route: if unmarked source uniform level .599 is proved, S(t)/H_N<=4.924939+o(1); R08 then requires high composite >=2.975 approximately, or safe illustrative 2.98; not additive with pair saving. High model 3.293155 is not a theorem.
- Next: attack moving-residue uniformity at Kloosterman/dispersion step, not sieve weights; seek uniform high-factor composite lower estimate. No Lean acceptance. Status DESIGN_INCOMPLETE.

## Latest continuation: Maynard uniform-residue local transfer
Report: [maynard-uniform-residue-local-transfer.md](rounds/maynard-uniform-residue-local-transfer.md), commit 00dabf0cd01e766b9ff72cdc1a0fca077fdf6774.
- PROVED local AP interface (rectangular prime convolution sources): Maynard arXiv:2006.08250v1 Prop 5.3 allows moving residue N. For source nu in [.490,.499], marked exponents u,v in [.1,.2] with u+v>=.294, squarefree auxiliary sieve d with P+(d)<=X^.07 and rsd in (X^.499,X^.503], canonical factor q2|d in [X^.022,X^.092] gives all strict Type II margins. No fixed-residue extrapolation needed. Nonunit source exception O(N^(2/3) log N), negligible with subpower divisor weights.
- Lower auxiliary cutoff .07 incurs no leading upper-sieve penalty on this pair region, because residual .503-u-v<=.209<3*.07. Curved-source gluing, normalization and lower-modulus classical supplier audit remain before full arithmetic envelope is accepted.
- Conditional numerical gain: seed +.00024432271 H_N; total separable gain cap +.00213934318 H_N on [.1,.2]; cross overlap improves only .094969%, not 12.25%. Floating-point, not certified global arithmetic gain. Do not count twice with Yang hypothetical transfer.
- New packing restriction eta<nu0-.4-4.4delta-3eps for this uniform greedy scheme. Next seek structured sieve decomposition or more substantial asymmetric Type II provider; no proof of R09/R12. DESIGN_INCOMPLETE, no Lean acceptance.

## Latest continuation: two-stage packing and envelope cap
Report: [two-stage-packing-envelope-cap.md](rounds/two-stage-packing-envelope-cap.md), commit 3ebefe7a13bc69fea932e33b78c486bd80c10865.
- PROVED packing lemma: if d>=X^ell, P+(d)<=X^U and 2ell<=U, choose one qualifying prime factor or accumulate smaller primes to get divisor in [X^ell,X^U]. Improves greedy overshoot.
- Local Maynard Prop 5.3 interface: theta=.504, ell=.044, U=eta=.09, nu in [.470,.499], u+v>=.234. Strict margins checked; uniform moving N for rectangular coprime sources. Main-term gluing still open. Comparison source fraction .167560815 (prior .05194471).
- Executed floating-point conditional budget: seed +.00469780616; full separable gain cap +.01328275648; cross overlap improvement .4506759%. Not globally proved arithmetic gain.
- Optimistic template limit: nu>.45+3.7delta+2eps and sigma>.2+5.2delta+6eps; ideal delta<=min((nu-.45)/3.7,(sigma-.2)/5.2). Even pointwise optimal ideal transfer yields cap +.03542121043 H_N; seed gain .01306217843; cross improvement 1.17639587%. This is a cap within this sufficient packing template and fixed first moments, not on all modulus factorizations or sieve methods. Stop routine pair-level tuning in this template; seek direct signed correlation/high composite estimates or substantially stronger providers, including checking three-factor interface. No Lean acceptance or full proof; DESIGN_INCOMPLETE.

## Latest continuation: log-mass high-composite switch
Report: [log-mass-high-composite-switch.md](rounds/log-mass-high-composite-switch.md), commit e142a74eefd4f36b3df9b35a89365bf70bedfeca.
- PROVED exact squarefree identity: C_high=T_A+T_B+O(N/N^t), t=.499/3; weight each proper prime divisor by log(r)/log(m), split at sqrt(m). A is small prime mark with rough cofactor, B is unique large prime switched to its small rough complement. No overlap subtraction; real lower bounds still open.
- Numerical comparison model (not arithmetic): high k=2 2.234484474, k=3 .952405458, k>=4 .106264888; k=2,3 supply 96.7732% of model. A=1.561360330, B=1.731794491. New sufficient R09 targets C_low>=2.88, A>=1.42, B>=1.56 (units H_N), or C_low>=2.88, exact k=2>=2.08, exact k=3>=.90; same mass, do not double count. Low additional gain .638893521. Conditional on separate parent upper 4.925, high>=2.98 alone suffices. Inherited providers and all new arithmetic lower bounds remain open.
- Classical direct log-mark lower sieve yields zero at .499 and only .177449479 at hypothetical uniform .599; cannot transplant prior upper-sieve cutoff relaxation to a lower bound.
- PROVED affine geometry obstruction: nonzero level ab+cd=N of rank-4 split quadratic form contains no affine plane, only affine subspaces of dimension<=1; direct GTZ finite-complexity linear-forms transfer fails for >=2 varying prime coordinates. Nevo-Sarnak Thm1.4 needs rank>=3, explicitly excludes n=2. Stop this affine-linear reduction; pursue genuine nonlinear fixed-N bilinear/trilinear correlation or new switching provider. Model integrals floating point; no Lean acceptance, no new uniform analytic lower bound, DESIGN_INCOMPLETE.
