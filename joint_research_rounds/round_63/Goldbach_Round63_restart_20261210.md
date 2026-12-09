# Round 63 — four-distinct frequency-pair contraction and actual cross-parity cofactor transport

Date 2026-12-10. Parent 92dc958e7682c33fe61431770d9979e06d496ec4. NOT_PROVED.
Research emphasis spectrum 60%, Ratios 40%, not measured compute. Preserve original arithmetic targets, R45–62 stops and R37.3–37.5 freezes. One standalone restart round; old archive index and all prior files unchanged.

## 63.1 Spectrum — a genuine four-distinct subcollection, via local frequency-pair degree

### 1. Original source and inherited gates

Retain exactly R32/R41/R42/R55–62 fixed, complete, p-independent canonical smooth physical sequences lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40,M_i~X^1/2,K_i~X^13/40, p~H=X^13/20, t=N/X. Original actual nu_H(p)<<H^-1 (no prime renormalization), c_pr(t)=nu_H(p)U_1 U_2/(X t p), nonzero rows, Z_p(N)=sum_{r!=0}c_pr(N/X)e(Nr/p), Z=sum_p Z_p. Original Q/P4 separate; historical SOURCE and final negativity still open. R62 pays all repeated-modulus classes in this explicit unprojected source. Do not reopen their estimates.

Let I be the complete actual row set i=(p,r), alpha_i=r/p, c_i(t)=c_pr(t), p_i=p, L=log X. Distinct alpha_i have circular spacing >>H^-2. R62 gives, uniformly in t,
    E(t)=sum_i |c_i(t)|² << X^-19/20 L^12.
For V(N)=sum_p |Z_p(N)|², R62 also gives
    sum_N V << X^1/20 L^12,
    sum_N |Z|² << X^7/20 L^12.
All sums in N are counting sums over [X,2X], not normalized. No additional derivative estimate is needed for the following pointwise coefficient contraction.

### 2. Four-distinct short pair-frequency contraction

Write a_i(N)=c_i(N/X)e(N alpha_i). Consider the ORIGINAL four-distinct expansion with a fixed pair of positions, e.g. positions 1,2 in a_i a_j conjugate(a_k a_l), or positions 1,3. Select that pair when its signed pair frequency lies in a fixed circle arc A of length delta. The arc may be located anywhere. This is a linear selection of the actual four-frequency expansion, not a change of the underlying canonical sequence or of Q. The other two frequency positions are entirely unrestricted except for four distinct moduli. For same-sign positions the pair condition is alpha_i+alpha_j in A; for opposite-sign it is alpha_i-alpha_j in A. Other conjugate orientations reduce by conjugation/renaming. Let T_pair(A) be that selected ordered signed subtotal.

For each i there are at most D_A=O(1+delta H²) eligible j by spacing (translation or reflection of A); conversely each j has at most D_A eligible i. Restrict p_i!=p_j as required. At any t, Cauchy on this bipartite incidence relation gives
    sum_{i,j eligible,p_i!=p_j}|c_i(t)c_j(t)|
       <= [sum_edges |c_i|² sum_edges |c_j|²]^.5
       <= D_A E(t).                                 (63.1.1)
No prime distribution in short arcs and no independence of phases assumed.

For selected i,j fix their two distinct moduli p,q. Summing the OTHER two unrestricted frequencies over their respective moduli gives exactly a contraction. Put S=Z-Z_p-Z_q. In the same-sign selected-pair case the remaining two conjugated positions sum to
    conjugate(S)² - sum_{s!=p,q} conjugate(Z_s)².
In the opposite-sign selected-pair case the remaining two positions sum to
    |S|² - sum_{s!=p,q}|Z_s|².
These are exact since the other two moduli must differ from each other and from p,q. Each expression has absolute value <= 2|Z|²+5V by |Z_p+Z_q|²<=2V. In particular the modulus exclusion does not permit blindly replacing the remaining factors by |Z|²; the correction above retains all distinctness constraints.

