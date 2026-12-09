# Round 64 — integer collision numerator / smooth localization; actual scale obstruction and calibrated mark transport

Date 2026-12-10. Parent b78e7b5a09295a2527af8a18a88ffae39328465c. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis, not metered compute. Original arithmetic targets unchanged. Preserve R45–63 stops and R37.3–37.5 freezes. One standalone restart record; prior archive index and files unchanged.

## 64.1 Spectrum — genuine four-distinct integer collision numerator and smooth localization

### 1. Original canonical domain

Retain R32/R41/R42/R55–63 complete p-independent fixed separable smooth sequences
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~X^13/40; p~H=X^13/20; actual nu_H(p)<<H^-1 with no prime renormalization. c_pr(t)=nu_H(p) U_1(r;t) U_2(r;t)/(X t p), r!=0, t=N/X, Z_p(N)=sum_r c_pr(N/X)e(Nr/p), Z=sum_p Z_p. Q/P4 separate; historical SOURCE and final negativity OPEN. R62 repeated multiplicity classes paid in this explicit domain. L=log X.

R62 gives uniformly on any fixed compact positive t interval, by exactly the same support and smooth-weight argument,
    |c_pr(t)| << X^-19/20 L²,
    sum_{p,r}|c_pr(t)|² << X^-19/20 L^12,
    sum_{p,r}|c_pr(t)| << L^10.
All fixed-order t derivatives satisfy corresponding bounds with constants depending on order: each derivative of f_i(m/(Xt)) is a finite combination of fixed smooth compact-window factors with uniformly bounded coefficients on that interval; the Poisson row cap and divisor envelope/large sieve proofs of R62 apply unchanged. The term E^(j) denotes squared derivative energy, not derivative of E. This is an extension of the same defined canonical functions, not admission of historical masks or a new arithmetic target.

### 2. Small integer numerator part of the ORIGINAL sharp interval

For an ordered four-distinct prime quadruple p1,p2,p3,p4, put P=p1p2p3p4, signs eps=(1,1,-1,-1). Let h be the representative in (-P/2,P/2] of sum_j eps_j r_j(P/p_j) modulo P. Then theta=sum eps_j r_j/p_j = h/P modulo 1. For each h and each ordered prime quadruple there is precisely one tuple r_j modulo p_j determined by
    r_j = eps_j h (P/p_j)^(-1) mod p_j.
All four r_j nonzero iff gcd(h,P)=1. In particular h=0 is absent. This CRT reindex retains all original coefficients and phases, not a replacement by uniform residues.

For any fixed B>=1 with B<P/2 for all quadruples, the original signed subtotal over 0<|h|<=B has absolute value bounded by
    O(X * H^4 * B * (X^-19/20 L²)^4)
      = O(B X^-1/5 L^8).                           (64.1.1)
Indeed for each integer h and prime quadruple at most one actual term, and each N summand bounded by the true coefficient cap; at most O(X) N. No derivative or cancellation needed, all actual arithmetic retained. For B=X^1/10 this pays O(X^-1/10 L^8). This is a genuine four-distinct subset (not an optimization of exact zero collisions, which are absent). It may overlap R63's selected fixed pair arcs and is not an independent disjoint payment if those are also subtracted. A ledger may take (64.1.1) and its exact complement alone. Same bound works for the smoothed consumer below.

### 3. Smooth nonnegative majorant eliminates distant total frequency differences

Choose a FIXED nonnegative psi in C_c^infty((1/2,3)) with psi>=1 on [1,2]. Extend the explicitly defined canonical source to t in [1/2,3] using exactly its original functions, scales and weights; the original N values are unchanged. Then
    sum_{X<=N<=2X}|Z(N)|^4 <= sum_{N in Z} psi(N/X)|Z(N)|^4.
This is an auxiliary sufficient upper bound for the original counting measure, not an equality, a normalized average, or a claim that the original sharp far subtotal is small. Repeated-modulus class estimates R62 apply on the larger fixed positive interval with a bounded weight psi: single-modulus Parseval uses O(X) length; CRT period exceeds that length for large X; the large sieve and contractions use Cauchy/Minkowski on that interval, with bounded psi. Thus they are O(X^-1/10 L^28) in total.

For a four-distinct tuple I let a_I(t)=psi(t)c_1(t)c_2(t)conj(c_3(t)c_4(t)). Poisson summation on N yields
    |sum_N a_I(N/X)e(N theta_I)|
      <= C_A X (1+X||theta_I||)^(-A) * ||a_I||_{C^A},
