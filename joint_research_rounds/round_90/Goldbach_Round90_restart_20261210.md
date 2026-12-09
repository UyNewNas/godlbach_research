# Round 90 — joint zero/nonzero shift recombination and actual small-tail-divisor marked parity

Date 2026-12-10. Parent c8792cb0c66939663be30bf2043acd6b579d0b73. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not metered compute. Preserve original targets and all R37.3–37.5 frozen restart conditions. Standalone record, no previous files/index modified. No full original fourth norm, ABS, V^-, signed energy, or Goldbach closure.

## 90.1 Spectrum — recombine zero and nonzero shifts before estimating; rapid cancellation on row-free rational neighborhoods

Keep R32/R41/R42/R55–89 complete common actual lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20,t=N/X in [1,2]. Original U_i(theta;t)=sum lambda_i(m;t)e(-m theta); original nu_H(p)<<1/H, no prime renormalization. Original Z=sum_(p~H,r!=0) nu_H(p)/(Xtp) U1(r/p;t)U2(r/p;t)e(Nr/p); original unnormalized counting ell4. Q/P4 separate, historical SOURCE/final positivity/external inputs OPEN. R89 read directly. Retain R88 smooth row-preserving J_X, G_X=J_X U1 U2 and Fourier coefficient D_F(j;t)=int G_X(theta;t)e(j theta)dtheta. Exact periodization yields original Z=N^-1 sum_p nu_H(p)sum_l D_F(N+l p;N/X). This is the complete physical source, not earlier hard masks or projected vectors.

### 1. Joint finite smooth kernel

Set R=floor(X^9/25), the existing R89 truncation scale. Fix a real even C-infinity compactly supported w, |w|<=1, w=1 for |s|<=1, w=0 for |s|>=2. Define
    P_R^w(theta)=sum_p nu_H(p) sum_(l integer) w(l/R)e(l p theta).
The l=0 term is W_H=sum_p nu_H(p). R88 tail proof, using the smooth J_X and original finite source, shows
    Z(N)=N^-1 integral_T G_X(theta;N/X) P_R^w(theta)e(N theta)dtheta + O_D(X^-D)
for every fixed D, uniformly N. Indeed w differs from the exact full sum only for |l|>R; |D_F(j;t)|<<_a X²(X/|j|)^a and p~H give the tail arbitrarily small since R H~X^1.01. This holds before ANY measurable amplitude or rational selector, and does not assert smooth Fourier decay after hard cutting G_X. First slow derivative estimates remain valid.

Unlike the sharp partial sum, the full smooth multiplier has Poisson form
    P_R^w(theta)=R sum_p nu_H(p) sum_(k integer) hat w(R(k-p theta)).
For all fixed A>1, sum_k |hat w(R(k-p theta))|<<_A (1+R||p theta||)^(-A), by nearest-integer decomposition and rapidly decaying tails. The full kernel includes the zero shift, so this identity encodes its possible cancellation with nonzero shifts. No sign of hat w assumed. A nonnegative Fejer kernel difference 2 F_(2R)-F_R also has a plateau on |l|<=R (finite diagnostic below), but its tails decay only quadratically; it is not used in the rapid-decay estimate.

### 2. Row-free rational neighborhoods with actual prime moduli

Let A_X be union on the torus of intervals |theta-a/v|<=c/(Hv), for all reduced a/v with 2<=v<=X^7/20, with c>0 fixed sufficiently small relative to the upper comparable support constant of original p~H. This definition does not modify J_X. It includes bands wider than the R88 notch neighborhoods and denominators beyond its notch denominator limit. For every p~H, p prime and p>v, ap/v is nonintegral at distance >=1/v from any integer. With c chosen so p|theta-a/v|<=1/(4v), obtain
    ||p theta|| >=3/(4v),   R||p theta|| >> X^1/100.
No distribution of primes in progressions is used. Therefore for every fixed D
    sup_(theta in A_X)|P_R^w(theta)| <<_D X^-D.
This follows by choosing the Fourier decay order A sufficiently large in D, since R<<X^9/25 and sum |nu_H|=O(1). Overlapping rational intervals cause no difficulty: the bound is pointwise uniform. We do NOT include the denominator-one rational center in this argument (the numerator-zero prime row must not be confused with the others).

