# Round 86 — low-pass physical convolution payment in Vaughan blocks and residue-conditioned true covariance

Date 2026-12-10. Parent 60298dce766460843e06e2942264bed0588a5156. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis, not measured compute. Original goals, earlier stops and R37.3–37.5 frozen restart conditions preserved. Standalone two-route archive; no previous files or index modified. No full Type-I/II, original fourth-norm, ABS, V^- or signed-energy closure.

## 86.1 Spectrum — pay an actual low-pass component of the complete physical source within every primitive Vaughan block

Retain R32/R41/R42/R55–85 complete common physical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i~B=X^27/40, t=N/X, H=X^13/20.
Original U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta); actual nu_H(p)<<1/H, no prime renormalization. Original counting ell4 on integers X<=N<=2X, no division by X. Q/P4 separate; historical SOURCE/final positivity/external inputs OPEN. R84/85 primitive Lambda conversion, actual Vaughan decomposition, short-cofactor square family S and its blockwise payments retained only in their proved scopes. R85 read directly. All original physical factors, signs and slow derivatives unchanged. This is not a statement for hard-masked p-dependent physical sources.

### 1. Exact physical low-pass projection

Put Y=X^1/2. Fix a real even smooth cutoff chi on R, 0<=chi<=1, equal to 1 near 0 and supported on [-1,1]. Use chi(Y theta) periodically on the torus, with theta represented in [-1/2,1/2]. Let D(j;t)=sum_(m1+m2=j)lambda_1(m1;t)lambda_2(m2;t).
Define
    D_low(j;t)= integral_T chi(Y theta) U1(theta;t)U2(theta;t)e(j theta) dtheta,
    D_high=D-D_low.
The corresponding exact spectral multipliers are chi(Y theta) and 1-chi(Y theta). Equivalently D_low is discrete convolution with the Fourier coefficients of the smooth cutoff; it need not have compact physical support. Do not assert that this is a deletion of original six-factor tuples. The slowly varying t derivatives commute with this fixed multiplier.

Using R82.1.2 on |theta|<=c/B and R82.1.1 on c/B<=|theta|<=1/Y (which lies below 1/K for large X), for r=0,1 the product rule gives
    sup_(j,t) |partial_t^r D_low(j;t)|
       <<_A X (log X)^(-A) + B² (log X)²/Y
       <<_A X (log X)^(-A).
Indeed B²/Y=X^17/20, a strict power saving relative to X. This uses the actual signed low-frequency estimate from R82, inherited not independently recertified. This by itself would not pay the original prime-sampled counting ell4; the next step does.

### 2. Counting fourth norm of the low-pass component, including artificial composite moduli

For any one of the three R85 nonzero Vaughan blocks, gamma(q) denotes its exact arithmetic coefficient (gamma(q)<<_eps X^eps by the divisor envelope). Retain original bounded extension tilde_nu(q), exact 1/log q and primitive fractions r/q with q~H, (r,q)=1. Allow any additional fixed bounded row mask, including the complement of R85's short-cofactor square family. Its low-pass coefficient is
    c_low(q,r;t)= chi(Y ||r/q||) tilde_nu(q)gamma(q)/(Xt q log q)
                           U1(r/q;t)U2(r/q;t)
where chi even, so chi(Y||r/q||) is the periodic cutoff above.
R84 actual row cap on reduced denominator q~H gives |U_i|+|partial_t U_i|<<B log X. Thus
    |c_low|+|partial_t c_low| <<_eps X^(-19/20+eps).
The number of rows with nonzero cutoff is at most
    O(H(1+H/Y))=O(H²/Y)=O(X^4/5).
There is no multiplication of one frequency by distinct divisor factorizations of q: the exact gamma(q) is aggregated before this count. Distinct primitive fractions, also across composite moduli, have spacing >>H^-2 on the circle.
Consequently
    E_low=sup_t sum_(q,r)(|c_low|²+|partial_t c_low|²)
       <<_eps X^(-11/10+eps).
