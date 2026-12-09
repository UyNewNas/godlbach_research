# Round 91 — actual small Poisson dual integers paid; nonvanishing label mass and uniform-weight obstruction

Date 2026-12-10. Parent dfba0dd0d15f196f576334ae786fde8e66dd1073. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not metered compute. Preserve original goals, previous stops and R37.3–37.5 frozen conditions. Standalone two-route report, no prior files/index changed. No full original fourth norm, ABS, V^-, signed energy or Goldbach closure.

## 91.1 Spectrum: pay the actual small nonzero k-Poisson dual variable in either side, in counting fourth norm

Original complete common canonical source R32/R41/R42/R55–90:
lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i=T_i M_i~B=X^27/40, H=X^13/20, t=N/X. U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta). Original nonnegative nu_H(p)<<1/H with no prime renormalization, p~H prime, r=1,...,p-1. Original Z(N)=sum_pr nu_H(p)/(Xtp) U1(r/p;t)U2(r/p;t)e(Nr/p) at t=N/X; counting ell4 over integer X<=N<=2X, no normalization of measure. Historical SOURCE, Q/P4 (separate), final positivity and external inputs remain open. R90 read directly. This argument works at the ORIGINAL discrete rows, not another choice of row-free arcs or amplitude cutoff. It starts from the complete physical source, and does not automatically combine with all previous six-factor masks or the R79 projection.

### 1. Actual exact dual decomposition

For fixed original d,n, write the k weight as a smooth compactly supported function W_(i,d,n,t)(k/K_i), including f_i(d n k/(Xt)). All fixed derivatives of W in its argument and t are uniformly bounded since dn K_i~X on original support. Poisson on k gives the exact original series
    U_i(r/p;t)=K_i sum_(d,n) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)
                    sum_(h integer) hat W_(i,d,n,t)(K_i(h+r d n/p)).
The sign convention is hat W(x)=integral W(s)e(-xs)ds; if the Fourier convention is reversed, replace h by -h accordingly. Define v=p h+r d n. Since d,n<p eventually, neither divisible by p, and r!=0 mod p, v is nonzero. The actual dual variable satisfies v=r d n mod p, not an independent free variable.

Fix V=floor(X^7/50), one sufficient power strictly below the natural p/K~X^13/40 scale. Let U_i^s consist of terms 0<|v|<=V, and U_i^r=U_i-U_i^s. The sum is exact, absolute convergence follows from smooth compact support, and this fixed selector is independent of t. For each such v, D=dn is in exactly one residue class mod p since r invertible; at most O(1+B/H) integers D in the containing interval. For each D, dropping mu sign ONLY for this upper bound, sum_(d|D) Lambda(d)=log D. Uniform boundedness of hat W and partial_t hat W, even with their d,n dependence, therefore gives
    |U_i^s(r/p;t)|+|partial_t U_i^s(r/p;t)|
       << K V (1+B/H) log X << X^(49/100) log X.
Here 13/40+7/50+27/40-13/20=49/100. No conjectural distribution of d,n in progressions, no assumption of random signs or cancellation in the short dual variable. Both signs of v included. Unlike a filter of the continuous Fourier product, this is an actual Poisson sub-source of the original rows.

### 2. Complete norm budget, with both-side overlap accounted

For the complete side U_i, inherited R55 additive large sieve (or classical additive large sieve on distinct reduced r/p with spacing >>H^-2 and original divisor-bound squared norm) gives
    sup_t sum_pr (|U_i|²+|partial_t U_i|²) <<_eps H² X^(1+eps).
The same upper bound holds for U_i^s, using its uniform cap and O(H²) rows, since 2*(49/100)<1. Therefore also for U_i^r=U_i-U_i^s by triangle. No need to invoke a large sieve on an artificially p-dependent physical coefficient sequence.

Exact algebra at each row:
    U1 U2 - U1^r U2^r = U1^s U2 + U1^r U2^s.
This includes the small-small intersection exactly once. For either product coefficient c=nu_H(p)/(Xtp) times the indicated factors, use the uniform small-side cap and summed squared energy of the other side, also after first t derivative by product rule including 1/t:
    E = sup_t sum_pr (|c|²+|partial_t c|²)
       <<_eps (X H²)^(-2) X^(98/100) H² X^(1+eps)
       = X^(-33/25+eps).