Bound only the selected pair in absolute value; sum the other pair with its actual signs first. Thus
    |T_pair(A)| <= C sup_t(D_A E(t)) sum_N(|Z|²+V)
                 << (1+delta H²) X^(-3/5) L^24.    (63.1.2)
For example delta=X^-4/5, so D_A=O(X^1/2), and
    |T_pair(A)| << X^-1/10 L^24.                     (63.1.3)
For delta=1/X the bound is O(X^-3/10 L^24). These are actual four-distinct signed subtotals; R62's repeated-modulus ledger does not overlap them. This is not a termwise absolute estimate over all four frequencies. The new input is R62's actual smooth-factor energy combined with local pair spacing and exact partial summation over the other pair. It pays one designated pair arc and its complement remains the exact residual. A finite number of such selected subtotals can be separately bounded, but arbitrary unions/intersections of different pair conditions require new proof; do not add overlapping payments.

### 3. Why the actual four-way near collision is still open

The full target T1111 involves alpha_i+alpha_j-alpha_k-alpha_l close to 0 with four distinct moduli. Neither pair sum need be close to any fixed arc; centering the arc at alpha_k+alpha_l makes it depend on the other two individual frequencies, invalidating the unrestricted contraction above. For a fixed k,l, (63.1.1) still bounds the absolute pair mass near that centre by D_A E(t). However summing the absolute other pair mass costs (sum_i |c_i|)²<<L^20 (R62). At scale 1/X, the elementary geometric-sum factor X then yields only the order X * X^3/10 * X^-19/20 = X^7/20 times logs for the near-collision absolute cost, even with static coefficients. This is an upper-bound budget, not a lower bound on actual correlations. Slow derivative does not magically yield the missing saving. Cannot cover the entire circle with many fixed arcs and add small estimates as if the arc count were constant.

Literature search this turn: Fouvry–Radziwill, Level of distribution of unbalanced convolutions, https://arxiv.org/abs/1811.08672 (abstract: specific weak level 1/2+1/66 and applications with sieve weights); https://doi.org/10.1112/S0010437X2500747X, Smooth numbers in arithmetic progressions to large moduli (abstract/excerpt on triple convolution and dispersion). Neither supplied an admitted bound for the original four-distinct signed additive-frequency consumer; multiplicative convolution/AP distribution is not automatically a four-frequency correlation. The actual proof above is elementary given inherited R62. Stop further fixed-arc width tuning; only an original remaining four-distinct arithmetic estimate paying the residual, or verified original historical mapping, qualifies as core progress. The entire fourth moment, original final negative part, historical SOURCE and external conditions remain OPEN. NEW_FULL_MULTIPLICITY_CLASSES=0; new partial four-distinct signed bound (63.1.3).

## 63.2 Ratios — cross-parity transport using actual DISTINCT integers, not representation changes

### 1. Exact normalized marked extraction

Fixed each sufficiently large even N. All original R53–62 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3), full small history X=x, A_x, B_y(m), actual prime P=N-m and masks unchanged. Original F(x)=E[U|X=x], U=v(m)mu(B_y(m)), v=w_N(N-m)kappa_N(m) in [0,1] as in R53–56. Original R=R(m) counts true marked primes y<r<=z=N^1/8, ell=log u. Retain original ABS, T4^sep/V^- and signed fiber energy. NEW_PAID_ABS=0.

Instead of the deterministic approximate normalization ell^k/k! of R62, use exact conditional normalization by binom(R,k) per actual m, restricted to R>=2 for both k=1 and k=2. This does not modify the original measure or observable; it defines two auxiliary pushforward measures on the SAME cofactor space:
    Q_k(x,b) =
       E[ 1_{R>=2} v(m)/binom(R,k)
          * sum_{S subset of marked primes of m, |S|=k}
                     1_{b=B_y(m)/prod_{r in S} r}
          | X=x ].
If the fiber has zero mass define Q_k=0. All actual original weights, true P and masks are retained. These finite measures are nonnegative, not renormalized to unit mass. Their total mass is exactly the same:
    M_x=sum_b Q_1(x,b)=sum_b Q_2(x,b)
       =E[1_{R>=2} v(m)|X=x].