where use any fixed integer A>=2, a_I extended by zero. Indeed Fourier transform decay follows by integration by parts and the integer translates other than the closest point contribute O(X^-A) to the bracket. For all tuples,
    sum_I ||a_I||_{C^A} <<_A L^40.
To see this without interchanging a supremum with a sum, for each fixed derivative order j<=A bound sum_i sup_t |c_i^(j)(t)| by sum_i |c_i^(j)(1)|+integral sum_i|c_i^(j+1)(t)| dt over [1/2,3] (or split at 1), all O_j(L^10); then apply Leibniz and the product of those L1 sums. No N-independent approximation of the coefficients.

Fix eta=1/40. On ||theta||>X^-1+eta the far smoothed four-distinct total is therefore
    O_A(X^(1-A eta)L^40),
which is O_D(X^-D) for any fixed D by choosing A sufficiently large. This only pays the smoothed far class, not the sharp interval far class. Combined with (64.1.1), a sufficient remaining smoothed four-distinct subtotal is the exact actual signed sum over
    X^1/10 < |h| <= P X^-1+1/40,
where upper bound is O(X^(13/5-1+1/40))=O(X^13/8).
This is a moving total collision, with both pair frequencies unrestricted. It does not discard any original weights or invoke R63's fixed-arc estimate at an invalid moving centre. No estimate o(1) for this remaining signed subtotal obtained. All prior stop/restart conditions retained; stop tuning the already-paid tiny h window or the smooth far cutoff as surrogate for the middle range.

### 4. Updated scalar countermodel after R62

The older R60 coherent spike with X^3/5 active primes no longer satisfies R62's improved energy. To determine whether R62's stronger scalar information alone suffices for the entire four-distinct class, choose K=floor(X^3/10) active primes p in [H/2,H] (enough by PNT), M=X^-3/10, even N0 in [X,2X]. Let static synthetic
    z_p(n)=M(1_{n=N0 mod p}-1/p),
    c_pr=M/p * e(-N0 r/p), r!=0
on those primes, zero elsewhere. Then sup |c|<<X^-19/20, E<<K M²/H<<X^-19/20, sum |c|<=KM<=1, slow derivatives zero, sup |z_p|<=M. For every fixed short arc R63's degree argument applies. Hence all scalar coefficient/energy gates used in R62/63 hold and the repeated-class bounds hold by the same consumers. But
    Z(N0)=M sum_p(1-1/p)=1-o(1),
so sum_N |Z(N)|^4 >=1-o(1). Subtracting the R62 repeated-class estimates gives the signed four-distinct subtotal >=1-o(1) for this model. If a smooth majorant as above is used the same conclusion holds for its total. This model is NOT the true common lambda_i source, does not assert that actual U_i factorization can produce it, and is not a counterexample to Goldbach. It refutes a deduction of the target from the new scalar gates alone, not the actual arithmetic route. Need true cross-modulus information that prevents coherent concentration even with small energy.

Literature search performed this turn: exact finite-field shifted bilinear Salié estimates https://arxiv.org/abs/2601.10113 (search abstract: shifted Type I/II sums and modular square roots of shifted primes); Bourgain-Gamburd-Sarnak affine sieve/expanders https://doi.org/10.1007/s00222-009-0225-3 (abstract), and Tao parity obstruction https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/comment-page-1/. None supplies the required actual four-prime-modulus signed correlation with original lambda_i and windows. No external theorem admitted this round beyond inherited classical tools. The integer-numerator and smooth-localization proofs above are elementary conditional on inherited R62 estimates, which were not independently re-certified. NEW_FULL_MULTIPLICITY_CLASSES=0. Reopen only actual remaining signed four-distinct arithmetic or verified historical source mapping, not generic norm tuning.

## 64.2 Ratios — original uniform one/two-mark transport has a deterministic scale bias; calibrate with maximum marking

### 1. Actual inherited local positive moments

Fixed each sufficiently large even N. All R29/R53–63 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, original small history x, A_x, v(m)=w_N(N-m)kappa_N(m) in [0,1], true central reflected prime, squarefree support and all masks unchanged. Original F(x)=E[v(m)mu(B_y)|X=x], ABS/T4^sep/V^- and original signed energy retained. NEW_PAID_ABS=0. Use L=log N, t=16 log L, delta=t/L, v0=4 log t (distinct from observable amplitude v(m)), y=exp(v0/delta), u=L/log y, ell=log u, z=floor(N^1/8). R=number of original marked primes in (y,z]. R63 defines Q1,Q2 by uniform one- and two-mark extraction, normalized per m on R>=2, with common mass M_x. Preserve their definitions in this audit.

