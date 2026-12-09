# Round 66 — large-square-divisor physical deletion and centered adjacent-fiber contrast

Date 2026-12-10. Parent 6fd89fd4c8bf7ee46a337f4ad2886af79b45e803. NOT_PROVED.
Spectrum 60%, Ratios 40% are research priorities, not measured compute. Original targets, R45–65 stops and R37.3–37.5 frozen conditions retained. Standalone restart record; no previous archive file modified.

## 66.1 Spectrum — delete an actual arithmetic sparse physical source in full counting fourth norm

### 1. Original domain, and why the dense inverse attempt remains open

Retain R32/R41/R42/R55–65 complete p-independent canonical smooth sequences
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20. Original actual nu_H(p)<<H^-1, no prime renormalization. U_i,p(r;t)=sum_m lambda_i(m;t)e(-rm/p), c_pr=nu_H(p)U_1 U_2/(Xtp), r!=0, t=N/X. Z(N)=sum_{p,r}c_pr(N/X)e(Nr/p). Q/P4 separate, historical SOURCE/final positivity and external inputs OPEN. All counts on X<=N<=2X, or any fixed positive comparable interval. R62 repeated-modulus estimates and R64/65 smooth middle localization unchanged.

In R65 CRT parametrization r_j=eps_j h*(prod_{k!=j}p_k)^(-1) mod p_j, apply original k-Poisson to each of the two U factors per row. If D=dn, its dual h_j,i (call it v_j,i to distinguish collision h) obeys exactly
    v_j,i prod_{k!=j}p_k = eps_j h D_j,i mod p_j.
The true window in v is of scale p_j/K_i~X^13/40 with Schwartz tails. However fixing h does not give independent moduli or separated coefficients: the eight D and dual variables remain in coupled congruences, and the true amplitude includes D-dependent Fourier transforms. Additive reciprocity moves the inverse but does not remove this dependence. No matched dense signed estimate from this substitution obtained. Do not treat the resulting product as a classical independent-weight Kloosterman bilinear form.

### 2. A genuine physical sparse-source deletion, using the complete source structure

A different attack is to exclude arithmetic sources with a large square divisor (e.g. arising from repeated large factors in the physical product). Define for fixed delta_s=1/4
    S={m<=C X : exists integer d>=X^delta_s with d²|m}.
Here C is a fixed support constant covering both original sequences on the comparable t interval. This set is independent of p and t. Let lambda_i^s=lambda_i 1_S, lambda_i^g=lambda_i-lambda_i^s. This is only an exact split of actual physical integers, no replacement of signs or truncation of the original goal. S is not the zero determinant set or R58 exact rational collision. For any fixed eps>0, divisor envelope gives |lambda_i| and any fixed t derivative <<_eps X^eps. Elementary counting:
    #S <= sum_{X^delta_s<=d<=sqrt(CX)} floor(CX/d²)
       << X^(1-delta_s).
Hence
    sum_m |lambda_i^s|² <<_eps X^(1-delta_s+eps),
    sum_m |lambda_i^s| <<_eps X^(1-delta_s+eps).
Same for one t derivative. The signed sum is not replaced by a positive proxy except in these upper bounds. Since lambda_i^s is p-independent, R55 additive large sieve gives
    sum_{p,r!=0}|U_i^s|² <<_eps H² X^(1-delta_s+eps),
while the full U_i energy is <<_eps H² X^(1+eps). The same holds for first slow derivatives. Do NOT claim the R62 k-Poisson row cap for the cutoff lambda_i^s, which need not preserve k smoothness.

For any two input sequences A,B from this split write Z[A,B] for the ORIGINAL bilinear physical output, with the original weight and nonzero rows unchanged. For c(A,B) define coefficient l1, squared l2 energy at fixed t. All bounds below hold for c' as well by product rule (including derivative of 1/t). For a sparse/full pair, Cauchy on all (p,r) with R55 gives
    sum|c(s,full)| <<_eps X^(-delta_s/2+eps).
Use the full side's actual R62 row cap |U_full|<<X^27/40 log X and the sparse side's additive large sieve energy to get
    sum|c(s,full)|² <<_eps X^(-19/20-delta_s+eps).