For any fixed measurable selector supported on A_X (including its intersection with R89 joint high amplitude E_X), original integral |G_X|+|G_X,t|<<X log^O(1) gives the entire ZERO PLUS NONZERO smooth shift output restricted to this selector O_D(X^-D) uniformly N and t. Thus its counting fourth norm is negligible to every fixed negative power. This is a joint cancellation statement in the equivalent continuous integral, even for arbitrary high amplitudes there. The original primitive prime rows are not in A_X: the same separation proof shows this exactly. Consequently it is NOT a new original discrete arithmetic sector closure, nor evidence that the actual high-amplitude set has substantial measure inside these bands. It explains concretely why a separate l=0 or nonzero-shift bound can impose unnecessary requirements.

### 3. Exact remaining consumer, preserve R89 and stop

For the smoothed nonzero kernel P_R^w-W_H, unique products l p for nonzero |l|<=2R<min p give L2²<<R/H, exactly the R89 exponent. Hence R89 low-amplitude nonzero payment remains valid with this kernel and with ANY fixed sub-selector of E_X^c: use the same L1 and L-infinity caps, Hausdorff-Young, slow integral Minkowski. The full zero plus nonzero kernel on A_X is paid by step 2. Thus a valid remaining consumer in this representation is
    W_H/N * int_(E_X^c \ A_X) G_X(theta;t)e(N theta)dtheta
       + 1/N * int_(E_X \ A_X) G_X(theta;t) P_R^w(theta)e(N theta)dtheta,
at t=N/X, up to counting ell4 o(1). This is the sum of two remaining terms, not separately necessary estimates. Exact identity follows by splitting the full smooth integral on A_X first and then low/high amplitude on the complement. In particular no tail estimate for a hard amplitude mask has been used. The low-amplitude zero term outside A_X is STILL OPEN; the high-amplitude full kernel outside A_X is STILL OPEN. No assertion that the zero shift has globally disappeared.

Attempted genuine high-amplitude arithmetic via large values of multiplicative exponential sums and sieve restriction estimates. Search results: Granville–Lamzouri, Large values of exponential sums with multiplicative coefficients, https://arxiv.org/abs/2604.02306 (abstract: bounds/large values for one-bounded multiplicative coefficients); Green–Tao, Restriction theory of the Selberg sieve, with applications, https://jtnb.centre-mersenne.org/item/JTNB_2006__18_1_147_0/ (abstract: estimates over prime tuples). Neither retrieved statement yields the needed signed correlation of the two actual Lambda-mu smooth convolutions with the long prime multiplier, or the remaining exact coincidence counting norm. No new external theorem admitted. This round's geometric recombination uses elementary Poisson, not a restriction theorem or statistical independence. It is a structural cancellation and diagnostic, not a solution of the actual dense consumer. STOP further row-free arc/filter/Fejer threshold optimization; no actual new original fourth-norm sector credit. NEW_JOINT_CONTINUOUS_CANCELLATION=1; NEW_ORIGINAL_DISCRETE_SECTORS_CLOSED=0.

## 90.2 Ratios — actual joint signed payment of all small residual tail divisors, not just marginal marked parity

Original fixed even N; retain R28–29/R36/R53–89 Omega_N, omega_m=log(N-m) f_delta(m), Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, original histories and ABS,V^-,T4^sep,D_pi(F)=o(lambda_N) and stronger rates. Read R89 directly. L=log N,t=16 log L,delta=t/L,v0=4 log t,y=exp(v0/delta),u=L/log y,ell=log u. New result is on the unselected actual supply in R89, not permission to remove original selected masks. Retain original label family C=Arq<=N^9/20 with A squarefree small part <=N^1/20 coprime N, distinct primes r,q>y coprime N, q>=alpha N^1/3. Same original interval I_C in central reflected-prime P range, with b=(N-P)/C rough squarefree coprime C N and original c=Arb<=D or c=Ab<=D with r<q. Allow arbitrary subfamily of labels (at most two representations per C). Do not enlarge D or replace true primes by synthetic observations. Keep R89 M_C=f_delta(C)|I_C|V_C(y)/phi(C), where V_C(y) is original one-dimensional local sieve factor.