Read original archived R29 route2/ratios_round29.md §2, in particular (29.R4) from the formal Henriot erratum, which holds for ANY growing prime subset J of (2,z] and each fixed s>0:
    E_{P_N} s^{Omega_J} <<_s prod_{q in J,q not dividing N}
       [1+s(1-q^-delta)/q]/[1+(1-q^-delta)/q].
Uniform constant in J,N, not a claim of independence. No new invocation of Henriot beyond the stated inherited result.

For fixed 0<a<1 define Y_a=exp((log y) u^a). Then y<Y_a<z eventually. For every fixed c>0 and fixed d>0, J=(y,c Y_a^d] lies within (y,z] for large N and
    sum_{q in J,q not dividing N}(1-q^-delta)/q = a ell + O_{c,d}(1)+o(1)
by prime Mertens, as in R29 §2.2. In fact log(log(c Y_a^d)/log y)=a ell+log d+o(1); forbidden q|N and q^-delta correction o(1) by R29. The local positive moment bound and Chernoff with s>1 and s<1, both fixed arbitrarily close to 1, give
    R_{cY_a^d}/ell -> a in P_N probability,
where R_T counts marked q<=T. For example upper tail R_T> (a+epsilon)ell costs exp(((s-1)a-(a+epsilon)log s)ell+O(1)), negative exponent for s sufficiently close to 1 above it; lower tail analogous s<1. No relative error within each x claimed. R/ell->1 by R29.R11, hence R_T/R->a in probability on R>=2. Boundedness gives L1 convergence, including after multiplication by any actual amplitude 0<=v(m)<=1. This uses the real original positive measure, not an iid model of prime factors.

### 2. Test the actual pushed-forward measures at the SAME cofactor threshold

For fixed a define on the common cofactor space at x
    B_a(x)={b : N/(A_x b)<=Y_a}.
For one-mark r, N/(A_x b)=(N/m)r. With original alpha N<=m<=beta N (alpha=8/27,beta=19/27), the indicator is sandwiched between r<=alpha Y_a and r<=beta Y_a. Uniform one-mark conditional probability is therefore between R_{alpha Y_a}/R and R_{beta Y_a}/R. Both ->a in probability and in L1 on R>=2. Multiplying actual v(m) and conditional expectation over x and integrating pi,
    E_pi Q1(x,B_a)=a E_pi M_x+o(1).

For two marks r,s, same observable is (N/m)rs. If both <=sqrt(alpha Y_a) the indicator holds; if the indicator holds then both <=beta Y_a. Uniform unordered two-mark conditional probability lies between
    binom(R_{sqrt(alpha Y_a)},2)/binom(R,2)
    and binom(R_{beta Y_a},2)/binom(R,2).
By the preceding concentration with d=1/2 or 1, both ->a² in probability and L1 on R>=2, R->infinity. Thus
    E_pi Q2(x,B_a)=a² E_pi M_x+o(1).
Moreover the same squeeze gives E_pi |Q1(x,B_a)-a M_x|=o(1), and similarly Q2 with a², by conditional Jensen and bounded convergence. All original weights retained, no averaging of N, no claim of a rate for conditional fiber errors.

Since equal-mass measures Q1,Q2 have TV deficit M_x-C_x >= |Q1(B)-Q2(B)| for any B,
    E_pi(M_x-C_x) >= (a-a²) E_pi M_x - o(1).
At a=1/2:
    E_pi(M_x-C_x) >= (1/4) E_pi M_x - o(1).       (64.2.1)
This is a structural lower bound on the R63 uniform extraction transport deficit for the TRUE original measure, conditional only on inherited R29 positive moments. If actual positive observable mass has a nonvanishing limsup (or is bounded below), the proposed o(1) transport gate cannot hold along that subsequence. If E M_x->0 then |F|<=E[v|x] already small in L1 by R29 rare event; no need for transport. No nonvanishing lower bound for E M_x assumed, and no lower bound on |F| inferred from a lower bound on transport deficit. This is NOT a counterexample to original ABS or signed energy. It explains why R63's uniform matching can be too strong even with perfect parity balance.

### 3. Scale-calibrated one-mark extraction (exact and still crosses original parity)

