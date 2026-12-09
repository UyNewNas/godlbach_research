# Round 68 — common-source coherent countermodel at the improved row scale; adjacent scaled-diagonal covariance deletion

Date 2026-12-10. Parent d42b15ba67bec1097747a771771d9e9e7b967fde. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis, not measured compute. Original arithmetic targets unchanged. Preserve R45–67 stops and R37.3–37.5 frozen restart conditions. Standalone restart record, previous archive/index unchanged.

## 68.1 Spectrum — a stronger common physical sequence obstruction after R62 and R67

### 1. Original source and exact scope

Keep the actual R32/R41/R42/R55–67 fixed, complete, p-independent canonical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40,M_i~X^1/2,K_i~X^13/40,p~H=X^13/20, t=N/X.
Original nu_H(p)<<1/H, actual recovered fixed nonnegative weight with positive lower bound c/H on a fixed positive-length subinterval of the modulus window (as in R42/R56). No prime renormalization. c_pr(t)=nu_H(p)U_1(r;t)U_2(r;t)/(Xtp), r!=0; Z(N)=sum c_pr(N/X)e(Nr/p). Original Q/P4 separate; historical SOURCE/final negativity/external hypotheses OPEN. R62 repeated-modulus, R64/65 partial collision bounds and R67 continuous reconstruction remain valid in their stated domains. No new actual dense signed estimate is proved below.

Read R56 original common-source countermodel directly. Its large Fourier peaks violate R62's later row cap. The R64 updated static row countermodel satisfies the improved scalar gates but is not shown to arise from common p-independent physical sequences. Here construct a stronger diagnostic example satisfying BOTH, using periodic quadratic character modulation and a triangular window. This is NOT the actual canonical Lambda mu arithmetic, and does NOT refute the actual target or Goldbach. The example concerns the unprojected explicit physical consumer only, with the actual recovered prime weights.

### 2. Explicit real common sequences with controlled rows

Let L=log X, q an auxiliary odd prime comparable to H (exists by PNT), c=floor(3X/4), N0=2c, K=floor(X/20). Define real sequences
    w(j)=(1-|j|/K)_+, a(c+j)=sqrt(L) w(j) chi_q(j),
    b(m)=a(N0-m),
where chi_q is the Legendre symbol, 0 on multiples of q. These are p-independent and t-independent, supported on a positive interval of size O(X); reflection keeps the same support. They have |a|,|b|<=sqrt(L)<<_eps X^eps, squared coefficient norm O(XL), hence satisfy the generic divisor-envelope size/energy budgets used in R62 (not pointwise domination by the literal d_3(m) at each prime m, and not actual factorization). The sqrt(L) scaling is essential for the constant lower bound with non-renormalized prime weights; do not claim bounded-by-one sequences give that lower bound here.

Use the finite Fourier expansion chi_q(j)=sum_{s mod q} gamma_s e(sj/q) with gamma_0=0 and |gamma_s|=q^-1/2 for s!=0, by the elementary quadratic Gauss sum identity (orthogonality, or expand squared magnitude and change variables). With F_K(v)=K^-1|sum_{u=1}^K e(uv)|², the exact transform is
    U_a(theta)=sqrt(L)e(-c theta) sum_{s=1}^{q-1} gamma_s F_K(theta-s/q).
For any theta, choose the nearest grid point s0/q, including s0=0. Every other grid point has distance >=k/(2q) for a distance index k>=1 with bounded multiplicity. Since F_K(v)<=min(K,C/(K||v||²)), the sum of all non-nearest F_K terms is O(q²/K). Consequently uniformly on the entire torus
    |U_a(theta)| <= C sqrt(L/q) (K+q²/K)
                  << X^27/40 sqrt(L).            (68.1.1)
Here K~X, q~X^13/20, q/K->0. The same bound holds for U_b because reflection gives U_b(theta)=e(-N0 theta)conj(U_a(theta)). At theta=0 the nearest gamma_0 is zero, so
    |sum a|=|sum b| << sqrt(L) q^(3/2)/K
                  << X^-1/40 sqrt(L).
Thus even a very small sequence mean does not defeat the model.

If theta is within c0/X of any nonzero grid point s/q, for a sufficiently small fixed c0, F_K(theta-s/q)>=c1 K (geometric sum or elementary cosine estimate). By the above absolute tail and q²/K²=o(1),
    |U_a(theta)| >= c2 sqrt(L) X/sqrt(q)            (68.1.2)
uniformly in s!=0. There is no cancellation assumption among other Gauss phases: the main term dominates their total absolute tail.

