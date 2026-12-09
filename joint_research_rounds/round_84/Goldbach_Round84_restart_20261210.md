# Round 84 — complete prime-power conversion cost and near-proportional actual reflected forms

Date 2026-12-10. Parent 3e35bba6e1ad838436d7a9c63a347199299377cf. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not measured compute. Original arithmetic targets and all earlier stops preserved. R37.3–37.5 frozen conditions read directly, unchanged. Standalone two-route report; previous files/index untouched.

## 84.1 Spectrum — a fully paid conversion of the actual prime modulus sum to von Mangoldt weighted integer moduli

### 1. Original source and exact conversion

Keep original R32/R41/R42/R55–83 complete canonical common physical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d) mu(n) rho_i(d/T_i) eta_i(n/M_i) chi_i(k/K_i) f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i=T_i M_i~B=X^27/40, H=X^13/20, t=N/X.
Original U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), original prime weights nu_H(p)<<1/H with fixed comparable support, original counting fourth norm (no division by X) on [X,2X]. Original Z=sum_{p~H} sum_{1<=r<p} nu_H(p)/(Xtp) U1(r/p;t)U2(r/p;t)e(Nr/p) at t=N/X.
All original factor windows, signs, normalizer, prime weights retained; Q/P4 separate, historical SOURCE/final positivity/external inputs OPEN. R75–83 local payments retained within proved scopes. This round concerns the COMPLETE common physical input, not a previously projected or hard p-dependent masked source.

Let tilde_nu_H(q) be a bounded extension of the recovered actual weight to integer q in the same comparable modulus window, equal to nu_H on primes, |tilde_nu_H(q)|<=C/H; use the same smooth extension wherever the original weight is given by a smooth formula. Existence of a bounded extension suffices for this proof; no new smoothness of a merely discrete weight is asserted. Define
    Z_Lambda(N)=sum_{q~H} tilde_nu_H(q) Lambda(q)/(N q log q)
                   *sum_{1<=r<q} U1(r/q;N/X) U2(r/q;N/X)e(Nr/q).
This agrees EXACTLY with the original terms for prime q. The difference E_pp=Z_Lambda-Z consists only of q=p^k, k>=2, with factor Lambda(q)/log q=1/k. No prime weight renormalization or replacement by a density. Prove counting sum_N |E_pp(N)|^4=o(1), including ALL nonprimitive frequencies. This is not deleting a sector of original prime rows, but paying an actual error in a new equivalent original consumer.

### 2. True row cap for any reduced denominator

Use original k-Poisson bound as R62/R82, also for first t derivative,
    |U_i(a/v;t)|+|partial_t U_i(a/v;t)|
       << L K sum_{D<=C B}(1+K||aD/v||)^(-A), A>1, L=log X,
where (a,v)=1 and 2<=v<=C H. Grouping dn=D costs sum_{d|D}Lambda(d)=log D in the positive envelope. Fixed compact smooth k windows, including the original f and its t derivatives, ensure uniform derivative bounds after scaling k/K. For each residue of D modulo v occupancy O(1+B/v), and multiplication by a permutes residues. Sum of the decay over one complete set of residues is O(1+v/K) by integral comparison. Thus
    |U_i|+|partial_t U_i| << L K(1+B/v)(1+v/K).
For large X, H=o(B), so this gives O(B L) if v>=K and O(X L/v) if v<K. This holds for reduced composite denominators too, because the permutation property is all that is used. No primitive-character theorem for composite modulus assumed.

In original prime-power row coefficient c_qr(t)=tilde_nu_H(q)/(X t q k) U1(r/q;t)U2(r/q;t), normalization O((XH²)^-1). Hence for reduced v>=K, |c_qr|+|c'_qr|<< X^-19/20 L²; for v<K cap O(X L²/(H² v²)). Derivative of 1/t included. All subsequent energies use sup_t of sum of squared coefficients AND first derivatives. Original fixed divisor envelope also gives sum_m (|lambda_i|²+|partial_t lambda_i|²)<<_eps X^(1+eps), sufficient here.

### 3. ALL nonprimitive rows paid, including very small reduced denominators

If q=p^k and r nonzero, reduction gives denominator v=p^j with 1<=j<=k. Nonprimitive means j<k. For fixed q and v the number of reduced numerators is phi(v)<=v, each occurring once. A given reduced denominator v and numerator can occur in at most O(log X) different prime powers q~H, because the base prime p is unique and k<=O(log X). For v<K, using the actual low-denominator cap and summing over even all integers v<=K,
    sum_{q,r nonprim, v<K} sup_t |c_qr|
      << (X L²/H²) O(log X) sum_{2<=v<K}1/v
      << (X/H²)L^4.