The dual additive large sieve on actual distinct r/p has constant O(X+H²)=O(H²). Write c(t)=c(1)+int_1^2 1_(t>=s)c'(s)ds, apply duality for fixed coefficient vectors and integral Minkowski on [X,2X]. Gives sum_N |Z_part|² <<_eps H² E = X^(-1/50+eps). At each N, Cauchy over O(H²) rows gives sup |Z_part|² << H² E with exactly the same exponent. Hence sum_N |Z_part|⁴ <<_eps X^(-1/25+eps). Minkowski for the two products proves
    sum_N |Z(N)-Z_rest,rest(N)|⁴ <<_eps X^(-1/25+eps)=o(1)
for sufficiently small fixed eps. Z_rest,rest uses original p,r and the retained Poisson dual terms on both sides. Norm equivalence with original goal follows, not an o(1) difference of fourth powers without a bound on the remainder.

This is an actual new Poisson-domain sub-source payment on original rows, not a new original modulus multiplicity class. It does not claim that the small dual domain carries a positive fraction of actual energy, or that deleting it after hard six-factor masks and prior centered projections has been proved. For the complete product the two-side overlap has been paid exactly; intersection with arbitrary physical masks that break product structure is NOT automatically paid by the complete-side energy bound. Do not combine these reductions without a new intersection argument. R88–90 filtered representation and R77–83 masks remain separate available reductions in their proven scopes.

### 3. Remaining actual arithmetic and stop

