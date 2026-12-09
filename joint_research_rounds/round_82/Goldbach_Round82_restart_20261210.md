# Round 82 — actual signed short-interval convolution cancellation and long prime-mark extraction

Date 2026-12-10. Parent 2d358ff3e74472814a6b0b1d1e0411d93bd17e53. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not metered compute. Original goals and all earlier stops retained; R37.3–37.5 frozen without changes. Standalone two-route report; no prior files/index modified. New signed short-interval estimate and actual polynomial-length prime mark support reduction. No full fourth-norm or ABS closure.

## 82.1 Spectrum — signed physical convolution sums in every interval longer than X^(7/20+eps)

### 1. Original domain

Retain R32/R41/R42/R55–81 complete p-independent canonical lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, B_i=T_i M_i~X^27/40, t in [1,2], original p~H=X^13/20, nonnegative nu_H(p)<<1/H, no prime renormalization. U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z=sum c_pr(N/X)e(Nr/p). Original Q/P4 separate; historical SOURCE, final positivity and external inputs OPEN. All original fourth norms count N in [X,2X] without dividing by X.

D(j;t)=sum_{m1+m2=j} lambda_1(m1;t)lambda_2(m2;t) has support j<=C X. R81 uniform absolute bound |D|+|D_t|<< X log log X, R62 original k-Poisson mechanism, R74 actual smooth Mertens cancellation inherited. R81/R57 directly read. We now use signed cancellation, not another optimization of the positive pointwise convolution cap. This argument uses the COMPLETE common physical windows. Do not apply it free of cost to R78 p-dependent masks, R79 centered projections or arbitrary hard cutoffs. Previous norm deletions retained only in their proven scope.

### 2. An actual low-frequency band estimate on the continuous torus

Write B=X^27/40,K=X^13/40,L=log X; all B_i,K_i comparable to these scales, B K=X. For any fixed order of t derivative, Poisson summation in the original smooth k window gives, for any fixed R>1,
    |partial_t^j U_i(theta;t)| <= C_R L K sum_{D<=C B} (1+K||D theta||)^(-R).
This is the same actual k-Poisson bound as R62; D=dn, the grouped positive coefficient is bounded by sum_{d|D}Lambda(d)=log D, and all smooth derivatives in k/K have fixed bounds. No phase cancellation assumed in this positive bound. All constants uniform t. For each actual term D~B with fixed positive lower and upper support constants.

For c/B<=|theta|<=1/K, c>0 fixed sufficiently small, partition D into sets where nearest integer to D theta is j0. There are O(1+B|theta|) possible integers j0. For each such j0 the D theta values have spacing |theta|, so summing the decreasing tails gives
    sum_{D:nearest(D theta)=j0}(1+K|D theta-j0|)^(-R)
        << 1+(K|theta|)^-1.
Proof by the nearest one or two terms and comparison of the remaining monotone tail with an integral; R>1. Consequently
    sum_{D<=CB}(1+K||D theta||)^(-R)
        << (1+B|theta|)(1+(K|theta|)^-1),
and multiplication by LK gives
    |partial_t^j U_i(theta;t)| << L (K+BK|theta|+1/|theta|+B)
                               << B L.           (82.1.1)
The endpoints and constants can cover both sides with the common B,K. In particular no rational approximant or arbitrary modulus distribution theorem used.

For |theta|<=c/B choose c such that |D theta|<=1/4 on original support, hence ||D theta||=|D theta|, D~B. Here retaining the original Lambda mean gives the stronger decay
    |partial_t^j U_i(theta;t)|<<_R X(1+X|theta|)^(-R).