For v>=K, count all nonprimitive rows by
    sum_{k=2}^{O(L)} sum_{p^k~H} p^(k-1) << H L.
Indeed for fixed k, p<=(C H)^(1/k), at most that many integers, and p^(k-1)<=(C H)^(1-1/k); each q has at most q/p nonprimitive rows. The large-v row cap gives their total absolute coefficient mass O(H X^-19/20 L³)=O(X/H² L³). Thus uniformly
    sup_N |E_nonprim(N)| << X/H² L^4 = X^-3/10 L^4,
    sum_N |E_nonprim(N)|^4 << X^-1/5 L^16.        (84.1.1)
No spacing or distinctness of the unreduced frequencies is required. In particular the small reduced denominator of a high prime power is not erroneously assumed comparable to H.

### 4. Primitive squares and cubes — admit an actual unconditional sparse-modulus large sieve

Verified Baier–Zhao, Large sieve inequality with characters for powerful moduli, arXiv:math/0508130v2, Theorem 1, equation (1.5), page 2, by opening the PDF and inspecting its rendered page. https://arxiv.org/pdf/math/0508130 .
It bounds the additive large sieve over reduced a/d^k, d<=Q, by
    C_(k,eps) (log log(10 X Q))^(k+1) (Q^(k+1)+X+X^(1/2+eps)Q^k)
times the squared l2 norm of an arbitrary complex sequence on an interval of length X (constant factors in length immaterial). It applies without RH or GRH. Here use ONLY fixed k=2,3 and Q comparable to H^(1/k); allowing all integer bases is a nonnegative enlargement of the true prime-base energy. This is a new explicit external classical input for this conversion, not an unverified distribution assumption. Fixed k factors absorbed into X^eps. The resulting large sieve constant is O_eps(X^(23/20+eps)) for BOTH k=2,3, since Q^(k+1)<=X^.975 and sqrt(X)Q^k~X^1.15.

Applying it to the common actual physical lambda_i and first t derivatives gives
    sum_{q=p^k~H,(r,q)=1} (|U_i|²+|partial_t U_i|²)
        <<_eps X^(43/20+eps).