The dual additive large sieve and the R85 slow integral Minkowski bridge give
    sum_N |Z_low(N)|² <<_eps H² E_low << X^(1/5+eps).
The direct sum of absolute row coefficients gives
    sup_N |Z_low(N)| <<_eps X^(-3/20+eps).
Hence
    sum_N |Z_low(N)|⁴ <<_eps X^(-1/10+eps)=o(1).
All inequalities are uniform over the three fixed blocks and the stated bounded masks. The same reasoning applies directly to the original prime output or to the R84 primitive Lambda output. This is a newly paid linear low-pass projection, not a claim of a disjoint physical sector, a new original p-multiplicity class, or a bound on the full fourth norm. It may overlap prior paid frequency sets; no additive credit is taken for overlapping subsets.

The exact identity for the original output is Z=Z_low+Z_high (and separately for every Vaughan block). Thus ||Z||_4=o(1) iff ||Z_high||_4=o(1). The identical statement applies to each fixed block with its square-family deletion, since the row-mask bound controls its intersection. This is a norm equivalence, not a statement that the difference of fourth powers is o(1) without a bound on the complementary norm. The original physical high-pass component must still be sampled at the actual prime shifts or via the recombined primitive Vaughan representation. The low-pass estimate does NOT justify replacing D by its smooth mean.

### 3. Attempt at remaining Type-II and stop

Searched the prime-modulus large sieve, https://ems.press/journals/rmi/articles/8736477, Fouvry–Radziwill Level of distribution of unbalanced convolutions https://arxiv.org/abs/1811.08672 (abstract states a level 1/2+1/66-eps for a multiplicative convolution with a Siegel-Walfisz component), and Lichtman–Teravainen Averages of the Mobius function on shifted primes https://arxiv.org/abs/2009.08969. The former convolution distribution concerns multiplicative convolution in arithmetic progressions; it does not directly estimate our additive physical convolution with coupled original windows and a counting fourth norm. No matching Type-II estimate admitted, no new external distribution theorem invoked. R85's bounded extension of original modulus weights is not automatically smooth, and blockwise cancellation is sufficient, not necessary; artificial composite terms cancel in the recombined Lambda. Direct dispersion attempts still require genuine joint signed estimates, not separate pointwise Fourier caps (R80 obstruction). STOP low-frequency/smoothing optimization and artificial sparse-modulus refinements. NEW_LOCAL_LINEAR_PROJECTION_NORM_PAID=1, NEW_FULL_TYPE_II_CLOSED=0. Need true high-pass sampled convolution or original dense signed consumer/historical SOURCE binding. No full PDF analyzed in this round.

## 86.2 Ratios — residue-conditioned centering of the actual marked-label covariance

Fixed sufficiently large even N, retain R28–29/R36/R53–85 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, actual histories, all original masks and rates. Original ABS, V^-, T4^sep, signed energy D_pi(F)=o(lambda_N) unchanged.
Read R72 and R85 directly. L=log N, delta=16 log L/L, y=exp(4 log(16 log L)/delta), u=L/log y, ell=log u. Common unreflected reference rho(b)=mu²(b)f_delta(b)/(u b) on rough coprime support b<=N^2/3, Rtot=sum rho=O(1). Good histories A_x<=N^1/20, pi(x)>=Q_hist(x)/2; bad incidence o(lambda_N), total edge mass O(lambda_N). Fix eps in (0,1/16) before N tends to infinity. R82 retained regression F_eps(x)=sum_b mu(b)rho(b)g_x(b), g_x=sum_i h_x,i, i=(r,q) the true two prime labels, r>=N^eps, q>=alpha N^1/3; actual m=A_x rbq, reflected prime N-m, all original selectors retained. R83 g_x=O_eps(1) uniformly on good x and b, sum rho g_x<=1. R82 double-limit omission O(sqrt(eps)); R83 overlapping-label and R84 near-proportional covariance payments; R85 three-Lambda conversion inherited. No actual lower or signed estimate is assumed.

### 1. Reference parity cancellation in each fixed residue class

