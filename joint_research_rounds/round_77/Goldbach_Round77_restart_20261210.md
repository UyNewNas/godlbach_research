# Round 77 — large common physical divisor norm deletion and actual long-mark B-supply deficit

Date 2026-12-10. Parent 9ad8d9b236bb72b223d4cd72f8e98f1cba62caad. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not metered compute. Original targets, R45–76 stops and R37.3–37.5 frozen restart conditions retained. Standalone new archive, previous files/index unchanged.

## 77.1 Spectrum — delete an actual two-source large-gcd sector, including its intersection with the paid frequency sectors

### 1. Fixed original domain
Retain R32/R41/R42/R55–76 original complete p-independent canonical smooth
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X.
Original nu_H(p)<<1/H, no prime renormalization. U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), c_pr=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z=sum c_pr(N/X)e(Nr/p). Original Q/P4 separate, historical SOURCE/final negativity/external inputs OPEN. Original counting fourth norm not an N average. R62 repeated classes and R75/R76 actual frequency-sector norm deletions retained.

Instead of adding more auxiliary denominator classes, partition actual physical pairs (m1,m2) by gcd. Fix G=X^9/20, and define the signed partial additive convolution
    D_G(j;t)=sum_{m1+m2=j, gcd(m1,m2)>=G} lambda_1(m1;t)lambda_2(m2;t).
Positive supports m1,m2<=C X, j<=2C X. This is NOT R66's single-sequence large-square-divisor deletion: it restricts actual pairs in the bilinear product, including pairs sharing the long Mobius variable n. The cutoff is independent of t and p. Define actual Z_G by replacing U1 U2 with the Fourier polynomial of D_G, leaving all original coefficients and moduli normalizers intact. No use of any R62 row cap on this newly masked convolution.

### 2. Direct physical coefficient and energy bounds
For fixed j, every actual common divisor g divides j. Number of pairs with gcd>=G is bounded by
    sum_{g|j, g>=G} floor(C X/g) <<_eps X^(1+eps)/G.
Use original divisor envelope |lambda_i|+|partial_t lambda_i|<<_eps X^eps from R41/R66, and product rule, to obtain uniformly
    |D_G(j;t)|+|partial_t D_G(j;t)| <<_eps X^(1+eps)/G,
    sum_j (|D_G|²+|partial_t D_G|²) <<_eps X^(3+eps)/G².