Use the primitive v=q~H row cap O(B L) for the other U factor in product rule and the exact original normalization:
    E_k := sup_t sum_{q,r primitive}(|c_qr|²+|c'_qr|²)
         <<_eps (XH²)^(-2) B² X^(43/20+eps)
         = X^(-11/10+eps).
The SAME additive large sieve in its dual direction applies to arbitrary coefficients on these reduced frequencies (restricting the full family to prime bases). The matrix operator norm bound and its adjoint have equal norm. For slow t=N/X use fundamental theorem of calculus, integral Minkowski on [1,2], and derivative squared energies: for coefficients c_j(t), write c_j(t)=c_j(1)+integral_1^t c'_j(s)ds; each inside N sum is over N>=Xs, so dual inequality on a full interval bounds its restriction. Thus
    sum_N |E_k,out(N)|² <<_eps X^(23/20+eps) E_k
                                << X^(1/20+eps).
For pointwise output, Cauchy over O(H^(1+1/k)) actual rows gives sup_N |E_k,out|² << H^(1+1/k) E_k. Combine with L2:
    sum_N |E_2,out|⁴ <<_eps X^(-3/40+eps),
    sum_N |E_3,out|⁴ <<_eps X^(-11/60+eps).
All primitive fractions in each family distinct; original weights on prime powers are retained, not enlarged in a signed sum. The only use of enlarged moduli was a positive squared norm bound.

### 5. Primitive powers k>=4 — elementary sparsity, no k-dependent theorem uniformity issue

The union contains O(H^(5/4)L) primitive rows, by summing O(H^(1+1/k)) for each k>=4 up to O(L). All reduced fractions distinct (their actual denominators uniquely identify prime powers), minimum circular spacing >>H^-2. Uniform row and derivative cap X^-19/20 L² gives total squared energy O_eps(X^(-87/80+eps)). The same slow integral bridge with classical additive large sieve O(H²) gives counting squared norm O_eps(X^(17/80+eps)); direct absolute coefficient sum gives pointwise O_eps(X^(-11/80+eps)). Therefore
    sum_N |E_ge4,out(N)|⁴ <<_eps X^(-1/16+eps).    (84.1.2)
No uniformity of Baier–Zhao in growing k assumed.

### 6. Complete conversion and stop

The four parts are an exact partition of every prime-power term in Z_Lambda-Z. Minkowski in the original counting ell4 norm yields
    sum_N |Z_Lambda(N)-Z(N)|^4 <<_eps X^(-1/16+eps)=o(1)
for sufficiently small fixed eps. Therefore
    ||Z||_4=o(1) iff ||Z_Lambda||_4=o(1).          (84.1.3)
This is a norm equivalence, not an unconditional o(1) difference between fourth powers without an independent bound on complementary norm.

Original full-row finite orthogonality, valid for any integer q, now gives the exact new consumer
    Z_Lambda(N)=sum_{q~H} tilde_nu_H(q) Lambda(q)/(N log q)
       *[ sum_{j congruent N mod q} D(j;N/X)
                         -(1/q)sum_j D(j;N/X) ],
where D is the COMPLETE original physical additive convolution. All centering retained. This permits an actual von Mangoldt identity in the modulus variable (and smooth weight splitting if the original extension is smooth); the resulting signed Type-I/II sums must still be proved small. R82 contiguous physical interval cancellation alone does not imply any such result. Tried low-pass replacement of the sampled values: it either suppresses all original nonzero frequencies by smoothing at scales above H, or leaves uncontrolled high-frequency sampling error. Not an admissible approximation to the full original source. No new actual prime-row fourth-norm sector or original multiplicity class closed, no full positivity or historical SOURCE proof. NEW_PRIME_POWER_CONVERSION_COST_CLOSED=1. STOP further prime-power savings or sparse-power theorem improvements: conversion is already sufficient. Need actual full von Mangoldt-weighted shifted convolution (including exact shift if separating) or original signed dense consumer. No claim this follows from a single-prime AP distribution theorem. Mathematical proof here combines sparse-sampling operator bounds with exact arithmetic support; no independence assumption.

## 84.2 Ratios — near-proportional actual reflected forms in the remaining four-distinct covariance

### 1. Original fixed-N domain

Keep R28–29/R36/R53–83 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, full histories and masks. Original ABS, V^-, T4^sep, signed energy D_pi(F)=o(lambda_N), stronger rates unchanged. Read R83 and R72 directly. L=log N, delta=16 log L/L, u=L/log y. Good histories pi>=Q_hist/2, A_x<=N^1/20; total edge weight O(lambda_N), bad incidence o(lambda_N). Reference rho(b)=mu²(b)f_delta(b)/(u b) on original rough squarefree coprime support, Rtot=sum rho=O(1). Fix 0<eps<1/16 before N tends to infinity, as R82. Retained true marked kernel h_{x,r,q}(b) nonnegative normalized by rho(b), with m=A_x rbq and true P=N-m prime, r>=N^eps and original q>=alpha N^1/3, all original weights/ratios/masks as R83. Both labels prime and distinct, r,q coprime to b and A_x. Original support alpha N<=m<=beta N. Original g_x=sum h, sum rho g_x<=1 and g_x(b)=O_eps(1), actual uniform marginal bounds and overlap payment R83. The omitted R82 weighted label mass costs O(sqrt(eps)) in limsup normalized original energy; cannot claim fixed eps is negligible. No new arbitrary removal of true prime conditions.

The actual individual bound established in R83 is
    h_{x,r,q}(b) <= C A_x L² b/(delta N).
For each endpoint x and label i=(r,q), define integer C_x(i)=A_x r q. This is the true linear coefficient of the reflection N-C_x(i)b. When h is nonzero, b<=beta N/C_x(i). Therefore for EVERY b (including invalid ones by zero extension),
    h_{x,i}(b) <= C' (L²/delta) A_x/C_x(i).
Also C_x(i)/A_x=rq>=alpha N^(1/3+eps) for every valid label. For fixed x and given C_x(i), there are at most two ordered choices (r,q) by unique prime factorization. This retains both actual selector roles even if a pair admits only one role ordering. These observations give an actual coefficient-incidence bound, not a conjectural distribution of labels.

### 2. Uniform thin proportionality neighborhoods, including centered mean terms

Fix endpoints x,x' of a good edge (allow x=x'). Fix an actual coefficient C=C_x(i)>0. Let a/b0 be any positive rational in a fixed compact subinterval [c0,C0] of (0,infinity). Here b0 is a rational denominator, not the rough cofactor b. Take 0<eta< c0/2. Define near labels j at x' by
    |C_x'(j)/C-a/b0|<=eta.