Define F_*(x)=E[1_{R>=2} U|X=x]. Squarefreeness and removal of distinct marked primes imply
    sum_b mu(b) Q_1(x,b) = -F_*(x),
    sum_b mu(b) Q_2(x,b) = +F_*(x).
Therefore
    2 F_*(x)=sum_b mu(b)[Q_2(x,b)-Q_1(x,b)].
R29 concentration R/ell->1 in probability, ell->infinity, gives E_pi |F-F_*|<=P_N(R<2)=o(1), without assigning any rate or a relative estimate to each fiber.

### 2. Actual cross-parity coupling and sufficient original consumer

Define C_x=sum_b min(Q_1(x,b),Q_2(x,b)). This is the largest mass that can be paired at identical b between these two positive measures: any pairing on the diagonal has mass at most the min pointwise, and pairing that mass at each b achieves it. If desired lift each matched b to actual marked configurations by taking the product of their actual conditional weights at b; no artificial edge or new prime is introduced. For equal masses M_x, the unmatched mass per side is M_x-C_x=1/2 sum_b|Q_1-Q_2|. The signed contributions of the common mass cancel exactly, yielding
    |F_*(x)| <= M_x-C_x = (1/2)||Q_1(x,.)-Q_2(x,.)||_1.
Consequently
    E_pi |F| <= E_pi(M_x-C_x)+o(1).                  (63.2.1)
If actual weighted overlap deficit on RHS could be proved o(1), the original bounded F would be o(1) in L1(pi) and the inherited R28/R29 bounded energy continuity (as used in R54) would pay the original signed energy relative to zero. This is a sufficient route for the ORIGINAL consumer, not a necessary condition or replacement for ABS. It is an exact transport inequality inspired by maximal coupling, not a proven closeness result.

### 3. The coupling really crosses original parity, with arithmetic admission constraints

At a common b a one-mark configuration has m_1=A_x b r, a two-mark configuration m_2=A_x b s t, r,s,t true marked primes; s!=t, all coprime to b. Both actual reflected endpoints P_1=N-m_1 and P_2=N-m_2 are prime and carry their original full selectors. Then mu(B_y(m_1))=-mu(b) whereas mu(B_y(m_2))=+mu(b); original parities differ. m_1!=m_2 by prime versus product, unlike R62 representation-only moves. Original central window alpha N<=m_i<=beta N requires
    alpha/beta <= r/(s t) <= beta/alpha.
For sufficiently large y, if r=s or r=t then the other marked prime >y would violate this fixed ratio. Hence any actual matched pair has r,s,t all distinct and
    gcd(N-P_1,N-P_2)=A_x b.
The graph is across genuine opposite-parity integers, not the parity-invariant R61 common-prime-endpoint graph.

One necessary upper-range constraint on a two-mark configuration is s t <= (beta/alpha) z. The fraction of two-mark selections with s t>z is o(1) in original averaged mass: if s t>z, one selected factor exceeds sqrt(z)=N^1/16, of which there are at most 16 in any m<=N. Given R>=2 the fraction of pairs containing such a factor is <=min(1,32/R). Its expectation tends to zero by R/ell concentration, with v<=1. This does not pay the overlap deficit; it only shows this one upper-range support obstruction is negligible. Conversely if marks are all restricted to a single fixed-ratio band (Y,CY] then the one-mark and two-mark projected b supports are disjoint for large Y because products of two marks exceed all single marks by an unbounded ratio. Such a restricted-band coupling cannot work. This is not a claim that the full original broad mark-range supports are disjoint.