Symmetric for full/sparse. No requirement that the sparse side satisfy that row cap. The large sieve for distinct reduced fractions r/p with spacing >>H^-2 (R49/R62), and the usual slow-parameter integral Minkowski bridge for the coefficient derivative, give
    sup_N |Z[s,full]| <<_eps X^(-delta_s/2+eps),
    sum_N |Z[s,full]|² <<_eps X^(7/20-delta_s+eps).
Multiplying yields
    sum_N |Z[s,full]|^4 <<_eps X^(7/20-2delta_s+eps)
                          = X^(-3/20+eps).          (66.1.1)
Same for full/sparse.

For sparse/sparse, use the two sparse global energies for l1, and the trivial physical cap |U_sparse|<<_eps X^(1-delta_s+eps) for one factor in l2:
    sum|c(s,s)| <<_eps X^(-delta_s+eps),
    sum|c(s,s)|² <<_eps H^-2 X^(1-3delta_s+eps).
Again with slow derivatives, the original output has
    sup_N |Z[s,s]| <<_eps X^(-delta_s+eps),
    sum_N |Z[s,s]|² <<_eps X^(1-3delta_s+eps),
so
    sum_N |Z[s,s]|^4 <<_eps X^(1-5delta_s+eps)
                       = X^(-1/4+eps).               (66.1.2)

By bilinearity the exact physical identity is
    Z[full,full]-Z[g,g]=Z[s,full]+Z[full,s]-Z[s,s].
Minkowski in counting ell4, (66.1.1–2), yield
    ||Z[full,full]-Z[g,g]||_4 <<_eps X^(-3/80+eps).   (66.1.3)
Thus the original canonical unprojected counting fourth norm is o(1) iff the complementary actual source Z[g,g] has counting fourth norm o(1). This genuinely deletes a physical sub-source in the target norm, including all its modulus combinations, and does not require small graph degree. The proof uses original signed sequences and the two distinct available caps correctly. It does NOT prove that the difference of the fourth POWERS is o(1) without a bound on the complementary norm; do not register it as a disjoint four-distinct signed-term payment. It can overlap earlier Poisson/physical decompositions. R62–65 estimates on the original full source remain valid; if using a new partition in the complementary source, do not assume its smooth row cap without a separate proof. This deletion is sufficient, not a new main theorem or a claim of dominance of the sparse sector.

Web checked this turn: Additive energy and a large sieve inequality for sparse sequences, DOI 10.1112/mtk.12140, abstract about sparse sequences of MODULI; not a direct theorem for the sparse physical integer support above. No new deep theorem is invoked; the proof uses inherited elementary/additive large sieve estimates and actual physical divisor bound. Stop the large-square cutoff optimization (fixed 1/4 sufficient); remaining dense physical arithmetic is unsolved. No independent dense inverse-correlation payment, no new complete multiplicity class. Original historical SOURCE/final negative part remain OPEN. Reopen only on actual dense signed estimate or same-source historical mapping with original consumers.

## 66.2 Ratios — exact centered contrast on common cofactors, with a direct original edge-energy consumer

### 1. Preserve original observable and edge measure

Fixed each sufficiently large even N. Original R28–29/R53–65 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, true P_N and full small history x, A_x, original v(m)=w_N(N-m)kappa_N(m) in [0,1], U=v(m)mu(B_y(m)), F(x)=E[U|X=x]. Original ABS/T4^sep/V^- and signed energy unchanged. Active small coordinate ell0; edge e=(x0,x1) differs only in that prime. Original c_pi(e)=pi(x0)pi(x1)/(pi(x0)+pi(x1)); Lambda_pi~lambda_N. R29.R12–13 actual edge measure comparison and R65 boundary deletion inherited. Use L=log N, ell=log u, R=marked prime count (y,z], z=floor(N^1/8), W(b)=mu²(b) f_delta(b) 1_{P^-(b)>y,(b,N)=1}. Original exact single-mark measures Q_x from R65:
    Q_x(b)=E[1_{R>=1} v(m)/R * sum_{r marked|m} 1_{b=B_y(m)/r} | X=x],
with zero summand when R=0. F_*(x)=-sum_b mu(b)Q_x(b), E_pi|F-F_*|=o(1), D_pi(F)=D_pi(F_*)+o(lambda_N).