### 3. Check all improved scalar gates and obtain the actual common-source coherent peak

Use synthetic sequences a,b ONLY in the diagnostic bilinear output, keep original prime weights nu_H, original p scale, nonzero rows, normalizer Xtp and count of N. From (68.1.1),
    sup |c_pr| << X^-19/20 L.
The original additive large sieve for common sequences gives sum_{p,r}|U_a(r/p)|²<<H² X L (same b). Hence using one factor's sup bound,
    E(t)=sum |c_pr|² << X^-19/20 L²,
    sum |c_pr| << L.
The only t dependence is 1/t, so same bounds for every fixed t derivative. These satisfy R62/R64 improved scalar gates (with room in logarithms), and sum_r |c_pr|<<X^-3/10 L gives the one-modulus cap. The entire R62 repeated-modulus class arguments apply to these synthetic coefficients. They also satisfy the shared Fourier-polynomial/reproducing-kernel structure of R67. No assertion that they are the original Lambda mu product is made.

For each actual p!=q in the positive-weight subinterval, choose 1<=h<=floor(c0 pq/X). For large X there are >>pq/X such h and h<min(p,q). CRT gives unique r mod p, s mod q such that rq-sp=h mod pq; both nonzero and r distinct as h varies (because h<p). Thus for each such r, the circular distance ||r/p-s/q||=h/(pq)<=c0/X. By (68.1.2), each |U_a(r/p)|²>>L X²/q. At N0 the reflection identity yields
    Z_ab(N0)=sum_p nu_H(p)/(N0 p) sum_{r!=0}|U_a(r/p)|²,
which is nonnegative termwise because the recovered actual nu_H is nonnegative. For p!=q in the positive-weight interval, restricting to these rows gives per-p contribution
    >= c nu_H(p)/(X p) * (pq/X)*(L X²/q)
    = c nu_H(p)L.
PNT in the fixed positive-length subinterval gives sum of nu_H there >>1/L even after removing q. Hence
    Z_ab(N0)>>1, and sum_{X<=N<=2X}|Z_ab(N)|^4>>1.   (68.1.3)
N0 is even; this is not an obstruction arising only on odd centers. Since repeated-modulus contributions are o(1) by R62, the synthetic four-distinct signed subtotal has positive liminf. No use of independent random phases or arbitrary unrelated row arrays. The result strengthens R56 and R64 jointly, but is a generic-tool impossibility result only. It neither claims the original arithmetic can realize the example nor invalidates any proved real-source subset bound.

### 4. Consequence for the R67 continuous energy and next actual arithmetic work

In R67's major arc set b<=X^1/4, width X^-19/20, each nonzero s/q grid point is separated from every small-denominator center by >>X^-9/10. Its c0/X neighborhood is therefore entirely minor for large X. These q-1 neighborhoods are disjoint because q=o(X). For this model |G|=|U_a|²/t; integrating (68.1.2) to the fourth power on the union gives, for fixed t,
    integral_minor |G|² >> q*(1/X)*(L² X⁴/q²)
                         = L² X³/q ~ X^47/20 L².
Thus the sufficient R67 gate B_X=o(X² sqrt(L)) does not follow even from the improved shared-source scalar envelopes. This is a lower bound only for the synthetic restriction energy; no lower bound on actual Lambda mu minor-arc energy. R67's transfer inequality remains correct.

Actual literature search: Matomaki et al., Higher uniformity of arithmetic functions in short intervals II, https://link.springer.com/article/10.1007/s00222-026-01408-6 (abstract: almost-all intervals, logarithmic decorrelation and Type II contagion argument); Harper, Minor arcs, mean values, and restriction theory for exponential sums over smooth numbers, https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/minor-arcs-mean-values-and-restriction-theory-for-exponential-sums-over-smooth-numbers/76DCADD0A34C1747423924C397926A9A (abstract: factorable sets, not signed actual Lambda mu sequence). No theorem from either has been admitted for the real R67 near-X² restricted fourth energy or original dense four-distinct term. Only accessible abstract/search extracts used, no full PDF analysis. The countermodel proof uses classical finite Gauss identity and elementary Fejer kernel, original large sieve, PNT, exact CRT. Stop generic shared-source envelope/sampling deductions including small global mean. Do not reoptimize scalar cutoffs. A next legitimate actual attempt must exploit the true convolution factors and show absence of periodic-character-like concentration, or bound real signed dense correlations. No actual new full multiplicity class paid; historical SOURCE remains open.

## 68.2 Ratios — pay the actual near-scaled-diagonal cross covariance in the paired contrast consumer

