# Round 81 — genuine dk-balanced physical convolution cap and two-polynomial-factor Ratios support

Date 2026-12-10. Parent 53acbd47fb0a9bf386e785a405553484c3ebcc12. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis (not metered compute). Preserve original arithmetic goals, R45–80 stops and R37.3–37.5 frozen restart conditions. Standalone report with separate routes; no prior files/index changed. New actual pointwise arithmetic estimate and double-limit support deletion; no full counting fourth-norm or ABS closure.

## 81.1 Spectrum — a genuine uniform absolute convolution bound exploiting the original balanced dk factors

### Original source, target, and scope

Retain R32/R41/R42/R55–80 original complete canonical physical lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, all fixed smooth positive-scale compact windows, p~H=X^13/20, t=N/X. Original nu_H(p)<<1/H, nonnegative, no prime renormalization. U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z=sum c_pr(N/X)e(Nr/p). Original Q/P4 separate; historical SOURCE, final positivity and external inputs OPEN. Counting fourth norm over X<=N<=2X remains original goal. Read R80, R61, R62, R66, R67, R54 and R79 directly. Prior payments retained only within proved scopes.

R80 flat-spectrum reflection countermodel had exact convolution peak D(N0) of order X log X. R61 only used a generic divisor envelope X^(1+eps) for the full physical coincidence source, insufficient to exclude an O(1) pointwise normalized coincidence. Here derive an actual better bound by using the original dk grouping (not dn grouping), both real factor windows, actual Lambda support, and a lattice count. We do not construct another generic countermodel.

### 1. Balanced grouping and weighted divisibility

Write A=X^1/2, a=dk~A (fixed constants may differ between sides), n~A. Use the positive weight
    w_i(a)=sum_(dk=a,d~T_i,k~K_i) Lambda(d)
with windows replaced by their fixed containing intervals only for an upper bound. The original signed weights and windows remain in D. Chebyshev sum_{d~T}Lambda(d)<<T gives sum_a w_i(a)<<T_i K_i<<A. Also w_i(a)<=sum_{d|a}Lambda(d)=log a<<L=log X. These include all actual prime powers in Lambda, not just primes.

For each integer g>=1 define W_i(g)=sum_(g|a)w_i(a). For 1<=g<=X^1/10, count k divisible by g/gcd(d,g) for each d:
    W_i(g) << (K_i/g) sum_(d~T_i) Lambda(d) gcd(d,g) + sum_(d~T_i)Lambda(d).
Use gcd(d,g)=sum_(h|d,h|g) phi(h). The h=1 term is O(T_i). For h>1 only prime powers h=l^e can occur with Lambda(d)>0. At fixed base prime l, the number of powers d=l^j in the fixed containing interval d~T_i is bounded by an absolute constant depending only on window ratios (l>=2). Therefore
    sum_(d~T_i) Lambda(d) gcd(d,g)
       << T_i + sum_(h|g,h>1, h prime power) phi(h) log l
       << T_i + g log(2g) << T_i.
Last step uses sum_(h|g)phi(h)=g and g<=X^.1 <<T_i. Since g<<K_i, the additive T_i error is also absorbed. Thus
    W_i(g)<< A/g   (g<=X^1/10).                    (81.1.1)
For g>X^1/10 use w_i(a)<<L and a<=C A, hence W_i(g)<< A L/g on the nonempty domain g<=C A; otherwise zero. No prime distribution in arithmetic progressions invoked. This is a weighted divisibility count for actual dk factors, not an asserted uniform prime density at variable g.

### 2. Uniform actual joint additive convolution cap

