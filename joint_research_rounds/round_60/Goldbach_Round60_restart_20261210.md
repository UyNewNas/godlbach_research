# Round 60 — mixed-spectrum norm obstruction and exact fixed-centre gcd graph

Date 2026-12-10. Parent 25fedbecb130c8b211cef18337ed28d5ca917b81 (restart from joint R58).
Status NOT_PROVED. Spectrum 60%, Ratios 40% as research priorities, not measured compute. R37.3–37.5 frozen. Original arithmetic targets and inherited stops unchanged. No alteration of previous files or the original archive index.

## 60.1 Spectrum — actual mixed cubic bound and a coherent-spike obstruction

### 1. Actual complete physical source

Retain R32/R41/R42/R55/R57/R58/R59's p-independent complete canonical separable smooth source, true Lambda(d)mu(n), original windows, H=X^(13/20), p~H, tau=N/X, nu_H(p)<<1/H. Z_p(N)=z_p(N;N/X), z_p(j;t)=sum_{r!=0}c_pr(t)e(jr/p), Z=sum_p Z_p. Q/P4 corrections and historical SOURCE remain separate. Count all integer N in [X,2X]; no density normalization. Put L=log X and M=X H^-2=X^-3/10. Bounds with eps absorb divisor losses. The actual previous inputs are:

- R58: sum_p E_p(t)<<H^-1 L^15, same for slow derivative; E_p=sum_r |c_pr|².
- R57/R58: uniform |c_pr|<<H^-1 L^5, |z_p|<<_eps M X^eps.
- R58: sum_{N,p}|Z_p|^4<<_eps X^-1/4+eps.
- R59: sum_{N,p!=q}|Z_p Z_q|²<<L^30.

Thus V(N)=sum_p |Z_p|² obeys sum_N V²<<L^30. Apply standard additive large sieve to the original distinct reduced fractions r/p, spacing >>H^-2. At fixed t the squared norm of sum_p z_p(N;t) on [X,2X] is <<(X+H²) E(t)<< H L^15. Apply the same to slow derivative and use Minkowski with the indicator t<=N/X (restriction to a subinterval only decreases the fixed-t norm). This gives
    sum_N |Z(N)|² << H L^15.

For each orientation of the full mixed multiplicity 3+1 define
    T = sum_N sum_{p!=q} Z_p(N)|Z_p(N)|² conjugate(Z_q(N)).
It equals sum_N (sum_p Z_p|Z_p|²) conjugate(Z) minus sum_{N,p}|Z_p|^4, exactly. Since |sum_p Z_p|Z_p|²|<=sup_p|Z_p| V(N), Cauchy gives
    |T| <<_eps M X^eps (sum_N V²)^.5 (sum_N |Z|²)^.5 + O_eps(X^-1/4+eps)
         <<_eps X^(1/40+eps).                 (60.1.1)
Conjugate orientations obey the same estimate; fixed multiplicity constants harmless. Subtract R59's zero cubic-frequency component O_eps(X^-3/10+eps) to get the same bound for the remaining nonzero cubic-frequency class. For comparison, treating the cubic coefficient energy only via Parseval, sum_p E_cubic,p <= sup|z_p|^4 E, and two separate large sieve estimates would cost H² M² E = X^(1/20+eps), with constant mode handled separately. Using R59's CRT product control halves that exponent deficit. Neither estimate is o(1). No new actual fourth-moment class is paid.

### 2. New abstract countermodel respecting all of the above norm gates

Motivation: coherent spikes / synchronization of periodic signals, rather than independent random phases. This is NOT the original Lambda mu arithmetic. It is stronger as an obstruction to the scalar norm argument than a single narrow-frequency cluster exceeding the R57 cap.