R65's strong L1 transport sufficient gate compares complete Q_x distributions. Instead of trying to match every integer's positive mass, examine the actual centered SIGNED DIFFERENCE on a common reference measure. This is analogous to a paired contrast/control-variate variance, but no probabilistic independence assumption or simulated prime data enters the proof.

### 2. Exact common reference densities and denominator

For positive fiber normalizer Z_x as in R53, exact extraction and squarefree factorization m=A_x r b give
    Q_x(b)=W(b) h_x(b),
    h_x(b)= [f_delta(A_x)/Z_x] * [1/(1+R(b))]
                   * sum_{r marked} H_{x,r}(b).
Here H_{x,r}(b)=f_delta(r) log(N-A_x r b) v(A_x r b) with all original validity masks (r not dividing b, true central reflected prime, squarefree, coprimality, original chi and kappa). At W=0 or Z_x=0 set h_x=0. Importantly R(m)=R(b)+1 for EACH valid summand, since r is marked and A_x has no marked factors. The factor 1/(R(b)+1) is exactly the SAME in both adjacent fibers. This is an actual common factor, not a substitution R=ell. Normalization Z_x and all original masks still vary with history.

Use typical histories A_x<=N^1/20 as in R54; P_N of the complement is o(1) by original history TV and Bernoulli E log A_x=O(log y). Under either endpoint of a typical edge, actual b=m/(A_x r)>=alpha N^33/40, and b<=N. The incidence mass of edges with an atypical endpoint is o(lambda_N): apply R65's exact incidence comparison to g(x)=1_{A_x>N^1/20}, bounded and E_pi g=o(1). Since |F_* difference|<=2, these edges are paid o(lambda_N) in ORIGINAL energy. Do not assume relative typicality per fiber.

Let the reference cells C be all dyadic intervals [2^j,2^(j+1)) intersecting [alpha N^33/40,N]. Their left endpoints >=N^4/5, right endpoints <=2N eventually. R54.2 reference mean bound applies to each:
    W_C=sum_{b in C}W(b)>0,
    m_C=W_C^-1 sum_C W(b)mu(b)=O(L^-4/5).
No dependence on either endpoint. The number of cells need not be fixed. For typical edge e define d_e(b)=h_x1(b)-h_x0(b), and mean dbar_e,C=W_C^-1 sum_C W d_e. The exact difference is
    F_*(x1)-F_*(x0)
      =-sum_C sum_C W(mu-m_C)(d_e-dbar_e,C)
       -sum_C m_C sum_C W d_e.
The last term is uniformly O(L^-4/5), since sum W|d_e|<=M_x0+M_x1<=2. This does not require the h densities to be bounded or any estimate on their individual variance.

### 3. Exact cross-covariance with the correct original normalization

Write
    V_e,C=sum_C W |d_e-dbar_e,C|²,
    B_e=(sum_C sqrt(W_C V_e,C))².
Since mu²=1 on positive W support and var(mu)<=1, Cauchy cellwise bounds the centered sum by sqrt(B_e). Both true F_* values lie in [-1,1], so
    |F_*(x1)-F_*(x0)|² <= min(4,B_e)+O(L^-4/5).
To justify the uniform error even for huge B_e: if B_e>=4 use the bound 4; otherwise sqrt(B_e)<=2 and square the preceding sqrt(B_e)+O(L^-4/5) bound. Summing ORIGINAL edge weights, deleting atypical edges as above, and using R65 bounded continuity yields
    D_pi(F) <= sum_{e typical} c_pi(e) min(4,B_e)+o(lambda_N). (66.2.1)
This is a sufficient condition, not a claim B_e is small. In particular if d_e is constant on each reference cell, the centered contrast is identically zero and that edge's true signed difference is O(L^-4/5) regardless of its individual fiber variances.

For each C the key actual covariance identity is
    V_e,C = Var_C(h_1)+Var_C(h_0)-2 Cov_C(h_1,h_0),
where Var,Cov use the UNNORMALIZED W mass and subtract W_C-normalized means. More explicitly set a_i=f_delta(A_xi)/Z_xi and J_{i,r}(b)=H_{xi,r}(b)/(R(b)+1). Then
    Cov_C(h_i,h_j)=a_i a_j sum_{r,s}[
        sum_C W J_{i,r} J_{j,s}
        -(sum_C W J_{i,r})(sum_C W J_{j,s})/W_C].
