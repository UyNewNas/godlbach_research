# W15 — principal zero-frequency restoration and E1 audit
2026-12-12. DESIGN_INCOMPLETE. Frozen source: UyNewNas/chen-imbalanced-semiprimes@b09e5791235ea2249ebc100db9d728251b276efa paper/release-20261106/en/analytic-appendix.tex blob 7cf3bbb16cd8924565eb439e474e0674f04631da, and argument.tex Proposition current-medium. W15 live STATUS already includes 65880d41 (continuous, smooth separation, multiplicity), so the independent BHM continuous-spectrum check below is corroboration, not new progress. Target unchanged, .555 restricted supplier and .0176(1-2eta)H remain conditional.

## 1. Alternative continuous spectrum source
Blomer-Harcos-Michel, Bounds for modular L-functions in the level aspect, revised PDF p.6 inspected https://www.epfl.ch/labs/tan/wp-content/uploads/2018/10/BlomerHarcosMichel_revised.pdf : cusp and Hecke eigen-Eisenstein spectral decompositions both use dt/(4pi); eigenvalues sum_{uv=A} chi1(u)chi2(v)(u/v)^{it}, bounded by tau(A) at real t. This independently supports preceding report's unramified extraction; no extra power cost, no new spectral gain. Pascadi v3 Lemma H includes continuous positive norms with DI coefficient normalization.

## 2. Explicit restoration of the full principal ZERO FREQUENCY from the clean domain
Notation from frozen appendix: ell=qd~Y, q~Q,d~D, Y=QD, r,s~R rough at z, d z-smooth, alpha one-bounded on [U,2U] and z-rough, eta_r=Lambda_d(r) bounded by tau(dr), and Y/U<=x^-delta. Define full zero-frequency candidate
 Z_full=V h0 sum_{q,d} psi(q/Q) sum_{r,s} eta_r conj(eta_s) phi(ell)c_ell(r,s) sum_b^* A_r(b) conj(A_s(b)).
On clean tuples phi(ell)c=1/(ell r s), so this agrees termwise with the actual CRT zero frequency. Uniform bound phi(ell)c<= (log x)^O(1)/(Y R^2). Thus restoration is an ABSOLUTE comparison of signed sums, not a positivity assumption or extension of the nonzero frequency.

Use divisor moment bound sum_{k<=T} tau(k)^B <= T(log x)^C for polynomial T, tau(ab)<=tau(a)tau(b); in particular sum_{r~R,p|r} tau(r)^B <= (R/p)(log x)^C for primes p<=2R, with no +1 loss by counting positive multiples from zero. Total d weight sum_{d~D} tau(d)^2 << D(log x)^C. For each ell, the number of n pairs in one common residue, summed over all residues, is <= O(U(U/Y+1)). Ignore extra coprimalities for upper bounds but keep (n_i,ell)=1.

(i) Bad (r,s)>1: union over common primes p>z; both weighted r,s sums contribute R/p, giving total weighted modulus-pair count << Y R^2(log x)^C/z.
(ii) Bad (s,ell)>1: p|s implies p>z and p cannot divide d, so p|q. Sum q multiples <= O(Q/p), weighted s multiples <= (R/p)log^C, and free r,d. Same bound. Both contributions to restored zero frequency << V(U^2/Y+U)log^C/z.
(iii) Bad (n1,n2)>1: both rough, p>z, p coprime ell from n1 coprime ell. For fixed p, choose n1 multiple p in O(U/p), then n2 in a class modulo p ell with O(U/(pY)+1) options. Summing p<=2U yields O(U^2/(Y z)+U log x), uniformly in ell. Multiply total weights and kernel.
(iv) Close pairs |n1-n2|<U log^-Csep, including equality: at most O(U(U/(Y log^Csep)+1)) by progression. Same weighted kernel bound.
Therefore |Z_full-Z_clean| << V log^C x [ U^2/(Y z)+U+U^2/(Y log^Csep)] (with log x in (iii) absorbed in C). For every requested A choose Csep sufficiently large; z dominates any fixed log-power and Y/U power-small, so this is O_A(VU^2/(Y log^A x)). This proves a separate step implicit in frozen text, ONLY restoration of zero-frequency main coefficient, not deletion in original S3' with an actual m-congruence. Expanding A_r=B_r/phi(ell)+d_r and sum_b d_r=0 yields exactly Z_full=M+P. P>=0 by Gram kernel, not cancellation.

## 3. S2 zero coefficient comparison
After removal of (m,s)>1 and restoration of exact product (these actual count estimates remain to audit), ratio [1/(ell r phi(ell s))]/c_ell(r,s)=s phi(ell r)/phi(ell r s)=prod_{p|s,p not|ell r}(1-1/p)^-1. All p>z, number O(log x), hence ratio 1+O(log x/z). No coprimality between r,s required for this identity. Signed coefficients controlled by absolute divisor means.

## 4. E1 algebra and completion
For smooth w on scale U, completion gives (U/M) sum_k hat w(kU/M) S(k,A;M); k=0 Ramanujan bound gcd(A,M) and nonzero k Weil bound sqrt(M)tau(M) sum_{d|(A,M),d|k} sqrt(d). Sum_{k!=0,d|k}(1+|k|U/M)^-2 << M/(Ud) by decreasing integral, for all U/M>0. Thus bound tau(M)^2 sqrt(M)+(U/M)gcd(A,M), uniform even frequency length <1.
At fixed d, Q'=dQ, R=mathcal R, absorb s,n2 sum into q-dependent coefficient bounded x^eps U/Q', and r,h coefficients bounded x^eps/(Q'R). Cauchy over q,n1 with O(Q'U) support gives |E1(d)|^2 << x^eps U^3/(Q'^3 R^2) T (smooth majorant n1, retain n1 coprimalities on expansion). j=hr'-h'r. j=0: O(RH x^eps) tuples by signed nonzero factorization; T contribution Q'RHU. j!=0 Weil square-root: Q'^{3/2}R^3H^2. Ramanujan: for g=gcd(r,r'), r=gu,r'=gv, gcd(u,v)=1,
 gcd(j,rr')=g gcd(hv-h'u,g u v) <=g^2 gcd(h,u)gcd(h',v) <=g^2 gcd(h,r)gcd(h',r').
 gcd(j,qrr')<=gcd(j,q)gcd(j,rr'), and sum_{q~Q'} gcd(j,q) <= O(Q' tau(|j|)) via divisor expansion, no +1. sum_{0<|h|<=H} gcd(h,r)<=2H tau(r) similarly. sum_{r,r'~R} g^2 << R^3 via multiples. Residue coprime to qrr', so gcd unaffected by a. Thus T_Ram<<x^eps U H^2 R. Substitution H<<Q'RU log^5/x yields frozen E1 polynomial exactly. This local check uses actual E1 formula, no new estimate for E2. The power margins in source suffice for E1 conditional on preceding variance reductions; d=x^o(1) is absorbed only within power saving.

## 5. Remaining boundary
Original S3' deletion count with two congruences and exact-product exclusions, S2 actual removal/restoration, smooth-tail/shifted-divisor audit, E2 bare->W4 bookkeeping and zero-difference cost, final parameter checks and .555 sieve realization remain. No unconditional .555 distribution, no new R09 gain, no Lean. Do not credit the corroborative continuous check as fresh closure. No modification to sibling frozen source or shared STATUS in this commit.