For large integer X, choose K=floor(X^(3/5)) distinct primes p in [H/2,H]; PNT guarantees enough, since X^(3/5)=o(H/log H). Fix an EVEN integer N0 in [X,2X]. Set on active primes (zero on all other primes)
    z_p(n) = M (1_{n=N0 mod p} - 1/p),
    c_pr = M/p * e(-N0 r/p), r=1,...,p-1.
The exact finite Fourier identity follows from orthogonality. These static coefficients respect the original frequency locations, have zero constant Fourier mode, sup |z_p|<=M, coefficient cap M/p<<H^-1, derivative zero, and
    E_p=(p-1) M²/p²,
    E=sum_p E_p << K M²/H << H^-1.
This does not claim the c's are produced by the original common physical sequences. It respects the scalar coefficient, energy and pointwise bounds available in R57–59. For any fixed arc of length <=1/X, at most O(H²/X) reduced fractions lie inside, so its coefficient L1 is << M H/X = X^-13/20, better than the R57 arc cap. Ordinary additive large sieve and R59 CRT apply. R58 same-modulus and exact collisions estimates also hold directly from these bounds. Thus this is not the previous large single-frequency-cluster mechanism.

For real z_p the 3+1 orientation is T=sum_N sum_{p!=q} z_p³ z_q. At N0:
    T_at_N0 >= K(K-1) M^4 (1-O(1/H)) = 1-o(1).
For N!=N0 in [X,2X], at most one active p divides N-N0, because pq>=H²/4 > X. When none divides, all z_p are negative, so every product z_p³ z_q>=0. When exactly one divides, all pairs not involving that prime remain nonnegative. The possible negative terms have absolute total per N <= C M^4 K/H, accounting both orientations (one cubic active, or one linear active). There are at most C K X/H such N (X/H>>1). Hence the negative aggregate is O(M^4 K² X/H²)=O(X^-3/10). Consequently
    T >= 1-o(1).                               (60.1.2)
This even holds if restricting the counted N to even integers. For the zero cubic-frequency component d_p0=mean_{j mod p} z_p(j)^3, |d_p0|<=M³/p, and each static z_q has partial-interval sum O(M) over consecutive integers (over even N too because p odd). So its total is O(K² M⁴/H)=O(H^-1). Subtract it: the actual synthetic NONZERO cubic-frequency mixed subtotal is also >=1-o(1). No cancellation of the obstruction by the paid zero frequency.

At N0 the same synthetic far 2+2 positive sum over |p-q|>floor(X^1/8) is >= (K(K-1)-2K floor(X^1/8)) M^4 (1-O(1/H)) = 1-o(1). All other N contribute nonnegatively to sum |z_p z_q|². Exact collisions in this class have absolute total O(X H^-2)=o(1) by the R58 energy proof; subtracting them still leaves a nonexact subtotal bounded below by 1-o(1). Thus generic scalar norm gates cannot close either remaining class. This is a counterexample to that sufficient-information strategy, NOT a counterexample to original arithmetic or Goldbach.

### 3. Next actual arithmetic attack and stopping