### 1. Original weights and typical edges

Fixed each sufficiently large even N; original R28–29/R53–67 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, true P_N, full small history x, A_x, original v(m)=w_N(N-m)kappa_N(m), U=v(m)mu(B_y(m)), F=E[U|X=x]. Original signed energy, ABS/T4^sep/V^- unchanged, NEW_PAID_ABS=0. L=log N, ell=log u, z=floor(N^1/8), R marked prime count in (y,z], active coordinate l0<=y; adjacent histories A0=A, A1=l0 A. Use R66 exact extraction Q_x=W h_x, W(b)=mu²(b)f_delta(b)1_{P^-(b)>y,(b,N)=1}. With Z_x=Z_N pi(x) including f_delta(A_x), put
    a_x=f_delta(A_x)/Z_x, J_{x,r}(b)=H_{x,r}(b)/(1+R(b)).
Thus h_x=a_x sum_r J_{x,r}; H contains true P=N-A_x r b and all original masks/weights, 0<=J<=L. The original exact mass satisfies sum_b W h_x=M_x<=1. This uses no approximation R=ell. F_*(x)=-sum W mu h_x as in R66, and D_pi(F)=D_pi(F_*)+o(lambda_N).

Read R55.2 directly for the normalization lower bound on histories A_x<=N^1/20, pi(x)>=Q_hist(x)/2 (the R67 good endpoints are even stronger). On such histories,
    a_x << A_x log y/(delta N).
Their complement has pi probability o(1) by original TV and R54 small-A argument. Its incident original edge mass is o(lambda_N) by R65; original bounded F differences allow deletion. No assumption of individual exact positive fiber asymptotics. R67 explicit normalized dilation contrast remains the main equivalent consumer; this is a partial estimate inside R66's alternative sufficient paired-contrast bound, not a replacement for R67.

### 2. Cross-covariance on the actual near dilation relation

Fix a good edge e. Choose dyadic cells C intersecting the union of the two actual support intervals for b (use the whole deterministic possible windows, which contain every nonzero J). If both sides empty there is nothing to bound. Since A1=l0 A>=A, all these cells lie below 2 beta N/(A y); hence total W_tot=sum_C W_C<<N/(A y), W_C=sum_C W(b), and
    a_0 W_tot << log y/(delta y).
Cells have lower endpoints >=N^4/5 for large N because both histories typical and r<=N^1/8; R66 reference means and (66.2.1) hold for this smaller collection. Zero W cells are ignored.

Define the exact unnormalized cross covariance
    K_C(r,s)=sum_C W J_{0,r}J_{1,s}
             -(sum_C W J_{0,r})(sum_C W J_{1,s})/W_C.
By positivity and J_{0,r}<=L,
    |K_C(r,s)|<=2 L sum_C W J_{1,s}.
This bound controls both the positive joint term and the subtracted first-moment product, regardless of sign. Set J0=floor(sqrt(y)) and define near cross pairs by |r-l0 s|<=J0, with r,s true original marked primes. For each s at most 2J0+1 possible integer r, regardless of l0 and primality. Therefore
    W_tot a_0 a_1 sum_C sum_{|r-l0 s|<=J0}|K_C(r,s)|
       <=2 L(2J0+1) W_tot a_0 M_1
       << L log y/(delta sqrt(y)) = o(1).          (68.2.1)
This uniform bound on good edges uses true one-mark masses and original prime masks. It treats a genuinely different cross-history covariance not paid by R55's within-history near pair estimate. The scaled relation is the true neighboring multiplier geometry, not |r-s|. We bound absolute values because the cross term enters with negative sign in the paired contrast. In particular a negative covariance is not a favorable term to drop from the original paired variance.

### 3. Exact consumer and non-double-counting

Let V_e,C be the R66 nonnegative unnormalized variance of h_1-h_0. It expands as two same-side covariance sums minus 2 a_0 a_1 sum K_C. Define the signed residual V_far,C by removing precisely the cross pairs above from the expansion, so
    V_e,C=V_far,C+E_near,C,
    E_near,C=-2 a_0 a_1 sum_near K_C.
No positivity asserted for V_far,C. Define
    B_far,e=(sum_C sqrt(W_C [V_far,C]_+))².
Then sqrt(B_e)<=sqrt(B_far,e)+sum_C sqrt(W_C |E_near,C|), where B_e is R66's original sufficient upper bound. Cauchy and (68.2.1) show the square of the final sum is <=W_tot sum_C |E_near,C|=o(1), uniformly on good edges. Thus
    min(4,B_e) <= min(4,B_far,e)+o(1)
