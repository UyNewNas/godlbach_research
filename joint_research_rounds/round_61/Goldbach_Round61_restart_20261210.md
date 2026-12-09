# Round 61 — exact physical coincidence removal and an arithmetic graph invariant

Date 2026-12-10. Parent f02ce6240d845d1b12f5ce9845d81e0f601c4c70. NOT_PROVED.
Spectrum 60%, Ratios 40% (research emphasis, not measured compute). Preserve original goals, all R45–60 stops and R37.3–37.5 freezes. Standalone restart round; prior archive index unchanged.

## 61.1 Spectrum: remove the common exact-integer additive source from mixed fourth moments

### Original source and exact split

Keep R32/R41/R42/R55–60 original common complete canonical sequences lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n) rho_i(d/T_i) eta_i(n/M_i) chi_i(k/H_i) f_i(m/(Xt)), T_i~X^7/40,M_i~X^1/2,H_i~X^13/40; p~H=X^13/20, actual nu_H(p)<<1/H, tau=N/X. Same real labels, fixed windows, signs and physical normalization. Q/P4 separate, historical SOURCE OPEN. All N in [X,2X] counted. For fixed N and tau set
    D(N;t)=sum_{m1+m2=N} lambda_1(m1;t)lambda_2(m2;t).
R41/R58 physical identity gives exactly
    Z_p(N)=nu_H(p)/N * [sum_{m1+m2 congruent N mod p} lambda_1 lambda_2 - P1 P2/p],
where P_i=sum_m lambda_i(m;t), t=N/X. Hence define D_p(N)=nu_H(p)D(N;N/X)/N and R_p(N)=Z_p(N)-D_p(N). R_p is precisely the nonzero-integer-difference congruence sum with the ORIGINAL zero Fourier subtraction. No independence, randomization or replacement of arithmetic coefficients. Note: the exact integer equality is NOT the exact rational-frequency collision of R58 and NOT the zero Poisson determinant of R45. This is an alternative physical decomposition, not disjoint payment on the earlier frequency ledger. R_p need not have zero Fourier mean and is not assumed to satisfy the old frequency-row description.

An actual source feature: for fixed m1,m2,N with 0<|m1+m2-N|<=C X, at most one p~H divides the difference for large X, since p q >> H² >> X. The only physical pair simultaneously contributing to two different prime moduli is an exact integer equality m1+m2=N. However, DIFFERENT physical pairs may contribute to different moduli at the same N. Thus this observation does not prove absence of collective coherence.

### Exact diagonal influence on the original mixed modulus classes

The original divisor envelope |lambda_i(m;t)|<< L d_3(m)<<_eps X^eps uniformly, support m<=CX, implies |D|<<_eps X^(1+eps), hence
    sup_{N,p}|D_p| <<_eps H^-1 X^eps.
Write V=sum_p |Z_p|², V_D=sum_p|D_p|², V_R=sum_p|R_p|².
By R58/59, sum_N V²<<L^30 (absorbing the smaller same-modulus term). By the true common integer convolution and #p=O(H),
    sup_N V_D <<_eps H^-1 X^eps,
    sum_N V_D² <<_eps X H^-2 X^eps=X^(-3/10+eps).
V_R<=2V+2V_D, so sum_N (V+V_R)²<<_eps X^eps.

For any 2+2 orientation of the mixed fourth expansion (including same-sign repeated pairs), let T22(Z) be its ordered sum over N,p!=q. Replacing every Z by R, telescope the four factors, one difference D at a time. The absolute difference for each N after summing p,q is <=C sqrt(V_D)(V+V_R)^(3/2): use Cauchy on the repeated modulus containing D, and sum squares on the other modulus. Dropping p!=q is legitimate only in this nonnegative majorant. Holder in N yields
    |T22(Z)-T22(R)| <<_eps (sum V_D²)^(1/4)(sum(V+V_R)²)^(3/4)
                     <<_eps X^(-3/40+eps).       (61.1.1)
Same argument works with any fixed modulus-pair subset (e.g. R59 far pairs). It does not select the frequency-nonexact terms and therefore is not an independent addition to that ledger. It shows physical exact-integer coincidence terms cannot be the dominant obstruction in the entire mixed 2+2 class.

For 3+1 define T31(A,B)=sum_N sum_{p!=q} A_p |A_p|² conjugate(B_q). Use the original B=Z, replace only the cubic block A=Z by A=R. With F(a)=a|a|², elementary complex inequality |F(a)-F(b)|<=C |a-b|(|a|²+|b|²). Thus the sum of the cubic differences over p has pointwise cap C H^-1 X^eps (V+V_R). R60's actual large sieve sum_N|Z|²<<H L^15, where Z=sum_p Z_p, now gives
    |sum_N [sum_p(F(Z_p)-F(R_p))] conjugate(Z)|
      <<_eps H^-1 X^eps (sum(V+V_R)²)^.5 (sum|Z|²)^.5
      <<_eps X^(-13/40+eps).
