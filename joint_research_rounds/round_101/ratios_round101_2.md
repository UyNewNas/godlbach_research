# 101.2 Ratios — genuine Vaughan Type-II residual after transferred Type-I deletion

Date 2026-12-10. Parent d4c635c1f2cf3c8d7cacce0152b1f8f055cea4fd. NOT_PROVED. 40% research emphasis, not measured compute. Fixed sufficiently large even N, original R28–29/R36/R53–100 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories,ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), stronger rates unchanged. Work on actual unselected C=Arq<=N^9/20 family with multiplicity <=2, original S_C and T_N, R100 transferred source S_C^+=f_delta(C) sum_(b in actual interval,(b,N)=1) mu(b) F^+(b) Lambda(N-Cb), F^+(b)=sum_(e|b,e<=N^1/40) lambda_e^+, |lambda_e^+|<=1. Read R100; inherit sum_C|S_C-S_C^+|=o(T_N) in its recorded scope. This alternative does not require R97 mark extraction.

## 1. Exact Vaughan identity and both Type-I costs

Let U=V=floor(N^1/10), use Dirichlet convolution *, 1 constant one, log(n), and truncated functions mu_<=U, Lambda_<=V with complementary > thresholds. Exact identity
    Lambda = mu_<=U * log - mu_<=U * Lambda_<=V * 1
             + Lambda_<=V + mu_>U * Lambda_>V * 1.
It follows by log=Lambda*1 and mu*1=epsilon. For P=N-Cb~N the third summand is zero. First summand is sum_(d|P,d<=U) mu(d) log(P/d). Second is sum_(d|P,d<=UV) gamma_d, gamma_d=sum_(i j=d,i<=U,j<=V) mu(i) Lambda(j), so |gamma_d|<=sum_(j|d)Lambda(j)=log d. Both d ranges lie <=N^1/5. R100 proof of Type I applies to both, not only its original -mu(d)log d weight: it bounded the absolute sum over d of the reduced AP mu errors with any O(L) coefficients. For the first summand split log(P/d)=log P-log d. The log P factor on each actual central interval is smooth monotone, bounded by L and total variation O(1); after substituting b=e v m in the coprimality convolution it is the SAME function of m for all d at fixed C,e,v. Partial summation with summed BV bounds at common endpoints (or integrate the uniform-in-endpoint summed estimate) costs O(L), absorbed by arbitrary log savings. Endpoints are comparable to N/(Cev) since b is central. Large v tail uses the same divisor cap L tau(P) as R100, since the absolute d coefficient is <=L in each term. No requirement of BV for a d-dependent arbitrary smooth mask. Thus sum_C absolute contributions of the first two Vaughan terms is o(T_N), with all actual transferred weights.

The remaining exact Type-II coefficient is
    beta(k)=sum_(l|k,l>V) Lambda(l),  0<=beta(k)<=log k,
    beta(k)=0 for k<=V.
Consequently
    sum_C |S_C| =
    sum_C | f_delta(C) sum_(b,d,k: Cb+dk=N, b in actual interval,
                (b,N)=1,d>U,k>V) mu(b) F^+(b) mu(d) beta(k) | + o(T_N).    (101.3)
Both reflected factors are now genuinely polynomial-long, since dk~N and each >N^.1 (and <=O(N^.9)). This is stronger structurally than the R100 single long-divisor tail, which permitted complementary factor 1. No prime condition dropped without the previously paid transfer; composite contributions in the convolution are intentional. No Type-II cancellation asserted yet. The equality of sums of absolute fibers follows from reverse triangle inequality, not a cancellation between C labels.

## 2. Explicit determinant family, preserving all congruences

Expand F^+(b) with b=e n, mu(b)=mu(e)mu(n)1_(n,e)=1, exactly. The equation becomes
    C e n + d k = N,
    (n,eN)=1, e<=N^1/40, d,k>N^.1.
All C,e,n are coprime to N; the equation forces (d k,C e)=1, (d k,n)=1 and (d k,N)=1. Conversely these restrictions are consequences on the original support, not replacements for the equation. For fixed C,e,k solve n in one reduced residue modulo k, write n=n0+k j and d=d0-Ce j with d0=(N-Ce n0)/k. The two actual Mobius arguments are affine in j, with determinant k d0+Ce n0=N (up to sign convention). The length of j is O(1+N/(C e k)); for k>=N/(Ce) it can be O(1). Hence a theorem about fixed affine forms with a fixed nonzero determinant, or fixed-shift Chowla, is not a uniform estimate here. For the balanced k~N^.5 and C near N^.45 it is at most N^(.05) even before e. The coefficients, determinant N and endpoint vary. No pointwise fixed-k Mobius cancellation claimed. Need actual joint average over k,d,n and the absolute C-fibers at scale o(T_N).

## 3. Recent cross-domain graph expansion input: verify scope rather than assume transfer

Read Jared Duker Lichtman, Improved bounds for the binary Chowla conjecture, arXiv:2611.28392, 20 Nov 2026, rendered HTML Theorems 1.1–1.2 and Proposition 7.1/Corollary 7.2. They report log savings for fixed-shift binary Mobius and p+2, and a typical-factor Type-II estimate with mu(mn+1) (or mn-1), not mu(N-Ce n) with growing Ce,N. The technique combines graph expansion, exact prime-interval patterns and determinant bilinear forms. Also read the December 5 updated community page https://mathcommunity.github.io/oai-math-revised/papers/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/ : its summary and reported Lean comparator concern fixed nonproportional affine forms, not growing coefficients; its notes explicitly distinguish comparator from independent semantic review. Retrieved Lichtman–Teravainen https://academic.oup.com/qjmath/article/73/2/729/6446139 and Matomaki–Radziwill–Tao https://arxiv.org/abs/1503.05121 abstracts, which average shifts, not this fixed N. No PDF analyzed, no theorem from these recent papers admitted to (101.3).

Graph/operator route to investigate next: the fixed product-difference family Ce n+dk=N, with signed mu(n)mu(d), actual beta(k), and label-dependent intervals; use divisor-graph expansion only if uniform in growing coefficients and the absolute fiber scale is established. No assertion that the determinant method for shift 1 transfers by replacing 1 with N. STOP changing Type-I thresholds or only reindexing complementary factors. A true signed Type-II estimate for (101.3), or original direct (97.5)/ABS input, is required. Original fixed w,chi selectors and ABS,V^-,T4^sep,signed energy remain open. NEW_ACTUAL_VAUGHAN_TYPE_II_RESIDUAL=1; NEW_BOTH_REFLECTED_FACTORS_POLYNOMIAL=1; NEW_TYPE_II_CANCELLATION=0; NEW_FULL_ACTUAL_PARITY_CLOSED=0; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0. Strong Goldbach NOT_PROVED.