uniformly (if B_far>=4 trivial; otherwise sqrt(B_far)<=2 and expand). R66.2.1, the o(lambda_N) bad-edge deletion and original edge mass O(lambda_N) yield
    D_pi(F) <= sum_{e good} c_pi(e) min(4,B_far,e)+o(lambda_N).
This is genuine negligible near-cross cost in the paired-variance sufficient consumer. It does NOT prove the actual signed energy small. No payment on ABS/B/T4^sep/V^-; no double count with within-fiber R55. Disjoint actual prime-support pairs can have NEGATIVE cross covariance from the mean subtraction, which enters the paired variance POSITIVELY, so one cannot simply discard cross terms with disjoint r/(l0 s) windows. The actual remaining far covariance or the original R67 dilation contrast remains open.

Actual literature search: Lichtman–Teravainen Averages of the Mobius function on shifted primes, https://doi.org/10.48550/arXiv.2009.08969, and Twin primes and the parity problem, https://www.sciencedirect.com/science/article/pii/S0022314X17302135 (abstracts only). Neither supplies a fixed-N estimate for the genuine growing multiplier r0/(l0 s) and full original w,kappa,chi masks. No additional external theorem invoked. Stop optimizing the near-scaled-pair threshold; do not infer smallness of far contrast from this deletion or from a positive sieve bound. Continue only actual original signed dilation/covariance or original ABS/energy estimate. NEW_PAID_ABS=0.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Full authoritative conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

180 Gauss sum magnitude checks (floating error at most 7.602807272633072e-13); 530 exact CRT row matching checks; 600 integer-scaled cross covariance/degree upper-budget checks. These test supporting identities only, not the asymptotic countermodel or original arithmetic covariance. Reproduce in Node:

    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const leg=(a,p)=>{a=((a%p)+p)%p;if(!a)return 0;
      for(let b=1;b<p;b++)if(b*b%p===a)return 1;return -1};
    let gauss=0,maxGauss=0,crt=0,cov=0;
    for(let q of [11,13,17,19,23,29,31,37])for(let j=0;j<q;j++){
      let a=0,b=0;
      for(let x=0;x<q;x++){let t=2*Math.PI*j*x/q,s=leg(x,q);
        a+=s*Math.cos(t);b+=s*Math.sin(t);}
      let err=Math.abs(a*a+b*b-(j?q:0));
      if(err>1e-8)throw Error("Gauss");maxGauss=Math.max(maxGauss,err);gauss++;
    }
    for(let p of [11,13,17,19,23,29])for(let q of [31,37,41,43,47]){
      let B=Math.min(p,q)-1,seen=new Set();
      for(let h=1;h<=B;h++){
        let r=0;while((r*q-h)%p!==0)r++;
        let j=0;while((r*q-j*p-h)%q!==0)j++;
        if(!r||!j||(r*q-j*p-h)%(p*q)!==0||seen.has(r))throw Error("CRT");
        seen.add(r);crt++;
      }
    }
    for(let seed=0;seed<200;seed++)for(let ell of [3,5,7]){
      let W=Array.from({length:10},(_,i)=>BigInt(1+(seed+i)%7)),T=W.reduce((a,b)=>a+b,0n);
      let H0=Array.from({length:30},(_,r)=>W.map((_,i)=>BigInt((seed+r*3+i*5)%11))),
        H1=Array.from({length:8},(_,s)=>W.map((_,i)=>BigInt((seed+s*7+i*3)%11)));
      let near=0n,budget=0n;
      for(let s=0;s<8;s++){
        let sum1=W.reduce((v,w,i)=>v+w*H1[s][i],0n),deg=0;
        for(let r=0;r<30;r++)if(Math.abs(r-ell*s)<=2){
          let a=W.reduce((v,w,i)=>v+w*H0[r][i],0n),
            b=W.reduce((v,w,i)=>v+w*H0[r][i]*H1[s][i],0n),K=T*b-a*sum1;
          near+=K<0n?-K:K;deg++;
        }
        if(deg>5)throw Error("degree");budget+=BigInt(deg)*20n*T*sum1;
      }
      if(near>budget)throw Error("cross");cov++;
    }
    console.log({gaussChecks:gauss,maxGaussError:maxGauss,crtChecks:crt,crossCovarianceChecks:cov});

No independent recertification of inherited estimates, Lean or mathematical/peer review. Next R69: actual multiplicative convolution anti-concentration or genuine dense signed term, and actual remaining signed dilation/paired covariance. Strong Goldbach NOT_PROVED.
