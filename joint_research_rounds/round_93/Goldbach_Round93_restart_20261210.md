# Round 93 — large-content rank-one dual return and actual large-tail Type-II collision payment

Date 2026-12-10. Parent 994751b13743fa989c8ce1c88e3f51cd66772f7d. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not measured compute. Original arithmetic goals and R37.3–37.5 frozen conditions retained. Standalone record; no previous files/index modified. No full original fourth norm, ABS, V^-, signed energy or Goldbach closure.

## 93.1 Spectrum — pay the actual rank-one retained dual domain of large common physical D factor

Keep R32/R41/R42/R55–92 complete p-independent canonical lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20,t=N/X. U_i(theta;t)=sum lambda_i e(-m theta), original nu_H(p)<<1/H without prime renormalization, original Z=sum_(p~H prime,r!=0) nu_H(p)U1(r/p;t)U2(r/p;t)e(Nr/p)/(Xtp), unnormalized counting ell4 on integer X<=N<=2X. Q/P4 separate; historical SOURCE/final positivity/external inputs OPEN. R92 directly read. R91 small-dual deletion and R92 Schwartz upper-tail estimate retained in their proved complete-source scope. Original truncated dual v_i=p h_i+r D_i, D_i=d_i n_i, V0=X^7/50<|v_i|<=V1=X^67/200. Both signs retained. This proof is for R92's actual dual determinant Delta=v1 D2-v2 D1, not the older physical determinant or a generic hard-masked source.

### 1. Exact rank-one return in an extended j-domain

When Delta=0, write D_i=g a_i, g=gcd(D1,D2), a_i positive coprime, v_i=j a_i. All D_i and hence g,a_i are units mod p. The row is r=j inverse(g) mod p, so r!=0 iff p does not divide j. Fix G=X^5/8 and restrict to g>=G. This is an exact physical selector in this rank-one domain. First extend j to ALL integers not divisible by p (including negative j); the added low and high dual terms are accounted for below.

For each actual d_i,n_i with d_i n_i=D_i, retain its signed factors and exact smooth k weights W_i(s) from R91, including f_i(D_i K_i s/(Xt)). Their supports lie in fixed compact positive intervals and their derivatives are bounded uniformly. Define
    F_i(x)=(K_i a_i)^(-1) W_i(x/(K_i a_i)),
    F=F_1*F_2
as ordinary real-line convolution. Then hat F(xi)=hat W1(K1 a1 xi)hat W2(K2 a2 xi). Since D_i~B, K_i a_i~X/g, F has positive support within [c X/g,C X/g] for fixed c,C>0, sup |F|<<g/X, integral |F|<<1. These bounds hold also for first slow derivatives; F is not assumed nonnegative. Poisson with Fourier convention e(-xi x) gives
    sum_(j integer) hat F(j/p)e(N j inverse(g)/p)
      = p sum_(x integer: x=N inverse(g) mod p) F(x).
Here inverse(g) is an integer representative modulo p. The excluded multiples j=p h contribute exactly sum_h hat F(h)=sum_(x integer)F(x), bounded O(1) using the support, sup bound, and X/g>>K. Thus the nonzero-row kernel is the difference of these two explicit expressions. No dropping of the original zero-frequency correction or reapplication of Q.

### 2. Pointwise physical divisor budget for the entire extended rank-one sector

For each g there are O((B/g)^2) actual a1,a2 possibilities; dropping coprimality only enlarges a positive bound. The original grouped d,n coefficients have absolute envelope O(log X) for each D_i by sum_(d|D) Lambda(d)=log D, including the exact W-dependent sum via triangle; fixed derivatives have the same bound. Multiplying the Poisson expression by original nu_H(p) K1 K2/(N p), the physical term for any g and supported integer x contributes at most
    O(nu_H(p) K²/N * (B/g)² * g/X * log² X)
       = O(nu_H(p) log² X/g),
since KB=X up to fixed comparability constants. Every supported x satisfies N-gx=l p, |l|<<X/H. Also gx>0, so N-lp is nonzero. For each p,l the possible g are divisors of this nonzero integer of size O(X), and the x is then unique. Thus
    sum_(g>=G, g | N-lp) 1/g <<_eps X^eps/G.