Indeed sum_d Lambda(d)<<T_i, sum_n |mu(n)|<<M_i and k-Poisson factor K_i. For |theta|<=L^b/X with any fixed b, use actual Mobius cancellation instead: fix d,k, sum over n with smooth weight and twist e(-dnk theta). Its variation is O_j(1+X|theta|), uniformly in d,k,t, since n~M_i and d n k~X. Classical Mertens estimate sum_{n<=x}mu(n)<<_A x(log x)^(-A) with Abel summation then gives |partial_t^j U_i|<<_A X L^-A for any prescribed A in this narrower interval, choosing the Mertens log exponent large enough to absorb L^b. No cancellation in a short Mobius interval required. Combining the near-zero Mertens bound and Poisson decay outside L^b/X proves
    integral_{|theta|<=c/B} |partial_t^j U_1(theta;t) partial_t^k U_2(theta;t)| dtheta
          <<_A X L^-A.                           (82.1.2)
For example take b=1, increase the Mertens and Poisson exponents as needed. The small integral length L/X handles the near-zero bound; the remaining integral of X²(1+X|theta|)^-R is O_A(X L^-A). This is genuinely signed arithmetic via original free smooth n; the same proof holds for each fixed t derivative of D via the product rule.

### 3. Uniform actual smooth and sharp short-interval cancellation

Fix h in C_c^infty(R), Fourier convention e(x)=exp(2pi i x). For Y>=X^(7/20+eps), Y<=X, and any real center v, Fourier inversion of h((j-v)/Y) gives an exact real-line integral of U_1(-theta;t) U_2(-theta;t) times Y hat h(Y theta)e(-v theta), with the sign convention adjusted by substitution if needed. Finite j support makes interchange legitimate. For fixed derivative use the corresponding product rule. Split real-line integral at |theta|=c/B and |theta|=1/K. First part is O_A(X Y L^-A) from (82.1.2) and bounded hat h. Middle part is O(B² L²) from (82.1.1) and Y integral_R |hat h(Y theta)|dtheta=||hat h||_1. For |theta|>1/K (including periodic repeats outside the main torus), use actual total L1 coefficient cap O(X) per side from Lambda mean and |mu|<=1, same for derivatives, hence product O(X²). Since Y/K >= X^(1/40+eps), rapid Fourier decay bounds the tail by O_D(X^-D) for any fixed D; choose sufficiently high decay exponent. Thus
    |sum_j partial_t^r D(j;t) h((j-v)/Y)|
        <<_{A,eps,h,r} X Y L^-A + X^(27/20)L².    (82.1.3)
For each fixed r and eps>0 this is O_A(X Y L^-A) after enlarging constants, because X^(27/20)/(XY)<=X^-eps. This is uniform in center v and t, using original signs and all fixed smooth windows.

To pass to a SHARP interval (v,v+Y], choose fixed nonnegative smooth compactly supported h with integral 1 and support [-1,1], mollifier h_W(s)=h(s/W)/W, W=Y/L^b. Smooth indicator of [v,v+Y] by convolution with h_W. It equals sharp indicator away from the two endpoint neighborhoods of width W, and bounded by 1. R81 pointwise cap for D and D_t bounds the sharp-versus-smooth error by O(X log log X (W+1)) for r=0,1 (its lattice proof extends to any fixed r). Choose b large in terms of desired A. Smoothed sum is integral over center s in [v,v+Y] of (1/W) sum_j D(j;t)h((j-s)/W) ds. Since W>=X^(7/20+eps/2) for large X, (82.1.3) applies at W, and the integral is bounded by
    O_A(XY L^-A + (Y/W) X^(27/20) L²).
The second term is O_A(XY L^-A) by fixed eps margin. Endpoint conventions cost at most O(X log log X), likewise absorbed. Thus the new signed arithmetic theorem:
    sup_{v real,t in [1,2]} |sum_{v<j<=v+Y} partial_t^r D(j;t)|
           <<_{A,eps,r} X Y (log X)^(-A)
for any fixed A>0, r=0,1, and X^(7/20+eps)<=Y<=X.   (82.1.4)
The all-interval estimate concerns original smoothed-in-factor convolution coefficients D, NOT individual Mobius values or primes in these intervals. No comparison of this exponent with general short-interval Mobius theorem exponents is valid. The result is an elementary genuine signed interval estimate at a sub-H scale, not a new proof of full physical fourth norm.

### 4. Why the original prime sampling is still open