Let D(j;t)=sum_(m1+m2=j) lambda_1(m1;t)lambda_2(m2;t), j positive and <=C'X. Also allow an arbitrary fixed bounded selector of the six original factors (possibly depending on an original p) for this POINTWISE absolute estimate; all derivative bounds require selector independent of t. The constants include the selector sup cap and fixed window/derivative bounds. Write a_i=d_i k_i. For fixed a_1,a_2 let g=gcd(a_1,a_2). The equation a_1 n_1+a_2 n_2=j has no solutions unless g|j. If it does, all solutions lie on a line with primitive step (a_2/g,-a_1/g). Each n_i interval has length O(A), and max(a_1,a_2)>>A, so number of solutions is O(1+g). Dropping |mu|<=1 and bounded smooth weights only in a nonnegative majorant (including product-rule derivative) gives
    |D(j;t)|+|partial_t D(j;t)|
       << sum_(a1,a2) w1(a1)w2(a2) 1_(g|j)(1+g)
       << A² + sum_(g|j) g W_1(g)W_2(g).
The second inequality uses only an overcount of exact gcd=g by divisibility of both a_i, so valid with arbitrary above bounded selectors. For g<=X^.1 use (81.1.1). For larger g use trivial W_i(g)<<A L/g and standard tau(j)<<_eps X^eps:
    sum_(g|j,g>X^.1) g W1(g)W2(g)
       << X L² sum_(g|j,g>X^.1)1/g
       << X^(9/10+eps)L²=o(X).
Hence uniformly on j,t
    |D(j;t)|+|partial_t D(j;t)| << X sigma_{-1}(j)
                                    << X log log X. (81.1.2)
Here sigma_{-1}(j)=sum_(g|j)1/g>=1. The last classical estimate follows, for example, from sigma_{-1}(j)<=prod_(l|j)(1-1/l)^-1: primes l<=log X have product O(log log X) by Mertens, and primes l>log X dividing j are at most O(log X/log log X), whose product is O(1). All fixed j<=C'X, including j=1, are covered for sufficiently large X. No bound on |mu| is interpreted as signed cancellation. This proof exploits the actual joint divisor structure and real Lambda average. It is not a theorem for arbitrary bounded common input sequences.

### 3. Actual exact physical equality pointwise paid, but not its counting fourth norm

For complete original rows at every p, orthogonality gives the R61 identity
    Z(N)=sum_p nu_H(p)/N *
       [sum_(j congruent N mod p)D(j;N/X)-(1/p)sum_j D(j;N/X)].
Separate the exact j=N term with coefficient sum_p nu_H(p)/N, leaving the original centering entirely in the complement. By Chebyshev prime count and original weight cap, sum_p |nu_H(p)|<<1/L. Therefore
    sup_(X<=N<=2X)|Z_exact(N)|
      << (log log X)/L=o(1).                      (81.1.3)
This also bounds the exact-equality contribution in any actual p-dependent fixed six-factor physical mask when all nonzero r at each p are kept, because (81.1.2) applies separately with uniform constants. It does not treat a partial Fourier row selection S as complete orthogonality, or claim a physical exact-equality identity for R79's projected vector.

R80's single exact-coincidence mechanism alone can no longer produce a nonvanishing pointwise peak in the real source. But nonzero j-N shifts may align, and counting fourth norm requires much more than o(1) sup. From this proof alone the counting fourth upper bound is O(X (log log X)^4/L^4), not o(1); no complete exact-diagonal deletion or independent norm payment claimed. R61/R62's previous mixed-class payments remain in their original ledger, not repeated. We have proved a new actual cross-source absolute convolution envelope and pointwise result, not real signed cancellation. NEW_ACTUAL_FULL_NORM_SECTORS=0.

### 4. Attempt at genuine signed nonzero-shift input

