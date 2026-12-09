# Round 71 — density-one auxiliary-comb counting fourth norm and quantitative small-core label mass

Date 2026-12-10. Parent 8e2b540a026d3d2657b8ba6fe2aa10ff8bcf5ba7. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not measured compute. Preserve original targets and R45–70 stops, R37.3–37.5 freezes. Standalone restart record; no previous files/index modified.

## 71.1 Spectrum — almost all auxiliary rational combs are negligible in the actual counting fourth norm

### 1. Fixed original domain

Retain R32/R41/R42/R55–70 complete p-independent fixed smooth canonical lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, actual primes p~H=X^13/20, t=N/X, original nu_H(p)<<1/H (no prime renormalization), c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z=sum c_pr(N/X)e(Nr/p). U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta). Original Q/P4 separate; historical SOURCE/final negativity/external inputs OPEN. R62 repeated classes remain paid. For a fixed C>0 and auxiliary prime q~H, let S_q be actual rows (p,r) within circular distance C/X of some nonzero s/q, s=1,...,q-1, as in R70. Z_{S_q} is the original output selecting those rows BEFORE any Q correction.

R70 gives a uniform pointwise comb bound X^(-13/160+eps) and only X^(17/160+eps) for its counting fourth moment. We now use the original common physical polynomial over ALL auxiliary prime moduli simultaneously, not another individual Burgess exponent or comb-width optimization. The conclusion is about almost all auxiliary primes, NOT all original rows or almost all N of the original Goldbach problem.

### 2. A rigorous joint supremum energy and large-sieve bound

For each auxiliary q put
    J_q=sum_{i=1,2} sum_{s=1}^{q-1} sum_{j=0,1}
             sup_{|u|<=C,1<=t<=2}|partial_t^j U_i(s/q+u/X;t)|².
Define auxiliary primes in a fixed comparable-scale interval [H/2,H] (or any original fixed positive-ratio interval). For every fixed pair u,t and mixed derivative of bounded order, the coefficient sequence is p- and q-independent and is supported on m<=C'X. Each derivative in u inserts bounded (m/X) powers; derivatives in t preserve fixed smooth windows. R55 divisor-energy bound gives sum_m |coefficient|²<<X L^10 for L=log X. The auxiliary fractions s/q have circular spacing >>H^-2. Therefore additive large sieve gives
    sum_q sum_{s!=0} |partial_u^a partial_t^b U_i(s/q+u/X;t)|²
         << H² X L^10
for each fixed derivative order used here. A common u/X translation does not change spacing; the result is also seen by absorbing e(-um/X) into the same common coefficients.

To pass to the joint sup, write each function at (u,t) as its value at (0,1) plus integrals of its two first derivatives on the base edges and the double integral of the mixed derivative on the rectangle between (0,1) and (u,t). Triangle inequality and Cauchy/Minkowski in the joint counting ell²(q,s) give the same bound after taking the two-variable sup, since the rectangle has bounded side lengths. For j=1 use up to second t derivative and the corresponding mixed derivative. No free exchange of sup and sum. Thus
    sum_q J_q << H² X L^10 = X^(23/10)L^10.        (71.1.1)
R70 also supplies uniform J_q<<_eps X^(307/160+eps) by the same supremum bridge (using its uniform fixed-order derivatives). Do not use the multiplicative principal character Burgess estimate.

### 3. Original fourth-moment consumer and exceptional comb count

Each fixed C/X tooth contains O(H²/X) actual rows by rational spacing; distinct teeth are disjoint for sufficiently large X. Consequently selected row U_i energies and their first t derivatives are <= O(H² J_q/X). Cauchy in the two factors and original normalization give
    sum_{(p,r) in S_q}|c_pr(t)| << J_q/X².
