# Round 62 — smooth-factor row cap propagated to all repeated-modulus fourth terms; Ratios marked-level audit

Date 2026-12-10. Parent 90160d3543228a1efdd42cef0fec200803b79e5a. NOT_PROVED.
60/40 research emphasis, not metered compute. Original R32/R41/R42 canonical physical source and R53–61 Ratios targets unchanged; preserve R37.3–37.5 freezes and inherited stops. Standalone restart archive, no changes to old records.

## 62.1 Spectrum — actual smooth k factor gives improved coefficient energy, pays every repeated-modulus fourth term

### 1. Original domain and row cap: recover the earlier Poisson scale, not a novel Poisson theorem

Keep exactly R41/R57's fixed p-independent, complete separable smooth physical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d) mu(n) rho_i(d/T_i) eta_i(n/M_i) chi_i(k/K_i) f_i(m/(Xt)).
Here T_i~X^(7/40), M_i~X^(1/2), K_i~X^(13/40), B_i=T_i M_i~X^(27/40); p~H=X^(13/20), t in [1,2], tau=N/X. Original prime modulus weight nu_H(p)<<H^-1, not normalized over primes. U_{i,p}(r;t)=sum_m lambda_i(m;t)e(-rm/p), 0<r<p. Keep physical coefficients c_pr(t)=nu_H(p) U_1 U_2/(X t p); z_p(N;t)=sum_{r!=0}c_pr(t)e(Nr/p); Z_p(N)=z_p(N;N/X), Z=sum_p Z_p. Q/P4 separate, full historical SOURCE mapping OPEN.

Fix d,n, set D=dn. As a function of v=k/K_i, chi_i(v) f_i(D K_i v/(Xt)) is supported on a fixed compact positive interval with uniformly bounded derivatives of every fixed order, since D~B_i and D K_i~X. Same for one t derivative. Poisson summation in k (or standard repeated summation by parts for smooth discrete weights) gives for fixed A>1
    |sum_k chi_i(k/K_i) f_i(Dk/(Xt)) e(-rDk/p)|
      <= C_A K_i (1+K_i ||rD/p||)^(-A),
including the full Poisson tails: the sum over frequencies other than the nearest integer is O_A(K_i^-A) inside the bracket. Constants uniform in D,t,p,r. The same inequality holds for a t derivative. No hard k cutoff or p-dependent coupled window is allowed.

The original signs and Lambda remain in U. Only when forming a positive upper bound, combine d,n with the same D and use sum_{d|D} Lambda(d)=log D, |mu|<=1 and fixed bounded rho,eta. This gives
    |U_{i,p}(r;t)| + |partial_t U_{i,p}(r;t)|
       << L K_i sum_{D<=C B_i} (1+K_i ||rD/p||)^(-A),   L=log X.
Since r!=0 mod prime p, each residue s is attained at most O(1+B_i/p) times. The sum over s mod p is O(1+p/K_i), by a decreasing integral or dyadic shells. B_i/p~X^(1/40) and p/K_i~X^(13/40) both tend to infinity. Therefore
    |U_{i,p}|+|partial_t U_{i,p}| << B_i L.               (62.1.1)
This elementary recovery of the earlier R32/R38 positive Poisson row scale (there O(B_i) under more detailed counting) is stronger than the R57 bilinear Cauchy cap X^(33/40)L^(5/2). The novelty here is NOT the local row estimate, but its propagation to the actual mixed fourth expansion of R58–61, which had used the weaker R57 cap. No extra signed cancellation of mu is claimed. No extension to unknown historical hard masks.

### 2. Improved actual global energy, slow derivative and pointwise cap