When a_i are fixed, n_1=n_10+(a_2/g)h and n_2=n_20-(a_1/g)h. In the dominant small-gcd range h has only O(1+g) possible values, often O(1); neither Davenport on an unrestricted n interval nor ordinary long-interval Chowla cancellation can be applied to each such line. Summing a_i jointly might give a dispersion or trace-function estimate but the actual coefficients w_i would then be signed Lambda mu with coupled smooth windows; one cannot use the positive w_i majorant for a cancellation estimate. For nonexact shifts j=N+lp there is also an actual moving-prime-modulus correlation. Literature search this round returned Kowalski–Michel–Sawin, Bilinear forms with Kloosterman sums and applications, https://annals.math.princeton.edu/2017/186-2/p02 (publisher abstract on bilinear hyper-Kloosterman), and Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums, https://link.springer.com/article/10.1007/s00039-026-00746-0 (web excerpt on Type-II bounds). Neither checked excerpt supplies the required true two-source shifted correlation with the six actual factor variables and original prime weights. No external bilinear theorem admitted, no full PDF analyzed. The lattice counting technique is exact finite geometry with actual von Mangoldt mean. STOP: do not optimize the g split or positive convolution log cap further. Need signed correlation of nonexact shifts and/or full exact-diagonal counting norm, or original dense four-distinct consumer/historical SOURCE binding.

## 81.2 Ratios — a genuine double-limit two-long-factor reduction of actual label support

### 1. Original source and already paid reference envelope

Fixed each sufficiently large even N; preserve R28–29/R36/R53–80 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, original actual histories and full masks. Original ABS G_bad=o(Z_N/ell²), original signed energy D_pi(F)=o(lambda_N), original V^-, T4^sep and all stronger rate obligations unchanged. Read R36, R29, R72 and R79 directly. Write L=log N, t=16 log L, delta=t/L, y=exp(v/delta), v=4 log t, u=L/log y, ell=log u. Distinguish original rho_c from reference rough measure
    R_N(d)=(1/u) mu²(d) f_delta(d)/d
         *1_(P^-(d)>y,(d,N)=1,d<=N^2/3).
Use R72 reference cumulative bound
    sum_(d<=V) R_N(d)<< 1/u + (log V)/L  (1<=V<=N^2/3).
The measure includes d=1 and has total O(1), not necessarily 1. On original good histories pi(x)>=Q_hist(x)/2, actual selected-label density H_x(d) satisfies 0<=H_x(d)<=C R_N(d), with F(x)=-sum_d mu(d)H_x(d). Here m=A_x d q0 with q0 an actual selected prime, d the label-free rough squarefree cofactor; H includes all original selector weights. Original good-history complement has o(lambda_N) edge incidence by R29/R65/R67. No change to the actual q0, reflected prime, or conditional density.

Earlier R71 and R78 paid small core and boundary mass. For a bilinear arithmetic attack one needs TWO polynomial-length factors of the same retained rough cofactor d, not merely d>N^eps (which can be essentially one large prime). We now prove this actual structural deletion in the original weighted errors, not an independence or separability assertion.

### 2. Two-long-factor reference support lemma

Fix 0<eps<1/12. Let E_eps be rough squarefree d on the above reference support admitting no factorization d=b1 b2 with b1,b2>=N^eps. For d<=N^(4eps), cumulative bound gives R_N-mass O(eps+1/u).

If d>N^(4eps) and all prime factors are <N^eps, greedily multiply distinct primes until reaching N^eps. The resulting b1 is in [N^eps,N^(2eps)), and b2=d/b1>N^(2eps), contradiction. Thus any remaining d in E_eps has a prime q>=N^eps. Its complementary b=d/q must be <N^eps (otherwise it is an allowed split), so q>N^(3eps). By squarefree multiplicativity, R_N(qb)=R_N(b) f_delta(q)/q whenever qb is in the original support and (q,b)=1. In a positive upper bound drop these last joint restrictions:
    sum_(d in E_eps,d>N^(4eps)) R_N(d)
       <= sum_(b<N^eps) R_N(b) *
                 sum_(N^(3eps)<q<=N^(2/3), q prime) 1/q
       << (eps+1/u)(1+log(1/eps)).