R61/R81 exact full-row identity:
    Z(N)=sum_{p~H} nu_H(p)/N [D(N;t)+sum_{l!=0}D(N+l p;t) - p^-1 sum_j D(j;t)], t=N/X.
All sums retain original support. The global centering sum is already small by smooth Mertens, and the exact coincidence has R81 pointwise smallness, not a counting fourth-norm payment. The new (82.1.4) controls signed contiguous integer blocks, NOT the values sampled at N+l p. Even l=1 selects prime shifts, not a contiguous interval, and summing l for fixed p is an AP of spacing H. Replacing prime samples by their mean would introduce an actual unproved correlation with primes, possibly of the full size. No argument here pays that residual or establishes pointwise cancellation of D(N). No fourth-power deletion, no original full multiplicity class, no new local counting fourth norm sector. NEW_ACTUAL_FULL_NORM_SECTORS=0.

Literature search this round returned Matomaki–Shao–Tao–Teravainen, Higher uniformity of arithmetic functions in short intervals I, https://arxiv.org/abs/2204.03754; Higher order uniformity of the primes and cancellation of the Mobius function in shorter intervals, https://arxiv.org/abs/2610.09567 (abstract on von Mangoldt Gowers uniformity on X^(3/5+eps) intervals); and Shifted convolution sums of divisor functions with Fourier coefficients, https://www.sciencedirect.com/science/article/pii/S0022314X24000659 (search excerpt on Kuznetsov/shifted divisor sums). None verified for this original prime-sampled convolution. No external new theorem imported, no full PDF analyzed. The actual argument borrows multiscale low-pass localization and smoothing from harmonic analysis; Mertens and Poisson are inherited classical inputs. STOP: do not improve contiguous-interval exponent or smoothing alone as proxy for original consumer. Reopen on true prime-weighted/AP sampled convolution, exact-diagonal counting fourth, or original dense signed four-distinct arithmetic/historical SOURCE.

## 82.2 Ratios — replace deterministic two-factor selection by an exact long prime-mark weighted decomposition

### 1. Original source retained

Fixed each sufficiently large even N, original R28–29/R36/R53–81 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, fixed histories and actual masks retained. Original ABS G_bad=o(Z_N/ell²), V^-=o(Z_N) sufficient gate and stronger rates, original signed energy D_pi(F)=o(lambda_N) unchanged. R29 and R36 read directly. Let L=log N,t=16 log L,delta=t/L,y=exp(4 log(t)/delta),u=L/log y,ell=log u. R72 common harmonic rough reference
    R_N(d)=(1/u)mu²(d)f_delta(d)/d * 1_{P^-(d)>y,(d,N)=1,d<=N^2/3},
includes d=1, total O(1), cumulative mass <=C(1/u+log V/L). On good histories pi>=Q_hist/2 (and original typical restrictions as needed), actual H_x(d) <=C R_N(d), F(x)=-sum_d mu(d)H_x(d), sum H_x<=1. Actual selected label q0 satisfies q0>=alpha N^1/3 and m=A_x d q0, all original weights retained. Good-state complement has o(lambda_N) original incident edge mass, by R29 and inherited R65. R81 used a deterministic divisor selector to obtain two long factors, leaving a possibly irregular extra selector. We remove THAT extra selector, not original chi or w.

### 2. Genuine weighted polynomial-size prime extraction

For squarefree d>1, exact identity sum_{r|d prime} log r=log d. Thus
    -mu(d) H_x(d) =
        sum_{r|d prime} (log r/log d) mu(d/r) H_x(d).
This is an exact weighted mark extraction: the weights sum to 1, and mu(d/r)=-mu(d). The original selected q0 is not replaced or merged with the new prime r; r divides d and hence differs from q0 on actual squarefree support. All original labels still inside H_x. On d=1 the mark identity is absent; this part has reference mass 1/u=o(1) on good histories.

