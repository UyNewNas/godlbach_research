# 98.2 Ratios — actual separated-mark pair consumer, with close pairs paid

Date 2026-12-10. Parent 81a31f513947d6a04cdc92c8baf87adc60ad8d84. NOT_PROVED. 40% research emphasis, not measured compute. Keep fixed sufficiently large even N, original R28–29/R36/R53–97 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, histories, ABS,V^-,T4^sep,D_pi(F)=o(lambda_N) and all stronger rates unchanged. Work only on the actual unselected R89/R96/R97 subfamily C=Arq<=N^9/20, at most two labels per C, actual W(C,b), mark set J1, q(a)=1/(1+R1(a)), U_C,V_C^*, M,T_N as R97. No extra selector regularity or provenance assumed. Inherit (97.5) in its recorded scope.

## 1. Explicit mark-pair decomposition in the true discrepancy

For s in J1 let W_s(C,a)=W(C,sa) (zero unless all original conditions including the mark hold), and let V_s(C,a)=v_(C,s) L_(C,s)(a) be the actual R96 reference contribution. Put e_s=W_s-V_s. Then U_C-V_C^*=sum_s e_s exactly. Break s into dyadic bands S<=s<2S, with original marks/coprimality restrictions kept. Each nonempty band satisfies S>=y/2 and S<=Y1; support in positive a<=O(A_CS), A_CS=N/(CS). On this domain |e_s|<< L^K0 for an absolute fixed K0 (W<=log N and R96 reference v<<L^O(1)). This includes actual W and V supports separately, not a new smoothed mask.

Define
    F_CS = sum_a sum_(s,s' in band, |s-s'|>sqrt(S)) e_s(C,a) e_s'(C,a)
with ordered pairs. By Cauchy using |mu(a)q(a)|<=1,
    |sum_a mu(a) q(a) sum_(s in band)e_s(C,a)|²
      << A_CS * sum_a (sum_s e_s(C,a))².
The diagonal and ALL close pairs |s-s'|<=sqrt(S) have absolute contribution <=O(A_CS S^(3/2) L^(2K0)): at most O(S(1+sqrt(S))) ordered integer pairs, each supported on O(A_CS) a. Drop primality only in this positive upper estimate. A_CS>=N^(.55-o(1)) so additive endpoint counts absorbed. Consequently the actual signed discrepancy is bounded by
    sum_C |sum_a mu(a)q(a)(U_C(a)-V_C^*(a))|
    << sum_(C,S) sqrt(A_CS [F_CS]_+) 
         + O(L^K0 sum_(C,S) (N/C) S^(-1/4)),
where [x]_+=max(x,0). The latter sum is O(N L^(K0+2) y^(-1/4))=o(T_N), because sum_C 1/C<=O(L) including original label multiplicity, O(L) dyadic bands, and log y/log L -> infinity (R89 definitions). This pays the diagonal and close-pair cost in this Cauchy consumer on the explicit T_N scale, even without using actual sign cancellation. It is not closure of the full signed discrepancy or a claim that all pair terms are individually positive. Thus in combination with R97
    sum_C |S_C| << sum_(C,S) sqrt(A_CS [F_CS]_+) + o(T_N).       (98.3)
A sufficient remaining estimate is that the displayed far-pair consumer is o(T_N). This is potentially stronger than the original signed condition, not an equivalent reformulation: Cauchy has removed the Mobius sign and could introduce a new obstacle. If this far-pair route cannot achieve its required scale, return to the direct signed (97.5). No arbitrary change of T_N or original ABS scale.

## 2. Actual two-form local covariance identity and missing distribution

For distinct marks s,s', the two actual prime forms N-Csa, N-Cs'a are distinct since a>0. Expanding e_s e_s' keeps their joint prime indicator, the two prime/reference cross terms, and the reference-reference term. At a prime l not dividing CNss', l>2, if a is restricted to nonzero residues (as for l<=y), the individual local survival probability for either form is (l-2)/(l-1). The joint survival probability is (l-3+1_(s=s' mod l))/(l-1), since the excluded nonzero roots coincide exactly when s=s' mod l. Subtracting the product of the two local probabilities gives exactly
    1_(s=s' mod l)/(l-1) - 1/(l-1)^2.                (98.4)
Averaging over all ordered pairs of nonzero s,s' residues modulo l cancels this local covariance exactly (uniform residue model only). At l|C or l|N, when the original unit constraints make both forms automatically nonzero, there is no corresponding root exclusion; l=2 is covered by N even. This is an exact finite local computation, not an assertion that actual marks or actual reflected primes obey that product model. For growing products of l, actual s and s' are primes with C,a-dependent support. The surviving far-pair term needs genuine distribution of the joint prime forms and mixed reference products; a one-prime BV estimate or a local product calculation alone cannot bound it. In particular taking independent model residues and then multiplying over all primes would not prove (98.3). No generic covariance assumption admitted.

Literature retrieved: https://academic.oup.com/qjmath/article/73/2/729/6446139 (shifted-prime Mobius cancellation with averaging), https://doi.org/10.1007/s00222-026-01408-6 (higher uniformity in almost all short intervals), https://arxiv.org/abs/2610.09567 (abstract claims all-interval Gowers uniformity at length X^(3/5+eps)). No transfer to the present fixed even N, varying large slopes Cs,Cs', and all original masks verified. At natural a length N/(CS)>=N^(.55-o(1)), an almost-all-interval result or a length threshold alone is not a theorem on these affine prime forms. No new external theorem used and no PDF analyzed. Cross-domain technique is covariance separation with short-range interactions paid explicitly, keeping the actual far interactions rather than assuming independence.

STOP further close-pair thresholds or local residue optimizations. Next attack actual long-range two-form covariance only if its cost in (98.3) is demonstrably admissible, otherwise direct signed fixed-N (97.5) using the actual Mobius factor and original selectors. Original ABS,V^-,T4^sep,signed energy remain open. NEW_ACTUAL_CLOSE_MARK_PAIR_COST_PAID=1 (in this Cauchy consumer only); NEW_LOCAL_COVARIANCE_IDENTITY=1; NEW_FULL_ACTUAL_PARITY_CLOSED=0; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0. Strong Goldbach NOT_PROVED.
