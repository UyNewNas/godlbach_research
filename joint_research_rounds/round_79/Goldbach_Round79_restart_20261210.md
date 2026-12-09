# Round 79 — centered zero-residue projection norm deletion and parity-resolved necessary supply conditions

Date 2026-12-10. Parent 5b3d7d27824d61c4278335acd23c42516a9e646c. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not metered compute. All original arithmetic targets, R45–78 stops, R37.3–37.5 frozen conditions retained. Standalone archive; no previous file/index modified.

## 79.1 Spectrum — delete the centered zero residue of the actual remaining p-dependent source

### Original domain and scope

Retain R32/R41/R42/R55–78 complete canonical smooth lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X. Original nu_H(p)<<1/H, no prime renormalization, c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, U_i(theta;t)=sum lambda_i(m;t)e(-m theta). Original Q/P4 separate; historical SOURCE/final positivity/external inputs OPEN. R77 and R78 combined deletion leaves the original six-factor summands with gcd(m1,m2)<G=X^9/20 and no small positive modular D-ratio bD2=aD1 mod p with 1<=a,b<=R=X^1/40; also retain only rows outside S, the paid R75/76 auxiliary teeth. Do not alter original factor windows. All counting norms unnormalized. R78 read directly, previous estimates inherited, not independently recertified.

For this round, first form the remaining physical selector for each p BEFORE the frequency restriction outside S. Let A_p(z;t) be its exact signed residue mass on m1+m2=z mod p. Let A_p^all be the corresponding original full physical residue mass, A_p^G the large-gcd physical mass, A_p^rat,<G the small positive modular ratio mass within gcd<G. Exact identity A_p=A_p^all-A_p^G-A_p^rat,<G. Define for any residue vector its centered version C_p(z;t)=A_p(z;t)-p^-1 sum_v A_p(v;t), and b_p(t)=C_p(0;t). On nonzero r the additive Fourier transform of C_p equals that of A_p exactly. Our new component is the single coordinate b_p(t) delta_0 of C_p. It is a linear projection, NOT the raw physical selector p|m1+m2: subtracting the residue average is essential. It is not a new application of Q/P4 or a change to the original target; the complementary coordinate vector is C_p-b_p delta_0 and may not have zero total sum. Its transform on r!=0 is used as-is.

### Actual cross-modulus L1 bound for the projected coefficient

For the original complete vector,
    b_p^all(t)=p^-1 sum_{r!=0} U_1(r/p;t) U_2(r/p;t)