Subtracting the p=q terms costs <=C sup|D_p| sup|Z_p| sum_N(V+V_R).
R58 sum_N V<<X H^-1 L^15 and sum_N V_D<<_eps X H^-1 X^eps, sup|Z_p|<<_eps X H^-2 X^eps. This cost is O_eps(X² H^-4 X^eps)=O_eps(X^(-3/5+eps)).
Therefore
    |T31(Z,Z)-T31(R,Z)| <<_eps X^(-13/40+eps).   (61.1.2)
Conjugate orientations similar. This is the exact diagonal influence on the cubic block only, not on the singleton.

### Remaining terms and actual arithmetic barrier

Replacing singleton Z by R as well leaves T31(R,D). With only sup_N|sum D_p|<<_eps X^eps, the original |R_p|<<_eps X H^-2 X^eps and sum_N V_R<<_eps X H^-1 X^eps, the straightforward absolute bound is X² H^-3 = X^(1/20), not o(1). Removing p=q costs the same harmless scale or less. No bound for this remaining term is claimed; the already available R60 full cubic bound X^1/40 is still the bound for the original T31. For residual far 2+2 and cubic, different physical pairs share N and the modular uniqueness observation does not control the signed sums. The 2+1+1, four-distinct and historical binding remain OPEN. No new full class paid, and no independent Poisson atom payment.

Literature check: Lichtman–Teravainen, Averages of the Mobius function on shifted primes (https://arxiv.org/abs/2009.08969, https://academic.oup.com/qjmath/article/73/2/729/6446139), explicitly averages shifts; no fixed-centre power-saving correlation supplied for the actual weighted singleton or offdiagonal congruence pairs. Dispersion and divisor switching lead: https://drappeau.perso.math.cnrs.fr/documents/divtm-alpha.pdf (search excerpt about fixed shifts and generalized Titchmarsh divisor problem). Not admitted for this signed multi-factor source. This round's estimates are self-contained conditional on inherited R58–60 proved inputs; those inputs not independently recertified. Keep prior stops: no more scalar norm tuning or optimizing exact-frequency collision. Stop further optimization of the exact-integer influence unless a real missing original consumer requires it. Reopen only actual mixed nonexact arithmetic estimate or verified historical same-source binding. Next attack: actual nonzero differences with distinct physical pairs and original signed weights, or joint correlation with D in singleton. NEW_PAID_ACTUAL_GENERAL_SECTOR=0.

## 61.2 Ratios — the true common-endpoint graph has a parity invariant

Fixed each sufficiently large even N, retain original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3), full small history x, actual W(b), H_{x,r}(b), t_x, pi, ABS/T4^sep/V^- and original signed fiber energy. R53–60 unchanged. NEW_PAID_ABS=0.

### Actual incidence graph and exact invariant

For fixed x and original cell C, form a bipartite graph of cofactors b (W(b)>0) and TRUE reflected primes P. Edge weight
    a(b,P)=W(b) H_{x,r}(b),  P=N-A_x r b,
when r is a true marked prime, y<r<=N^1/8 and all original selectors allow a positive edge. Zero weight edges omitted. There is at most one r for fixed b,P. Retain all actual weights and masks. On an edge, squarefreeness and (r,b)=1 give
    mu(b)=-mu((N-P)/A_x),
    Omega(b)=Omega((N-P)/A_x)-1.              (61.2.1)
If b and b' share the same P, then r b=s b'. Thus mu(b)=mu(b') and even Omega(b)=Omega(b'). Any two-step walk through true P preserves these values EXACTLY; no statistical assumption. This applies equally after restricting edges to any original subcell or keeping all cells of a history. No redefinition of the original signed energy chain; the graph walk is auxiliary to the R60 reindex.

For each nonisolated b,P define d_b=sum_P a(b,P), e_P=sum_b a(b,P), and define reversible two-step Markov operator on b
    K(b,b')=sum_{P:e_P>0} a(b,P)a(b',P)/(d_b e_P).