Use prime Mertens for fixed eps then N->infinity; constants uniform in eps for the stated limsup since prime Mertens has bounded absolute error and the cumulative bound constant is fixed. Thus
    limsup_(N->infty) sum_(d in E_eps) R_N(d)
                         << eps (1+log(1/eps)).   (81.2.1)
A fixed positive eps gives only this small constant, not an o(1) assertion. We will take a double limit; no unjustified power-size uniform threshold. No use of a conjectural distribution of largest prime factors. For every retained d choose its least divisor b1>=N^eps with d/b1>=N^eps, and b2=d/b1. This deterministic choice is exact, preserves multiplicity (one pair per d), and satisfies b_i<=N^(2/3-eps). Both rough and squarefree and coprime by original d conditions; mu(d)=mu(b1)mu(b2). It introduces a coupled selector for the chosen factorization, not independent arbitrary factors. No prime conditions replaced.

### 3. Actual signed energy error at original scale

Set F_eps(x)=-sum_(d not in E_eps) mu(d) H_x(d), including zero-probability states coordinated as before. On good states
    |F(x)-F_eps(x)| <= C sum_(d in E_eps) R_N(d).
Both actual regressions bounded by 1. The bad-state edge incidence is o(lambda_N). Thus from the square contrast Lipschitz bound |u²-v²|<=4|u-v| for u,v in [-2,2], and total edge weight O(lambda_N),
    limsup_N |D_pi(F)-D_pi(F_eps)|/lambda_N
                                  << eps(1+log(1/eps)). (81.2.2)
This also applies to the R80 exact bounded-refresh paired-history contrast by its marginal actual pi and bounded costs; no independent arithmetic coupling is asserted. Therefore to prove original energy small it is sufficient to prove the real retained bilinear support energy small for a sequence of fixed eps decreasing to zero, then take eps down. The exact signed regression on retained support is a sum over the deterministic factorization pairs of mu(b1)mu(b2) H_x(b1 b2), where H retains actual q0 and true reflected prime N-A_x b1 b2 q0 and every original mask. H is NOT established separable or regular on these two variables. This result allows a genuine two-long-variable attack without silently deleting prime-dominated cofactors.

### 4. Actual ABS-scale support error with original weights

For each original core c=A d split off full small history part A (primes<=y) and its rough part d. R36 actual reference envelope gives
    m_c/Z_N << (1/t) [f_delta(A) R_sing(A)/A]
                       [f_delta(d) R_sing(d)/d],
where R_sing(a)=prod_(p|a,p>2)(p-1)/(p-2), and R_sing(d)=O(1) on rough support. The sum of all small-part weights is C_y<<delta log y=t/u by R72. Therefore summing over c with d in E_eps (positive overcount of c cutoff) gives
    limsup_N (1/Z_N)sum_(c:d in E_eps)m_c
                   << eps(1+log(1/eps)).
To insert 1/J_c use R74's original reference lower-mark tail: with original shorter mark band count R(c), B~ell/2, mass sum_{R<B/2}m_c/Z_N<<exp(-c0 B), and on complement J_c>>ell². Thus
    limsup_N (ell²/Z_N) sum_(c:d in E_eps) m_c/J_c
                         << eps(1+log(1/eps)).     (81.2.3)
Original selected nu(c)=A_c^kappa/J_c <= C_E m_c/J_c; hence this is a real ABS bad-mass deletion at the original scale, including its intersection with any original bad set. For V^- use R36 sigma_c~ell, B_c>=0 and rho_c<=1: each omitted term <=C ell² m_c/J_c, so normalized omitted cost relative to Z_N has the same limsup bound. This is a double-limit domain reduction, not a proof of full ABS/V^- or the stronger o(Z_N/t) rates. No change to original core cutoff or supply B_c on retained cores.

### 5. Remaining arithmetic and stop