### 1. Exact full parity decomposition and new target

R89 J1={prime p:y<p<=Y1=exp(L/ell²),p not dividing N}, R1(b)=#J1 divisors, marked sign s1(b)=(-1)^R1(b). On true rough squarefree b, define residual tail divisor set d|b, P^-(d)>Y1, including d=1 by convention. Then exactly
    mu(b)=s1(b) sum_(d|b, P^-(d)>Y1) (-2)^omega(d).
Indeed (1-2)^Rtail=(-1)^Rtail. This is a joint expansion of the full actual sign, not an independence claim. Fix V=N^1/100, used only as an internal divisor truncation below the BV budget. Define
    S_C(d)=sum_(b valid,d|b) s1(b) log P f_delta(Cb).
The new actual joint estimate is, for every fixed A0>0,
    sum_labels sum_(d<=V, d squarefree, P^-(d)>Y1, (d,CN)=1)
                 2^omega(d) |S_C(d)|
      <= o(1) sum_labels M_C + O_A0(N L^-A0).       (90.2.1)
Uniform over original cutoff and label subfamilies. This extends the R89 actual partial parity estimate (d=1) to a full weighted family of prescribed tail divisors, with the absolute values taken BEFORE summing d and labels. It is not a statement about conditioning on the entire tail factorization.

### 2. Proof by true prime AP factorial moments with an extra tail divisor

For fixed admissible C,d, first omit f_delta(b) and squarefree/coprime-to-rq constraints on b, keeping roughness, mark set excluding primes dividing C, and d|b. For squarefree h from at most k+1=ceil(20 ell)+1 marked primes, h<=Y1^(k+1)=N^o(1), with (h,d C N)=1. The actual prime constraint h d|b and sieve divisibility e|b with e squarefree composed of primes <=y not dividing N is exactly P=N mod C d h e. The local sieve factor for e is unchanged since d,h coprime C and to the sieve primes. With R89 sieve level D_s=N^1/40, modulus C d h e<=N^(9/20+1/100+1/40+o(1))=N^(.485+o(1))<=N^.49 eventually. The same quantitative fundamental lemma as R89 at s=u/40 yields main
    |I_C| V_C(y)/(phi(C)phi(d)phi(h)) * (1+O(exp(-u/40)))
plus absolute AP errors O(sum_(e<=D_s) E(C d h e)), where E denotes maximum endpoint reduced-residue theta error, with inclusive endpoint conventions absorbed as R89. Coprimality to N ensures reduced residue P=N. The mark count has factorial truncation as R89: Taylor remainder for (1-z)^R1 at z=2 is <=2^(k+1) binom(R1,k+1). This bounds actual remainder by positive factorial moments. Evaluating the corresponding main term gives product prod_(p in J1,p not dividing C)(1-2/(p-1)). Write B_C=sum_(p in J1,p not dividing C)1/(p-1)=ell-2log ell+O(1) uniformly as R89. Product absolute value <=exp(-2 B_C); Taylor remainder <=(2B_C)^(k+1)/(k+1)!, and the fundamental lemma error is amplified by at most exp(2B_C) plus the factorial remainder. Thus the signed count for each C,d before restoring weights has main bounded by
    (|I_C|V_C(y)/(phi(C)phi(d))) * O(exp(-2 B_C)
          +(2 B_C)^(k+1)/(k+1)!+exp(-u/40+2B_C)),
plus the absolute AP errors with h multipliers 2^omega(h).

Crucial new cost: summing tail divisor weights DOES NOT require a polynomial in log N. By prime Mertens and Y1=exp(L/ell²),
    sum_(d<=V,squarefree,P^-(d)>Y1) 2^omega(d)/phi(d)
       <= prod_(Y1<p<=N)(1+2/(p-1))
       << exp(2*(2log ell+O(1))) << ell^4.
Consequently all three main errors above times ell^4 are o(1), since B_C~ell and u=exp(ell). The Euler upper bound is only a positive overcount of admissible d, not an independence model for actual prime data.