Rows sum to 1; d_b K(b,b')=d_b' K(b',b), hence stationary measure proportional to d_b. The identity above implies K mu=mu, and K f(Omega)=f(Omega) for every function f. Whenever both signs have positive graph weight, mu minus its stationary mean is a nonzero eigenvector of eigenvalue 1; the corresponding Dirichlet form is exactly zero. If only one sign has mass, the eigenvector after centering is zero, but that is no evidence of balance. More generally each occupied Omega level is a separate invariant class. The original signed extracted mass in C is exactly sum_b mu(b)d_b, so graph mixing within a level cannot determine relative mass between levels. This proves a failure of the proposed common-endpoint graph mixing method on the TRUE supports, not an estimate of original far covariance, and not a statement about the original R28/R29 fiber Markov chain.

### Sparse overlaps are also exact, but do not remove the invariant

If b!=b' have a common endpoint then b'/b=r/s with distinct primes r,s. The ratio is reduced, hence this pair of marked primes is uniquely determined by b,b'. Consequently b,b' have at most one common endpoint and the bipartite graph is C4-free. This property survives all original selectors and weighting. For the positive row degree d_b this gives a combinatorial overlap identity/upper bound on the b-to-b' graph; it does not make the original r-to-s covariance K_C small. In particular, even perfect expansion within each occupied level cannot bridge the invariant. No new ABS/B/V^-/T4^sep or signed fiber energy bound.

The graph-theoretic viewpoint was checked against Spielman, Spectral and Algebraic Graph Theory (https://cs-www.cs.yale.edu/homes/spielman/sagt/sagt.pdf, search excerpt on normalized Laplacian) and neighborhood graph theory (https://arxiv.org/abs/0910.3118, search abstract). The finite weighted Markov proof here is self-contained, no external spectral theorem required. Literature on averaged shifts does not justify a transition that changes parity under original masks. Stop common-endpoint walk mixing as a proof of balance across Omega classes; stop repeating reference Fourier/marginal/local-factor arguments. Reopen core only actual fixed-N weighted arithmetic paying original ABS/deficit/correlation or signed energy, not by changing the original chain or adding artificial edges. The next direct attack should return to genuine arithmetic signed information between different Omega levels or direct original far covariance; neither has been obtained.

## Frozen routes (unchanged)

37.3 conductor: FROZEN_NO_ADMITTED_RESTART; actual four-distinct signed term, masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7: FROZEN_NO_ADMITTED_RESTART; actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph: FROZEN_NO_ADMITTED_RESTART; direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original file ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Finite checks actually executed

Toy finite ranges, not the original asymptotic windows: 1663 nonempty graphs, 9259 edges, 12597 ordered two-step paths, 1669 distinct shared-endpoint cofactor pairs, 557 graphs with both parity signs; 205 finite integer physical split checks using surrogate convolution coefficients. Reproduce in Node:
    
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
    function mu(n){let s=1;for(let p=2;p*p<=n;p++){if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}}return n>1?-s:s}
    function omega(n){let k=0;for(let d=2;d*d<=n;d++)if(n%d===0){k++;while(n%d===0)n/=d;}return k+(n>1?1:0)}
    let graphs=0,edges=0,paths=0,multi=0,nonconst=0,diagChecks=0;
    for(let N=100;N<=1000;N+=2)for(const A of [1,3,5,7,15]){
      let byB=new Map(),byP=new Map();
      for(let b=1;b<N/(11*A);b++){
        if(!mu(b)||gcd(b,210*N)!==1)continue;
        for(const r of [11,13,17,19,23]){
          let P=N-A*r*b;
          if(gcd(b,r)!==1||gcd(r,N)!==1||P<=23||!prime(P))continue;
          const w=1+(b+r+P)%7,e={b,r,P,w};
          if(!byB.has(b))byB.set(b,[]);
          if(!byP.has(P))byP.set(P,[]);
          byB.get(b).push(e);byP.get(P).push(e);edges++;
        }
      }
      if(!byB.size)continue;
      graphs++;
      if(new Set([...byB.keys()].map(mu)).size===2)nonconst++;
      let pairs=new Set();
      for(const arr of byP.values())for(const e of arr)for(const f of arr){
        if(mu(e.b)!==mu(f.b)||omega(e.b)!==omega(f.b))throw Error("parity");
        paths++;
        if(e.b<f.b){let key=e.b+","+f.b;if(pairs.has(key))throw Error("4cycle");pairs.add(key);multi++;}
      }
    }
    for(let p of [5,7,11,13,17])for(let N=20;N<=60;N++){
      let d=0,all=0,off=0,total1=0,total2=0;
      for(let m=1;m<=37;m++){
        const a=(m%5)-2;total1+=a;
        for(let n=1;n<=41;n++){
          const b=(n%7)-3;if(m===1)total2+=b;
          if(m+n===N)d+=a*b;
          if((m+n-N)%p===0){all+=a*b;if(m+n!==N)off+=a*b}
        }
      }
      if(p*all-total1*total2!==p*d+(p*off-total1*total2))throw Error("physical split");
      diagChecks++;
    }
    console.log({graphs,edges,paths,distinctSharedEndpointPairs:multi,bothParityGraphs:nonconst,physicalSplitChecks:diagChecks});

No Lean, independent mathematical review or peer review. Finite tests do not certify the asymptotic bounds or full original masks. Strong Goldbach remains NOT_PROVED.