R62 original row cap |U_i|+|partial_t U_i|<< X^27/40 L, together with the selected energy on the other factor, yields
    sum_{S_q}(|c_pr|²+|c'_pr|²)
        << X^(-33/20)H^-2 J_q L².
These hold uniformly in t and include the actual 1/t derivative. Use the additive large sieve on original row frequencies, followed by the inherited slow integral Minkowski bridge, to obtain
    sup_N |Z_{S_q}(N)| << J_q/X²,
    sum_N |Z_{S_q}(N)|² << X^(-33/20)J_q L²,
    sum_N |Z_{S_q}(N)|⁴ << X^(-113/20) J_q³ L².   (71.1.2)
All sums on N are counting sums over [X,2X], not averages. For J_q<=X^9/5, (71.1.2) gives X^-1/4 L². By (71.1.1) the count of exceptional primes J_q>X^9/5 is O(X^1/2 L^10), a proportion O(X^-3/20 L^11)=o(1) by PNT in a fixed comparable interval. Thus the true single-comb fourth norm is o(1) on a density-one family of auxiliary primes. We do NOT claim every auxiliary comb is paid.

There is also an average quantitative bound using R70 uniform cap and (71.1.1):
    sum_{q~H} sum_N |Z_{S_q}(N)|⁴
      <<_eps X^(-113/20+2*307/160+23/10+eps)
      = X^(39/80+eps).
Dividing by the number of auxiliary primes ~H/log H gives
    mean_q sum_N |Z_{S_q}(N)|⁴ <<_eps X^(-13/80+eps). (71.1.3)
All fixed logs absorbed in eps. This is an actual new joint estimate of original comb outputs (no synthetic random phases). For any fixed finite list of good q the sum of their comb outputs has counting fourth norm o(1) by Minkowski; this does not give a union-selector estimate if overlaps are not handled, and does not permit summation over an unbounded number of combs without the appropriate cost.

### 4. Core obstruction unchanged

No evidence that the remaining true full physical output is covered by a bounded number of typical combs, or that auxiliary exceptional combs are negligible in the original sum. Different combs may overlap and their outputs are not orthogonal; (71.1.3) is NOT an upper bound for the original full fourth moment. Indeed original rows p=q form a legitimate subset of each corresponding comb, but summing one comb per prime introduces both overlaps and potentially coherent cross terms. No inference of density-one Goldbach, much less fixed-center positivity. No new full multiplicity class paid. Keep R62–70 stops; do not tune the good threshold or average auxiliary moduli as a replacement for a true dense signed estimate. Next actual input must pay inter-comb signed recombination, full original dense four-distinct correlation, or the R67 restricted mixed fourth energy; historical SOURCE binding remains OPEN.

Actual literature search: Ayyad–Cochrane–Zheng, The congruence x1x2≡x3x4 (mod p), the equation x1x2=x3x4, and mean values of character sums, https://www.sciencedirect.com/science/article/pii/S0022314X96901055 (abstract states nonprincipal fourth interval-character moment O(B² log²p)); Multiplicative functions in short arithmetic progressions, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12546 (abstract on exceptional moduli and average variance). Checked the possibility of using fourth character moments in the true product D M K; the unsigned DM fourth moment and dependence between factors do not give the desired uniform missing power. Neither theorem used as a new arithmetic input. Instead the joint sampling argument above uses inherited additive sieve and real common coefficients, with multiband-energy/reconstruction perspective from R70. No full PDF analyzed.

## 71.2 Ratios — original small-core label mass at polynomial scales and controlled double-limit deletion

### 1. Preserve original label source

Fixed each sufficiently large even N, original R28–29/R36/R53–70 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, true P_N, complete small history x, A_x. Original F(x)=E[w_N(N-m)kappa_N(m)mu(B_y(m))|X=x], original ABS/T4^sep/V^- and signed energy unchanged. NEW_PAID_ABS=0 (no full gate closed). Original labels q0>=alpha N/D with m=c q0, c=A_x d, d the label-free rough remainder of R70. alpha=8/27, beta=19/27. L=log N, t=16 log L, delta=t/L, y=exp(v/delta), v=4 log t, u=L/log y, ell=log u. Use fixed N throughout.

Read R36.1–36.8 directly: already proved uniform positive envelope A_c^kappa<=A_c<=C_E m_c, where
    m_c=(beta-alpha) f_delta(c) S_2(cN) (N/c)/log(N/c),
    S_2(cN)=2 C_2 prod_{p|cN,p>2}(p-1)/(p-2).
And Z_N=h_N delta N S(N), h_N->11/27, with S(N) the same original Goldbach singular product S_2(N) (or equivalent fixed normalization). This is inherited, NOT a new proof of R36. The upper sieve is applicable to the actual moving N,c; R36 gives local squarefree root count 1 if p|cN and 2 otherwise, with (c,N)=1, and uniform Selberg error. Original prime powers are not counted as primes. We need only the positive A envelope, not a B_c supply or asymptotic. Web reviewed Kedlaya's Selberg sieve notes https://kskedlaya.org/ant/chap-selberg.html and Green–Tao restriction theory https://www.numdam.org/item/JTNB_2006__18_1_147_0/; no new external sieve theorem admitted because R36 gives the precise uniform input.

### 2. A new quantitative bound by summing the existing envelope with the rare tilt

For 1<=Y<=N^(2/3), since log(N/c)>=L/3 for the original core domain and (c,N)=1,
    Z_N^-1 sum_{1<c<=min(Y,D)} A_c^kappa
      << 1/t * sum_{c<=Y,mu²(c)=1,(c,N)=1}
          [f_delta(c)/c prod_{p|c,p>2}(p-1)/(p-2)].
The right sum is bounded by the positive finite Euler product over 2<p<=Y:
    prod (1+(1-p^-delta)(p-1)/(p(p-2))).
Log of this product is at most sum_{p<=Y}(1-p^-delta)/p+O(1), since the local multiplier correction is O(1/p²) uniformly. Split at exp(1/delta). Below it use 1-p^-delta<=delta log p and Chebyshev partial summation sum_{p<=V}log p/p<<log V, giving O(1). Above it use 1-p^-delta<=1 and prime Mertens sum_{V<p<=Y}1/p=log(log Y/log V)+O(1) when Y>=V. For Y<V there is no upper range. Therefore the Euler product is <<1+delta log Y, with absolute constants for large N and all Y stated. Conclude
    Z_N^-1 sum_{1<c<=min(Y,D)} A_c^kappa
       << (1+delta log Y)/t.                      (71.2.1)
In particular for any fixed 0<epsilon<1/3,
    Z_N^-1 sum_{c<=N^epsilon} A_c^kappa
       << epsilon+1/t.                            (71.2.2)
This is actual selected label mass with original w,kappa,chi. No label multiplicity issue: A_c^kappa sums one term per actual label q0 of m, and their total at m is omega_m v(m)<=omega_m. It is not an asymptotic or proof of positivity. Uniformity of (71.2.1) also permits epsilon_N->0, but the fixed-epsilon double limit below is important: for one fixed positive epsilon we do not claim o(1).

### 3. Direct use in original ABS and energy, with correct error scales

Original ABS has the weight 1/J_c where J_c=(k_c+2)(k_c+3)/2, k_c=#prime factors of c greater than y. Every selected label q0>N^1/8 is outside the mark interval of R29, so k_c>=R_N(m) (number of marks in (y,N^1/8]). Fix a in (0,1). On R_N>=a ell, J_c>>_a ell². On complement R29 positive moments give P_N{R_N<a ell}<<_a u^(-I(a)), where I(a)>0. Since ell=log u, this is o(ell^-2); sum of original label fractions at each m<=1. Thus, without assuming anything about B_c,
    sum_{c<=N^epsilon} A_c^kappa/J_c
       << (epsilon+1/t) Z_N/ell² + O_a(Z_N u^(-I(a))).
Hence
    limsup_N (ell²/Z_N) sum_{c<=N^epsilon} A_c^kappa/J_c
       << epsilon.                               (71.2.3)
Restricting to the original bad core set B_c<eta A_c only decreases this positive upper bound. This is a genuine quantitative small-core contribution in the original ABS scale, not a new closure of ABS. In particular a growing threshold with epsilon_N->0 is paid at o(Z_N/ell²); for fixed epsilon only O(epsilon) relative budget. No claim of the stronger o(Z_N/(t ell²)) if that is needed.

For R70 label-free remainder d=c/A_x, define g_epsilon(x)=sum_{d<=N^epsilon}H_x(d), with actual H_x and no change to original label weights. It is bounded in [0,1]. The inherited history TV and E_Q log A_x=O(log y)=o(L) show pi{A_x>N^epsilon}=o_epsilon(1) for each fixed epsilon. On its complement, d<=N^epsilon implies c<=N^(2epsilon); take 0<epsilon<1/6. By (71.2.2),
    E_pi g_epsilon << epsilon+o_epsilon(1).
Use original endpoint rate bound under Q_hist:
    sum_e c_Q(e)(g(x0)+g(x1)) <= E_Q[g(lambda_N+K_C)]
        <= 2lambda_N E_Q g + sqrt(lambda_N E_Q g²),
since E_Q K_C=lambda_N and Var K_C<=lambda_N. Original state TV and R29 edge TV add o(lambda_N) (g bounded). Therefore total original incident mass of deleted d<=N^epsilon is O(epsilon lambda_N)+o_epsilon(lambda_N).

Define F_{>epsilon}(x)=-sum_{d>N^epsilon}mu(d)H_x(d). Both F and F_{>epsilon} in [-1,1]; difference <=g_epsilon(x). For each edge the difference of squared contrasts is <=4(g_epsilon(x0)+g_epsilon(x1)), from |a²-b²|<=4|a-b|. Consequently
    limsup_N |D_pi(F)-D_pi(F_{>epsilon})|/lambda_N << epsilon. (71.2.4)
This also transfers to the R70 exact signed product consumer using the already paid shared-factor and bad-edge costs, with d,d'>N^epsilon and product >N^(2epsilon). No new parity cancellation of that product. Equations (71.2.3–4) permit a legitimate DOUBLE LIMIT: if for a sequence of fixed epsilon->0 the retained original cores / signed energy can be proved small at their respective original scale, the full original gate follows by the displayed uniform O(epsilon) error. They do not say that any single fixed epsilon cutoff is negligible, or that the remaining label-free support has an unconditional polynomial lower bound carrying all mass.

### 4. Remaining real arithmetic and stopping

Search for actual signed inputs included Averages of the Mobius function on shifted primes https://arxiv.org/abs/2009.08969 (averaged shifts), and a recent preprint On the Hardy--Littlewood--Chowla conjecture https://arxiv.org/abs/2610.20242 (abstract claims a fixed shift +2 result). No independent validation of the latter claim; even its stated fixed shift +2 result does not give growing fixed-center N, original weighted two-prime forms N-cq0, or the original arbitrary fixed masks. No theorem admitted from either. The R28 uniform all-w obstruction remains. The genuine open target is the original signed dilation contrast / R70 product-kernel sum with original masks, not the new cutoff. Stop optimizing small-core thresholds; the above double-limit estimate is adequate. NEW_PAID_ABS=0, no closure of signed energy, B, T4^sep or V^-. All previous stops retained.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

17340 exact local root-count identities (inherited R36 input), 79 finite auxiliary comb-spacing checks with 89532 selected-row occurrences counted, 30 finite shifted additive Parseval checks (max relative floating error 2.9095739623753688e-15). Finite tests only, not asymptotic large sieve, rare tilt or original signed arithmetic certification. Reproduce in Node:

    let local=0,comb=0,cover=0,energy=0,maxerr=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    const ps=Array.from({length:70},(_,i)=>i+2).filter(prime);
    for(let N=20;N<=160;N+=2)for(let c=1;c<=30;c++)if(gcd(c,N)===1)
      for(const p of ps){
        let v=0;for(let a=0;a<p;a++)if(a*(N-c*a)%p===0)v++;
        if(v!==(N*c%p===0?1:2))throw Error("roots");local++;
      }
    for(let X of [400,800,1600,3200]){
      let H=Math.floor(X**.65),qs=Array.from({length:H+1},(_,i)=>H+i).filter(prime);
      for(let q of qs){
        let counts=Array(q).fill(0);
        for(let p of qs)for(let r=1;r<p;r++){
          let s=Math.round(r*q/p);
          if(s>0&&s<q&&Math.abs(r*q-s*p)*X<=p*q){counts[s]++;cover++;}
        }
        if(Math.max(...counts)>1+Math.ceil(8*H*H/X))throw Error("comb spacing");comb++;
      }
    }
    for(let seed=0;seed<30;seed++){
      let q=17,L=54,a=Array.from({length:L},(_,i)=>(i*13+seed*7)%17-8),u=.37;
      let v=Array.from({length:q},()=>[0,0]);
      for(let m=0;m<L;m++){
        v[m%q][0]+=a[m]*Math.cos(2*Math.PI*u*m/L);
        v[m%q][1]+=a[m]*Math.sin(2*Math.PI*u*m/L);
      }
      let lhs=0;
      for(let s=0;s<q;s++){
        let r=0,j=0;for(let m=0;m<L;m++){
          let t=2*Math.PI*(s/q+u/L)*m;r+=a[m]*Math.cos(t);j+=a[m]*Math.sin(t);
        }lhs+=r*r+j*j;
      }
      let rhs=q*v.reduce((z,[r,j])=>z+r*r+j*j,0),err=Math.abs(lhs-rhs)/Math.max(1,rhs);
      maxerr=Math.max(maxerr,err);if(err>1e-10)throw Error("Parseval");energy++;
    }
    console.log({localRoots:local,combCounts:comb,selectedRows:cover,shiftedParseval:energy,maxRelativeError:maxerr});

No independent recertification of inherited estimates, Lean or mathematical/peer review. Next R72: genuine signed inter-comb/full dense correlation (not summing typical comb estimates as if independent), and real original fixed-N weighted signed core product or dilation contrast, or ABS on retained actual cores. Strong Goldbach NOT_PROVED.