No sign cancellation is asserted here; only actual support geometry. Distinct reduced fractions r/p have spacing >>H^-2. Original additive large sieve and X<H² give for c_G, the actual row coefficient from D_G,
    sum_pr (|c_G|²+|c'_G|²) <<_eps X H^-2 G^-2 X^eps. (77.1.1)
This uses precisely the original factor nu_H(p)/(Xtp), bounded by O(1/(XH²)); derivative of 1/t included. Slow integral Minkowski (R62) then gives
    sum_N |Z_G(N)|² <<_eps X G^-2 X^eps.

### 3. Use complete original rows to get a better pointwise bound
Exact additive orthogonality over all nonzero r modulo each original prime p gives
    Z_G(N)=sum_p nu_H(p)/N * [
       sum_{j congruent N mod p} D_G(j;N/X) - (1/p)sum_j D_G(j;N/X)].
Each residue class on the actual j support contains O(X/p+1) integers. Using the divisor bound and sum_p |nu_H(p)|=O(1) gives
    sup_N |Z_G(N)| <<_eps X/(H G) X^eps.
Combining the two true estimates,
    sum_N |Z_G(N)|^4 <<_eps X³/(H² G⁴) X^eps
                         = X^(-1/10+eps)=o(1).       (77.1.2)
Thus the entire large-common-divisor pair source is paid in original counting fourth norm. This also pays the complete equal-n physical subsource if treated separately by the same support-count proof, since n~X^1/2>=G eventually; no separate additive credit for that overlapping subset. Proof works for a bounded fixed selector of physical pairs inside gcd>=G (and fixed slow smooth weights satisfying the same coefficient and derivative envelopes). Do not use complete-r orthogonality on arbitrary row selectors.

### 4. Pay intersections to permit simultaneous physical and frequency deletions
R75 paid prime teeth for auxiliary denominators between X^.35 and X^.39, R76 paid balanced distinct-prime semiprime teeth q~X^.36. Let S be their disjoint union (fixed C/X tooth width). The complete-r argument above cannot be invoked after restricting to S. Instead transfer (77.1.1) directly to exact tooth amplitudes for the G-masked source, with the same slow phase e(Xt delta). Cauchy per tooth costs O(H²/X) by original row spacing, including first derivative:
    E_G,tooth <<_eps (H²/X) X H^-2 G^-2 X^eps
                      = G^-2 X^eps = X^(-9/10+eps).
For any R75 dyadic band Q<=X^.39 the full pair-frequency consumer is O(Q^4 E_G,tooth²), by R75 CRT and same-comb estimate. For R76 semiprime band use its complete factor-sharing collision ledger with cost O(X^1.44). Both proofs are purely frequency/slow-energy statements, so apply unchanged to the masked source with exact retained row phases. Thus per prime band fourth moment << X^(-.24+eps), composite band << X^(-.36+eps). Minkowski over O(log X) bands proves ||Z_{G,S}||_4=o(1).
Exact inclusion-exclusion now gives
    Z - Z_{gcd<G, rows outside S} = Z_G + Z_S - Z_{G,S},
whose counting fourth norm is o(1) by (77.1.2), R75/76 and the intersection bound. This is a legitimate combined norm deletion; no assertion that fourth powers differ by o(1) absent a bound on the complementary norm. No unproved intersection with R66 or other physical subsets claimed. No new original p-multiplicity class, no proof of dominant mass. NEW_PHYSICAL_PAIR_NORM_CLOSED=1. The remaining dense coprime-or-small-gcd physical source outside S is still open, with original historical SOURCE and final positivity also open.

STOP: do not optimize G or count additional overlapping large-gcd subsets as new progress. The direct method loses power at smaller gcd and is not a full signed cancellation proof. Need actual small-gcd/dense signed correlation or original full consumer. Searched shifted convolution and twisted divisor literature; the result https://www.sciencedirect.com/science/article/pii/S0022314X24001586 describes a twisted additive divisor asymptotic, not a theorem for these true signed Lambda mu coefficients and moving prime moduli. No new external result invoked here; proof uses original inherited divisor and large-sieve inputs. Cross-domain idea is sparse collision support followed by exact sampling/orthogonality; no random-phase or independent row assumption. Search snippets only, no full PDF analyzed.

## 77.2 Ratios — actual long-mark split of B_c and payment in the original lower-deficit square norm

Fixed each sufficiently large even N, all original R28–29/R36/R53–76 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, actual histories and masks retained. Original G_bad=sum_{B_c<eta A_c}A_c^kappa/J_c=o(Z_N/ell²) and signed energy D_pi(F)=o(lambda_N) unchanged. NEW_PAID_ABS=0.
R36 m_c=a0 f_delta(c) S2(cN)(N/c)/log(N/c), a0=11/27; sigma_c=log(log(N/c)/log y-1)=ell+O(1), J_c=(k_c+2)(k_c+3)/2, rho_c=1-log c/log(beta N). R36 original V_N^- =sum_c rho_c/(J_c m_c) (sigma_c m_c-B_c)_+², sufficient if o(Z_N), stronger rates must be separately paid. R74 sum_c m_c/J_c<<Z_N/ell², R76 B_c<=C_B ell m_c. All inherited estimates not independently recertified. Distinguish this original unselected B supply from actual selected label transport in R75.

### 1. A long but subpolynomial band captures essentially all original B natural-scale mass
Use a NEW band J_*={r prime: y<r<=Y_*, r∤N}, with
    Y_*=exp(L/sqrt(ell)), L=log N.
This is not a change to the R72/R75 mark sets used in their own consumers. Since u=L/log y -> infinity, ell=log u -> infinity, Y_*=N^o(1), and eventually y<Y_*. Write original B_c=B_small,c+B_tail,c by its true smaller rough prime r<s, according to r<=Y_* or r>Y_*.

The R76 two-root upper sieve for fixed r was uniform up to sqrt(beta N/c), with the true reflected prime and original omega_crs, so its proof gives the sharper tail bound
    0<=B_tail,c<<m_c sum_{Y_*<r<=sqrt(beta N/c), r prime}
                               (f_delta(r)/r)*(r-1)/(r-2)
                  << m_c(1+log ell).                (77.2.1)
Use prime Mertens with upper endpoint <=N and log Y_*=L/sqrt(ell), f_delta<=1, local factor bounded. Empty range is zero. This is a uniform actual supply-tail estimate, not just a reference distribution. All original c<=D kept.

Since c<=N^2/3 and alpha N<=crs, both r,s<=Y_* is impossible eventually (Y_*²=N^o(1)). In fact r<=Y_* forces s>=alpha N/(cY_*)>Y_*. Define auxiliary notation A^*(a) as the same unselected prime-reflection sum sum_{q>y prime: aq in Omega_N}omega_aq for eligible squarefree coprime a, even when a>D, but only for a=rc arising here. This is an EXACT reindexing of actual B_small, not a new core proof domain or a new selected-label target. Then
    B_small,c = sum_{r in J_*, r∤c} A^*(rc).          (77.2.2)
Original A^*(a)=A_a on original eligible domain, and no original label selector is added to B. Every term has s>Y_*, so each unordered pair counted exactly once. Keeping a>D is essential near the original c cutoff: do not silently delete rc>D. R36 uniform sieve proof also applies to these auxiliary a: N/a>=N^(1/3)/Y_*>=N^1/4 eventually, log(N/a)>=L/4, (a,N)=1, both true primes above its sieve cutoff. Hence A^*(a)<=C_* m_a with the same explicit m formula extended merely for this reindexing.

### 2. Normalize the ACTUAL long-band average
Let a^*(a)=A^*(a)/m_a, bounded on relevant a; for invalid a set it zero. w_r=f_delta(r)/r, B_*=sum_{r in J_*}w_r. Prime Mertens, removal of primes dividing N (cost O(u/y)) and f_delta(r)=1+O(y^-delta) give
    B_*=ell-(1/2)log ell+O(1)+O(ell y^-delta)
        =ell-(1/2)log ell+O(1).
Here y^-delta=exp(-v)=t^-4, ell t^-4=o(1). Define T_*a^*(c)=(1/B_*) sum_{r in J_*,r∤c} w_r a^*(rc); missing weights zero. Exact ratio
    m_rc/m_c = w_r * (r-1)/(r-2) * log(N/c)/log(N/(rc))
             = w_r(1+O(ell^-1/2+1/y))
uniformly by log r<=L/sqrt(ell) and log(N/(rc))>=L/4. Therefore
    B_c/m_c = B_* T_*a^*(c) + O(sqrt(ell)+log ell+1)
and uniformly
    B_c/(ell m_c) = T_*a^*(c)+O(ell^-1/2).
All remaining A^* are actual fixed-centre double-prime conditions. This is not a new asymptotic or lower bound on actual T_*.

### 3. Pay the actual tail in the ORIGINAL V^- consumer, not the ABS itself
Write V^-_small with B_small in place of B_c in the original R36 V^-. Since B_tail>=0,
    0 <= (sigma m-B_small)_+²-(sigma m-B_c)_+²
       <= 2 sigma m B_tail.
Indeed positive-part is 1-Lipschitz, both terms before squaring lie in [0,sigma m]. Multiply by original rho_c/(J_c m_c) and sum. With R74 reference mass, sigma~ell and (77.2.1) obtain
    0<=V^-_small - V_N^- << Z_N (1+log ell)/ell=o(Z_N).  (77.2.3)
Thus the original R36 lower-deficit sufficient gate V_N^-=o(Z_N) is equivalent to its ACTUAL small-factor truncated supply gate. More explicitly define
    V_* = ell² sum_c (rho_c m_c/J_c) [1-T_*a^*(c)]_+².
Because sigma_c/ell=1+O(1/ell), normalized B_c/(ell m_c) differs from T_* by O(ell^-1/2), and all these quantities are uniformly bounded (R76 and R36), the squared positive-part difference is O(ell^-1/2) uniformly. Hence
    |V_N^- - V_*| << Z_N/sqrt(ell)=o(Z_N).           (77.2.4)
This is a rigorous equivalence inside the original sufficient V^- route, not a proof that V_* is small, nor an equivalence between V^- and ABS itself. In particular the remaining target is the original unselected prime supply averaged over one actual rough multiplier, with its reference target 1. The truncated unselected A^* need not equal or be bounded below by the original SELECTED density a_N=A_c^kappa/m_c. The signed mixed-difference gate R73 and actual bad-core coverage gap R75 remain separate. Tail budget here is not o(Z_N/t) and does not pay stronger rate obligations. No new full ABS, signed energy, or T4^sep closure.

Attempted use of R75 aggregate actual B supply and R76 upper bound to conclude V_* small fails: an upper bound and a first moment do not preclude a set with positive reference mass and below-target supply. Even bounded toy supply equal to zero on half the mass and twice its mean on the rest shows the logical insufficiency; not a counterexample to actual primes. Literature check: Friedlander–Iwaniec Asymptotic sieve for primes, https://arxiv.org/abs/math/9811186 and https://annals.math.princeton.edu/articles/13036, adds a genuine arithmetic axiom to break parity; no matching original fixed-N bilinear supply established. No theorem imported. No further generic deletion scales or reference/transport identities: actual long-band lower deficit, original bad-set coverage or signed mixed-difference is needed. R28 all-w obstruction retained. Search abstracts/snippets only.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: original weighted return lower bound or source lower and singleton upper with original losses, or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics
16704 divisor-cap checks, 288 actual full-residue orthogonality checks (max floating absolute error 4.106937012693379e-12), 15075 true finite prime-reflection small/tail split checks, 51000 exact one-sided square-loss inequality checks. Surrogate finite signed coefficients and integer weights; not asymptotic verification. Reproduce in Node:

    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    let conv=0,orth=0,maxerr=0,split=0,loss=0;
    for(let X of [40,60,100,150])for(let G of [5,9,13])for(let seed=0;seed<8;seed++){
      let A=Array.from({length:X+1},(_,m)=>m?((m*7+seed)%11-5):0),
        B=Array.from({length:X+1},(_,m)=>m?((m*3+seed)%13-6):0),C=Array(2*X+1).fill(0);
      for(let m=1;m<=X;m++)for(let n=1;n<=X;n++)if(gcd(m,n)>=G)C[m+n]+=A[m]*B[n];
      for(let j=2;j<=2*X;j++){
        let a=0;for(let g=G;g<=X;g++)if(j%g===0)a+=Math.floor(X/g);
        let count=0;for(let m=1;m<=X;m++){let n=j-m;if(n>=1&&n<=X&&gcd(m,n)>=G)count++;}
        if(count>a)throw Error("divisor cap");conv++;
      }
      for(let p of [17,23,29]){
        let u=0;for(let r=1;r<p;r++)for(let j=0;j<C.length;j++)u+=C[j]*Math.cos(2*Math.PI*r*(X-j)/p)/p;
        let v=C.reduce((s,c,j)=>s+c*((X-j)%p===0?1-1/p:-1/p),0),e=Math.abs(u-v);
        if(e>1e-7)throw Error("orth");maxerr=Math.max(e,maxerr);orth++;
      }
    }
    for(let N=100;N<=500;N+=2)for(let c=1;c<=25;c++)for(let Y of [7,11,17]){
      let full=0n,small=0n,tail=0n,lab=0n;
      for(let r=5;r*r<=19*N/(27*c);r++)if(prime(r))
        for(let s=r+1;c*r*s<=19*N/27;s++)if(prime(s)&&27*c*r*s>=8*N&&prime(N-c*r*s)&&gcd(c,r*s)===1&&gcd(c*r*s,N)===1){
          let w=BigInt(1+(c*r*s)%11);full+=w;if(r<=Y)small+=w;else tail+=w;
        }
      for(let r=5;r<=Y;r++)if(prime(r))for(let s=Math.max(r+1,Y+1);c*r*s<=19*N/27;s++)
        if(prime(s)&&27*c*r*s>=8*N&&prime(N-c*r*s)&&gcd(c,r*s)===1&&gcd(c*r*s,N)===1)lab+=BigInt(1+(c*r*s)%11);
      if(full!==small+tail||lab>small)throw Error("split");
      if(27*c*Y*Y<8*N&&lab!==small)throw Error("separated");split++;
    }
    for(let b=0;b<50;b++)for(let d=0;d<=b;d++)for(let s=0;s<40;s++){
      let a=Math.max(s-b,0),z=Math.max(s-(b-d),0);
      if(z*z-a*a<0||z*z-a*a>2*s*d)throw Error("loss");loss++;
    }
    console.log({divisorCapChecks:conv,orthogonalityChecks:orth,maxAbsoluteError:maxerr,realPrimeSplitChecks:split,oneSidedLossChecks:loss});

No independent recertification, Lean or mathematical/peer review. R78 entry: true remaining physical small-gcd and complementary frequency dense signed correlation; actual long-band supply deficit or original signed mixed difference/ABS, not further threshold optimization. Strong Goldbach NOT_PROVED.