Use R55 actual additive large sieve: sum_{p,r!=0}|U_i|² << H² X L^10, and same for partial_t U_i because differentiating f_i preserves the fixed support/divisor envelope and p-independence. From (62.1.1) and product rule,
    sup_{p,r,t} (|c_pr|+|c'_pr|) << B_1 B_2 L²/(X H²) = X^(-19/20)L².
    E(t)=sum_{p,r}|c_pr|², E'(t)=sum_{p,r}|c'_pr|²
    E(t)+E'(t) << X^(-19/20) L^12.                    (62.1.2)
For example the energy bound is B_1² L² * H² X L^10/(X² H^4). Apply Leibniz (including derivative of 1/t) and use the same estimate for each summand. Do not interpret E' as the derivative of E.

By direct sum over r, sup_{p,N}|Z_p(N)| << X^(-3/10)L²; denote this cap M*. Also sum_{p,r}|c_pr| << L^10 by Cauchy on the two R55 U energies, so sup_N |Z(N)|<<L^10. All original phases retained.

For fixed t, one-modulus Parseval over [X,2X] gives sum_{N,p}|z_p(N;t)|² << X E(t). The derivative version and integral/Minkowski for t=N/X as in R58 give
    sum_{N,p}|Z_p|² << X^(1/20)L^12.
The global additive large sieve with distinct fractions r/p, spacing >>H^-2, similarly gives
    sum_N |Z|² << H² X^(-19/20)L^12 = X^(7/20)L^12.   (62.1.3)
Thus the still-crude full fourth norm satisfies
    sum_N |Z|^4 << X^(7/20)L^32,                       (62.1.4)
not o(1). This last bound is used only as a consumer to pay terms with repeated moduli.

### 3. All repeated-modulus classes

All sums count integers N in [X,2X]. The fourth expansion has ordered modulus multiplicities 4,3+1,2+2,2+1+1,1+1+1+1; each placement multiplicity is bounded by a fixed constant. Claims below are signed subtotals, not termwise absolute values of frequency expansions.

(a) One modulus:
    sum_{N,p}|Z_p|^4 <= (M*)² sum_{N,p}|Z_p|²
      << X^(-11/20)L^16.                               (62.1.5)
This improves R58 but is not a new class.

(b) Two moduli, 2+2: for fixed t, X+1 < pq for large X. CRT and Parseval give
    sum_N |z_p(N;t)z_q(N;t)|² <= pq E_p(t) E_q(t).
The same product derivative estimate follows by replacing either E_p by its derivative energy and applying triangle inequality. Sum p!=q and use the integral/Minkowski bridge for the slowly varying product itself. Thus
    sum_N sum_{p!=q}|Z_p Z_q|² << H² X^(-19/10)L^24
      = X^(-3/5)L^24.                                 (62.1.6)
Every 2+2 orientation, including p repeated in same-sign factors, is bounded by this positive sum. This now pays the ENTIRE 2+2 class, not just exact collisions or near-modulus subset. Previously paid portions must not be double counted. For a ledger retaining R58 exact collision subtraction, the mixed exact subset bound X E²=O(X^-9/10 L^24) follows by the same R58 proof with (62.1.2); all remaining nonexact 2+2 is also o(1).

Let V(N)=sum_p |Z_p|². Combining (a),(b):
    sum_N V² << X^(-11/20)L^24.                        (62.1.7)

(c) 3+1: exact R60 contraction, T=sum_N sum_{p!=q} Z_p |Z_p|² conjugate(Z_q). The full p,q sum is sum_N (sum_p Z_p|Z_p|²) conjugate(Z), then subtract p=q. Using (62.1.3),(62.1.7) and M*:
    |T| << M* (sum V²)^.5 (sum|Z|²)^.5 + sum_{N,p}|Z_p|^4
         << X^(-2/5)L^20.                              (62.1.8)
Conjugate orientations identical. The entire 3+1 class is now paid. The R59 zero cubic-frequency subcomponent already paid O_eps(X^-3/10+eps), so subtraction shows the remaining nonzero cubic component is also o(1) (its exponent after that subtraction need not be -2/5).

(d) 2+1+1: repeat p twice. For opposite-sign repetition the inner ordered q,r!=p,q!=r sum is exactly
    |Z-Z_p|² - sum_{q!=p}|Z_q|²;
for same-sign repetition it is (conjugate(Z-Z_p))² - sum_{q!=p}conjugate(Z_q)², or the conjugate orientation. Each absolute value <=2|Z|²+3V. Multiplying by |Z_p|² and summing p,N yields
    |T211| <= C sum_N [V |Z|²+V²]
          <= C (sum V²)^.5 (sum|Z|^4)^.5 + C sum V²
          << X^(-1/10)L^28.                           (62.1.9)
This pays the ENTIRE three-modulus class with original signed sum. It is not an upper bound on the sum of absolute values over all individual q,r terms. No circular assumption of the target fourth moment: (62.1.4) is a proved crude upper bound, not an o(1) hypothesis.

These three new full mixed multiplicity-class payments are relative to the explicit R58 complete unprojected canonical block. All previous subcollections within them are subsumed, not counted again. The physical exact-integer decomposition of R61 is not used as a new disjoint ledger payment.

### 4. Remaining four-distinct actual term

Define T1111 as the ordered sum of c1 c2 conjugate(c3 c4) and actual phases over four DISTINCT prime moduli (equivalently Z_p Z_q conjugate(Z_r Z_s) with distinct moduli), retaining actual slow coefficients. From the expansion,
    sum_N |Z|^4 = T1111 + O(X^(-1/10)L^28).           (62.1.10)
Here fixed placement multiplicities absorbed. No exact rational collision can occur for four distinct primes, by R58 CRT reduction. The signed total is real by conjugation symmetry, not necessarily a sum of positive atoms.

The old R60 coherent-spike example with K=floor(X^3/5), E~H^-1 violates the NEW energy bound X^-19/20 L^12 (its actual energy is comparable to H^-1). Do not infer that ALL synthetic coherence is ruled out: one can use fewer active primes and still fail an adequate full fourth norm. Direct pair-frequency large sieve with denominators pq~H² has spacing H^-4 and costs at most H^4 E²= X^7/10 times logs (after unique CRT pair numerator and bounded order multiplicity); this is worse than the crude bound (62.1.4). A power-saving signed estimate of the four-distinct original term is still absent. Do not pretend controlling three of four mixed multiplicity types is a numerical fraction of proof completion.

Literature searched this turn: Macourt–Petridis–Shkredov–Shparlinski, Bounds of Trilinear and Trinomial Exponential Sums, https://arxiv.org/abs/2003.03493; Petridis–Shparlinski, https://arxiv.org/abs/1604.08469. Abstracts found, no theorem with the full original physical masks and four-modulus correlation admitted. This proof uses the original smooth factor, elementary Poisson/orthogonality, inherited R55 large sieve and R58–60 contraction identities. It is not the first occurrence of the row cap in the research history. Prior R45–61 stops retained; stop optimizing now-paid repeated modulus classes or using generic four-frequency spacing as a substitute for true signed cancellation. Reopen these only for a genuine original consumer not already covered. Remaining core: actual four-distinct nonexact signed arithmetic estimate and historical SOURCE/positive conclusion/external inputs. NEW_FULL_MIXED_MULTIPLICITY_CLASSES=3 within canonical physical domain; NOT_PROVED.

## 62.2 Ratios — exact parity-changing marked extraction, and the factorial-moment obstruction

Fixed each sufficiently large even N. Preserve R53–61 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3), actual full small history x, A_x, original R(m) count of marked primes y<r<=N^1/8, ell=log u, U=w_N(N-m)kappa_N(m)mu(B_y(m)), F=E[U|X=x]. No altered ABS or signed fiber energy. R37.3–37.5 frozen. NEW_PAID_ABS=0.