Weighted endpoint BV errors are also paid. In the absolute sum over C,d,h,e, modulus j=C d h e<=N^.49 appears with at most twice the four-factor divisor count; the weights 2^omega(d)2^omega(h) <=tau(j)^2 (even without requiring disjointness). Thus total multiplicity O(tau(j)^5) (four-factor count <=tau(j)^3). Ordinary endpoint BV with arbitrary logarithmic savings applies. Cauchy using E(j)<<N L²/j and sum_(j<=N)tau(j)^10/j<< L^O(1) yields weighted total O_A0(N L^-A0) as R89. Endpoint convention errors cost O(N^.49 L^O(1)) by the same fixed divisor-moment bound; can be absorbed in that error. All estimates summed absolutely before cancellation.

### 3. Restore every actual mask and f_delta weight

Multiplying by f_delta(C)<=1 is harmless for absolute errors and restores the correct M_C. Restore squarefree b and coprimality to r,q before restoring f_delta(b). Per C the number of removed b<=N/C is O(N/(Cy)): either a prime square p² divides rough b (p>y), or r or q divides it. Coprimality to N automatic for true P in central range since C>=alpha N^1/3 and a shared prime p would equal P, too large to divide b. In the weighted tail-divisor sum, total coefficient per b is <=sum_(d|b,d squarefree)2^omega(d)=3^omega(b)<=tau(b)^2. By Cauchy and standard fixed divisor moments, over the removed b the weighted count is
    O((N/(Cy))^1/2 * ((N/C)L^O(1))^1/2)
       = O(N/(C sqrt(y)) L^O(1)).
Multiply by prime log <=L and sum C with multiplicity <=2 and harmonic sum O(L). Since y grows faster than every log power, this costs O_A0(N L^-A0). This restoration is for actual signs of absolute value one; it is not applied separately to every artificial h term.

To restore f_delta(b), use f_delta(b)=1+O(u t^-4) uniformly on true rough b. The positive mass summed with 2^omega(d) is O(ell^4 sum M_C)+O_A0(N L^-A0) by the same sieve/BV proof with h=1, no sign. The multiplicative error u t^-4 ell^4=o(1) since t=16 log L and u=t/(4 log t). Thus restoration costs o(1) sum M_C plus arbitrary-log saving. This proves (90.2.1). No arbitrary original w_N or chi_N inserted into a signed estimate.

### 4. Apply to the full Mobius sign, identify unpaid large-divisor terms

For each actual C, let S_C^full=sum_valid mu(b) log P f_delta(Cb). Exact decomposition from step 1 gives
    S_C^full =
       sum_(d<=V, squarefree, P^-(d)>Y1, (d,CN)=1) (-2)^omega(d) S_C(d)
       + sum_(d>V, squarefree, P^-(d)>Y1, (d,CN)=1) (-2)^omega(d) S_C(d).
Divisors d=1 included; d|b enforced in S_C(d). By (90.2.1), the entire first subtotal is paid in the original aggregate actual unselected supply scale, even allowing any label subfamily. Equivalently the difference between the summed absolute full sign and summed absolute large-divisor subtotal is at most o(1) sum M_C+O_A0(N L^-A0), by reverse triangle inequality. This is genuine joint marked-tail-divisor arithmetic, not a mere extension of marginal parity frequency. The second subtotal is still open, and its absolute sum may be large. In particular a tail divisor >V can already be a single large prime; the result does not assert that most tail factors or tail signs are covered. The weighted divisor expansion has cancellations within each b; one cannot discard its large-divisor terms on the basis of an unweighted tail count.

R89's actual B_c aggregate lower bound and partial parity remain within their original D condition. No new full parity lower bound, original selected signed regression, ABS or V^- result. Averages of Mobius on shifted primes, Lichtman–Teravainen, https://arxiv.org/abs/2009.08969, https://academic.oup.com/qjmath/article/73/2/729/6446139 (search results explicitly require averaged shifts) cannot substitute for the present fixed growing center and original selectors. BV statement checked via https://openmaths.org/courses/NT-DIRL/NT-DIRL-15.html search result; quantitative fundamental lemma inherited from R89, not independently re-proved. No full PDF analyzed. STOP further tuning V,Y1,k or computing more marginal factorial moments: the unpaid large-divisor signed subtotal or direct original selected/ABS/deficit estimate is now the relevant arithmetic. NEW_ACTUAL_JOINT_SMALL_TAIL_DIVISOR_PAYMENT=1; NEW_FULL_PARITY_CLOSED=0; NEW_PAID_ABS=0.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited unchanged. Cancelled old 37–50 not inherited. No frozen restart condition met.

