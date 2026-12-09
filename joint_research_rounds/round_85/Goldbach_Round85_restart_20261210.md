# Round 85 — Vaughan primitive-modulus decomposition, short-cofactor square family, and three von Mangoldt slots in Ratios

Date 2026-12-10. Parent 6645505e0946c72958c4856c726c58ded3002c8c. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not measured compute. Original arithmetic targets, earlier stops and R37.3–37.5 frozen restart conditions retained. Standalone two-route archive. No previous files/index modified.

## 85.1 Spectrum — actual Vaughan blocks and a separately paid composite-modulus family

### Original source and primitive conversion

Retain R32/R41/R42/R55–84 complete common physical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i~B=X^27/40, H=X^13/20, t=N/X.
U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta); original nu_H(p)<<1/H, no prime renormalization. Original Z uses c_pr=nu_H(p)/(Xtp) U1(r/p;t)U2(r/p;t), r!=0 and prime p~H. Counting fourth norm on [X,2X] unnormalized. Q/P4 separate, historical SOURCE/final positivity/external inputs OPEN.
Read R84 directly. Bounded extension tilde_nu_H(q) of original weights to integer moduli q~H, equal on primes. R84 pays all prime powers and their nonprimitive frequencies. Consequently original full fourth norm is o(1) iff the following PRIMITIVE consumer is o(1) in fourth norm:
    Z_Lambda^prim(N)=sum_{q~H} tilde_nu_H(q) Lambda(q)/(N q log q)
       *sum_{1<=r<q,(r,q)=1} U1(r/q;N/X)U2(r/q;N/X)e(Nr/q).
This uses R84 before splitting Lambda, not a nonprimitive error estimate for individual Vaughan blocks. Bounded extension suffices for this round; no unproved smoothness or separability assumption. All original physical windows and signs retained. No application of prior hard-masked source estimates to a new common sequence.

### 1. Exact Vaughan decomposition of the modulus slot

Let U=V=floor(H^(1/3)), with truncations of arithmetic functions by their integer argument. Using Dirichlet convolution *, log=Lambda*1 and mu*1=unit mass at 1, the exact identity is
    Lambda = mu_<=U * log + Lambda_<=V
             - mu_<=U * Lambda_<=V * 1
             + mu_>U * Lambda_>V * 1.
Indeed expand mu*Lambda*1 and isolate the part with Lambda_<=V, using mu*1=unit. See also Encyclopedia of Mathematics, Vaughan identity, https://encyclopediaofmath.org/wiki/Vaughan_identity and Tao's Notes 3 https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/ (web search snippets consulted). For q~H, Lambda_<=V(q)=0 eventually. The first term is Type I, a<=U and b=q/a with log b. The second nonzero term is Type I, a<=UV, a coefficient sum over d|a of mu(d)Lambda(a/d) restricted to d<=U,a/d<=V, and free b. Third is Type II, a>U, b>V, mu(a), and beta(b)=sum_{v|b,v>V}Lambda(v). Each summed arithmetic coefficient at q is O_eps(X^eps) by divisor estimates and logs. This is exact with the same tilde_nu, 1/log q, and original kernel on reduced r/q. No Type-I or Type-II smallness inferred from the identity.

Exact primitive orthogonality is c_q(h)=sum_{v|(q,h)}v mu(q/v), the Ramanujan sum. Thus the primitive modulus kernel differs from the all-row congruence kernel at general composite moduli in the separate blocks; dropping the primitive restriction would introduce nonprimitive frequencies that R84 did NOT pay for arbitrary blocks. Preserve primitive frequencies before splitting, not after a claim of individual block estimates.

### 2. Short-cofactor square family in each artificial integer-modulus block

Set T0=X^1/40 and S={q~H: q=t0 s² for integers 1<=t0<=T0,s>=1}. This includes general composite moduli not just prime powers, and is a cleanup of artificial moduli in EACH Vaughan block, not a new nonzero prime-row sector. If q has several representations, use the family as a set; enlarge positively to all representations only in squared estimates. All actual arithmetic coefficient weights at q retained exactly once.