The remaining issue is actual mass matching with r~s t and the two TRUE reflected prime patterns N-A_x b r and N-A_x b s t, weights and masks intact. Neither R29 count concentration nor individual prime AP first moments proves their pushforward measures close in L1. No quantitative lower bound for C_x sufficient for (63.2.1) obtained. Literature check: https://doi.org/10.48550/arXiv.2009.08969 (Möbius on shifted primes; explicitly averaged results), https://www.sciencedirect.com/science/article/pii/S0022314X17302135 (fixed-shift parity conjecture and EH conditional implication). Neither addresses the growing fixed-centre, weighted common-b one-vs-two mark pattern. The finite coupling argument is self-contained. Preserve all earlier stops; stop using representation-only parity moves, narrow-band coupling, and moment/marginal-only arguments as proof. Reopen only actual fixed-N weighted arithmetic paying original ABS/deficit/correlation or signed energy. NEW_PAID_ABS=0. No claim that original ABS follows solely from the auxiliary signed energy estimate.

## Frozen routes (unchanged)

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Full original conditions: ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

15000 exact complex-integer pair contractions, 2853 actual finite prime-reflection toy transport cases (2042 nonempty), 465 common-cofactor occurrences. Tests use surrogate positive weights and small windows, not original asymptotic masks or verification of the new upper bound. Reproduce in Node:
    
    const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],sub=(a,b)=>add(a,neg(b)),
      mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],
      eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=a=>a.reduce(add,[0n,0n]);
    let tests=0,transportTests=0,overlap=0,examples=0;
    for(let seed=0;seed<250;seed++){
      let z=Array.from({length:6},(_,i)=>[BigInt((seed*7+i*13)%17-8),BigInt((seed*11+i*5)%13-6)]);
      for(let p=0;p<6;p++)for(let q=0;q<6;q++)if(p!==q){
        const v=z.filter((_,i)=>i!==p&&i!==q),s=sum(v);
        for(const same of [false,true]){
          let direct=[0n,0n];
          for(let j=0;j<v.length;j++)for(let k=0;k<v.length;k++)if(j!==k)
            direct=add(direct,mul(same?conj(v[j]):v[j],conj(v[k])));
          let compact=sub(mul(same?conj(s):s,conj(s)),sum(v.map(a=>mul(same?conj(a):a,conj(a)))));
          if(!eq(direct,compact))throw Error("contraction");tests++;
        }
      }
    }
    const isPrime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}return n>1?-s:s}
    for(let N=100;N<=2000;N+=2)for(let A of [1,3,5]){
      const Q1=new Map(),Q2=new Map();let F=0;const inc=(Q,b,w)=>Q.set(b,(Q.get(b)||0)+w);
      for(let B=1;A*B<=0.8*N;B++){
        if(A*B<0.2*N||!mu(B)||gcd(B,6*A*N)!==1||!isPrime(N-A*B))continue;
        const rs=[5,7,11,13,17,19].filter(r=>B%r===0);let R=rs.length;
        if(R<2)continue;let w=1+(B%5);F+=60*w*mu(B);
        for(const r of rs)inc(Q1,B/r,60*w/R);
        for(let i=0;i<R;i++)for(let j=i+1;j<R;j++)inc(Q2,B/(rs[i]*rs[j]),120*w/(R*(R-1)));
      }
      let S1=0,S2=0,W1=0,W2=0,L1=0,c=0;
      for(const b of new Set([...Q1.keys(),...Q2.keys()])){
        let a=Q1.get(b)||0,d=Q2.get(b)||0;S1+=mu(b)*a;S2+=mu(b)*d;
        W1+=a;W2+=d;L1+=Math.abs(a-d);c+=Math.min(a,d);if(a&&d)overlap++;
      }
      if(S1!==-F||S2!==F||W1!==W2||2*Math.abs(F)>L1||L1!==2*(W1-c))throw Error("transport");
      if(W1)examples++;transportTests++;
    }
    console.log({complexPairContractions:tests,transportTests,nonemptyTransportCases:examples,commonCofactors:overlap});

No independent review, Lean or peer review. Inherited inputs not independently re-certified. Next R64: genuine four-way signed near-collision estimate without freezing the other pair's individual frequencies, and actual original weighted one-vs-two mark overlap or direct original fixed-N signed correlation. NOT_PROVED.