### 1. Actual one-mark and two-mark relation

For each original squarefree m=A_x B_y, choose an unordered set S of k DISTINCT marked prime factors of B_y (k=1 or 2), and write b=B_y/prod_{r in S}r. Every actual reflected prime N-m, weight, mask, support, and small history remains unchanged. Then mu(b)=(-1)^k mu(B_y). A transition at fixed m from S to S union {s}, s not in S, flips the auxiliary cofactor mu(b). Thus unlike the fixed-one-mark graph in R61, allowing varying number of marked factors really permits a parity flip. However (-1)^|S| mu(b)=mu(B_y) is exactly invariant. In particular the signed ORIGINAL physical observable, with the correction for the number extracted, remains invariant under such moves. A walk changing the number of marks at fixed reflected prime does not compare opposite original parities.

For k fixed, define F_ext,k(x)=E[binom(R,k)/a_k * U | X=x], where a_1=ell and a_2=ell²/2. R29 concentration R/ell ->1 and its fixed positive parameter exponential moment bound (as used in R53) imply UI of fixed powers (in particular squared normalized R). Consequently binom(R,k)/a_k ->1 in L1, giving E_pi |F_ext,k-F|=o(1). For the bounded original energy consumer clip F_ext,k to [-1,1], exactly as R53. This is an exact extension of extraction, NOT smallness of F itself. The one- and two-mark signed auxiliary sums with mu(b) differ in sign after correcting normalization, simply because the underlying U is identical. Comparing them cannot yield cancellation by equating them without the sign correction.

### 2. Why control of finitely many marked-count moments cannot by itself settle parity

An exact probability model clarifies the obstacle, not a counterexample to real reflected primes. Let n=floor(2 ell) tend to infinity and let R0 have Binomial(n,1/2) law. Define R_even and R_odd by conditioning on the respective parities. Their probability generating functions are
    G_even(z)=2^-n[(1+z)^n+(1-z)^n],
    G_odd(z)=2^-n[(1+z)^n-(1-z)^n].