Fix 0<eps<1/16. Keep only r>=N^eps and b=d/r>=N^eps. First pay small marks r<N^eps in the log-weighted sum. Reference-weighted logarithmic small-prime count satisfies
    sum_d R_N(d) sum_{r|d prime, r<N^eps} log r
      <= (sum_b R_N(b)) sum_{y<r<N^eps} f_delta(r) log r/r
      << eps L+1.
This uses exact R_N(rb)=R_N(b) f_delta(r)/r on original allowed squarefree coprime pairs, followed by positive overcount and the classical Chebyshev bound by partial summation (sum_{p<=z}log p/p<<log z). No prime asymptotic in growing AP or actual independence assumed. On d>N^sqrt(eps), divide by log d>=sqrt(eps)L to bound the small-mark reference fraction by O(sqrt(eps))+o(1). On d<=N^sqrt(eps), reference cumulative mass O(sqrt(eps)+1/u) pays the entire mark sum, whose total fraction is <=1. Therefore
    limsup_N sum_{d>1} R_N(d) sum_{r|d, r<N^eps} log r/log d
           << sqrt(eps).                         (82.2.1)

For r>=N^eps but b=d/r<N^eps, first remove d<=N^(4eps) at cost O(eps+1/u). On the remaining support r>N^(3eps). Use R81 positive multiplicative bound:
    sum_{d>N^(4eps)} R_N(d) sum_{r|d, r>=N^eps,d/r<N^eps} log r/log d
      <= sum_{b<N^eps}R_N(b) sum_{N^(3eps)<r<=N^(2/3)}1/r
      << (eps+1/u)(1+log(1/eps)).
Here dropping log r/log d<=1 is legitimate only for this positive bound, and prime Mertens gives the last bound at fixed eps. Taking limsup N then eps down, both omitted categories cost O(sqrt(eps)) since eps log(1/eps)<<sqrt(eps) for eps in stated range. Constants absolute for limsup eps family; no claim of uniform vanishing eps_N rates.

Define retained actual regression with ALL admissible marked prime factors, no extra arbitrary divisor choice:
    F_eps(x)=sum_{r prime >=N^eps, b>=N^eps, rb in rough reference support}
                  mu(b) (log r/log(rb)) H_x(rb).  (82.2.2)
Actual H_x(rb) has zero unless the original q0 and reflected prime N-A_x r b q0 satisfy all original conditions. Both r and b have polynomial length <=N^(2/3-eps). r and b are coprime, b squarefree rough. No synthetic prime replacement, no new selected-label multiplicity: exact log identity partitions unit mass over all prime divisors. F_eps is bounded by 1 since total retained mark fraction per d <=1. On good histories,
    limsup_N sup_good |F(x)-F_eps(x)| << sqrt(eps).
Here use the actual uniform H_x domination and d=1 error. Thus this is stronger in structural specificity than R81's b1,b2 both long but arbitrary factor type and hard deterministic divisor selector; one long factor is now prime, the other has the true signed Mobius weight. The smooth factor log r/log(rb) has no extra least-divisor condition. The original masks inside H_x still need not be smooth or separable.

### 3. Original energy and ABS budgets preserved

As R81, both regressions bounded by 1, good-state bad edge mass o(lambda_N), and total original edge mass O(lambda_N). Squared contrast Lipschitz bound gives
    limsup_N |D_pi(F)-D_pi(F_eps)|/lambda_N << sqrt(eps). (82.2.3)
This applies to R80's equivalent true paired-history test as well using actual marginals, no assumption of prime-level independent refresh. For original selected core mass, define discarded mark fraction e_eps(d) in [0,1] as 1 minus retained log-mark weight sum (1 on d=1). Equations above give limsup_N sum R_N(d)e_eps(d)<<sqrt(eps). For c=A d, original m_c/Z_N << (1/t) f_delta(A)R_sing(A)/A * f_delta(d)R_sing(d)/d, rough singular multiplier bounded and sum small-part weights C_y<<t/u. Sum the positive envelope and e_eps(d), then insert original 1/J_c exactly as R81: original shorter mark low-tail contributes o(Z_N/ell²); on complement J_c>>ell². Hence
    limsup_N (ell²/Z_N) sum_c (m_c/J_c)e_eps(d(c)) << sqrt(eps).
