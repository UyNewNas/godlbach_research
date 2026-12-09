# Round 72 — distinct-comb mixed fourth norm and dominated harmonic rough reference centering

Date 2026-12-10. Parent 2aaa5a1c3430ce4aacf69950a1f1ddaab4ad135c. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not measured compute. Preserve original targets and R45–71 stops, R37.3–37.5 freezes. Standalone restart record; old files/index unchanged.

## 72.1 Spectrum — uniform mixed counting fourth norm for two different actual auxiliary combs

### 1. Original domain and exact tooth amplitudes

Retain R32/R41/R42/R55–71 complete p-independent canonical smooth physical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X.
Original nu_H(p)<<1/H with no prime renormalization; U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z=sum c_pr(N/X)e(Nr/p). Q/P4 separate; historical SOURCE, final negativity and external inputs OPEN. R62 repeated classes paid. R70 and R71 actual comb and derivative energy estimates inherited, not independently recertified.

For each auxiliary prime q~H, fix C>0 and define S_q as original rows within circular distance C/X of some nonzero s/q. Each tooth has O(H²/X) original rows by spacing, and the teeth are disjoint within one q for large X. One may additionally select ANY fixed subset of S_q (independent of N), with all retained coefficients unchanged; bounds below hold for it. For each retained row assign its unique tooth s/q and signed circular offset delta_pr,q in [-C/X,C/X]. Define
    a_q,s(t)=sum_{rows in tooth s} c_pr(t) e(X t delta_pr,q).
For integer N the frequency identity is exact modulo integers:
    Z_Sq(N)=sum_{s=1}^{q-1} a_q,s(N/X)e(Ns/q).
No approximation of the original rows. Different combs may share original rows; no disjointness across q is assumed.

Recall R71 J_q, the sum of sup squared U_i and first slow derivatives on all teeth, with t in [1,2] and |u|<=C. R70/R71 give
    J_q <<_eps X^(307/160+eps), sum_q J_q << H² X L^10, L=log X.