Both probability laws have identical factorial moments E binom(R,k) for every 0<=k<n, since the difference is 2^(1-n)(1-z)^n. Each R/ell ->1 in probability, and bounded R/ell<=2 gives UI of every fixed normalized power. For fixed s>0, E exp(sR)<=2*((1+exp(s))/2)^n<=2 exp(ell(exp(s)-1)), so the usual exponential upper envelope also holds. Yet E[(-1)^R_even]=1, E[(-1)^R_odd]=-1. Thus even a growing number of identical factorial moments together with this concentration and upper exponential control does not imply small parity. This does not match all the actual R29 arithmetic inputs and does not assert these surrogate laws arise from the true N-m prime weights. It rules out inferring parity from such count summaries alone. The actual parity of B_y additionally includes unmarked factors >N^1/8 (at most eight); knowing R parity without their joint law is not sufficient.

### 3. Literature / stop

Read Lichtman–Teravainen abstract and accessible journal excerpts, https://arxiv.org/abs/2009.08969 and https://academic.oup.com/qjmath/article/73/2/729/6446139; their averaged shifted-prime Mobius estimates do not furnish the fixed centre with growing A_x and original selectors. Also reviewed abstract of Tao–Teravainen logarithmically averaged correlations https://arxiv.org/abs/1708.02610; no transfer from log-averaged correlations to this original fixed-even-N weighted problem admitted. No claim of new external theorem. No original ABS, true B, T4^sep/V^- or signed-energy payment. Stop parity-flipping walks that only change representation of the SAME m, and finite-moment-only parity inference. Need genuine arithmetic transfer between distinct m with original weights or a direct fixed-N weighted signed correlation. Preserve original stop/restart.

## Frozen routes

37.3 conductor FROZEN_NO_ADMITTED_RESTART; only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART; actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART; only direct quantitative original prime-edge mass lower bound or original sufficient core with paid true degree/common-neighbor estimates.
Full original conditions: ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Finite diagnostics executed

318 modular occupancy checks; 300 real integer 2+1+1 contraction checks; 3239 exact parity-conditioned binomial factorial-moment checks; 3318 subset extraction binomial identities. Surrogate finite identities only; the complex contraction and smooth asymptotic are mathematical derivations above, not certified by these tests. Reproduce in Node:
    
    let groups=0,partitions=0,binomialChecks=0,extractChecks=0;
    for(let p of [11,13,17,19,23,29])for(let r=1;r<p;r++)
      for(let B of [p+3,2*p+1,3*p-1]){
        let cnt=Array(p).fill(0);for(let D=1;D<=B;D++)cnt[(r*D)%p]++;
        for(let s=0;s<p;s++)if(cnt[s]>Math.ceil(B/p))throw Error("residue occupancy");groups++;
      }
    for(let seed=0;seed<300;seed++){
      const z=Array.from({length:6},(_,i)=>BigInt((seed*17+i*13)%19-9)),Z=z.reduce((a,b)=>a+b,0n),V=z.reduce((a,b)=>a+b*b,0n);
      let direct=0n,compact=0n;
      for(let p=0;p<z.length;p++){
        compact+=z[p]**2n*((Z-z[p])**2n-(V-z[p]**2n));
        for(let q=0;q<z.length;q++)for(let r=0;r<z.length;r++)
          if(p!==q&&p!==r&&q!==r)direct+=z[p]**2n*z[q]*z[r];
      }
      if(direct!==compact)throw Error("211");partitions++;
    }
    const choose=(n,k)=>{let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n-i+1)/BigInt(i);return c};
    for(let n=2;n<=80;n++){
      for(let k=0;k<n;k++){
        let a=0n,b=0n;
        for(let j=k;j<=n;j++){const v=choose(n,j)*choose(j,k);if(j%2)a+=v;else b+=v;}
        if(a!==b)throw Error("factorial moments");binomialChecks++;
      }
      for(let k=0;k<=n;k++){
        let a=0n;for(let j=0;j<=n;j++)if(j>=k)a+=choose(n,j)*choose(j,k);
        if(a!==choose(n,k)*2n**BigInt(n-k))throw Error("extraction");extractChecks++;
      }
    }
    console.log({residueOccupancy:groups,real211Identity:partitions,parityMomentChecks:binomialChecks,subsetExtractionChecks:extractChecks});

No Lean, independent mathematical review or peer review. Inherited R55/R29 inputs not independently re-certified. No full historical SOURCE binding or strong Goldbach proof. Next R63 should focus on actual four-distinct signed term and original fixed-N weighted parity correlation, not re-optimize repeated classes or representation-only parity moves.
