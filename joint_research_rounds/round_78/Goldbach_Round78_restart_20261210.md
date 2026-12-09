# Round 78 — actual small positive rational factor-ratio sector and original-core boundary payment

Date 2026-12-10. Parent 6345ea3082a44ab778eb6fdee9e42bf316d94b96. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not measured compute. All original arithmetic targets, R45–77 stops and R37.3–37.5 frozen restart conditions retained. Standalone archive; prior files/index unchanged.

## 78.1 Spectrum — a row-dependent original factor-ratio sector paid in the full counting fourth norm

### Original domain and scope
Retain R32/R41/R42/R55–77 complete canonical smooth physical sequence lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X. Original nu_H(p)<<1/H, no prime renormalization. Original c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), r!=0, Z=sum c_pr(N/X)e(Nr/p). Original Q/P4 separate, historical SOURCE/final negativity/external inputs OPEN. R75/76 paid frequency teeth S, R77 large physical gcd G=X^9/20 and its intersections retained. All counting norms unnormalized. No new physical smoothness assumed after inserting a hard selector.

Write D_i=d_i n_i, B=X^27/40, K=X^13/40, so D_i~B, k_i~K, BK=X, B/H=X^1/40. Choose R=X^1/40. Select the original physical SIX-factor summands in U_1 U_2 for which
    b D_2 = a D_1 (mod p)
for at least one positive coprime pair 1<=a,b<=R. This is a union selector, NOT repeated summation of the same term for every slope. The selector depends on the original prime p, not on r or t. All d_i,n_i<p eventually, hence D_i are invertible mod p. The q-independent polynomial method of R77 cannot be used directly for this p-dependent source. Positive slopes and the small scale ensure 0<b k_1+a k_2<p for large X (RK=X^7/20=o(H)). This avoids a zero-residue degeneracy. No assertion for negative slopes. R49 Poisson determinant selection is different; no disjoint credit against it or the already paid physical/frequency subsets. Read original R32/R38/R49 records for possible overlap; these are not assumed independently disjoint.

More generally every bound below holds for ANY additional fixed bounded selector of the six original variables and p within this sector, independent of r and t, with the original smooth weights/derivatives retained. In particular it holds for the original complement of R77's large physical gcd cutoff. This flexibility is needed for valid intersection accounting.

### Actual residue mass caps
For each p and residue z, let A_p(z;t) be the signed mass of the retained original factor tuples with D_1 k_1+D_2 k_2=z mod p. Let M_p(z) denote its positive envelope, also bounding the first t derivative by increasing a fixed constant. All original factor weights have divisor envelopes: grouping d_i,n_i into D_i costs O_eps(X^eps) per tuple of D_1,D_2,k_1,k_2 (absorb finite products of divisor bounds and Lambda logs into eps). This is valid even for the extra selector; it is only used in positive upper bounds.

For each slope and fixed k_1,k_2, the congruence for target z is
    D_1 (b k_1+a k_2) = b z (mod p).
The coefficient is invertible. For z=0 there is no tuple since D_1 is invertible. Otherwise D_1 is uniquely determined mod p, and D_2 likewise. Each has O(1+B/p)=O(B/H) representatives in its actual positive support. There are O(K²) choices of k_1,k_2 and O(R²) slopes. Therefore
    max_z M_p(z) <<_eps X^eps R² K² (B/H)²
                    = X^(2+eps) R²/H².
For total mass, choose D_1 freely (O(B) choices), D_2 in one residue class, both k freely and a slope. This gives
    sum_z M_p(z) <<_eps X^(2+eps) R²/H.
Both inequalities remain valid under arbitrary bounded extra fixed masks and first slow derivative. No prime equidistribution or signed cancellation assumed. In particular summing the positive overcount over slopes is legitimate for the union selector, with no multiplication of the actual signed source.

The original selected row coefficient c^rat_pr=nu_H(p)/(Xtp) times the finite additive Fourier transform of A_p(z;t) is exact. Complete finite Parseval, with r=0 harmless for the upper bound, gives
    sum_r |DFT A_p(r;t)|² = p sum_z |A_p(z;t)|²
                         <= p max M_p sum M_p.