For any common coefficient sequence a_m of length O(X), U(theta)=sum_m a_m e(-m theta), fix t0, s and numerator b reduced modulo s². All numerators r reduced modulo q=t0 s² lie among r=b+j s², 0<=j<t0, (b,s)=1. Dropping (r,t0)=1 only enlarges a positive sum. Write m=t0 n+h, 0<=h<t0. Then
    U((b+j s²)/(t0 s²))
      = sum_h e(-h b/(t0 s²)) e(-h j/t0)
                *sum_n a_(t0 n+h)e(-n b/s²).
Exact Parseval in j gives
    sum_{j=0}^{t0-1}|U((b+j s²)/(t0 s²))|²
       = t0 sum_h |sum_n a_(t0 n+h)e(-n b/s²)|².
No assumption (t0,s)=1 is needed for this upper bound. Apply Baier–Zhao square-modulus large sieve (Theorem 1, equation (1.5), page 2, arXiv:math/0508130v2, https://arxiv.org/pdf/math/0508130; PDF page 2 reopened and visually verified this round) on each h-subsequence of length O(X/t0+1), with s<=O(sqrt(H/t0)). It gives a factor
    O_eps(X^eps)[(H/t0)^(3/2)+X/t0+sqrt(X/t0)(H/t0)].
After the preceding t0 factor and sum over h, this bounds the fixed-t0 family with factor
    O_eps(X^eps)[H^(3/2)/sqrt(t0)+X+sqrt(X)H/sqrt(t0)].
Sum t0<=T0, using sum t0^-1/2<<sqrt(T0). Thus actual distinct primitive fractions of S have primal large sieve constant
    Delta_S <<_eps X^eps [X T0+H^(3/2) sqrt(T0)+sqrt(X) H sqrt(T0)]
            <<_eps X^(93/80+eps).
The same bound holds by duality on these distinct fractions. Their number is O(H^(3/2) sqrt(T0))=O(X^79/80), since for each t0 there are O(sqrt(H/t0)) bases and at most O(H) numerators. These exponents do not count duplicate representations as distinct frequencies in duality.

### 3. Actual coefficient budget and counting fourth norm

R84 original k-Poisson row cap for reduced denominator q~H is |U_i|+|partial_t U_i|<<B log X. Actual physical squared coefficient norm and derivative norm O_eps(X^(1+eps)). For a Vaughan block with arithmetic coefficient gamma(q)=O_eps(X^eps), its primitive row coefficient on S is tilde_nu_H(q) gamma(q)/(Xt q log q) U1 U2. Original normalizer bounded by O_eps(X^eps/(XH²)); gamma does not depend on t=N/X. For each derivative use product rule including 1/t. Primal sieve gives summed squared U_i energy O_eps(X Delta_S X^eps). Then
    E_S=sup_t sum_{q in S,r prim}(|c|²+|partial_t c|²)
        <<_eps X^eps (XH²)^(-2) B² X Delta_S
        <<_eps X^(-87/80+eps).
Indeed -2-4*(13/20)+2*(27/40)+1+93/80=-87/80. The dual sieve and original slow integral Minkowski bridge yield sum_N|Z_S|²<<Delta_S E_S, with X^eps absorbed. At each N Cauchy over the row count gives sup_N |Z_S|²<<X^(79/80) E_S. Consequently
    sum_N |Z_S(N)|⁴ <<_eps X^(79/80+93/80-174/80+eps)
                   = X^(-1/40+eps)=o(1).
For completeness the slow bridge writes c(t)=c(1)+integral_1^t c'(v)dv and applies duality to the fixed coefficient vectors and restrictions N>=Xv of the original interval. Integral Minkowski controls the counting l2 norm without claiming t constant across N.

Every individual nonzero Vaughan block admits this deletion, even with arbitrary fixed bounded extra modulus and row masks. No cancellation between blocks needed. The original Lambda on S is supported only on prime powers (no prime q~H can have this representation since t0<<H), already paid by R84. Thus this is a meaningful independent cleanup in the new representation but not new actual prime-domain closure, not a new original multiplicity class, and no claim of substantial mass of the artificial Type-I/II terms. The remaining primitive Vaughan terms are on q outside S. It is not asserted that each remaining block must be small to prove the original sum; their separate smallness is only sufficient. Original signed Type-I/II joint correlation remains OPEN. Stop tuning T0, sparse square families or prime powers: the next useful input is actual dense bilinear arithmetic or the original prime-sampled shifted convolution. Literature search verified the standard identity and previously used Baier–Zhao theorem statement; no additional unverified distribution theorem admitted.

## 85.2 Ratios — fully paid replacement of the THREE true prime slots by normalized von Mangoldt weights

### 1. Original fixed-N kernel and normalization

Preserve R28–29/R36/R53–84 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, histories and original masks. Original ABS, V^-, T4^sep, signed energy D_pi(F)=o(lambda_N), stronger rate obligations unchanged. Read R84 and R69 directly.
L=log N, delta=t/L, t=16 log L, y=exp(4 log(t)/delta), u=L/log y, ell=log u. Good histories x satisfy A_x<=N^1/20 and pi(x)>=Q_hist(x)/2, with original bad-state edge incidence o(lambda_N) and total edge weight O(lambda_N). Original normalization a_x=f_delta(A_x)/(Z_N pi(x))<<A_x log y/(delta N). Reference rho(b)=mu²(b) f_delta(b)/(u b) on original rough squarefree coprime b<=N^2/3, Rtot=sum rho=O(1). Fixed eps in (0,1/16) before N limit; R82 retained log-mark regression F_eps(x)=sum_b mu(b)rho(b) sum_{r,q}h_{x,r,q}(b). Actual m=A_x rbq, alpha N<=m<=beta N, P=N-m, r prime>=N^eps and q prime>=alpha N^1/3; all original masks, real log weights, squarefree m, coprime support, original selected-label q and additional log-mark r retained. R82 double-limit error O(sqrt(eps)) normalized energy; no fixed-eps o(1) claim. Original h normalized by rho, explicit numerator from R83:
    rho(b) h_{x,r,q}(b) = a_x f_delta(rbq) log(P) w_N(P)
           *(log q/log m) chi_N(P,A_x rb,q) *(log r/log(rb))
on admissible tuples, zero otherwise, including the three true prime indicators.

Define Lp(v)=Lambda(v)/log v for integers v>=2, zero at v=1. Replace the three prime indicators at r,q,P by Lp(r), Lp(q), Lp(P). Preserve original squarefree m mask and all other algebraic masks. Extend w,chi (if defined only on original prime domain) to new integers by any bounded values in [0,1], equal on original inputs. This proof needs only boundedness, not any unproved regularity of extension. Keep original a_x, pi and reference normalization EXACTLY; do not renormalize artificial fibers. Denote the extended kernels by h^Lambda, g^Lambda=sum_{r,q}h^Lambda, F_eps^Lambda=sum_b mu(b)rho(b)g^Lambda(b).

### 2. Two exact prime-power exclusions and one small actual error

If Lp(r)>0 and r is not prime then r=p^k,k>=2. Since r divides m, m is not squarefree; original mask kills the tuple. Same for q. Therefore both label-slot replacements are EXACT with all original squarefree constraints. No enlargement to arbitrary nonsquarefree cores or dropping the original large label cutoffs.

The only difference is P=N-m a proper prime power, with P comparable to N. There are O(sqrt(N) log N) such integers P by summing bases of powers k>=2 up to O(log N). Each fixes m uniquely. For a fixed good history x and fixed such m, the positive extended mass over all q and r is at most a_x L: f_delta<=1, Lp(P)<=1, all masks and w,chi<=1. Indeed the sum of log q/log m over admissible distinct prime divisors q of m is <=1; for each q the sum of log r/log(rb) over prime divisors of the remaining d=rb is <=1, by exact squarefree log identity, with cuts only decreasing mass. The remaining b is fixed by x,m,r,q. Hence uniformly on good x,
    0<= sum_b rho(b)(g^Lambda_x(b)-g_x(b))
      <= C a_x L sqrt(N) log N
      << N^(-9/20) L² log y / delta =: e_pp,N=o(1).
Actual kernel equality on old tuples gives nonnegative difference. Thus
    |F_eps^Lambda(x)-F_eps(x)|<=e_pp,N.
This directly proves a good-history original-edge energy equivalence at cost O(e_pp,N lambda_N). More precisely evaluate extended regression on good edges only (or set it equal to original on bad states): original F_eps bounded by 1, extended regression bounded by 1+e_pp,N on good states, and original bad-state edge incidence o(lambda_N) already paid. Then original signed energy is o(lambda_N) if and only if the extended good-edge energy has the corresponding property in the R82 double-limit sense. At fixed eps, equivalence concerns retained regression only. No assertion of bounded extended regression on arbitrary exceptional histories.

### 3. Also pay conversion inside the actual R84 remaining covariance

For fixed b, admissible label pairs are distinct primes r,q and products rq<=beta N/(A_x b). Each integer product has at most two orderings by unique factorization. The R83 direct individual cap still holds on the enlarged P support, since only log(P)<=L and other weights<=1 were used:
    h^Lambda_{x,r,q}(b) << A_x L² b/(delta N).
Counting positive integer products, even dropping prime conditions only in the count, gives g^Lambda_x(b)<<L²/delta, uniformly on good histories and b. Set d_x(b)=g^Lambda_x(b)-g_x(b)>=0. Its integrated mass <=e_pp,N. For arbitrary fixed pair subset of ordered labels i,j and good endpoints x,x', the raw product difference between enlarged and original nonnegative kernels is bounded by
    sum_b rho(b)[d_x(b)g^Lambda_x'(b)+g_x(b)d_x'(b)]
       << e_pp,N L²/delta.
Likewise for the product of separate reference means, divided by Rtot, use integral rho g^Lambda <=Rtot sup g^Lambda and integral rho d<=e_pp,N. If Rtot=0 all terms vanish; no positive lower bound on Rtot needed. This proves the same error bound for any restricted centered covariance, by triangle inequality, including R84 four-distinct labels outside near-proportional bands for each particular endpoint. Expand original edge differences into four signed endpoint terms first, preserving the label mask, then use this positive error estimate. Summing over original good edges costs o(lambda_N), since e_pp,N L²/delta=o(1). Thus the actual R84 sufficient covariance consumer can be studied with all three von Mangoldt slots without an unproved prime-power error. This is a conversion of arithmetic representation, not a covariance cancellation estimate.

### 4. Remaining arithmetic and stops

All three prime weights now normalized Lambda(v)/log v on integer slots, with the original squarefree condition making the first two exact. Vaughan/Heath-Brown identities can be applied algebraically to these weights, but each resulting component retains actual m=A_x rbq and P=N-m and original masks/weights. No assumption of factorability of w or chi, and no claim that prime powers are separately small in each new decomposition block before recombination. This conversion concerns original selected signed kernel, not a replacement of unselected A_c or B_c in ABS or V^-; those remain OPEN. R84 remaining actual four-distinct covariance, direct signed regression and original supply lower deficit are still open. NEW_PAID_ABS=0, NEW_SIGNED_ENERGY_CLOSED=0, NEW_THREE_PRIME_SLOT_CONVERSION_COST_CLOSED=1. Stop prime-power and cutoff optimizations after this payment; next required input is genuine signed arithmetic for the original consumers. Literature on Vaughan identity checked as above; no new signed fixed-N theorem admitted. Cross-domain idea is exact projection before linear decomposition and deterministic operator-energy transfer, no statistical independence.

## Frozen routes unchanged
Authoritative joint_research_rounds/round_37/stopping_signals_round37_3_5.json read directly at parent.
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination. Restart only admitted E_F <= x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree and common-neighbor estimates.
Cancelled old 37–50 not inherited. No frozen restart or edits.

## Executed finite diagnostics
7200 Vaughan identities, 3912 exact finite Fourier lift identities (evaluated with floating arithmetic), 1214 squarefree label-mass and normalized Lambda slot checks. Total 12326. Maximum recorded absolute/normalized floating discrepancy 4.302435484879039e-13. Supporting finite identities only, not asymptotic certification. Reproduce in Node:

    let va=0,lifts=0,slots=0,maxErr=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const fac=n=>{let f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let e=0;while(n%p===0){n/=p;e++}f.push([p,e])}if(n>1)f.push([n,1]);return f};
    const mu=n=>{let f=fac(n);return f.some(([p,e])=>e>1)?0:(-1)**f.length};
    const lam=n=>{let f=fac(n);return f.length===1?Math.log(f[0][0]):0};
    const ds=n=>{let a=[];for(let d=1;d*d<=n;d++)if(n%d===0){a.push(d);if(d*d!==n)a.push(n/d)}return a};
    for(let n=1;n<=1200;n++)for(let U of [3,7,15])for(let V of [4,9]){
      let z=n<=V?lam(n):0;
      for(let a of ds(n))if(a<=U){z+=mu(a)*Math.log(n/a);for(let b of ds(n/a))if(b<=V)z-=mu(a)*lam(b)}
        else for(let b of ds(n/a))if(b>V)z+=mu(a)*lam(b);
      let er=Math.abs(z-lam(n));maxErr=Math.max(er,maxErr);if(er>1e-9)throw Error("Vaughan");va++;
    }
    for(let t=1;t<=12;t++)for(let s=2;s<=11;s++)for(let a=1;a<s*s;a++)if(gcd(a,s)===1){
      let z=Array.from({length:71},(_,m)=>(m*11+t+s)%19-9),l=0,r=0;
      for(let j=0;j<t;j++){let re=0,im=0;for(let m=0;m<z.length;m++){let x=2*Math.PI*m*(a+s*s*j)/(t*s*s);re+=z[m]*Math.cos(x);im+=z[m]*Math.sin(x)}l+=re*re+im*im}
      for(let h=0;h<t;h++){let re=0,im=0;for(let m=h;m<z.length;m+=t){let x=2*Math.PI*((m-h)/t)*a/(s*s);re+=z[m]*Math.cos(x);im+=z[m]*Math.sin(x)}r+=t*(re*re+im*im)}
      let er=Math.abs(l-r)/Math.max(1,r);maxErr=Math.max(er,maxErr);if(er>1e-8)throw Error("lift");lifts++;
    }
    for(let m=2;m<=2000;m++){if(mu(m)===0)continue;let f=fac(m),mass=0;
      for(let [q] of f){let d=m/q;if(d<=1)continue;let a=0;for(let [r] of fac(d))a+=Math.log(r)/Math.log(d);mass+=Math.log(q)/Math.log(m)*a}
      if(mass>1+1e-10)throw Error("mass");
      for(let d of ds(m))if(d>1&&lam(d)>0&&Math.abs(lam(d)/Math.log(d)-1)>1e-10)throw Error("squarefree");slots++;
    }
    console.log({vaughan:va,squareLifts:lifts,squarefreeLabelMass:slots,maxErr,exponents:{row:79/80,sieve:93/80,energy:-87/80,fourth:-1/40}});

No independent recertification of inherited estimates, Lean or peer review. R86 entry: actual Type-I/II on remaining dense primitive moduli, and actual signed normalized-Lambda triple-slot kernel or original ABS/lower deficit. Strong Goldbach NOT_PROVED.