Fix an integer M>=2, independent of N. All b on the reference support are units mod M eventually, since y->infinity. For each residue a and each V<=N^2/3 define
    S_a(V)=sum_(b<=V,b=a mod M) mu(b)rho(b).
We extend R72 reference parity theorem to these classes using only marks that preserve the class.
Set Y0=exp(sqrt(L log y)), J_M={p prime:y<p<=Y0,p not dividing N,p=1 mod M}, w_p=f_delta(p)/p, B_M=sum_(p in J_M)w_p.
The classical fixed-modulus Mertens theorem in progressions (e.g. https://openmaths.org/courses/NT-DIRL/NT-DIRL-02.html, weighted Mertens statement and partial summation) gives
    B_M=(log u)/(2 phi(M))+O_M(1)->infinity.
Removing primes dividing N costs O(u/y), and the factor p^-delta costs o(1) as in R72. Only fixed M is used; no uniform growing-modulus assumption.

For R_M(b)=#J_M prime divisors of b, the same positive Euler envelope as R72 yields, for any fixed s>0,
    sum_b rho(b)s^R_M(b) <<_s exp((s-1) B_M).
Indeed the untilted product divided by u is O(1), and the logarithmic ratio has error O_s(sum_(p>y)p^-2). Chernoff and the positive exponential upper-tail first moment bound imply sum rho |R_M-B_M|=o_M(B_M). This is not a normalized independent prime model; no lower reference mass assumed.

Exact squarefree extraction, now preserving b=a mod M because p=1 mod M:
    sum_(d<=V,d=a mod M) mu(d)rho(d) R_M(d)
       = -sum_(p in J_M) w_p sum_(b<=V/p,b=a mod M,(b,p)=1) mu(b)rho(b).
The left side equals B_M S_a(V)+o_M(B_M) uniformly in a,V by concentration. For fixed kappa>0 and V>=N^kappa, V/p>=N^(kappa/2) eventually, so R72 one-dimensional rough sieve and partial summation bound the upper boundary mass by O((1+log p)/L); shared-p mass costs O(1/p). These are positive bounds even with a residue restriction. Replacement of the inner sum by S_a(V) therefore costs O(B_M(1+log Y0)/L+sum 1/p²)=o_M(B_M). Hence B_M S_a(V)=-B_M S_a(V)+o_M(B_M). For V<N^kappa use R72 cumulative mass O(1/u+kappa), then kappa down to zero. We conclude
    max_(a mod M) sup_(V<=N^2/3) |S_a(V)|=o_M(1).
Since M fixed, sum_a |S_a(N^2/3)|=o_M(1). This is an unconditional theorem for the UNREFLECTED reference, not an assertion that actual reflected-prime weights have parity balance within a class.

### 2. Actual covariance conditional on local arithmetic information

For cell a let rho_a=sum_(b=a mod M)rho(b), and define P_M g(b) as the rho-weighted average of g in its cell, zero if empty. For a good edge e=(x0,x1), set g_e=g_x1-g_x0. Since g_e=O_eps(1), the projection is uniformly bounded by the same cap. The preceding reference parity estimate gives
    F_eps(x1)-F_eps(x0)
      = sum_b mu(b)rho(b)(g_e-P_M g_e)(b)+o_(eps,M)(1).
Thus weighted Cauchy, bounded contrast, and original bad-edge incidence give
    D_pi(F_eps) <= Rtot sum_(e good)c_pi(e) ||g_e-P_M g_e||²_(L²(rho))
                    + o_(eps,M)(lambda_N).
No lower bound on rho_a is needed. This new sufficient gate is at least as weak as the global centered variance: conditional mean projection is orthogonal in L²(rho), and global constants belong to the subspace. Exact difference of variances is the nonnegative squared norm of the cell means minus the global mean. This permits actual local congruence biases to be removed from the sufficient consumer. For example for fixed prime l|M the divisibility of N-C_x(i)b by l depends only on b mod M; no such local condition is replaced by independence. It does not follow that the conditional covariance is small, or that the remaining prime constraints are independent.

### 3. Preserve earlier paid label masks and the three-Lambda conversion

For ordered endpoints x,x' and labels i,j define
    Cov_M(x,i;x',j)=sum_b rho(b)h_x,i(b)h_x',j(b)
         -sum_(a:rho_a>0)
               [sum_(b=a mod M)rho(b)h_x,i(b)]
               [sum_(b=a mod M)rho(b)h_x',j(b)]/rho_a.
Expanding the signed edge into four endpoint pairs gives exactly ||g_e-P_M g_e||² as the full signed covariance sum. Apply label selectors after expanding endpoint pairs as in R84.
R83 label incidence bounds and R84 near-proportional bounds are uniform in b,b' (including separate cells). For either removed relation the raw-product absolute subtotal is bounded by a pointwise small marginal times integrated total first kernel. For cell mean products, if sup_(b') sum_(j in forbidden relation to i) h_x',j(b')<=B_N, then
    sum_(j forbidden) sum_(b'=a)rho h_x',j <= B_N rho_a.
The denominator cancels, and sum over cells and i costs B_N sum_b rho g_x<=B_N. This proves the same o_eps(1) absolute covariance payment for shared-label and near-proportional classes as R83/84; the first is applied by fixing i and summing at most two prime incidences. Empty cells omitted. No factor M loss or inverse cell-mass problem. Let C_e,far^M be the signed remaining four-distinct, non-near endpoint covariance sum. Then
    D_pi(F_eps) <= Rtot sum_(e good)c_pi(e)[C_e,far^M]_+
                    +o_(eps,M)(lambda_N).
This is a SUFFICIENT gate only. It is not equivalent to the original signed energy, and a fixed eps does not eliminate R82's small constant error.

R85 normalized-Lambda conversion h^Lambda>=h with integrated difference e_pp,N=o(1) on good histories and sup_b g^Lambda_x(b)<<L²/delta. For raw products, total absolute conversion cost on any fixed label subset <=O(e_pp,N L²/delta). For conditional means the same bound follows cell-by-cell: integrate g^Lambda over each cell, bound by rho_a sup g^Lambda, cancel rho_a, sum integrated differences. This handles both endpoints and all four signed terms, retaining R84 masks. Hence the R85 conversion is valid in this new conditional covariance too. No claim that h^Lambda has a bounded pointwise cap independent of N, or that reference parity cancellation with its cell means alone absorbs a polylogarithmic factor: transfer from original bounded g by integrated errors instead.

### 4. Scope and stop

The new local centering genuinely removes actual covariance of finite residue-class mean profiles from the sufficient bound, but the arithmetic input on remaining true four-distinct correlations is NOT established. Fixed M chosen as a diagnostic local modulus, not a new arithmetic target. No optimization of growing M, reference-only parity, or threshold refinement. For original energy closure still need actual conditional covariance o_eps(lambda_N) for fixed eps down to zero, or a direct signed estimate; ABS and original unselected V^- remain independent. Lichtman–Teravainen shifted-prime results (abstract https://arxiv.org/abs/2009.08969 and journal https://academic.oup.com/qjmath/article/73/2/729/6446139) concern averaged shifts; no verified theorem for the actual fixed center, three slots, and original selectors. NEW_PAID_ABS=0, NEW_SIGNED_ENERGY_CLOSED=0. The cross-domain technique is conditional expectation/orthogonal projection from statistical variance decomposition, with actual arithmetic reference parity justified above rather than assuming probabilistic independence.

## Frozen routes unchanged

Authoritative joint_research_rounds/round_37/stopping_signals_round37_3_5.json inherited unchanged from parent R85.
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Cancelled old 37–50 not inherited; no frozen restart or edits.

## Executed finite diagnostics

5 reduced low-pass row-count checks, 868 exact residue-preserving mark extraction identities, 150 conditional covariance expansion checks (maximum floating discrepancy 2.3092638912203256e-14). Total 1023. The finite examples use surrogate reference weights, not the original asymptotic arithmetic. Reproduce in Node:

    let rc=0,ident=0,cov=0,maxErr=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true};
    const fac=n=>{let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0){n/=p;k++}a.push([p,k]);}if(n>1)a.push([n,1]);return a};
    for(let X of [100,300,1000,3000,10000]){
      let H=Math.floor(X**.65),Y=Math.sqrt(X),seen=new Set(),count=0;
      for(let q=H;q<=2*H;q++)for(let r=1;r<q;r++)if(gcd(r,q)===1&&Math.min(r,q-r)*Y<=q){
        let k=r+"/"+q;if(seen.has(k))throw Error("duplicate");seen.add(k);count++;
      }
      if(count>10*H*H/Y)throw Error("count");rc++;
    }
    for(let M of [3,4,5,6,7,12,30])for(let N=120;N<=240;N+=4){
      let D=250,ps=[];for(let r=7;r<=D;r++)if(prime(r)&&N%r!==0&&gcd(r,M)===1)ps.push(r);
      let J=ps.filter(r=>r%M===1),W=Array(D+1).fill(0n),mu=Array(D+1).fill(0n),R=Array(D+1).fill(0);
      let denom=ps.reduce((s,p)=>s*BigInt(p)**2n,1n);
      for(let d=1;d<=D;d++){
        let f=fac(d);if(f.some(([p,k])=>k!==1||!ps.includes(p)))continue;
        let w=denom;for(let [p] of f)w=w/BigInt(p)**2n*BigInt(p-1);
        W[d]=w;mu[d]=(-1n)**BigInt(f.length);R[d]=f.filter(([p])=>J.includes(p)).length;
      }
      for(let a=0;a<M;a++)if(gcd(a,M)===1){
        let l=0n,rhs=0n;
        for(let d=1;d<=D;d++)if(d%M===a)l+=W[d]*mu[d]*BigInt(R[d]);
        for(let p of J)for(let b=1;b*p<=D;b++)if(b%M===a&&b%p!==0&&W[b])
          rhs-=mu[b]*(W[b]/BigInt(p)**2n)*BigInt(p-1);
        if(l!==rhs)throw Error("AP insertion");ident++;
      }
    }
    for(let M of [2,3,5,7,11])for(let seed=0;seed<30;seed++){
      let n=37,w=Array.from({length:n},(_,b)=>((b*7+seed)%11)/11),
        f=Array.from({length:4},(_,i)=>Array.from({length:n},(_,b)=>((b*13+i*7+seed)%23-11)/11)),
        g=w.map((_,b)=>f.reduce((s,a)=>s+a[b],0)),tot=0,cv=0;
      for(let a=0;a<M;a++){
        let ids=w.map((_,b)=>b).filter(b=>b%M===a),mass=ids.reduce((s,b)=>s+w[b],0);
        if(!mass)continue;
        let means=f.map(v=>ids.reduce((s,b)=>s+w[b]*v[b],0)),mean=means.reduce((s,v)=>s+v,0)/mass;
        tot+=ids.reduce((s,b)=>s+w[b]*(g[b]-mean)**2,0);
        for(let i=0;i<f.length;i++)for(let j=0;j<f.length;j++)
          cv+=ids.reduce((s,b)=>s+w[b]*f[i][b]*f[j][b],0)-means[i]*means[j]/mass;
      }
      let er=Math.abs(tot-cv);maxErr=Math.max(er,maxErr);if(er>1e-9)throw Error("conditional covariance");cov++;
    }
    console.log({rowCountChecks:rc,arithmeticProgressionMarkIdentities:ident,conditionalCovarianceChecks:cov,maxErr});

No independent recertification of inherited estimates, Lean or peer review. R87 entry: genuine signed high-pass prime/Vaughan sampling or original dense four-distinct estimate, and actual residue-conditioned four-distinct covariance or original signed regression/ABS. No more generic low-pass or local-reference refinements. Strong Goldbach NOT_PROVED.