R71 also gives uniform in t
    sum_{S_q} (|c_pr|²+|c'_pr|²) << X^(-33/20) H^-2 J_q L².
Because X |delta_pr,q|<=C, differentiating the tooth phase costs a fixed constant. By Cauchy within each tooth and summing the disjoint teeth,
    sum_s (|a_q,s(t)|²+|a'_q,s(t)|²)
       << (H²/X) X^(-33/20) H^-2 J_q L²
       = X^(-53/20) J_q L².                        (72.1.1)
This uses the exact slow phase, not an assumption of fixed coefficients or random offsets.

### 2. Genuine cross-comb product estimate, including exceptional combs

For q!=q' two different auxiliary primes, the frequencies s/q+s'/q' are distinct modulo 1 for 1<=s<q and 1<=s'<q'. Multiply the exact two tooth expansions. Its slow coefficients are b_ss'(t)=a_q,s(t)a_q',s'(t), with
    sum_ss' (|b_ss'|²+|b'_ss'|²)
       << X^(-106/20) J_q J_q' L^4
by (72.1.1) and product rule. For fixed t, over any interval of at most qq' integers, exact CRT orthogonality and positivity imply
    sum_N |sum_ss' b_ss'(t)e(N(s/q+s'/q'))|²
       <= qq' sum_ss' |b_ss'(t)|².
The original counting interval has O(X) integers, smaller than qq'~H²=X^1.3 for large X. The same bound holds on its subintervals. For slow coefficients use b(N/X)=b(1)+integral_1^2 b'(v)1_{v<=N/X}dv and integral Minkowski in the counting ell²(N) norm. This pays the true derivative, with no new averaging over N. Thus
    sum_{X<=N<=2X} |Z_Sq(N) Z_Sq'(N)|²
       << X^-4 J_q J_q' L^4.                     (72.1.2)
In particular uniformly for q!=q',
    sum_N |Z_Sq Z_Sq'|² <<_eps X^(-13/80+eps).     (72.1.3)
This is a new mixed fourth-moment bound on actual comb outputs, valid even when both q are R71 exceptional primes, and valid for arbitrary fixed within-comb row selectors. It does not establish the fourth moment of one exceptional comb. The equality q=q' is not admissible in the CRT product step. For four distinct combs, Cauchy also gives the signed integrated product bound
    |sum_N Z_Sq1 Z_Sq2 conj(Z_Sq3 Z_Sq4)|
       << X^-4 (J_q1 J_q2 J_q3 J_q4)^1/2 L^4.
No assertion of additional signed cancellation in this estimate.

### 3. Whole-family budget and a deterministic reconstruction cost

Summing (72.1.2) over ordered distinct q,q' and using R71,
    sum_{q!=q'} sum_N |Z_Sq Z_Sq'|² << X^3/5 L^24.
This is not o(1). It is a bound for the mixed square function, not the full fourth moment of sum_q Z_Sq. Signed four-comb terms have still more summation cost. No disjoint payment in original four-modulus expansion: the combs can overlap and their labels are auxiliary.

Moreover a generic scalar reconstruction of the full row vector by whole comb selectors cannot have bounded total coefficient weight. Indeed each S_q has O(H * H²/X)=O(H³/X) rows. Original row set has ~H²/log H rows (in a fixed positive-length prime interval). If scalar weights w_q satisfy the exact rowwise identity sum_q w_q 1_{row in S_q}=1 on that whole row set, then summing the absolute row constraints gives
    sum_q |w_q| >> X/(H log H) ~ X^7/20 / log X.
This is conditional on such weights existing, not a proof of existence. It demonstrates why triangle inequality of comb norms with bounded coefficient cost is not a justified full-output reconstruction. It is not an impossibility theorem for arithmetic signed recombination, nor a lower bound on the actual fourth moment. No new full multiplicity class paid. Stop improving generic comb incidence/coverage or scalar summation as a substitute for the dense arithmetic correlation. Continue actual joint signed cancellation or the R67 original restriction energy (or historical SOURCE with its consumers).

Literature searches this turn actually returned Fouvry–Radziwill, Level of distribution of unbalanced convolutions https://arxiv.org/abs/1811.08672; additive energy and sparse-modulus large sieve https://arxiv.org/abs/2103.12659; and Primes in arithmetic progressions to large moduli with multilinear weights (search summary https://pith.science/paper/2611.29075). None supplies a checked dense original signed four-comb estimate; the last summary states fixed-residue AP results, not our four-frequency correlation. No external theorem from these leads admitted. Cross-domain technique here is exact demodulation into slow amplitudes and orthogonal tensor-product frequencies, proved directly. No full PDF read. Historical SOURCE remains OPEN.

## 72.2 Ratios — a uniform harmonic density envelope and a reference parity theorem at all core scales

### 1. Original unchanged weights, and a sharper actual label-free domination

Fixed each sufficiently large even N. Preserve R28–29/R36/R53–71 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, original P_N and histories, true reflection P=N-m and all selectors. Original F(x)=E[w_N(N-m)kappa_N(m)mu(B_y(m))|X=x], ABS/T4^sep/V^- and signed edge energy unchanged. NEW_PAID_ABS=0. R70 label-free H_x(d) retains ALL actual labels q0 with m=A_x d q0 and their original fractional weights; original q0>y, q0 not dividing d. Then exactly
    H_x(d)=A_c^kappa/(Z_N pi(x)), c=A_x d,
on the allowed c with the correct full small history, and zero outside. F(x)=-sum_d mu(d)H_x(d), sum H_x<=1. No label substitution. Good states pi(x)>=Q_hist(x)/2, A_x<=N^1/20; their complement incident edge mass is o(lambda_N) as R69. Good edges only.

Read R36 uniform upper sieve and R71 Euler envelope directly. Define L=log N, t=16 log L, delta=t/L, v=4 log t, y=exp(v/delta), u=L/log y. Original Z_N=h_N delta N S_2(N), h_N->11/27 (fixed normalization equivalent). Original Bernoulli comparison
    Q_hist(x)=C_y^-1 f_delta(A_x)/A_x prod_{p|A_x}(p-1)/(p-2),
    C_y=prod_{2<p<=y,p not dividing N}(1+(1-p^-delta)(p-1)/(p(p-2))).
R71 shows C_y<<1+delta log y<<delta log y. By original A_c^kappa<=A_c<< f_delta(c) S_2(cN) (N/c)/log(N/c), log(N/c)>=L/3. The full small-factor weight and singular factors cancel against Q_hist and Z_N, giving uniformly on good x
    H_x(d) << C_y/(delta L) * f_delta(d)/d * prod_{p|d}(p-1)/(p-2).
All prime factors of d exceed y; at most u of them occur since d<=N. Their multiplier product is exp(O(u/y))=O(1), uniformly. Define common reference
    rho_N(d)= (1/u) mu²(d) f_delta(d)/d * 1_{P^-(d)>y,(d,N)=1,d<=N^(2/3)}.
P^-(1)=infinity. Then the actual uniform envelope is
    0<=H_x(d)<=C rho_N(d)                           (72.2.1)
with fixed C, including d=1 if allowed. This is substantially sharper than R70 L log y/(delta d); it uses the actual R36 double-prime upper sieve, not a uniform conditional distribution or prime asymptotic. All original selectors remain inside H. In particular the actual label densities are uniformly bounded relative to one common harmonic rough reference. This is not a payment of ABS or parity energy.

The reference total Rtot=sum rho_N is O(1), since the Euler upper bound is (1/u)prod_{y<p<=N^(2/3)}(1+1/p)<<1. Likewise for any 1<=V<=N^(2/3),
    sum_{d<=V} rho_N(d) << 1/u + log V/L.           (72.2.2)
This follows from prime Mertens if V>y, and just d=1 otherwise. Uniform H_x small-scale mass follows immediately, stronger in quantifiers than R71 averaged deletion. We will use the envelope for reference centering, not optimize cutoffs.

### 2. A reference parity theorem without the original reflected-prime condition

Prove the new uniform cumulative estimate
    sup_{1<=V<=N^(2/3)} |sum_{d<=V} mu(d) rho_N(d)| = o(1).
                                                        (72.2.3)
This is a theorem about the auxiliary unreflected harmonic reference ONLY, not the actual H_x or reflected primes. It uses insertion of a rough prime, with multiplicative reference weights exactly retained. In particular unlike R54 mean bound for b>=N^4/5, the reference here covers all polynomial label-core scales and even cumulative intervals.

Let Y=exp(sqrt(L log y))=N^(1/sqrt(u)), J={r prime:y<r<=Y,r not dividing N}. For sufficiently large N, Y<N^2/3. Write R(d)=#r in J dividing d and B=sum_{r in J} f_delta(r)/r. Prime Mertens gives B=(1/2)log u+o(1): removing primes dividing N costs O(u/y), and the sum r^(-1-delta) above y is o(1) by the inherited R29 Chebyshev bound. In particular B->infinity, log Y/L=1/sqrt(u)->0.

For any fixed s>0, positive Euler upper bounds give
    sum_d rho_N(d) s^R(d)
       <= (1/u) prod_{y<p<=N^(2/3),p not dividing N}
                     (1+s^(1_{p in J}) f_delta(p)/p)
       <<_s exp((s-1)B).
Indeed the untilted product divided by u is O(1), and the log ratio is (s-1)B+O_s(sum_{p>y}p^-2). No assertion of independent primes under truncated rho. Chernoff with fixed s above and below 1 yields exponentially small rho-mass outside |R/B-1|<=epsilon for each fixed epsilon>0. For the upper tail integrate the same s>1 exponential bound to get uniform integrability of R/B (or use the fixed exponential tail beyond (1+epsilon)B). Since Rtot=O(1), this proves
    sum_d rho_N(d)|R(d)-B|=o(B).
The reference is a finite positive measure, not necessarily a probability; this argument does not need a positive lower bound on its mass.

Let S(V)=sum_{d<=V}mu(d)rho_N(d). Exact extraction of one marked r from the squarefree reference gives
    sum_{d<=V} mu(d)rho_N(d) R(d)
       = -sum_{r in J} f_delta(r)/r
               sum_{b<=V/r,(b,r)=1} mu(b)rho_N(b).       (72.2.4)
All b on the right are within the defined reference support. The left is B S(V)+o(B) uniformly in V by the preceding L1 estimate. Compare each inner sum on the right to S(V). A shared-r deletion costs
    sum_{b:r|b} rho_N(b) <= (f_delta(r)/r) Rtot << 1/r
by exact factorization and positive support.

For upper boundary cost, fix any epsilon>0 and V>=N^epsilon. Then V/r>=N^(epsilon/2) eventually, uniformly r<=Y. The elementary one-dimensional Selberg upper sieve yields
    #{b<=x:P^-(b)>y} << x/log y
uniformly for x>=N^(epsilon/2), x<=N^(2/3). To justify: use the R36 finite Selberg weight argument with one root 0 mod every prime, z=floor(y), squarefree d<=z; G(z)=sum_{d<=z}mu²(d)/phi(d)>>log z by the same small-prime Euler product/Markov argument as R36 (dimension one). The root-count errors in the quadratic sum are O(z²), since every squarefree lcm has one root. As y=N^o(1), z²=o(x/log y) uniformly in this fixed epsilon range. No growing-coefficient external sieve assumption. Partial summation and W<=1 then give
    sum_{V/r<b<=V} rho_N(b) << (1+log r)/(u log y)
                            = (1+log r)/L.
Therefore the total error on replacing the right inner sums in (72.2.4) by S(V) is
    O(B(1+log Y)/L + sum_{r in J}1/r²)=o(B)
uniformly V>=N^epsilon. Consequently B S(V)+o(B)=-B S(V)+o(B), so sup_{V>=N^epsilon}|S(V)|=o_epsilon(1). For V<N^epsilon use (72.2.2), obtaining limsup_N sup_V |S(V)|<<epsilon. Let epsilon decrease to zero to prove (72.2.3). This is a legitimate double-limit proof of uniform o(1), not a guessed rate or a claim of uniform short intervals with relative error.

### 3. Apply the reference theorem to actual adjacent-fiber contrasts

On good x define g_x(d)=H_x(d)/rho_N(d) on positive rho support, zero otherwise. Then 0<=g_x<=C uniformly by (72.2.1). For each edge e=(x0,x1), h_e=g_x1-g_x0 is bounded in magnitude by C (or 2C), and
    F(x1)-F(x0)=-sum_d mu(d)rho_N(d)h_e(d).
Take any partition into at most a FIXED number K of consecutive integer intervals in [1,N^(2/3)] (endpoints may depend on N, even on the edge), and let P_e h_e be the rho-weighted mean on each interval (zero on empty cells). Each mean bounded by 2C. By uniform (72.2.3),
    sum_d mu(d)rho_N(d) P_e h_e(d)=o_K(1)
uniformly in good edges, regardless of how large or small the actual reference cell masses are. Hence the original signed contrast equals its centered density contrast plus uniform o(1). By Cauchy and Rtot=O(1),
    D_pi(F) <= Rtot sum_{e good} c_pi(e)
                       ||h_e-P_e h_e||_{L²(rho_N)}² + o_K(lambda_N).
                                                        (72.2.5)
All bad-edge costs are inherited R69 and original bounded F. To square the centered bound, both h and projection are uniformly bounded, so the error is uniformly o(1); no clipping required. The residual is a true actual conditional signed arithmetic difference, not an unreflected reference replacement of the original source. More generally (72.2.3) pays any test of uniformly bounded sup and total variation in d by partial summation, but no such regularity is established for actual g_x. In contrast to earlier R66 dyadic paired covariance, this proof gives bounded densities and a common harmonic reference over the full label-free scale. It can ignore any bounded finite-scale mean variation without requiring each fiber to be absolutely balanced.

No estimate o(lambda_N) for the residual norm or actual centered signed contrast obtained. The original w_N and chi_N have no admitted smoothness; domination by rho does not imply parity independence (a bounded density can be supported on one parity class). This is a tool limitation, not a counterexample to actual weights. Do not claim closure of ABS, B, T4^sep, V^- or signed energy. Do not repeat harmonic envelope / reference-only centering. Continue only actual arithmetic estimates on the remaining densities, original R67 dilation contrast, or original ABS/signed energy supply.

Literature search this turn returned Friedlander–Iwaniec, Asymptotic sieve for primes https://arxiv.org/abs/math/9811186 (additional bilinear axiom, not proved for our fixed N masks) and Prime Factor Marking and Signed Correlations in Binary Goldbach https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7701112 (search summary describes unsifted marked sum, not admitted actual parity correlation). No external theorem from either used. R36 and R29 inputs read directly. The harmonic reference proof is self-contained with inherited finite Selberg sieve, prime Mertens and elementary positive moments. No full PDF analyzed. NEW_PAID_ABS=0.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

1740 exact CRT pair-frequency injection checks, 120 finite complete-period product Parseval checks (max relative floating error 1.9643556746267464e-14), 492 exact integer-scaled harmonic insertion identities. Finite tests use surrogate rational prime weights f(p)=1-1/p, not the original asymptotic N-dependent delta. Reproduce in Node:

    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    let crt=0,parseval=0,identity=0,maxerr=0;
    const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sq=a=>a[0]**2+a[1]**2;
    for(const q of [5,7,11,13,17,19])for(const v of [5,7,11,13,17,19])if(q<v){
      const seen=new Set();
      for(let s=1;s<q;s++)for(let t=1;t<v;t++){
        let h=(s*v+t*q)%(q*v);
        if(seen.has(h)||h%q===0||h%v===0)throw Error("CRT");seen.add(h);crt++;
      }
      for(let seed=0;seed<8;seed++){
        const a=Array.from({length:q-1},(_,i)=>[(seed+3*i)%9-4,(seed*7+i)%7-3]),
          b=Array.from({length:v-1},(_,i)=>[(seed*5+i*7)%11-5,(seed+i*3)%5-2]);
        const evalF=(a,q,n)=>{let re=0,im=0;for(let i=0;i<a.length;i++){
          const t=2*Math.PI*(i+1)*n/q,z=mul(a[i],[Math.cos(t),Math.sin(t)]);
          re+=z[0];im+=z[1];}return [re,im];};
        let lhs=0;for(let n=0;n<q*v;n++)lhs+=sq(evalF(a,q,n))*sq(evalF(b,v,n));
        const rhs=q*v*a.reduce((x,z)=>x+sq(z),0)*b.reduce((x,z)=>x+sq(z),0);
        let err=Math.abs(lhs-rhs)/Math.max(1,rhs);maxerr=Math.max(maxerr,err);
        if(err>1e-10)throw Error("parseval");parseval++;
      }
    }
    for(let N=20;N<=100;N+=2)for(let y of [3,5,7])for(let D of [50,100,150,200]){
      let ps=Array.from({length:D-1},(_,i)=>i+2).filter(p=>prime(p)&&p>y&&N%p!==0),
        band=ps.filter(p=>p<=23),B=ps.reduce((z,p)=>z*BigInt(p)**2n,1n),w=[],sign=[],R=[];
      for(let n=1;n<=D;n++){
        let m=n,z=B,sgn=1n,count=0;
        for(let p of ps)if(m%p===0){
          m/=p;if(m%p===0){z=0n;break;}
          z=z/BigInt(p)**2n*BigInt(p-1);sgn=-sgn;if(p<=23)count++;
        }
        if(m!==1)z=0n;w[n]=z;sign[n]=sgn;R[n]=count;
      }
      let lhs=0n,rhs=0n;for(let n=1;n<=D;n++)lhs+=w[n]*sign[n]*BigInt(R[n]);
      for(let p of band)for(let b=1;b*p<=D;b++)if(b%p!==0){
        if(w[b]%BigInt(p)**2n!==0n)throw Error("denom");
        rhs-=w[b]/BigInt(p)**2n*BigInt(p-1)*sign[b];
      }
      if(lhs!==rhs)throw Error("extraction");identity++;
    }
    console.log({crtPairFrequencyChecks:crt,crtProductParsevalChecks:parseval,maxRelativeError:maxerr,exactHarmonicInsertionChecks:identity});

Finite checks do not certify asymptotic estimates or the original source. No independent recertification of inherited results, Lean, or mathematical/peer review. R73 entry: original dense signed inter-comb/physical correlation (not generic coverage), and original label densities' arithmetic centered signed difference or original ABS. Strong Goldbach NOT_PROVED.