The near coefficients C' lie in an interval of length 2 eta C and are all comparable to C. They are multiples of A_x', so at most 2 eta C/A_x'+1 different integers occur, at most two labels each. For every rough b', use the preceding individual cap and C'~C. If there is any valid label in this interval, A_x'/C<<N^(-1/3-eps), by actual rq lower bound; if not the sum is zero. Hence, uniformly for fixed x,x',i and arbitrary b',
    sum_{j near} h_{x',j}(b') << (L²/delta)(eta+N^(-1/3-eps)).
This same pointwise incidence holds independently of whether the first h_{x,i} uses b' or another b. Thus it controls both shared-b products and the products of separate reference means; no independence is invoked.

Let 0<kappa=1/20 fixed, and take all reduced positive rationals with numerator and denominator <=N^kappa in [c0,C0], with eta=N^(-3 kappa). This is a union condition; sum the above bound as a positive overcount. Uniform actual near mass is
    B_N << (L²/delta)[ N^(-kappa)+N^(2 kappa-1/3-eps) ]=o_eps(1).
In particular this includes near-equal coefficients (ratio 1), with a power saving, rather than merely labels that share prime factors. For the common-b raw term both actual nonzero h's force C'/C in [alpha/beta,beta/alpha]; choose any fixed compact subinterval covering this and 1. The mean-product term may involve other ratios; this round only removes the stated compact interval bands, not all ratios.

