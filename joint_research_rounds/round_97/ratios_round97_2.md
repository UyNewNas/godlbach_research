# 97.2 Ratios — exact reciprocal marked transfer and weighted reference cancellation

Date 2026-12-10. Parent ab5bb5bcde52d10e6dcb158c487bdf23ed9ca52f. NOT_PROVED. 40% research emphasis (not measured computing time).
Retain R96 actual unselected C=Arq<=N^.45, original labels/masks/core intervals, W(C,b), M_C,M,T_N, full Mobius, fixed even N and original ABS,V^-,T4^sep,D_pi(F) and fixed selectors. No new regularity of w,chi or provenance claimed. R96 definitions L,t,delta,y,u,ell,Y1,J1, R1, U_C,V_C^* are unchanged. In particular M<=sum M_C^full<<T_N ell.

## 1. Remove the R96 O(M/sqrt(ell)) mark replacement error exactly

For squarefree b with R1(b)>0, mu(b)=-sum_{s in J1,s|b} mu(b/s)/R1(b). On the actual mark support b=sa, s not dividing a, R1(b)=1+R1(a). Put q(a)=1/(1+R1(a)), E_C^0=sum_{b:R1(b)=0} mu(b)W(C,b). Then the exact identity (all original masks are inside W)
  S_C=E_C^0 - sum_a mu(a) q(a) U_C(a).                (97.2)
This is an inverse-multiplicity correction, not an average replacement, and avoids the R96 O(M/sqrt(ell)) error at its source. The method is the exact Ramare extraction; external article abstract https://ems.press/journals/jems/articles/4411198 was retrieved, not used as a theorem for fixed N.

We pay E_C^0 on the explicit original R96 scale T_N. Upper bound its absolute value by the enlarged rough prime-log support times f_delta(C) (nonnegative, dropping squarefree/coprimality and f_delta(b)<=1). Use the R95 factorial AP main terms and Bonferroni truncations for prod_{s|b,s in J1}(1-1), with k a neighboring even/odd integer to 20ell. For a fixed C the model product is prod_{s in J1,s not dividing C}(1-1/(s-1))<=exp(-B_C)<<ell^2 exp(-ell), since B_C=ell-2log ell+O(1). Truncation errors <=B_C^(k+1)/(k+1)! = exp(-c ell) with c>1. The relative fundamental-lemma error amplified by exp(B_C) is exp(-u/40+O(ell)); the aggregated endpoint BV error is O_A(N L^-A) by the identical R95 product-length and divisor-weight budget (max h<=Y1^(k+1)=N^o(1), moduli below N^.49). No new BV level. Thus
  sum_C |E_C^0| << M (ell^2 exp(-ell)+exp(-c ell)+exp(-u/40+O(ell))) + O_A(N L^-A)
                     = o(T_N).                       (97.3)
All estimates are summed over labels, not pointwise BV claims. This is a nonnegative upper bound; no need to restore dropped masks for it.

## 2. Weighted unreflected reference with full Mobius

R96 proved cancellation of the unweighted V_C^* by a uniform central-length rough Mertens bound. We need the actual reciprocal q, not replace it by 1/ell. For each C,s in that baseline, let Z~N/(Cs), E include primes <=y and divisors of CsN. The interval restrictions remain the original exact induced intervals. Use q(a)=integral_0^1 z^R1(a) dz. Uniformly 0<=z<=1, expand z^R as prod_{p in J1,p|a}(1-(1-z)). Truncate the Taylor expansion at k=ceil(20ell). The absolute remainder <=binom(R,k+1), by the real product derivative bound (all factors in [0,1] during interpolation). This step does not estimate the actual reflected prime profile.

For each squarefree mark divisor d of order <=k, coprime to E, mu(a)1_{d|a}=mu(d)mu(a/d)1_{gcd(a/d,d)=1} on the rough domain, with exclusion E enlarged by primes of d. (In this notation coprime to E means no prime factor belonging to E.) Since d<=Y1^k=N^o(1), the endpoints for a/d are comparable to Z/d>=N^.54 eventually: C<=N^.45 and s*d=N^o(1). R96's rough Mertens proof applies uniformly to this enlarged E: extra primes >y divide CsNd, still an integer of size N^O(1), so their Rankin-product cost is unchanged. For an arbitrary interval inside the comparable range use the difference of endpoints, yielding O((Z/d)L^-11/10), not a short-interval relative bound. Sum absolute coefficients <=sum_d 1/d <=exp(sum_{p in J1}1/p)=exp(O(ell))=L^o(1). Thus the main truncated signed contribution per C,s is O(Z L^-11/10+o(1)), uniformly z.

For the remainder, use the positive upper count of rough multiples of each mark divisor d of order k+1. The rough fundamental lemma for integers at level N^1/40, after rescaling by d, yields <=O((Z/d)V_rough(y))+O(N^1/40) for each d; dropping squarefree and extra coprime constraints only increases the count. Length Z/d remains >=N^.54. The harmonic elementary symmetric sum is <=(ell+O(1))^(k+1)/(k+1)! = exp(-c' ell) with c'>1. The number of d is N^o(1), as is the number of marks s per C. Even after summing O(N^.45) labels (multiplicity <=2) and the original v_{C,s}<<L^O(1), additive sieve errors are O(N^(.475+o(1)))=o(T_N). The full-interval positive envelope from R96 gives sum_{C,s} v_{C,s} Z V_rough(y)<< T_N ell^2. Therefore summing all errors and integrating z (uniform bounds) gives
  sum_C |sum_a mu(a) q(a) V_C^*(a)|
     << T_N ell^2 [L^(-1/10+o(1)) + exp(-c' ell)] + o(T_N)
      = o(T_N).                                      (97.4)
The conversion of L^-11/10 to L^-1/10 uses 1/V_rough(y)<<log y<=L. Full original Mobius sign retained; no parity theorem for actual reflected primes used.

## 3. Exact remaining discrepancy on the explicit scale

Combining (97.2)-(97.4),
  sum_C |S_C| <= sum_C |sum_a mu(a) q(a) (U_C(a)-V_C^*(a))| + o(T_N).   (97.5)
The previous mark replacement loss is genuinely gone, even if M is comparable to T_N ell. The signed discrepancy remains unproved. One sufficient condition is weighted variance control: define E_w=sum_{C,a:V_C^*>0} q(a)(U_C(a)-V_C^*(a))^2/V_C^*(a), P_w=sum q(a)V_C^*(a). Cauchy gives discrepancy <=sqrt(P_w E_w). Without any concentration claim P_w<=sum V_C^*=O(ell M)+O_A(NL^-A) by R96, hence P_w<=O(T_N ell^2). E_w=o(T_N/ell^2) would suffice, but is not proved or asserted necessary. The support of U is contained in the positive reference support. No use of a first-moment matching claim as a variance estimate. All results remain on the unselected R96 subfamily; original fixed w,chi, ABS,V^-,T4 and stronger rates stay open.

STOP more marginal mark concentration/reciprocal extraction refinements, fixed residue tests and generic covariance criteria. Next attack actual signed reflected prime-profile discrepancy (97.5) or original ABS/selector-specific input directly. The exact inverse-multiplicity correction is an incidence-weighting technique, not a proof of parity cancellation on actual prime support.
NEW_EXACT_RECIPROCAL_MARK_TRANSFER=1; NEW_ZERO_MARK_ERROR_ON_T_SCALE=1; NEW_WEIGHTED_UNREFLECTED_PARITY_ON_T_SCALE=1; NEW_FULL_ACTUAL_PARITY_CLOSED=0; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0. Strong Goldbach NOT_PROVED.
