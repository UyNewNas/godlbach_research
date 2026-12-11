# W15 — positive-kernel obstruction and conditional overlap budget (unnumbered continuation)
Date: 2026-12-12 China time. Status DESIGN_INCOMPLETE. Parent checkpoint c5221ad4778e4df60f4d5b22097b7043a72950ab. Do not renumber earlier incomplete historical recovery.

## Locked target
For every sufficiently large even N, N=p+rq with p,q prime, r=1 or prime, r^2<=q. Keep R07/R08/R09 and the separately recovered R12 open.

## Scope and arithmetic inputs
Fix the same real bad-semiprime source n=ab, a<b<a^2, and m=N-n rough at y=N^beta; theta=.499, beta=.1, t=theta/3. Mark distinct prime divisors of m with exponent u=log(r)/log(N) in I=[beta,h], h=.245<theta/2. A prime m in this range costs O(N^h)=o(H_N); m=1 is unmarked. Use the inherited W15.019 first-moment lower envelope L(u)=log((theta-u)/beta-1)/(u(theta-u)), and ordered pair upper envelope U(u,v)=1/[uv(theta-u-v)], normalized by K=4 log(2). These are sieve budget inputs, not re-proved arithmetic estimates here; uniform distribution, endpoint errors and normalization still require audit. All numerical integration here is ordinary floating point, not a rational certificate.

## Exact analytic obstruction
For 0<=w<=1, the pointwise inequality sum w_r - sum_{r<s} w_r w_s <= indicator of at least one mark follows by applying the first two inclusion-exclusion terms to independent Bernoulli variables with probabilities w_r, conditional on each fixed actual factorization. The inherited budget is J(w)/K=int_I w L - (1/2) int_I^2 w(u) U(u,v) w(v).
U is positive semidefinite: U(u,v)=int_0^infty exp(-theta s) exp(us)/u exp(vs)/v ds. Fubini is justified by h<theta/2. For w*=1_[beta,t], g(u)=L(u)-int_beta^t U(u,v)dv=log((theta-u-t)/t)/(u(theta-u)). g>=0 below t and <=0 above t. Thus
(J(w*)-J(w))/K = int_I |g(u)| |w(u)-w*(u)|du + (1/2) int_0^infty exp(-theta s)(int_I (w-w*)(u)exp(us)/u du)^2 ds >=0.
Consequently w* is the unique maximizer up to a.e. equality for this entire separable certificate family. This is not a universal parity barrier, nor a bound on the real union mass. J(w*)/K=int_beta^t log((theta-2u)/u)/(u(theta-u))du; J(w*)~2.241106479 H_N in normalized units, equal to the inherited classical low-region seed. Hence no further separable reweighting of these exact envelopes can improve the seed. A true change to arithmetic envelopes or a nonseparable/higher-order certificate is necessary.

## Nonseparable finite LP test (not a universal theorem)
Split [beta,h] into n equal bins, integer k_i>=0, sum lower_endpoint_i*k_i<=1. Include all such patterns (a safe superset). Optimize sum_i a_i M_i - sum_{i<=j} b_ij P_ij, a_i,b_ij>=0, with constraints sum a_i k_i - sum_i b_ii binom(k_i,2) - sum_{i<j}b_ij k_i k_j <=1 on every nonzero pattern. M_i=K int_bin L; P_ij=K int_bin_i x bin_j U (halve diagonal). These signs are necessary to combine the available one-sided envelopes. Scipy quad and HiGHS linprog numerical results:
h=.166333333333: n=3,6,10: 2.241106479 each
h=.18: 2.233288227,2.241056272,2.241056173
h=.20: 2.241056272,2.241056272,2.241056210
h=.22: 2.241055231,2.241055634,2.239848986
h=.24: 2.232857138,2.235029175,2.240653512
h=.245: 2.239354848,2.239482313,2.240301044
No scan beat the classical seed. Discretization and solver tolerance preclude an exact global LP impossibility claim. Add t as an exact bin boundary in any later test. Do not keep scanning unless new moments or certified dual structure are available.

## Quantitative local restart: cross-overlap savings
For A=[beta,t], B=(t,.2], choose w=1_A+x 1_B, 0<=x<=1. Let L_B=int_B L=.4486787777284, P_AB=int_A x B U=.5112936617480, Q_BB=int_B^2 U=.2568822150061. Suppose a NEW uniform aggregate arithmetic bound reduces the cross term P_AB by fraction rho without changing other bounds. The incremental certified budget in units H_N is K[(L_B-(1-rho)P_AB)x-Q_BB*x^2/2]. Optimizer x=clip((L_B-(1-rho)P_AB)/Q_BB,0,1). A positive increment requires rho>1-L_B/P_AB~12.2464%; full x=1 gives positive increment only when rho>(P_AB-L_B+Q_BB/2)/P_AB~37.3672%. At rho=.2,.3,.5,1 the optimized increments are respectively .0084815,.0444669,.2010851,.8878874. These are conditional examples, not achieved savings. Even eliminating this cross overlap cannot alone meet the ~3.62 additional R09 budget. Target correlated reductions across multiple disjoint windows or new first/higher moment information. Do not omit within-window overlap or count the same gain twice. 
Research sources: https://epubs.siam.org/doi/abs/10.1137/15M100866X (union probability LP); https://www.sciencedirect.com/science/article/pii/S0167715216300323 (weighted partial information); https://arxiv.org/abs/2405.19063 (weighted switching sieve). None provides the required fixed-N W15 arithmetic bound directly.
No Lean verification or new uniform arithmetic estimate. This round proves an analytic optimization theorem on the inherited envelopes and computes conditional numerical restart thresholds. No proof of the target.