exactly by finite orthogonality; r=0 is removed BEFORE estimating. R55 common physical additive large-sieve bound sum_{p,r!=0}|U_i|²<<H² X L^10, L=log X, also for the first slow t derivative. Cauchy and product rule give
    sum_p (|b_p^all(t)|+|(b_p^all)'(t)|) << H X L^10.
One cannot infer this bound for the raw A_p^all(0), because its r=0 contribution can be too large. No uniform AP Mobius cancellation is assumed.

R77 actual large-gcd divisor count yields |D_G(j;t)|+|partial_t D_G(j;t)|<<_eps X^(1+eps)/G; each residue contains O(X/H) possible j. Therefore the absolute centered zero contribution and its derivative are O_eps(X^(2+eps)/(HG)), including the residue mean, with sum over p O_eps(X^(2+eps)/G). R78 actual small positive modular ratio selector has zero mass at residue 0, even with gcd<G, and total absolute mass and derivative <=X^(2+eps)R²/H. Its centered zero contribution thus has sum over p O_eps(X^(2+eps)R²/H). Both these exponents (1.55 and 1.4 respectively) are strictly less than 1.65 for HX. Consequently by the exact physical subtraction,
    sum_p (|b_p(t)|+|b'_p(t)|) <<_eps H X^(1+eps).
Integrate the fundamental theorem of calculus on [1,2] to obtain
    sum_p sup_t |b_p(t)| <<_eps H X^(1+eps).       (79.1.1)
Independently, for each p and residue z, fixing m1<=CX leaves O(X/H) positive possibilities for m2 in one residue, and the original grouped divisor envelopes remain valid under any of the fixed physical masks. Thus |A_p(z;t)|<=O_eps(X^(2+eps)/H), same for its mean and first derivative. In particular
    sup_(p,t)|b_p(t)| <<_eps X^(2+eps)/H.           (79.1.2)
This proof distinguishes an actual common-source large sieve for b^all from positive bounds on the two p-dependent deleted masks. No common sequence is invented for the remaining masked source.

### Full projected zero slot and intersection with the already paid frequency teeth

The output of the zero slot with all original r!=0 retained is exactly
    Z0(N)=sum_p nu_H(p)b_p(N/X)/(Np) [p 1_{p|N}-1].
There is at most one p~H dividing N in the counting interval [X,2X], since the product of any two such primes exceeds 2X for large X. With |nu_H(p)|<<1/H, N~X, (79.1.1–2),
    sup_N |Z0(N)| <<_eps X^(1+eps)/H² + X^eps/H
                         << X^(-3/10+eps).
Hence
    sum_N |Z0(N)|⁴ <<_eps X^(-1/5+eps)=o(1).       (79.1.3)
There is no need to assume the zero residue is rare in every individual physical source. The saving is in the actual centered output.

To subtract this projection from the R78 survivor we need the S intersection; the preceding complete-r orthogonality cannot be used after selecting S. For a fixed p, let S_p={r: (p,r) in S}, M_p=|S_p|. All auxiliary reduced denominators q in S are <=C' X^.39, p>>q. Closeness ||r/p-j/q||<=C/X is equivalent to a nonzero signed integer h modulo pq with |h|<=C pq/X. Since (p,q)=1, each h determines at most one (r,j) via CRT; h=0 impossible. Hence for each q at most O(pq/X) rows, including none if the bound is <1. Summing even over ALL integers q<=C' X^.39 gives
    M_p << (H/X) X^.78 = X^.43.
For the fixed subset S_p the periodic sum K_p(N)=sum_(r in S_p)e(Nr/p) has sup<=M_p and exact period mean square M_p. Since p<X, its counting fourth moment on [X,2X] is <=C X M_p³ by complete periods and one partial. These estimates do not require distinct q teeth or random signs. Therefore, using Minkowski over original p, with the slow b_p bounded by its sup,
    ||Z0,S||_4 <= sum_p O(sup_t|b_p|/(XH²)) * (X M_p³)^1/4
       <<_eps (X^.25 X^(.43*3/4))/H * X^eps
       = X^(-31/400+eps).
Thus sum_N |Z0,S|⁴<<_eps X^(-31/100+eps)=o(1). Subtracting the projection on the actual surviving rows outside S costs ||Z0-Z0,S||_4=o(1). This explicitly accounts for the previous physical masks and frequency intersection, without reusing a full-row orthogonality formula on a partial row set.

Original full fourth norm is now equivalent to the original R78 survivor with its centered zero coordinate set to zero on each p before frequency selection. This is a legitimate norm deletion, not an assertion that fourth powers differ by o(1) absent a complementary bound. No raw zero-residue pair deletion claimed; no new full original p-multiplicity class or full historical SOURCE bound. NEW_CENTERED_RESIDUE_PROJECTION_NORM_CLOSED=1. The surviving nonzero residue vector still contains dense signed correlations. Do not optimize small residue sets or move to arbitrary new centering conventions as a proxy for full cancellation. Need actual dense arithmetic on remaining source or original full consumer. Cross-domain technique is projection onto a coordinate in residue space and exact periodic Fourier norm, no stochastic mixing or random phase assumption.

## 79.2 Ratios — parity-resolved actual supply conditions forced by the original lower-deficit gate

Fixed each sufficiently large even N. Original R28–29/R36/R53–78 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, actual histories and masks preserved. Original ABS G_bad=o(Z_N/ell²), signed energy D_pi(F)=o(lambda_N), stronger rate obligations unchanged. NEW_PAID_ABS=0.
Read R36 directly: V_N^- =sum_c rho_c/(J_c m_c)(sigma_c m_c-B_c)_+², sufficient at o(Z_N). R78 proves
    V_N^- = ell² sum_c W_c [1-T a(c)]_+² + o(Z_N),
where W_c=rho_c m_c/J_c, M=Z_N/ell², a(c)=A_c/m_c the original UNSELECTED density, bounded 0<=a<=C_E, and T=T_*^D is the R77 long-mark insertion restricted to rc<=D. The error O(Z_N/sqrt(ell)) does not pay a stronger o(Z_N/t) rate. Original selected A_c^kappa is not substituted for A_c. Define sign epsilon(c)=(-1)^k_c where k_c is the number of rough prime factors p>y. This is the rough-core parity, not parity of the integer c and not total Mobius sign including its small factors.

### Reference parity balance at the ORIGINAL weighted scale

Let f=f_delta and R_sing(c)=prod_{p|c,p>2}(p-1)/(p-2). From original R36 m_c and rho_c,
    rho_c / log(N/c) = L^-1(1+O(1/L))
uniformly on c<=N^2/3, L=log N (since log(beta N)=L+O(1) and log(N/c)>=L/3). Thus rho_c m_c=(a0 N S2(N)/L) f(c)R_sing(c)/c * (1+O(1/L)).
The reference m_c/Z_N is bounded by a fixed multiple of the positive Euler weight f(c)R_sing(c)/(t c), t=delta L. Its total mass O(1) from R71. For k_c the full rough prime count, the positive product bound with tilt s^k (fixed s>0) gives
    sum_c (m_c/Z_N) s^k_c <<_s exp((s-1)(ell+O(1))).
Indeed the total local rough weight over y<p<=N^2/3 excluding p|N is ell+O(1) by Mertens, the singular correction O(sum p^-2), and sum_{p>y}p^(-1-delta)=o(1) by inherited R29 estimate. This upper product can include all eligible rough primes up to N^2/3 even if actual D smaller: positivity preserves the bound without assuming k concentration under a normalized probability or reference lower mass. The same positive Chernoff argument as R74/75 implies reference mass outside k_c/ell near 1 exponentially small in ell. In the central region J_c=(k_c+2)(k_c+3)/2 gives ell²/J_c near 2; on lower tail ell²/J_c<=ell²/3, and upper tail bounded. Taking first N large then tolerance small proves
    sum_c |W_c - (2a0 N S2(N)/(L ell²))*f(c)R_sing(c)/c| = o(M).  (79.2.1)
All constants uniform over original D. This does not assert W has nonvanishing total.

Split c=A d into the complete small part and the rough part. On d<=N^2/3 the rough singular multiplier R_sing(d)=1+o(1) uniformly because at most u factors, each >y and u/y=o(1). For each fixed A the R72 proved reference parity theorem gives
    sum_{d<=D/A, rough, (d,N)=1} mu(d) mu²(d) f(d)/d = o(u)
uniformly in the cutoff, using its harmonic measure normalized by 1/u. The omitted core c=1 costs O(N S2(N)/(L ell²))=o(M) since t->infty. Sum over all A with weights f(A)R_sing(A)/A, bounded by C_y<<delta log y=t/u. With (79.2.1), this yields
    sum_c W_c epsilon(c)=o(M).
If W_+=sum_{epsilon=+1}W_c, W_-=sum_{epsilon=-1}W_c, then W_+=W_-= (1/2) sum W_c +o(M), in the sense of equality up to o(M). This is a reference parity statement, NOT parity balance for A or A^kappa.

### Exact actual reverse incidence with long marks

Use J_* from R77, y<r<=Y_*=exp(L/sqrt(ell)), r prime not dividing N, w_r=f(r)/r, B_*=sum w_r~ell. For an eligible child d and each valid marked divisor r, parent c=d/r>1 is eligible. Exact ratio of the original reference weights is
    w_r W_(d/r)/W_d =
      (r-2)/(r-1) * [ (rho_(d/r)/log(N/(d/r))) / (rho_d/log(N/d)) ]
      * J_d/J_(d/r).
The middle factor is 1+O(1/L) uniformly. J ratio is (k_d+3)/(k_d+1), bounded and 1+O(1/k_d). The number R_*(d) of J_* marks satisfies
    sum_d W_d |R_*(d)/B_*-1|=o(M).
Proof is the same positive Euler tilt as above with local mean B_*+o(1), using R77 evaluation of B_* and singular correction. Exponential lower tail handles J_d, upper tail first moment controlled by a slightly smaller positive exponential tilt, and central region by arbitrarily small tolerance and sum W=O(M). Since 0<=a<=C_E, the same statements hold with W_d a(d). Children with R_* below B_*/2 or with parent 1 have negligible total incidence at scale M (for the latter d=r, R_*=1). On the other children the displayed ratios are 1+o(1) uniformly. For either sign s in {+1,-1}, reindex the ACTUAL weighted sum by child:
    sum_(epsilon(c)=s) W_c T a(c)
      = sum_(epsilon(d)=-s) W_d a(d) *
          [1/B_* sum_(r|d, r in J_*, d/r>1) w_r W_(d/r)/W_d]
      = A_{-s}^{wt}+o(M),                          (79.2.2)
where A_s^{wt}=sum_(epsilon(c)=s) W_c a(c)=sum_(epsilon(c)=s) rho_c A_c/J_c. Every r deletion flips rough parity exactly by squarefreeness. No replacing N-rcq by a different prime, no stationarity assumption. All original c and children rc<=D; this is the original long-band consumer with its previously paid boundary. No actual lower bound for either A_s^{wt} obtained.

### A necessary parity-resolved lower bound for V^-, and a precise obstruction

Let L_s=sum_(epsilon(c)=s) W_c [1-T a(c)]_+². Cauchy and positivity imply
    (W_s - sum_(epsilon(c)=s)W_c T a(c))_+ <= sqrt(W_s L_s).
If W_s=0 the inequality is trivially zero. Combining (79.2.2) and the R78 identity (ell²(L_++L_-)=V_N^-+o(Z_N)), we obtain for both s
    (W_s-A_{-s}^{wt})_+ <= sqrt(W_s V_N^-/ell²)+o(M). (79.2.3)
To justify the error under the square root, W_s=O(M), and sqrt(W_s o(M))=o(M); take absolute error if needed. The actual V_N^- is nonnegative. In particular V_N^-=o(Z_N) forces BOTH
    A_+^{wt} >= (1/2)sum W_c - o(M),
    A_-^{wt} >= (1/2)sum W_c - o(M).
If additionally total unselected weighted supply is asymptotic to sum W_c (NOT established), then these two necessary inequalities force its rough parity imbalance o(M). If one parity has a deficit >=epsilon M for fixed epsilon>0 along an infinite N subsequence, (79.2.3) forces V_N^->>_epsilon Z_N there. This is a diagnostic obstruction to the stronger sufficient V^- gate, not a lower bound for the actual V^- without proving a real parity deficit. It is not a necessary condition on ABS itself, which is weaker. In the case sum W=o(M) these parity conditions may be vacuous; no artificial positive reference mass is assumed. No sufficiency of parity-specific first moments: a set with positive mass and low local supply could remain within each parity. The original selected-label signed regression uses actual w_N and chi_N and cannot be replaced with this unselected aggregate.

Attempted use of parity-sensitive sieve as actual input: searched Friedlander–Iwaniec Asymptotic sieve for primes https://arxiv.org/abs/math/9811186 (returned abstract explicitly requires an additional axiom), and their special polynomial sieve https://pubmed.ncbi.nlm.nih.gov/11038598/ (abstract describes harmonic analysis of special biquadratic sequences). Neither supplies the present fixed-N reflected-prime parity-resolved supply or local lower deficit; no theorem admitted. Cross-domain idea is a two-class mass balance and conditional Jensen/Cauchy lower-loss constraint, proved directly. No full PDF analyzed. Actual parity-specific supply, true local deficit, original ABS and original signed mixed differences remain OPEN. Stop further abstract transfer identities or parity-sector average refinements without a genuine arithmetic estimate. NEW_PAID_ABS=0.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier, recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses, or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

4800 centered zero-projection identities, 55 auxiliary-comb CRT incidence counts, 160 exact parity reverse-incidence identities, 960 one-sided Cauchy checks. These use finite surrogate weights, not certification of original asymptotic reference concentration or actual supply. The first archive lookup for R32 used a wrong filename and returned 404; the actual R78 and R36 records were successfully read, no reliance on the failed lookup. Reproduce in Node:

    let zero=0,mask=0,trans=0,parity=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true};
    for(const p of [11,17,23,29])for(let s=0;s<20;s++){
      let A=Array.from({length:p},(_,j)=>BigInt((s*7+j*13)%31-15)),P=A.reduce((a,b)=>a+b,0n),B=A.map(a=>BigInt(p)*a-P),b=B[0];
      for(let n=1;n<=3*p;n++){
        let lhs=BigInt(p)*B[n%p],z=b*(BigInt(p)*(n%p===0?1n:0n)-1n),C=B.slice();C[0]=0n;
        let rem=BigInt(p)*C[n%p]-C.reduce((a,b)=>a+b,0n);
        if(lhs!==z+rem)throw Error("projection");zero++;
      }
    }
    for(let X of [200,400,800,1600]){
      let H=Math.floor(X**.65),Q=Math.floor(X**.39);
      for(let p=H;p<=2*H;p++)if(prime(p)){
        let set=new Set(),count=0;
        for(let q=2;q<=Q;q++)for(let s=1;s<q;s++)if(gcd(s,q)===1){
          let r=Math.round(s*p/q);
          if(r>0&&r<p&&Math.abs(r*q-s*p)*X<=2*p*q){set.add(r);count++;}
        }
        let cap=0;for(let q=2;q<=Q;q++)cap+=2*Math.floor(2*p*q/X);
        if(count>cap||set.size>cap)throw Error("comb");mask++;
      }
    }
    for(let D of [50,100,200,400])for(let seed=0;seed<20;seed++){
      let marks=[3,5,7,11],W=Array(D+1).fill(0n).map((_,i)=>BigInt((i*7+seed)%13)),
        a=Array(D+1).fill(0n).map((_,i)=>BigInt((i*11+seed)%17)),
        R=d=>marks.filter(r=>d%r===0).length,sg=d=>R(d)%2?-1n:1n;
      for(let sign of [-1n,1n]){
        let left=0n,right=0n;
        for(let c=2;c<=D;c++)if(sg(c)===sign)for(let r of marks)if(c%r&&r*c<=D)
          left+=W[c]*a[r*c]*BigInt(r);
        for(let d=2;d<=D;d++)if(sg(d)===-sign)for(let r of marks)
          if(d%r===0&&d/r>1&&(d/r)%r)right+=W[d/r]*a[d]*BigInt(r);
        if(left!==right)throw Error("reverse");trans++;
      }
    }
    for(let w=1;w<=30;w++)for(let j=0;j<=2*w;j++){
      let a=Array.from({length:w},(_,i)=>(i<j?2:0)),T=a.reduce((x,y)=>x+y,0),
        V=a.reduce((x,y)=>x+Math.max(1-y,0)**2,0);
      if(Math.max(w-T,0)**2>w*V)throw Error("deficit");parity++;
    }
    console.log({centeredProjectionChecks:zero,combIncidenceChecks:mask,parityTransferChecks:trans,oneSidedCauchyChecks:parity});

No independent recertification, Lean, or mathematical/peer review. R80 entry: remaining dense signed nonzero-residue source; actual fixed-N parity-resolved unselected supply and actual local deficit or original selected signed correlation. No generic threshold or transfer-identity optimization. Strong Goldbach NOT_PROVED.