The original selected label weights A_c^kappa/J_c <= C_E m_c/J_c yield same upper error, including restriction to actual bad cores. In original V^- each full term bounded by O(ell² m_c/J_c); multiplying by omitted mark fraction gives the corresponding O(sqrt(eps)) normalized error. This is only a weighted partition of original costs: it is NOT permission to replace B_c by a new prime-marked supply or change the actual bad set. No stronger o(Z_N/t) rate asserted. A fixed eps costs a small constant, not o(1); use double limit. NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0.

### 4. Remaining genuine arithmetic target

The retained kernel now has a polynomial-sized true prime r, long rough b with mu(b), actual selected prime q0, and actual prime N-A_x r b q0. The log mark decomposition removes an artificial divisor choice but not the original three true prime slots or arbitrary original selectors. In particular applying a bilinear theorem with arbitrary mask assumed factorable would be invalid. Searched actual parity-sensitive sieves (Friedlander–Iwaniec, https://pubmed.ncbi.nlm.nih.gov/11038598/) and average shifted-prime/almost-prime correlations, https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/correlations-of-almost-primes/08F8E4E4C36F68ED6DDA373CCAF7A221. The latter abstract explicitly concerns averages over shifts, not the present fixed center and original labels. No matching arithmetic cancellation admitted. Cross-domain idea of a weighted partition of unity eliminates a coupled divisor-choice mask, with exact multiplicative identity and actual reference cost; no model independence assumed. STOP: no further abstract factor extraction, threshold optimization or reference-only improvements without actual signed input. Need a real signed estimate on (82.2.2) or actual original ABS/lower deficit. The R79 unselected parity-specific supply remains distinct and OPEN.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited. No frozen route restarted.

## Executed finite diagnostics

1600 positive Poisson shell count checks, 6076 squarefree logarithmic factor identity checks (maximum floating discrepancy 2.220446049250313e-16), 18228 log-mark partition checks. Total 25904. These test elementary finite ingredients, not actual asymptotic cancellation or original prime-sampled correlation. Reproduce in Node:

    let shell=0,extract=0,short=0,err=0;
    for(const B of [60,100,150,300])for(const K of [5,10,20,30])for(let j=1;j<=100;j++){
      let theta=1/(4*B)+(1/K-1/(4*B))*j/100,s=0;
      for(let d=1;d<=B;d++){let t=d*theta;s+=(1+K*Math.abs(t-Math.round(t)))**-3;}
      let bound=(1+B*theta)*(1+1/(K*theta));
      if(s>8*bound)throw Error("shell");shell++;
    }
    function factors(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){
      let k=0;while(n%p===0){n/=p;k++;}a.push([p,k]);}
      if(n>1)a.push([n,1]);return a;}
    for(let d=2;d<=20000;d++){
      let fs=factors(d);if(fs.some(([p,k])=>p<=3||k!==1))continue;
      let mu=(-1)**fs.length,lhs=-mu,rhs=0;
      for(let [p] of fs)rhs+=(-1)**(fs.length-1)*Math.log(p)/Math.log(d);
      err=Math.max(err,Math.abs(lhs-rhs));if(Math.abs(lhs-rhs)>1e-12)throw Error("extract");extract++;
      for(let R of [3,7,17]){
        let a=0,b=0,c=0;for(let [p] of fs){
          let w=Math.log(p)/Math.log(d);if(p<R)a+=w;else if(d/p<R)b+=w;else c+=w;
        }
        if(Math.abs(a+b+c-1)>1e-12)throw Error("split");short++;
      }
    }
    console.log({poissonShellBoundChecks:shell,exactLogFactorIdentityChecks:extract,partitionChecks:short,maxFloatingError:err});

No independent recertification of inherited estimates, Lean or mathematical/peer review. Next R83: true original prime-sampled shifted convolution and actual long prime-mark signed kernel / original ABS, not further contiguous smoothing or reference support refinements. Strong Goldbach NOT_PROVED.