Same for first derivative. Sum p using O(H) primes, normalization O(1/(XH²)), product rule for 1/t:
    E_rat=sup_t sum_pr(|c^rat_pr|²+|(c^rat_pr)'|²)
              <<_eps X^(2+eps) R^4/H^5
               = X^(-23/20+eps).                 (78.1.1)
This proof works for p-dependent masks because it uses per-p Parseval, not the additive large sieve on a fictitious common input.

### Full counting fourth norm and simultaneous deletions
The original reduced row frequencies r/p have spacing >>H^-2. Apply additive large sieve to these coefficients (now arbitrary p-dependent coefficients are allowed in the frequency-to-N direction) and the inherited slow integral Minkowski bridge:
    sum_N |Z_rat(N)|² <<_eps H² E_rat
                       << X^(3/20+eps).
For complete r!=0 at each p, exact orthogonality gives
    Z_rat(N)=sum_p nu_H(p)/N [ A_p(N mod p;N/X) - (1/p) sum_z A_p(z;N/X)].
Since sum_p |nu_H(p)|=O(1), the preceding positive caps give
    sup_N |Z_rat(N)| <<_eps X^(1+eps) R²/H²
                     = X^(-1/4+eps).
Consequently
    sum_{X<=N<=2X}|Z_rat(N)|^4
      <<_eps X^(4+eps) R^8/H^7 = X^(-7/20+eps)=o(1). (78.1.2)
This pays the entire stated original modular factor-ratio sector in counting fourth norm. It does NOT use complete-r orthogonality after a frequency restriction.

For intersection with R75/R76 S, transfer the true energy (78.1.1) to exact tooth amplitudes: Cauchy within each tooth costs O(H²/X), phase derivative O(1). Thus E_tooth<< X^(-17/20+eps). R75 generic pair-frequency consumer costs Q^4<=X^1.56 per band; R76 collision ledger costs X^1.44. The intersection fourth moments are bounded respectively by X^(-.14+eps) and X^(-.26+eps). Minkowski over O(log X) bands pays the whole intersection. These estimates apply even after imposing gcd(m_1,m_2)<G, by the arbitrary extra selector version of the residue caps. Hence subtracting the new ratio sector from the R77 surviving source (small physical gcd and outside S) costs o(1) in ell4, with no unproved triple intersection: use full ratio AND gcd<G, then subtract its S intersection. Exact set difference is on original six-factor summands and rows. Original full norm is equivalent to the surviving norm. No claim that fourth powers differ by o(1) absent a complementary bound. No claim about intersection with any independently stated R66 deletion beyond the mask lemma, and no new original p-multiplicity class paid. NEW_ORIGINAL_FACTOR_RATIO_SECTOR_NORM_CLOSED=1.

Remaining true source has small physical gcd, lies outside paid S and has no such small positive modular D-ratio. This does not bound its dense signed correlation or show that the deleted ratio sector carries dominant coefficient mass. The proof pays a modular algebraic subsource, not generic independence of the remaining slopes. Stop tuning R, adding negative slopes without a zero-residue analysis, or repeating equivalent collision counts. Next actual input must address dense ratio complement or the original full consumer. Searched modular inverse/short-interval multiplicative energy (Garaev bibliography https://www.matmor.unam.mx/~garaev/Publications.html); no matching full four-distinct estimate verified. No theorem imported other than inherited additive large sieve, divisor and slow-parameter estimates. Cross-domain viewpoint: sparse linear constraints in a finite-field incidence system, and exact discrete Fourier Parseval. No full PDF analysis.

## 78.2 Ratios — close the original D boundary cost of the R77 long-mark lower-deficit consumer

### Original fixed-N domain
Retain R28–29/R36/R53–77 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, actual histories and masks. Original G_bad=o(Z_N/ell²), D_pi(F)=o(lambda_N), and any stronger rate obligations unchanged. R36 V_N^- =sum_c rho_c/(J_c m_c)(sigma_c m_c-B_c)_+², sufficient at o(Z_N), with m_c=a0 f_delta(c) S2(cN)(N/c)/log(N/c), a0=11/27. Read R36 directly. R77 equivalence V_N^-=V_*+o(Z_N), where V_* uses normalized unselected A^*(rc), including rc>D, Y_*=exp(L/sqrt(ell)), B_*=sum_{y<r<=Y_*,r prime,r∤N} f_delta(r)/r~ell, and T_* is the R77 normalized insertion average. We do NOT assume this auxiliary extension is already paid. This round attempts to remove it by actual reference-weight control, not by discarding legitimate B terms without cost.

### Uniform short multiplicative interval bound at the original reference scale
Let C_y be the R72 Euler normalization of all small factors, C_y<<delta log y. Split each eligible core c=A d into its complete small part A (primes <=y) and rough part d (primes >y), both squarefree coprime N. The original m_c/Z_N is bounded by
    C/t * f_delta(A)R_sing(A)/A * f_delta(d)R_sing(d)/d,
where t=delta L, L=log N, R_sing(a)=prod_{p|a,p>2}(p-1)/(p-2), from R36 and Z_N normalization. Uniformly d<=N^2/3 the rough singular factor is O(1) since #rough primes<=u and y>>u. The total small-part weights summed over all A are at most C_y. Use the common harmonic rough reference of R72:
    rho_N^ref(d)=(1/u)mu²(d) f_delta(d)/d 1_{P^-(d)>y,(d,N)=1,d<=N^2/3}.
Here rho_N^ref is a measure, distinct from original rho_c. We prove uniformly for ANY positive V,
    sum_{V/Y_*<d<=V} rho_N^ref(d) << ell^-1/2.     (78.2.1)
For d<=Y_*, R72 cumulative Euler bound gives O(1/u+log Y_*/L)=O(ell^-1/2). For d>Y_* use the one-dimensional upper sieve as in R72 with z=floor(y) on all x>=Y_*. It gives #{n<=x:P^-(n)>y}<<x/log y uniformly, since z²<<Y_*/log y (log y=L/u, u=e^ell, so Y_*=N^(1/sqrt(ell)) is much larger than y²). This is the elementary finite Selberg argument from R36 with one local root; no new distribution hypothesis. Partial summation, dropping f_delta<=1 only for an upper bound, gives for a,b>=Y_* with b/a<=Y_*,
    (1/u) sum_{a<d<=b, rough}1/d
      << (1+log(b/a))/(u log y)
      <= (1+log Y_*)/L.
Intersect with actual support as needed; lower endpoint can be increased to Y_* and upper decreased to N^2/3, preserving ratio. This proves (78.2.1). Uniformity includes tiny or large V, not just a fixed positive-power scale.

For any core interval W_D=(D/Y_*,D], fix A and apply (78.2.1) at V=D/A. Sum all A:
    sum_{c in W_D} m_c/Z_N
       << (u C_y/t) ell^-1/2 << ell^-1/2.
No assumption of typical A or distribution of the true labels is required. To pass to J_c, use inherited R74 positive exponential lower-tail bound for the reference mark count in its ORIGINAL shorter band: reference m_c/Z_N mass where R(c)<B/2 is O(exp(-c_0 B)), B~ell/2. On its complement J_c>>ell². Thus uniformly over every original D,
    sum_{c in W_D} m_c/J_c
       << Z_N/ell^(5/2) + Z_N exp(-c_1 ell)
       << (Z_N/ell²) ell^-1/2.                  (78.2.2)
This pays the boundary strip at the original ABS scale; original selected-label mass there is bounded by C_E times it. The reference bound does not give an actual supply lower bound.

### Eliminate the extended auxiliary core domain from the R77 consumer
Define a_0(c)=A_c/m_c on the ORIGINAL eligible core set and zero outside. (This a_0(c) function is distinct from the constant a0=11/27.) Let T_*^D a_0 use the same R77 mark weights, with child rc<=D and r not dividing c, and zero otherwise. All original eligible c, genuine reflected-prime conditions and unselected label weights retained. The two averages T_*a^* and T_*^D a_0 agree when c<=D/Y_*. Everywhere the latter is no larger than the former, both nonnegative and bounded by inherited R77 sieve envelope. Therefore
    0<= ell² sum_c (rho_c m_c/J_c)
              ([1-T_*^D a_0(c)]_+²-[1-T_*a^*(c)]_+²)
      <= ell² sum_{c in W_D} m_c/J_c
      << Z_N/sqrt(ell).
Use 0<=rho_c<=1, and positive part squared lies in [0,1] for nonnegative supply. By R77,
    V_N^-=ell² sum_{c original} (rho_c m_c/J_c)
                     [1-T_*^D a_0(c)]_+² + O(Z_N/sqrt(ell)). (78.2.3)
Thus no extension beyond the original core domain is needed for the o(Z_N) sufficient gate. The original A is unselected; replacing it with the selected A^kappa would be a different, stronger sufficient estimate, not an equivalence. The displayed cost does NOT pay the stronger o(Z_N/t) scale. Original ABS and signed energy are still separate open obligations.

Attempted actual lower bound via prime AP distribution: classical Bombieri–Vinogradov (Kedlaya https://kskedlaya.org/ant/chap-bombieri.html) concerns a single prime condition averaged over moduli, even with maximum over classes. The original A_{rc} still counts a prime q AND the prime N-rcq simultaneously for each fixed N, and r-average has original weights. No admitted estimate giving small lower deficit. Friedlander–Iwaniec asymptotic sieve (https://arxiv.org/abs/math/9811186, abstract checked) requires an additional parity-breaking axiom; no verification for this actual source. No new external theorem invoked in this route, no full PDF read. No claim that reference interval control yields actual supply or signed correlation. Stop boundary/mark threshold tuning; original core average lower deficit or actual signed mixed difference remains the target. NEW_PAID_ABS=0.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier, recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses, or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics
80 rational slope cases, 824 residue cap cases, 16 finite Parseval tests (max relative floating error 2.946874188752695e-15), 57888 true finite reflected-prime core boundary checks. These use surrogate finite signed weights/short ranges, not certification of original asymptotic estimates. Reproduce in Node:

    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    let ratios=0,residue=0,parseval=0,maxerr=0,cutoff=0;
    for(let p of [31,43,59,73])for(let R of [2,3])for(let K of [3,4]){
      if(2*R*K>=p)continue;
      let slopes=new Set();
      for(let a=1;a<=R;a++)for(let b=1;b<=R;b++)if(gcd(a,b)===1){
        let v=1;while((b*v-a)%p!==0)v++;slopes.add(v);ratios++;
      }
      let B=2*p,A=Array(p).fill(0),count=Array(p).fill(0);
      for(let d=1;d<=B;d++)if(d%p)for(let f=1;f<=B;f++)
        if(f%p&&[...slopes].some(v=>(v*d-f)%p===0))
          for(let k=1;k<=K;k++)for(let l=1;l<=K;l++){
            if((d+f+k*l)%3===0)continue;
            let z=(d*k+f*l)%p;count[z]++;A[z]+=((d+2*f+k-l)%7)-3;
          }
      let cap=slopes.size*K*K*4;
      if(count[0]||Math.max(...count)>cap||count.reduce((s,c)=>s+c,0)>slopes.size*B*2*K*K)throw Error("count");
      residue+=p;
      let e=0;for(let r=0;r<p;r++){
        let x=0,y=0;for(let j=0;j<p;j++){
          x+=A[j]*Math.cos(2*Math.PI*r*j/p);y+=A[j]*Math.sin(2*Math.PI*r*j/p);}
        e+=x*x+y*y;
      }
      let rhs=p*A.reduce((s,c)=>s+c*c,0),er=Math.abs(e-rhs)/Math.max(1,rhs);
      if(er>1e-10)throw Error("Parseval");maxerr=Math.max(maxerr,er);parseval++;
    }
    for(let N=100;N<=500;N+=2)for(let D of [10,20,30,40])for(let Y of [5,7,11]){
      let A=c=>{let a=0;for(let q=5;q*c<=19*N/27;q++)
        if(prime(q)&&27*c*q>=8*N&&prime(N-c*q)&&gcd(q,c)===1&&gcd(c*q,N)===1)a++;return a;};
      let B=0,T=0;
      for(let c=2;c<=D;c++){
        let all=0,inside=0;for(let r=5;r<=Y;r++)
          if(prime(r)&&gcd(r,c*N)===1){let a=A(r*c);all+=a;if(r*c<=D)inside+=a;}
        if(c*Y<=D&&all!==inside||inside>all)throw Error("cutoff");
        B+=all-inside;if(c*Y>D)T+=all;cutoff++;
      }
      if(B>T)throw Error("boundary");
    }
    console.log({rationalSlopeChecks:ratios,residueCapChecks:residue,parsevalChecks:parseval,maxRelativeError:maxerr,actualBoundaryChecks:cutoff});

No independent recertification, Lean or mathematical/peer review. R79 entry: remaining dense original modular ratio complement/true small-gcd arithmetic, and original-domain lower deficit or signed mixed difference. No further ratio thresholds or core boundary tuning. Strong Goldbach NOT_PROVED.