For the retained true label tuples the two variables b1,b2 have polynomial lengths, but neither the prime q0 nor the reflected prime may be discarded in a signed estimate. The deterministic divisor selector and the original w_N,chi_N need not be separable or smooth. An actual Type-II estimate would need to pay this coupled kernel at fixed N and preserve these masks. The R79 parity-specific unselected supply remains distinct and open. Literature search returned Large prime factors of well-distributed sequences, https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/large-prime-factors-of-welldistributed-sequences/270043D7BAB4CDA2A601A061FB482AA0 (web snippet on intermediate-size factors, not a theorem for the present selected two-prime support). Also reviewed search results on largest prime factors of shifted primes; those fixed-shift distribution statements do not justify the retained signed fixed growing center. No new external theorem admitted in Ratios. The proof is direct multiplicative factor counting with the inherited real upper envelope and original edge/ABS budgets. No more optimizing factor cutoffs or reference measures. Reopen on a genuine bilinear signed estimate on these retained variables, original bad-core coverage, or actual lower-deficit supply. NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0.

## Frozen routes unchanged

Read authoritative ../round_37/stopping_signals_round37_3_5.json directly.
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Cancelled old 37–50 not inherited. No route restarted.

## Executed finite diagnostics

19500 integer lattice-line count tests, 600 weighted dk divisibility identities (floating log weights; tolerance 1e-7), 14993 squarefree rough factorization dichotomy tests, including 9119 successful splits (subset, not additional independent tests). All passed. These are supporting finite identities, not asymptotic proof certification. Reproduce in Node:

    let grid=0,div=0,split=0,bijection=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const factors=n=>{let out=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0){n/=p;k++;}out.push([p,k]);}if(n>1)out.push([n,1]);return out;};
    for(let A of [20,30,40,60])for(let a=1;a<=A;a++)for(let b=1;b<=A;b++)
      for(let j of [A*A,A*A+1,2*A*A-1]){
        let g=gcd(a,b),count=0;
        for(let n=A;n<2*A;n++){let u=j-a*n;if(u%b===0&&u/b>=A&&u/b<2*A)count++;}
        if(count>(j%g===0?1+Math.floor(A*g/Math.max(a,b)):0))throw Error("lattice");grid++;
      }
    for(let D of [16,25,40,60])for(let K of [30,60,90]){
      let w=Array(2*D*2*K+1).fill(0);
      for(let d=D;d<2*D;d++){let fs=factors(d);if(fs.length!==1)continue;for(let k=K;k<2*K;k++)w[d*k]+=Math.log(fs[0][0]);}
      for(let g=1;g<=50;g++){let lhs=0,rhs=0;for(let a=g;a<w.length;a+=g)lhs+=w[a];
        for(let d=D;d<2*D;d++){let fs=factors(d);if(fs.length!==1)continue;let h=g/gcd(d,g);rhs+=Math.log(fs[0][0])*(Math.floor((2*K-1)/h)-Math.floor((K-1)/h));}
        if(Math.abs(lhs-rhs)>1e-7)throw Error("multiple sum");div++;
      }
    }
    for(let d=1;d<=20000;d++){
      let fs=factors(d);if(fs.some(([p,k])=>k>1||p<=3))continue;
      for(let R of [2,5,10]){if(d<=R**4)continue;let ok=false;
        for(let b=R;b*b<=d;b++)if(d%b===0&&d/b>=R){ok=true;if(gcd(b,d/b)!==1)throw Error("squarefree");break;}
        if(!ok&&!fs.some(([q])=>q>=R&&d/q<R))throw Error("factorization");
        split++;if(ok)bijection++;
      }
    }
    console.log({lattice:grid,weightedDivisibility:div,roughFactorization:split,validSplits:bijection});

No independent recertification of inherited estimates, Lean, or mathematical/peer review. R82 entry: actual joint signed shifted convolution, not further positive caps, and genuine arithmetic on the two-long-factor retained Ratios support or direct original ABS/lower-deficit supply. Strong Goldbach NOT_PROVED.