The desired signed estimate for the remaining large dual terms is still open. The variables v and D are coupled by a single actual r modulo p; treating them as independent would lose the signed arithmetic. Attempted to use bilinear finite-field trace-function estimates: Kowalski–Michel–Sawin, Bilinear forms with Kloosterman sums and applications (publisher abstract https://annals.math.princeton.edu/2017/186-2/p02); Fouvry–Kowalski–Michel–Sawin, Bilinear forms with trace functions (abstract https://arxiv.org/abs/2511.09459). The abstracts describe nontrivial estimates below the Polya–Vinogradov range under specific trace-function conditions. No derivation of the required true coupled kernel satisfying those hypotheses was obtained. No new theorem admitted, no PDF analyzed. Cross-domain method is exact dual-coordinate projection with original operator-norm energy, as in multiscale Fourier analysis. STOP further tuning V or counting small Poisson shells as a proxy for the remaining signed high-dual joint estimate. NEW_ACTUAL_POISSON_DUAL_SUBSOURCE_NORM_PAID=1; NEW_FULL_ORIGINAL_FOURTH_NORM_CLOSED=0.

## 91.2 Ratios: actual nonvanishing label mass in an admissible diagnostic subfamily rules out the all-bounded-weight strategy; large divisor conversion still open

Fixed each sufficiently large even N; preserve R28–29/R36/R53–90 original Omega_N, omega_m=log(N-m) f_delta(m), Z_N, A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c, w,chi,eta, all histories, ABS,V^-,T4^sep, original signed energy D_pi(F)=o(lambda_N) and stronger rates. R28, R29, R36, R89, R90 read directly. L=log N, t=16 log L, delta=t/L, y=exp(4 log(t)/delta), u=L/log y, ell=log u. P_N=omega_m/Z_N on original true reflected-prime central squarefree coprime source. Q_hist and true pi state TV e_N=o(1), original active edge comparison R29. No replacement of original fixed chi or w. The diagnostic below tests the stronger UNIFORM claim that would hold for every admissible bounded chi,w without any other structural hypotheses. It does not assert failure for the actual fixed choice of chi,w.

### 1. Verify normalization scale needed for actual mass lower bound

Write T_N=delta N (N/phi(N)). An independent short upper-bound argument shows Z_N<<T_N, without requiring an unstated formula for the original singular factor.

Let z0=exp(1/delta)=N^o(1), S0 the odd primes <=z0 not dividing N. For original m=N-P, the nonnegative weight f_delta(m)<=prod_(p in S0,p|m)(1-p^-delta). To bound positive prime-log mass, enlarge to all central true P primes (dropping squarefree and coprimality only in an upper bound). Interpret the right-hand side as the average of the indicator that no p of a randomly chosen subset S of S0 divides N-P, choosing each p independently with probability p^-delta. This is an EXACT identity for a finite product, not a probabilistic assumption about prime divisors.

For every fixed subset S, use the same dimension-one upper fundamental lemma as R88–90, with local density 1/(p-1) for p in S and zero otherwise, sieve level N^1/10, parameter s=t/10 tending to infinity. Primes are in the central interval comparable to N; for any squarefree sieve divisor d, the divisibility constraint is P=N mod d with reduced residue because d coprime N. The usual interval endpoint BV errors summed over d<=N^1/10 are O_A(N L^-A), uniformly in S since coefficients bounded by 1. The upper sieve main term is O(N prod_(p in S)(1-1/(p-1))) uniformly in subsets: sieve dimension bounded by the full odd-prime set, so fundamental-lemma constants uniform. Averaging the finite product in S gives
    Z_N << N prod_(p in S0)(1-p^-delta/(p-1))+O_A(N L^-A).
For p>=3, ratio of each displayed factor to (1-1/p) is at most 1+(1-p^-delta)/(p-1). The sum of the latter additive corrections for p<=z0 is O(delta sum_(p<=z0) log p/p)=O(1). Mertens product and omission of p|N give
    prod_(p in S0)(1-p^-delta/(p-1)) << (1/log z0) N/phi(N)=delta N/phi(N).
The factor for p=2 is absorbed in the constant. Thus Z_N<<T_N. This proof uses only classical BV and the inherited dimension-one fundamental lemma, not a new assumption about Z_N. T_N>=delta N, so BV error is absorbed.

### 2. Genuine nonzero eligible label mass on the R88 region

Define kappa_full(m)=sum_(q|m, q prime,1<m/q<=D) log q/log m, i.e. the diagnostic admissible selector chi=1. Do not assign this selector to the original fixed consumer. Assume the original cutoff includes R88's concrete region, D>=beta N^13/20 (the result is not claimed for a smaller cutoff). Use the actual R88 positive supply lower bound over A<=N^1/100, r in [N^1/50,N^3/100], q in [N^7/20,N^9/25], C=A r q, original true rough squarefree b, m=A r b q and P=N-m prime. All original positive weights retained. That lower bound is >> T_N, including the TWO actual logarithmic label weights log q/log m and log r/log(rb). The latter are bounded below by fixed positive constants on this concrete region; no need to change the cutoff or introduce extra multiplicities.

For each actual m and eligible q, summing log r/log(rb) over the allowed r gives at most 1, because r|B_y(m)/q and rb=B_y(m)/q, and the squarefree logarithmic partition holds exactly. The complete small part A is unique, and b fixed once r,q chosen. Thus the weighted sum of tuples in this region is bounded ABOVE by sum_m omega_m kappa_full(m). By the R88 lower bound and step 1,
    E_{P_N} kappa_full >= c_*>0
uniformly for sufficiently large N satisfying the specified D condition. This is an actual nonvanishing arithmetic mass in the diagnostic selector, not an unproved positive limit. It also holds with a reduced constant for any chi bounded below by a positive constant on this actual subregion. For an arbitrary fixed original chi that may vanish on it, no nonvanishing claim is made.

### 3. Use the original R28 quantifier theorem, not a synthetic arithmetic model

R28.R14 proves, for any fixed admissible selector with M_N=E_P kappa, the inequality
    sup_(0<=w<=1) I_Q(F_w) >= (M_N/2 - 2 e_N - |a_N|)_+² / V_N,
where a_N=E_Q active parity tends to zero and V_N~(4 lambda_N)^(-1). Here F_w=E_P[w(N-m) kappa(m) mu(B_y(m))|history] and w may read the entire actual prime p=N-m at fixed N. The R28.R12 maximizing choices use the actual full mu(m) sign, not an independent model. Since M_N>=c_* for kappa_full, R28 gives sup_w I_Q(F_w)>>lambda_N. The R29 true-edge comparison is uniform for |F_w|<=1, so
    sup_(0<=w<=1) D_pi(F_w; kappa_full) >> lambda_N.
Same for a selector with the just-stated positive mass condition. Thus a proof strategy that attempts uniform little-o energy over ALL bounded w and chi from just the original support and boundedness assumptions is false in that cutoff regime, even on the actual arithmetic source. This is a substantive instantiation of R28's previously abstract quantifier condition. It is NOT a counterexample to Goldbach, nor to the original fixed w and chi, nor to a uniform result for weights with a demonstrated regularity restriction. It does not prove that an actual given selector has nonvanishing mass or bad energy. Do not freeze Ratios merely for this reason. It indicates that the original selector-specific structure must be recovered and used, or an actual signed estimate for the particular fixed weights obtained. For the fixed original chi, the conditional diagnostic 'M_N nonvanishing implies no all-w theorem' remains R28.

### 4. Attempt at the actual R90 large-tail-divisor sum

On the true squarefree b in R90, write b=d a for tail divisor d with P^-(d)>Y1 and d>V=N^1/100. Then (a,d)=1 and the actual marked sign s1(b)=s1(a) exactly. The unpaid subtotal is an actual bilinear sum with coefficient (-2)^omega(d), s1(a), real reflected prime P=N-C d a, all original masks retained. Switching d and a does not supply cancellation: it leaves a signed multiplicative weight on the large variable, while BV can control only appropriate positive prime AP remainders. The R90 estimate is for small d and cannot be applied after discarding the coefficient on d. The divisor-product weights also cannot be assumed independent of the actual reflected prime. Checked Lichtman–Teravainen, Averages of the Mobius Function on Shifted Primes, https://academic.oup.com/qjmath/article/73/2/729/6446139 (HTML search result explicitly emphasizes averaging the shift entering mu), and https://arxiv.org/abs/2009.08969 (abstract). No matching fixed growing N signed estimate admitted. No new external distribution theorem, no full PDF analyzed. R88/89 actual positive supply and R90 small-divisor payment retained in their original scope. No new full parity, original selected regression, ABS or V^- closure. STOP any uniform all-bounded-selector proof that ignores the R28/R91 obstruction, and stop further marginal-tail cutoff refinements. Need a genuine actual large-divisor signed estimate, original fixed-selector regularity/structure or original ABS/lower deficit. NEW_ACTUAL_DIAGNOSTIC_LABEL_MASS_LOWER=1, NEW_FULL_PARITY_CLOSED=0, NEW_SIGNED_ENERGY_CLOSED=0, NEW_PAID_ABS=0.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited unchanged. Cancelled old 37–50 not inherited. No restart condition satisfied; new diagnostic selector mass is not original full-mask supply.

## Executed finite diagnostics

2718 dual congruence occupancy checks, 82369 exact integer bilinear split identities, 6082 squarefree double-label weight partition checks, 1 exponent budget check. Total 91170. All passed. These are finite supporting identities/counts, not actual asymptotic or independent mathematical certification. Reproduce in Node:

    let congr=0,part=0,labels=0,exps=0;
    for(let p of [31,43,59,73,101])for(let B of [p+3,2*p,3*p+7])
      for(let r=1;r<p;r++)for(let V of [2,4,7]){
        let count=0;for(let D=1;D<=B;D++){if(D%p===0)continue;
          let v=(r*D)%p;if(v>p/2)v-=p;if(Math.abs(v)<=V)count++;
        }
        if(count>2*V*(Math.floor(B/p)+1))throw Error("cap");congr++;
      }
    for(let x=-20;x<=20;x++)for(let y=-20;y<=20;y++)for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){
      if(x*y!==(x-a)*(y-b)+a*y+(x-a)*b)throw Error("bilinear");part++;
    }
    const fac=n=>{let f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let e=0;while(n%p===0){n/=p;e++;}f.push([p,e]);}if(n>1)f.push([n,1]);return f};
    for(let m=2;m<=10000;m++){
      let f=fac(m);if(f.some(([p,k])=>k!==1))continue;let mass=0,kap=0;
      for(let [q] of f){let c=m/q;if(c<=1||c>m**.7)continue;kap+=Math.log(q)/Math.log(m);
        for(let [r] of f)if(r!==q&&r<=m**.35)mass+=Math.log(q)/Math.log(m)*Math.log(r)/Math.log(c);
      }
      if(mass>kap+1e-10||kap>1+1e-10)throw Error("label");labels++;
    }
    const a=13/40+27/40-13/20+7/50,E=-2*(1+2*13/20)+2*a+2*13/20+1,l2=2*13/20+E,fourth=2*l2;
    if(Math.abs(a-.49)>1e-12||Math.abs(E+1.32)>1e-12||Math.abs(fourth+.04)>1e-12)throw Error("exponents");exps++;
    console.log({congruenceCountChecks:congr,bilinearSplitChecks:part,labelWeightChecks:labels,exponentChecks:exps,a,E,l2,fourth});

No independent recertification of inherited estimates, Lean verification or peer review. R92 entry: genuine signed correlation of retained actual dual variables or original dense consumer; Ratios actual large-tail divisor and original fixed selector (not arbitrary bounded-weight uniformity) or actual ABS/deficit. Strong Goldbach NOT_PROVED.
