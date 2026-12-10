# 97.1 Spectrum — active-prime CRT decomposition of the actual quartic form

Date 2026-12-10. Parent ab5bb5bcde52d10e6dcb158c487bdf23ed9ca52f. NOT_PROVED. 60% research emphasis (not measured computing time).
Preserve R96/R95 actual common lambda_i, original prime p~H=X^(13/20), nu_H(p), nonzero r, counting ell4 norm, actual retained nonzero determinant and content bands. No change to the original SOURCE, Q/P4, positivity or external-input requirements. Inherit R94 rank-one and R91/R92 extension payments only in their recorded scopes; no independent certification. Do not restart those paid sectors.

## 1. Active denominators, not just a count of distinct denominators

Write a content band as D=GJ, c_{p,r}^D(t) the actual R96 coefficients (including original prefactor). R96 proves sup_t (|c|+|partial_t c|) <<_eps X^(-19/20+eps)/D. Here D is band product, not D_i=d_i n_i. For a product of four possibly different bands D_1,...,D_4 write B=product D_i. Expand the actual quartic expression with signs (+,+,-,-), conjugating the last two coefficients. Its phase is theta=sum_i eps_i r_i/p_i modulo 1. For fixed ordered p_i, let m_p be its multiplicity, and let h_p=sum_{i:p_i=p} eps_i r_i modulo p. Call p active if h_p!=0. Let a be the number of active primes, k the number of distinct primes. By CRT, theta has reduced denominator Q_a=product of active primes, and theta=0 exactly when a=0. A singleton prime is always active because r_i!=0. This is a classification of terms of the actual signed quartic expansion, not a replacement source.

For fixed p_i and prescribed vector (h_p), the number of nonzero row tuples is <=product_p p^(m_p-1) << H^(4-k): choose all but one r in each block, and the remaining r is determined. CRT maps the active residue vectors injectively into h/Q_a with gcd(h,Q_a)=1. Fix also an active subset of the distinct primes. On [X,2X], partial summation with the actual slow t-dependent product yields for each tuple
  |sum_N c_1(t)c_2(t)conj(c_3(t)c_4(t)) e(N theta)|
  <<_eps X^(-19/5+eps)/B * min(X, ||theta||^-1).
At theta=0 use X. The derivative bound follows by the product rule and t=N/X, so the integrated variation is of the same order as the coefficient cap. If restricting to even N instead of all integers, replace theta by 2 theta; all p are odd eventually and multiplication by 2 permutes the CRT residues, so the same estimate holds. No smooth enlargement is required.

For a>=1 the sum of the kernel over possible active residues is O(Q_a log(2Q_a)): use sum_{h=1}^{Q_a-1} Q_a/min(h,Q_a-h), and ignore coprimality only in this positive upper bound. For a=0 there is only the zero residue vector. There are O(H^k) ordered denominator choices for each fixed multiplicity pattern and only finitely many patterns/active subsets. Consequently the absolute value of the contribution, bounded even after taking absolute values of the individual N-sums, is
  a=0: O_eps(X^(-1/5+eps)/B),
  a>=1: O_eps(X^((13/20)(4+a)-19/5+eps)/B).      (97.1)
Explicit exponents a=1,2,3,4 are -11/20, 1/10, 3/4, 7/5 respectively. This pays every exact resonance and every one-active-prime term uniformly, including mixed bands and terms in which a repeated prime is inactive while other primes remain. Summing over the dyadic content bands costs at most logarithms (or use summability of 1/D); in particular all a<=1 contributions are o(1) in the original unnormalized counting quartic expansion. This is NOT an ell4 bound on any row-subsource: these are subsets of the quartic expansion, not linear projections.

For a=2,3,4 the same proof pays the region B>=X^(e_a+eta) for fixed eta>0, where e_a=1/10,3/4,7/5 respectively. In a single band B=D^4, e.g. two-active-prime terms are paid for D>=X^(1/40+eta), much earlier than the complete-band R96 threshold D~X^(7/20). These are sufficient positive upper budgets, not lower bounds on actual error. Rank-one/low-high extension is still inherited rather than proved here.

## 2. Remaining genuinely signed terms and stop

After the above subtraction, the outstanding retained quartic terms have >=2 active primes and insufficient mixed content product. In particular four distinct prime denominators are always all active; their interior budget is still X^(7/5+eps)/B. This count is not a new saving on that core. The exact CRT decomposition is analogous to separating disconnected/connected fourth-moment contributions in moment methods, but it does not establish statistical independence or a cumulant bound. Keep the actual determinant, Lambda/mu, smooth weights and nu_H. No extra optimizations of inactive primes, content cutoffs, exact resonance, or generic absolute CRT counting: stop these now unless needed for the signed core. Next attack: actual signed correlations in the >=2 active blocks, preferably an estimate exploiting common physical determinant constraints in the four-active-prime block. Do not use random coefficient assumptions.

NEW_ACTUAL_QUARTIC_ACTIVE_PRIME_BUDGET=1; PAID_ZERO_AND_ONE_ACTIVE_PRIME_TERMS=1 (quartic contributions only); NEW_FULL_ORIGINAL_NORM_CLOSED=0. Original strong Goldbach NOT_PROVED.