Sum over O(1+X/H)=O(X/H) possible l and over original weights (absolute sum O(1)). The complete physical term is O_eps(X^(1+eps)/(H G)). The excluded j=p h correction has the same bound: sum_(g>=G)(B/g)^2<<B²/G, and its prefactor K²/(N H), giving X/(H G) up to logs. Hence the extended large-g rank-one output has uniform pointwise bound X^(-11/40+eps) and counting fourth moment O_eps(X^(-1/10+eps)). No prime distribution theorem or cancellation assumption on Mobius used. The large g threshold is just one sufficient power with margin, not an assertion of its optimality or prevalence.

### 3. Pay precisely the intersection with R91/R92 dual cutoffs

The extended j-sum includes terms with either |j a_i|<=V0. On the actual rank-one g>=G, a_i<=C B/G, and a1,a2 comparable because D_i comparable. Thus for a given pair with max(a1,a2)=s, the low intersection has 0<|j|<=C V0/s. There are O(s) pairs with given maximum, so sum over s<=C B/G gives O(V0 B/G) choices of (a1,a2,j). For each fixed original row p,r!=0, the congruence r g=j mod p forces g into a single residue class; at most O(1+B/H) representatives in the support. The two true grouped divisor-weight envelopes and bounded hat W give the following uniform row coefficient and first t derivative bounds:
    |c_small|+|partial_t c_small|
      <<_eps X^eps [K²/(X H²)] (B/G) V0 (1+B/H)
      << X^(-287/200+eps).
The exponent is -33/20+1/20+7/50+1/40=-287/200. Distinct reduced r/p are spaced >>H^-2. Summed squared energy over O(H²) rows is O(X^(-157/100+eps)); dual additive large sieve and the standard slow integral Minkowski bridge give counting l2 squared O(X^(-27/100+eps)). Cauchy at each N over O(H²) rows yields the same bound for sup squared amplitude. Counting fourth moment is O(X^(-27/50+eps)). Both low sides and their intersection are counted as one union, not double-subtracted. No invocation of the complete product R91 energy after a selector that breaks product structure.

The added upper tails where either |j a_i|>V1 are negligible to arbitrary fixed negative power: Schwartz decay for the corresponding hat W, whose argument |K_i j a_i/p|>>X^1/100, and polynomial absolute counts of g,a1,a2,d_i,n_i. More explicitly sum j over an unbounded tail of spacing one using decay (1+K_i a_i |j|/p)^(-A), integral comparison costing at most a polynomial factor p/(K_i a_i)+1; choose A arbitrarily large. The other Fourier factor and derivatives are bounded. Polynomial outer normalization and counting N cost absorbed. This bound is for the actual rank-one selector, not inferred from a difference of two full signed outputs.

Minkowski proves the original retained rank-one g>=G sub-source has counting fourth moment O_eps(X^(-1/10+eps)). In particular it can be removed from the R92 retained source while retaining the same original full norm target. This is a genuine local dual sub-source payment, not a claim that all Delta=0 is now paid, or that previous hard physical projections commute. Remaining rank-one domain X^17/50<<g<G and all nonzero Delta are open. No claims that individual smallness is necessary for the full sum; cancellation across sectors allowed. NEW_ACTUAL_RETAINED_RANK_ONE_LARGE_G_NORM_PAID=1, NEW_FULL_ORIGINAL_FOURTH_NORM_CLOSED=0.

### 4. Literature and stop

Search returned Pascadi, Sums of Kloosterman fractions and applications https://arxiv.org/abs/2611.34917, and Blomer–Pascadi, Bilinear forms with Kloosterman sums via quadratic characters https://arxiv.org/abs/2607.24311. Available abstracts only; no new theorem matching the retained actual nonzero determinant kernel was verified or admitted. This round's proof is self-contained modulo classical Poisson and inherited additive large sieve/divisor envelope. Cross-domain technique: transform the rank-one subspace back into physical convolution before counting, rather than apply a dense inverse-phase operator bound. STOP tuning large-g or small-dual thresholds as proxies for the remaining core. The rank-one return provides a specific geometry-dependent bound; the remaining smaller g rank-one and nonzero determinant genuinely need further signed arithmetic. No frozen conductor result imported.

## 93.2 Ratios — actual large-tail-divisor second-moment collision payment and growing-center conjugacy cost

Keep original fixed even N, R28–29/R36/R53–92 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, actual histories and original ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), stronger rates unchanged. R92 read directly, R90 actual unselected large-tail-divisor expansion retained. L=log N,t=16 log L,delta=t/L,y=exp(4 log(t)/delta),u=L/log y,ell=log u, Y1=exp(L/ell²), V=N^1/100. Same actual C=A r q<=N^9/20, original central interval I_C, all original rough squarefree and coprime masks, core cutoff D unchanged. Labels have multiplicity at most two for each C. This new payment is on R90's genuine unselected sign consumer, not a proof of original selected signed energy.