A sharper universal estimate derived solely from these R57–59 scalar bounds cannot prove the required o(1) for the 3+1 nonzero or far 2+2 class. Need information ruling out joint concentration of the actual physical z_p near the same N. Do not merely improve numerical cutoffs, exact collisions, or generic large sieve constants. An approach based on actual common Lambda mu sources must retain their factorization and signs, not assume generic row independence. Literature checked: standard additive large sieve duality (https://kskedlaya.org/ant/chap-largesieve.html), and bilinear Kloosterman/additive-combinatorial estimates (https://doi.org/10.1112/jlms.12753 abstract); no theorem admitted for the required actual source. R45–59 stops remain. Reopen only with true mixed nonexact arithmetic or original historical same-source binding with remaining consumers. Historical SOURCE, actual final negative part, external conditions OPEN. NEW_PAID_ACTUAL_GENERAL_SECTOR=0.

## 60.2 Ratios — reindex the actual joint term by a large gcd and test a coupling obstruction

Fixed each sufficiently large even N, retain Omega_N, omega_m, Z_N, A_c, B_c, A_c^kappa, w, chi, eta, J_c, rho_c, D<=N^(2/3), all original masks and full small factor history x, actual W(b), H_{x,r}(b), t_x, pi(x), original ABS, T4^sep/V^- and signed fiber energy. Use R53–59 definitions and typical history domain unchanged. NEW_PAID_ABS=0.

### 1. Exact arithmetic reindex, no independent translate

Within actual cell C=(I,a mod Q), distinct marked primes r,s in (y,N^1/8] and a common actual rough squarefree b yield two actual primes P=N-A_x r b, P'=N-A_x s b. Put g=gcd(N-P,N-P'). Since r,s are distinct primes:
    g=A_x b, r=(N-P)/g, s=(N-P')/g.             (60.2.1)
Thus for fixed history x the mapping from (r,s,b) to ordered distinct actual prime endpoints (P,P') is injective. Its inverse uses exactly g/A_x, and is admitted only if g divisible by A_x, r,s are distinct marked primes in the original range, b=g/A_x is in C and satisfies all original roughness/squarefree/coprimality constraints, and the original masks admit the terms. No condition is dropped. Where x is the full squarefree small-prime support, A_x equals the <=y prime part of g, so that history too is recovered. Do not use that extension if the historical interface has additional non-product labels.

Let h_r=sum_{b in C} W(b) H_r(b), W_C=sum_C W>0. For any original far pair set F_C, the positive joint subtotal J_C=sum_{(r,s) in F_C}sum_C W H_r H_s can therefore be written as a weighted sum over these ordered distinct prime pairs with exact gcd g and recovered r,s,b, weight W(g/A_x) H_{x,r}(g/A_x) H_{x,s}(g/A_x). The far constraint |r-s|>floor(sqrt y) and every original selector remain. The original centered subtotal is exactly J_C - (sum_{(r,s) in F_C}h_r h_s)/W_C. The negative term is NOT an identical-gcd sum: the independent first moments involve possibly different b,b'. Cannot replace it with the same gcd counting formula. For typical histories and actual b>=N^(.8) (R54 domain), g>=N^(.8), well above square-root modulus. This reframing reveals a common large-modulus two-prime graph, not a proof of mixing.

### 2. Collision probability formulation on the actual weighted rows

For h_r,h_s>0 put q_r(b)=W(b)H_r(b)/h_r on the positive reference support; similarly q_s. Let q_0(b)=W(b)/W_C. These are probability laws on the original cell. Then exactly
    K_C(r,s) = (h_r h_s/W_C) [sum_{b:W>0} q_r(b)q_s(b)/q_0(b) - 1].   (60.2.2)
Rows with h=0 have K=0. No reference distribution substituted for actual primes; this is simply the weighted common-cofactor collision statistic. The R59 local zero-product pairs have zero overlap. To pay remaining actual covariance one needs the weighted aggregate of these actual overlap deviations, not just control of h_r or h_s. This is an equivalent diagnostic, not an additional sufficient target that can replace the original arithmetic.

Test the marginal-only approach by a finite surrogate: a cell of 2k equal-weight sites, two rows each supported on k sites, with identical positive row cap B. Both rows have h=kB. When supports coincide, K=+kB²/2; if disjoint, K=-kB²/2, with exactly identical first moments. Can repeat separately inside each prescribed coarse congruence cell, so knowing all those first moments alone is not enough. This is not a prime-pattern counterexample; no claim of actual compatible prime masks realizing the synthetic arrangement. It only proves lack of inference from first moments alone.

### 3. Literature transfer and stop

Searched recent multilinear-weight prime AP work (https://arxiv.org/abs/2611.29075, abstract: bilinear weights up to x^(8/15-eps) in a specified region), and fixed-residue large-modulus AP work (https://doi.org/10.1090/memo/1542), plus parity barrier context (https://arxiv.org/abs/1407.4897). No theorem admitted: the gcd formulation has g>=N^.8 in the stated typical b-domain and actual residue N modulo g, two true prime endpoints with full masks; the cited abstract does not provide this two-prime estimate, and uniformity in the growing centre N and actual weights has not been verified. For individual moduli A_x r in the original marked-prime formulation, first-moment AP estimates, even if uniform in N, do not give the required matched common-cofactor overlap. No signed actual correlation, ABS, B coverage, T4^sep/V^- or signed energy payment. Stop marginal-only / local-factor / independent-translate substitution. Reopen only an actual fixed-N weighted arithmetic estimate paying original ABS/deficit/correlation or signed energy. Preserve R42–59 stop/restart. The exact gcd graph and overlap statistic are research diagnostics, not new closure of an obligation.

## Freeze / restart ledger

- 37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
- 37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: restart only actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
- 37.5 quaternion / actual prime graph FROZEN_NO_ADMITTED_RESTART: restart only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original freeze: ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 remain excluded. No new external hypotheses treated as proven.

## Finite checks executed and reproducibility

Executed 447 exact rational-scaled cubic contraction tests, 5326 actual finite prime-pair gcd checks (small toy ranges, not the original asymptotic windows), and 21609 marginal covariance model tests (some repeated identical model sizes, NOT independent cases). Reproduce in Node:
    
    const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
    const ps=[11,13,17,19,23],P=ps.reduce((a,p)=>a*BigInt(p),1n);
    let tests=0,checks=0,actualPairs=0;
    for(let x=30;x<=115;x+=5)for(let n0=x;n0<=2*x;n0+=3){
      let direct=0n,formula=0n;
      for(let n=x;n<=2*x;n++){
        const z=ps.map(p=>((n-n0)%p===0?BigInt(p-1):-1n)*(P/BigInt(p)));
        const total=z.reduce((a,b)=>a+b,0n);
        const cube=z.reduce((a,b)=>a+b*b*b,0n);
        const fourth=z.reduce((a,b)=>a+b*b*b*b,0n);
        formula+=cube*total-fourth;
        for(let i=0;i<ps.length;i++)for(let j=0;j<ps.length;j++)
          if(i!==j)direct+=z[i]**3n*z[j];
        if(n!==n0&&ps.filter(p=>(n-n0)%p===0).length>1)
          throw Error("multiple divisibility");
      }
      if(direct!==formula)throw Error("cubic contraction");tests++;
    }
    const primes=Array.from({length:501},(_,i)=>i).filter(n=>n>=2&&
      Array.from({length:Math.floor(Math.sqrt(n))-1},(_,i)=>i+2).every(d=>n%d!==0));
    for(let N=50;N<=500;N+=2)for(const A of [1,3,5,7,15])
      for(const r of [11,13,17,19])for(const s of [11,13,17,19])if(r!==s)
      for(let b=2;A*Math.max(r,s)*b<N;b++){
        const p=N-A*r*b,q=N-A*s*b;
        if(!primes.includes(p)||!primes.includes(q))continue;
        const g=gcd(N-p,N-q);
        if(g!==A*b||(N-p)/g!==r||(N-q)/g!==s)throw Error("gcd");actualPairs++;
      }
    for(let i=1;i<50;i++)for(let j=1;j<50;j++)for(let k=1;k<10;k++){
      const means=k,W=2*k,aligned=k*W-means*means,disjoint=-means*means;
      if(aligned!==k*k||disjoint!==-k*k)throw Error("covariance");checks++;
    }
    console.log({cubicExactTests:tests,actualPrimePairGcdTests:actualPairs,covarianceModelTests:checks});

No Lean, independent review, or peer review. These finite identity checks are not certification of inherited inputs or asymptotics. R61 should attack actual joint concentration using the common factorized physical source, and true fixed-centre weighted prime overlap or the original ABS via actual arithmetic, not optimize the proved abstract obstruction.