The cross term between adjacent fibers retains the actual two reflected prime forms N-A r b and N-A ell0 s b; original q selectors, all masks and the exact shared denominator are included. Its coefficient enters with NEGATIVE sign in the paired variance. It is insufficient to upper bound the two same-side covariance sums without handling this cross term, and it is unnecessary to prove each individually o(1) if common fluctuations cancel. Conversely no lower bound of the required cross-covariance is proved here. The R54 mean payment is reused, not counted as new ABS. Unlike R54 single-fiber variance or R65 total variation, this sufficient condition allows common fluctuations and cellwise constant density differences. It does not replace the original arithmetic target.

### 4. Stop and literature

Web reviewed Lichtman–Teravainen Averages of the Mobius function on shifted primes, https://arxiv.org/abs/2009.08969 and journal abstract https://academic.oup.com/qjmath/article/73/2/729/6446139; also Twin primes and the parity problem, https://www.sciencedirect.com/science/article/pii/S0022314X17302135. The first gives results averaged over shifts; the second discusses a fixed-shift parity conjecture with EH conditional implication. Neither supplies the actual fixed-centre, adjacent-history cross covariance above. No new external theorem invoked. R28 uniform-weight obstruction remains: no claim of a uniform all-w estimate. Stop seeking full integer-by-integer transport as a necessary gate; do not infer (66.2.1) is small merely from reference means, first moments or positive upper sieves. Continue only with actual cross-covariance matching, actual direct signed difference, or original ABS/deficit/energy supply. NEW_PAID_ABS=0; original signed energy remains OPEN.

## Frozen routes (unchanged)

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Original authoritative file ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

230 square-divisor union-bound checks, 1500 exact integer-scaled weighted centered contrast/Cauchy/covariance identities. These are finite diagnostic tests of the algebra/counting, not verification of the original asymptotic source or prime covariance. Reproduce in Node:

    let sqChecks=0,edgeChecks=0;
    for(let X=50;X<=500;X+=10)for(let D of [3,5,9,15,25]){
      let n=0;for(let m=1;m<=X;m++){
        let hit=false;for(let d=D;d*d<=m;d++)if(m%(d*d)===0){hit=true;break}
        if(hit)n++;
      }
      let cap=0;for(let d=D;d*d<=X;d++)cap+=Math.floor(X/(d*d));
      if(n>cap||cap>X/(D-1))throw Error("square count");sqChecks++;
    }
    for(let seed=0;seed<500;seed++){
      let W=[],mu=[],q0=[],q1=[];
      for(let i=0;i<12;i++){
        W.push(BigInt(1+(seed+i*7)%9));mu.push(BigInt((seed+i)%2?1:-1));
        q0.push(BigInt((seed*3+i*5)%13));q1.push(BigInt((seed*11+i*7)%17));
      }
      for(let k=0;k<3;k++){
        let w=0n,s=0n,a=0n,b=0n,ma=0n,mb=0n,ab=0n,aa=0n,bb=0n;
        for(let i=4*k;i<4*k+4;i++){
          w+=W[i];s+=W[i]*mu[i];a+=W[i]*q0[i];b+=W[i]*q1[i];
          ma+=W[i]*mu[i]*q0[i];mb+=W[i]*mu[i]*q1[i];
          ab+=W[i]*q0[i]*q1[i];aa+=W[i]*q0[i]**2n;bb+=W[i]*q1[i]**2n;
        }
        let cent=w*(mb-ma)-s*(b-a),varM=w*w-s*s,
          varD=w*(aa+bb-2n*ab)-(b-a)**2n;
        if(cent*cent>varM*varD)throw Error("contrast");
        if(varD!==(w*aa-a*a)+(w*bb-b*b)-2n*(w*ab-a*b))throw Error("covariance");
        edgeChecks++;
      }
    }
    console.log({squareDivisorChecks:sqChecks,centeredContrastChecks:edgeChecks});

No independent re-certification of inherited estimates, no Lean or independent mathematical/peer review. R67 should attack the true dense signed four-distinct sector and actual paired signed contrast, not repeat sparse cutoff or reference mean arguments. Strong Goldbach remains NOT_PROVED.