### 1. Actual large divisor switching with complete sign

For each label C let b=d a, d>V, P^-(d)>Y1, d squarefree. The original b squarefree and coprime masks retained, so gcd(a,d)=1, and the marked sign s1(b)=s1(a). The unpaid R90 sum is exactly
    R_C=sum_(a,d) s1(a) (-2)^omega(d) W_C(a,d),
where W_C(a,d)=log(P) f_delta(Cad) times all actual support masks, P=N-Cad required prime. There is no removal of the true reflected prime; zero outside actual conditions. W_C real nonnegative, <=L. Any original additional bounded fixed selectors can be included in the positive upper estimates below, but the R90 SMALL-divisor signed payment was for the unselected source and is not thereby proved for those selectors.

Use dyadic boxes a~A0,d~D0 with a>=1,d>V, A0 D0 comparable to N/C by actual central support. At endpoints the actual masks are kept. At most O(L²) boxes. Set B_C(a,d)=(-2)^omega(d) W_C(a,d) in that box. Exact Cauchy:
    |R_(C,box)|² <= O(A0) sum_a |sum_d B_C(a,d)|².
The expanded squared norm is a signed sum over d,d', both genuine prime forms N-Cad and N-Cad' if W is nonzero. Use H0=N^1/200, and isolate ALL pairs gcd(d,d')>=H0, including d=d' (since d>V). For each fixed a, the number of such ordered pairs is bounded by
    sum_(g>=H0, g<=2D0) floor(2D0/g)^2 << D0²/H0.
Here every pair has at least one such common divisor; positive overcount only. Since 2^omega(d)<=tau(d)<<_eps N^eps and W<=L, total absolute subtotal of these pairs in the actual squared norm is O_eps(N^eps A0 D0²/H0), absorbing the fixed logs and adjusting eps. This uses actual arithmetic restrictions in the definition of the kernel, dropping them only in a positive bound. No independence of prime forms or of the signed coefficients.

Let Q_(C,box)^far be the SIGNED subtotal with gcd(d,d')<H0; it may be negative. Nonnegative full squared norm is bounded by [Q^far]_+ plus the just-proved absolute error. Taking square roots after Cauchy gives
    |R_(C,box)| <= O(sqrt(A0 [Q^far]_+))
                     + O_eps(N^eps (N/C)/sqrt(H0)).
The absolute sum of all second terms over labels and boxes is O_eps(N^(1-1/400+eps) L³)=O_A(N L^-A) for every fixed A, choosing eps<1/400. Use label multiplicity<=2 and sum_(C<=N^9/20)1/C<<L. Thus, after the R90 paid small tail-divisor subtotal, a sufficient genuine remaining arithmetic gate is the total of sqrt(A0[Q^far]_+) over boxes and original labels being o(sum_labels M_C)+O_A(N L^-A). All large-common-factor terms, including exact diagonal, are now paid at the actual original aggregate scale in this Cauchy consumer. This is not a proof of the remaining gate, and not an equivalence or original ABS payment; no claim on sign of remaining covariance. Original large divisor d is still signed by (-2)^omega(d), original w,chi not assumed separable.

### 2. Growing-center conjugacy on the actual common quotient, not an artificial block

R92 records the algebraic map T_j on residue-slope classes for primitive vectors with unit first coordinates. In the actual equality-of-quotients step of a Type-II square, write two marked positive factors a,b and common positive quotient z, with P=N-C a z and P'=N-C b z, both central (these may also represent true positive Vaughan products in an expanded algebraic step, if all support masks retained). Then
    b P-a P'=N(b-a).
Because actual a,b divide integers coprime N, they are units modulo N. Their common slope residue is j=-Cz mod N. Since 0<Cz<N (from a>=1 and Ca z<=beta N), the representative is j=N-Cz. The exact R92 transformation on these vectors is
    T_j(a,P)=(a,a-1),  T_j(b,P')=(b,b-1).
Thus this special actual common-quotient determinant square lands on a single affine line within EACH slope class. The map removes the coefficient N algebraically but the remaining multiplicities and all coefficients are still precisely the actual conditional z fibers. For fixed C and marked factors in [A0,2A0], possible z are O(1+N/(C A0)), not N arbitrary classes; each has a distinct j because C is coprime N and z<N. All actual first coordinates in this specific formulation are units, so the earlier generic nonunit concern is not needed here. This observation does NOT cover every nonunit coordinate in a general expanded matrix proof; those would need their own treatment. Nor does the count of occupied classes bound their combined signed operator moment. On the transformed line any two marked factors have determinant their difference, so no new independence of the transformed pairs follows. This is an explicit growing-center transfer audit: the desired uniform signed sum over fibers is still missing, and a fixed-center parity conjugacy cannot merely be invoked after the change of coordinates.

### 3. Literature and source limits

Searched arXiv:2610.20242 (Lu, Wang, Wu, On the Hardy–Littlewood–Chowla conjecture). Available search results and the ProofXiv summary https://proofxiv.org/problems/green-s-open-problem-64-green-64 describe a fixed shift +2 claim and the Type-II determinant method; both primary HTML and mirror full-text attempts failed this round. No independent reading of the complete Type-II proof in this round, no admission of its asserted theorem. The same summary describes an infinitude-only result for a different shifted-prime parity question, not the uniform growing-center estimate required here. The exact derivation above uses only R92's recorded algebra, not the truth of that preprint. Original fixed selector provenance remains unresolved from prior bounded search, and R91/R92 diagnostic uniform-weight counterexamples remain in force. Stop further overlap, gcd or dyadic threshold tuning in this new Type-II consumer. Reopen with actual signed non-diagonal moment or original selector-specific signed/ABS/deficit input. NEW_ACTUAL_LARGE_TAIL_SECOND_MOMENT_COLLISION_PAID=1; NEW_FULL_PARITY_CLOSED=0; NEW_SIGNED_ENERGY_CLOSED=0; NEW_PAID_ABS=0.

## Frozen routes unchanged
R37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
R37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
R37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited from R92 unchanged; no frozen route investigated or restarted, cancelled old 37–50 not inherited.

## Executed finite diagnostics

97660 rank-one congruence identities, 1098675 integer physical return congruences, 25 gcd-pair positive upper bound checks, 180 exact integer Cauchy expansion and inequality checks. Total 1196540, all passed. These support finite algebra only; no asymptotic or independent proof certification. Reproduce in Node:

    let rank=0,congruence=0,gcdPairs=0,cauchy=0;
    const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
    for(let p of [31,43,59])for(let g=2;g<=2*p;g++)if(g%p)for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)if(gcd(a,b)===1&&a%p&&b%p){
      for(let j=-10;j<=10;j++)if(j){let r=1;while((r*g-j)%p!==0)r++;if(r>=p||(r*g*a-j*a)%p||(r*g*b-j*b)%p)throw Error("rank");rank++}
      for(let N=1;N<=100;N+=7)for(let x=1;x<=15;x++){let r=0;while((r*g-N)%p!==0)r++;if((x%p===r)!==((N-g*x)%p===0))throw Error("congruence");congruence++}
    }
    for(let D of [12,20,40,75,100])for(let G of [2,3,5,8,12]){
      let n=0;for(let d=D;d<2*D;d++)for(let e=D;e<2*D;e++)if(gcd(d,e)>=G)n++;
      let ub=0;for(let g=G;g<2*D;g++)ub+=Math.floor((2*D-1)/g)**2;
      if(n>ub)throw Error("gcd");gcdPairs++;
    }
    for(let A of [5,10,20])for(let D of [9,15,30])for(let seed=0;seed<20;seed++){
      let M=Array.from({length:A},(_,a)=>Array.from({length:D},(_,d)=>((a*7+d*11+seed)%19-9)));
      let L=M.reduce((s,r,a)=>s+((a+seed)%2?1:-1)*r.reduce((s,x)=>s+x,0),0);
      let Q=0,diag=0,off=0;for(let r of M)for(let d=0;d<D;d++)for(let e=0;e<D;e++){let v=r[d]*r[e];Q+=v;if(d===e)diag+=v;else off+=v;}
      if(Q!==diag+off||L*L>A*Q)throw Error("cs");cauchy++;
    }
    console.log({rank,congruence,gcdPairs,cauchy,total:rank+congruence+gcdPairs+cauchy});

No independent recertification of inherited estimates, Lean verification or peer review. R94 entry: actual smaller-g rank-one and nonzero determinant signed estimates, and actual small-gcd Type-II moment / original fixed selector or ABS. Strong Goldbach NOT_PROVED.