For actual pair endpoints x,x', define centered covariance
    Cov_(x,x')(i,j)=sum_b rho(b) h_{x,i}(b) h_{x',j}(b)
        - (sum_b rho h_{x,i})(sum_b rho h_{x',j})/Rtot .
If Rtot=0 all terms vanish. Positivity, uniform B_N bound and total integrated first kernel <=1 yield
    sum_{i,j near} |Cov_(x,x')(i,j)| <= 2 B_N .
Indeed raw term is bounded by integral rho g_x B_N <=B_N. For the mean term integrate the near marginal bound over rho at second endpoint, obtaining at most B_N Rtot, which cancels the denominator, then sum the first integrated kernel. This does not require a positive uniform lower bound on Rtot. The same bound holds on restriction to four pairwise distinct labels, because these are positive upper estimates for absolute values. No need to pay old shared-label intersections again.

### 3. Exact endpoint bookkeeping and actual remaining covariance

R83 used h_e,i=h_x1,i-h_x0,i and Cov_e(i,j) on that difference. Expand Cov_e into four endpoint pairs with signs (+,+,-,-) BEFORE imposing coefficient-ratio selector, since C_x(i) depends on the endpoint. Define C_e^far as the signed sum of these endpoint covariance terms over four-distinct labels and excluding the near-proportional bands for their particular endpoints. Then the actual R83 four-distinct subtotal C_e^4 differs from C_e^far by O(B_N) uniformly; triangle over just four endpoint choices. Thus its original sufficient gate becomes
    D_pi(F_eps) <= Rtot sum_{e good} c_pi(e) [C_e^far]_+ + o_eps(lambda_N).
Old overlap payments retained. If this remaining gate is o_eps(lambda_N) for a sequence of fixed eps decreasing to zero, R82 double-limit error yields original signed energy o(lambda_N). This is NOT an equivalence of energy with covariance, nor a proof of this sufficient gate.

An exact zero determinant of the two linear forms would mean C_x(i)=C_x'(j). For four distinct labels this cannot occur: all r,q,s,q' exceed y eventually (for fixed eps), while A_x,A_x' have only primes <=y, so uniqueness of the large-prime factorization forbids equality. More generally the near-proportional deletion now pays a quantitative neighborhood, not just the exact equality; this is separate from R83's shared-label exclusion. Actual reflected primes in common-b products are distinct in the four-distinct sector. For products of means with distinct b,b', equality of reflected primes can still occur; no claim of exclusion in that case. No control of genuine well-separated four-distinct covariance or its sign is obtained. In particular distinct or well-separated linear forms do not have independent prime values.

### 4. Actual arithmetic attempt and stop

Searched Lichtman–Teravainen, Averages of the Mobius function on shifted primes, https://arxiv.org/abs/2009.08969 and the journal abstract https://academic.oup.com/qjmath/article/73/2/729/6446139. These results average shifts and do not justify the actual fixed-N reflected pairs with coefficients depending on original histories, marked labels and selectors. Attempting to use separate Selberg upper bounds on N-Cb and N-C'b only gives a positive upper envelope, not the sign of centered covariance nor a lower product asymptotic. No additional theorem admitted. Cross-domain idea: thin bands around proportional linear measurements have small deterministic incidence in a discrete coefficient space; this proof uses actual factorization and weights, not statistical decorrelation. STOP further rational-band/overlap/threshold tuning. Need a genuine signed estimate on remaining well-separated actual covariance, original regression, ABS or lower-deficit supply. No ABS/V^-/T4^sep or original signed energy closure; no stronger fixed-eps omission rate. NEW_NEAR_PROPORTIONAL_COVARIANCE_COST_PAID=1, NEW_PAID_ABS=0.

## Frozen routes unchanged

Read authoritative joint_research_rounds/round_37/stopping_signals_round37_3_5.json at the parent SHA.
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term; actual masks; common large multiplier and recombination. Restart only admitted E_F <= x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree and common-neighbor estimates.
Cancelled old 37–50 not inherited. No frozen restart, no edits to authoritative file.

## Executed finite diagnostics

5424 prime-power reduced fraction checks, 64 complete-residue orthogonality identities (max floating absolute discrepancy 1.794120407794253e-13), 60588 near-coefficient actual finite reflected-prime window incidence checks, 5 exponent budget checks. Total 66081. These verify finite identities/count bounds and numerical exponent signs, not the original asymptotic arithmetic or independent proof certification. Reproduce in Node:

    let reductions=0,identities=0,near=0,exponents=0,maxerr=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true};
    for(let p of [2,3,5,7,11])for(let k=2;k<=5;k++){
      let q=p**k;if(q>3000)continue;let cnt=new Map();
      for(let a=1;a<q;a++){
        let g=gcd(a,q),r=a/g,v=q/g;if(gcd(r,v)!==1||q%v)throw Error("reduction");
        cnt.set(v,(cnt.get(v)||0)+1);reductions++;
      }
      for(let j=1;j<=k;j++)if(cnt.get(p**j)!==p**j-p**(j-1))throw Error("totient");
      let z=Array.from({length:Math.min(q*2,100)},(_,m)=>(m*13+q)%17-8);
      for(let n of [0,1,3,7]){
        let lhs=0;
        for(let a=1;a<q;a++)for(let m=0;m<z.length;m++)lhs+=z[m]*Math.cos(2*Math.PI*a*(n-m)/q)/q;
        let rhs=z.reduce((s,w,m)=>s+w*((n-m)%q===0?1-1/q:-1/q),0);
        let e=Math.abs(lhs-rhs);maxerr=Math.max(e,maxerr);
        if(e>1e-7)throw Error("orth");identities++;
      }
    }
    for(let N=240;N<=600;N+=12)for(let A of [1,2,3,5])
      for(let b=2;b<=Math.floor(N**(2/3));b++){
        let map=new Map();
        for(let r=7;r<=N;r++)if(prime(r)){
          if(A*b*r*7>19*N/27)break;
          for(let q=7;A*b*r*q<=19*N/27;q++)
            if(prime(q)&&q!==r&&gcd(r*q,A*b*N)===1&&27*A*b*r*q>=8*N&&prime(N-A*b*r*q)){
              let v=A*r*q;map.set(v,(map.get(v)||0)+1);
            }
        }
        for(let [v,n] of map)if(n>2)throw Error("multiplicity");
        for(let u of [N/b*.3,N/b*.5,N/b*.7])for(let w of [.01,.05,.15]){
          let l=u*(1-w),h=u*(1+w),count=0;
          for(let [v,n] of map)if(v>=l&&v<=h)count+=n;
          if(count>2*(Math.floor(h/A)-Math.ceil(l/A)+1))throw Error("near");near++;
        }
      }
    for(let k of [2,3,4,5,6]){
      let m=.65*(1+1/k),s=k<=3?1.15:1.3,E=k<=3?-1.1:m-1.9,ex=m+s+2*E;
      if(ex>=0)throw Error("budget");exponents++;
    }
    console.log({reducedFractionChecks:reductions,orthogonalityChecks:identities,nearSlopeWindowChecks:near,exponentChecks:exponents,maxAbsoluteError:maxerr});

No independent recertification of inherited estimates, Lean verification or peer review. Actual theorem statement in Baier–Zhao checked on PDF page 2; not a claim of independently re-proving their theorem. R85 entry: the original equivalent von Mangoldt-weighted modulus consumer, genuine Type-I/II or dense signed arithmetic, and original fixed-N well-separated covariance or ABS/lower deficit. Strong Goldbach NOT_PROVED.