## Executed finite diagnostics

500 finite Fejer identities (max floating error 1.9184653865522705e-13), 467 plateau coefficient identities for the unused Fejer alternative, 48640 exact full-parity/tail-divisor split identities, 20 coprime local totient product checks, 156246 rational-neighborhood separation checks (endpoints and centers, exact integer arithmetic). Total 205873 checks; passed. The first two tests are exploratory, not a proof of rapid smooth Fourier decay. These are finite supporting identities, not certification of BV, sieve, actual asymptotic sign or counting norm. Reproduce in Node:

    let fejer=0,weights=0,tail=0,prod=0,maxerr=0;
    const pf=n=>{let f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let e=0;while(n%p===0){n/=p;e++}f.push([p,e])}if(n>1)f.push([n,1]);return f};
    for(let R of [4,7,11,20,35]){
      for(let l=-3*R;l<=3*R;l++){let w=2*Math.max(0,1-Math.abs(l)/(2*R))-Math.max(0,1-Math.abs(l)/R);
        let t=Math.abs(l)<=R?1:Math.abs(l)<2*R?2-Math.abs(l)/R:0;
        if(Math.abs(w-t)>1e-12)throw Error("coefficient");weights++}
      for(let j=0;j<100;j++){let x=(j+.25)/100;
        let F=n=>Array.from({length:2*n-1},(_,i)=>i-n+1).reduce((s,l)=>s+(1-Math.abs(l)/n)*Math.cos(2*Math.PI*l*x),0);
        let y=(Math.sin(Math.PI*R*x)/Math.sin(Math.PI*x))**2/R,er=Math.abs(F(R)-y);
        maxerr=Math.max(maxerr,er);if(er>1e-8||F(R)<-1e-8)throw Error("Fejer");fejer++}
    }
    for(let b=1;b<=20000;b++){let f=pf(b);if(f.some(([p,e])=>e!==1))continue;
      let marks=f.filter(([p])=>p<=11),large=f.filter(([p])=>p>11);
      for(let cutoff of [20,50,100,200]){let sm=0n,lg=0n;
        for(let mask=0;mask<1<<large.length;mask++){let d=1,w=1n;
          for(let i=0;i<large.length;i++)if(mask>>i&1){d*=large[i][0];w*=-2n}
          if(d<=cutoff)sm+=w;else lg+=w}
        let s=(-1n)**BigInt(marks.length);if(s*(sm+lg)!==(-1n)**BigInt(f.length))throw Error("full parity decomposition");tail++}
    }
    for(let a of [3,5,7,11,13])for(let b of [17,19,23,29]){
      let n=a*b,phi=n=>{let s=0;for(let i=1;i<=n;i++){let u=i,v=n;while(v)[u,v]=[v,u%v];if(u===1)s++}return s};
      if(phi(n)!==phi(a)*phi(b))throw Error("local product");prod++}
    let n=0;const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=p=>{if(p<2)return false;for(let i=2;i*i<=p;i++)if(p%i===0)return false;return true};
    for(let H of [30,60,90,140])for(let p=H;p<=2*H;p++)if(prime(p))
      for(let v=2;v<=Math.floor(H/2);v++)for(let a=1;a<v;a++)if(gcd(a,v)===1)
        for(let t of [-1,0,1]){let num=8*H*a+t,den=8*H*v,z=((p*num)%den+den)%den,dist=Math.min(z,den-z);
          if(4*v*dist<3*den)throw Error("row-free band");n++}
    console.log({fejer,weights,tail,prod,maxerr,rationalSeparation:n});

No independent recertification of inherited results, Lean or peer review. R91 entry: actual remaining low-amplitude zero term and high-amplitude full kernel on the row-containing complement, or original dense consumer; Ratios actual large-tail-divisor marked signed subtotal, original selected regression or ABS/deficit. No more filter or marginal-divisor cutoff tuning. Strong Goldbach NOT_PROVED.