Instead of changing the original source, change only the auxiliary extraction kernel: for each actual m with R>=2 choose a uniform unordered pair S={r,s} from the original marks. For the one-mark side retain only max(r,s) as the removed prime; for the two-mark side remove both as in R63. Let Q1^max be this one-mark pushforward; Q2 unchanged. Equivalently, sorted marked prime at rank j (1<=j<=R ascending) receives one-mark probability (j-1)/binom(R,2). Sum of probabilities exactly 1. Both measures have total M_x and the exact parity identities
    sum_b mu(b) Q1^max(x,b)=-F_*(x), sum_b mu(b)Q2(x,b)=F_*(x).
Thus if C_x^max=sum_b min(Q1^max,Q2), then exactly as R63,
    E_pi|F| <= E_pi(M_x-C_x^max)+o(1).
No change to original F, pi or signed energy; only a different sufficient auxiliary coupling.

At threshold B_a, the event max(r,s)<=T has exact probability binom(R_T,2)/binom(R,2). Sandwich using alpha Y_a,beta Y_a and the same actual local moments:
    E_pi |Q1^max(x,B_a)-a² M_x|=o(1),
    E_pi |Q2(x,B_a)-a² M_x|=o(1),
so E_pi |Q1^max(x,B_a)-Q2(x,B_a)|=o(1) for every fixed 0<a<1. This removes the specific macroscopic scale bias found in (64.2.1). It does NOT prove full TV closeness on the integer cofactors (even matching all fixed macroscopic thresholds asymptotically does not imply TV small). At identical b across the two sides the original integers are still genuinely distinct and of opposite parity, with original true prime endpoints. Pairing them still requires actual weighted prime-vs-two-prime product mass for r~st with the R63 admission conditions and full masks. There is no new actual overlap lower bound, no ABS/true B/T4^sep/V^- or signed energy payment. Stop the UNIFORM one-mark versus two-mark full-overlap gate unless the observable mass is negligible. Do not repeat threshold/marginal matching as a substitute for actual integer-scale coupling. The calibrated kernel is a candidate auxiliary path only, restart on actual weighted overlap or a direct original signed arithmetic supply. Original stops and goals remain.

Literature review this turn: Tao general parity obstruction (2014) above and Friedlander-Iwaniec asymptotic sieve for primes (search excerpt, Annals of Mathematics 148 (1998), 1041–1065). No applicable bilinear input admitted for the original fixed-centre full-mask problem. R29 source read directly; this round's comparison is based on its frozen positive moment bound and elementary binomial extraction, not any new external transport theorem.

## Frozen routes (unchanged)

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Original conditions: ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Finite diagnostics actually executed

2415 exact CRT numerator tests (1500 all-nonzero admissible); 5148 pair-count tests and 5148 maximum-mark checks on the same cases (not independent). Reproduce in Node:

    const ps=[5,7,11,13,17,19],mod=(a,p)=>((a%p)+p)%p;
    let crt=0,small=0,mark=0,maxTest=0;
    for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++)
      for(let k=j+1;k<ps.length;k++)for(let l=k+1;l<ps.length;l++){
        const p=[ps[i],ps[j],ps[k],ps[l]],P=p.reduce((a,b)=>a*b,1),sgn=[1,1,-1,-1];
        for(let h=-80;h<=80;h++){
          let r=p.map((q,a)=>{
            let z=mod(h*sgn[a],q),b=P/q;
            for(let u=0;u<q;u++)if(mod(b*u,q)===z)return u;
            throw Error("inverse");
          });
          let n=r.reduce((s,v,a)=>s+sgn[a]*v*(P/p[a]),0);
          if(mod(n-h,P)!==0||r.some((v,a)=>(v===0)!==(h%p[a]===0)))throw Error("CRT");
          crt++;if(r.every(v=>v>0))small++;
        }
      }
    for(let R=2;R<=100;R++)for(let k=0;k<=R;k++){
      let c=0,m=0,t=0;
      for(let i=0;i<R;i++)for(let j=i+1;j<R;j++){
        t++;if(i<k&&j<k)c++;if(Math.max(i,j)<k)m++;
      }
      if(2*c!==k*(k-1)||2*t!==R*(R-1))throw Error("pair count");
      if(c!==m)throw Error("max");mark++;maxTest++;
    }
    console.log({crtNumeratorChecks:crt,admissibleNumerators:small,markCountChecks:mark,matchedMaximumChecks:maxTest});

Finite identities, not certification of asymptotic estimates, actual overlap, inherited R29/R62 inputs or historical SOURCE. No Lean, independent mathematical review or peer review. Next R65: actual middle collision signed arithmetic (not scalar norms), and either actual integer-scale calibrated overlap or original fixed-N signed correlation. Strong Goldbach NOT_PROVED.
