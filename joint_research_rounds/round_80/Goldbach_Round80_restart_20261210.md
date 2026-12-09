# Round 80 — flat-spectrum reflected-source obstruction and bounded-refresh true-history energy test

Date 2026-12-10. Parent 3a2a5f48bd7b983fb18a9a4c1c731842528414f1. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not metered compute. Preserve all original arithmetic targets, previous stops and R37.3–37.5 frozen restart conditions. Standalone archive; no previous file/index changes. No new actual arithmetic fourth-norm sector or ABS gate closed this round. The two results below diagnose stronger remaining barriers and give a bounded-refresh equivalent test for the original signed energy.

## 80.1 Spectrum — even flat common-source Fourier spectra do not force the original counting fourth norm small

### 1. Unchanged target and precise countermodel scope

Actual original source remains the R32/R41/R42/R55–79 fixed smooth p-independent canonical lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X. Original recovered nonnegative weight nu_H(p)<<1/H, with positive lower bound comparable to 1/H on a fixed positive-length subinterval of its modulus window (R42/R68); no prime renormalization. Actual c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), r!=0; Z=sum c_pr(N/X)e(Nr/p). Q/P4 separate, historical SOURCE and final positivity and external inputs OPEN. Read R79 directly; all earlier paid actual subsets remain paid within their own hypotheses.

R68 used a periodic shifted quadratic-character source with coherent spectral comb. R69–72 supplied genuine one-character and joint-comb anti-concentration for actual Lambda mu. Here test whether a proof based solely on strong single-source uniform Fourier control, zero global mean, and single-comb norm bounds can rule out coherence. It cannot. The following is a synthetic COMMON physical source, not the actual Lambda mu factorization. It does not have six-factor labels, and no claim is made that it satisfies the actual R78 small-modular-factor-ratio mask, or that it refutes the original arithmetic goal. No new actual sector is being paid.

### 2. Construct real, balanced, flat-spectrum common sources

Let L=log X, c=floor(3X/4), N0=2c, M=floor(X/40). For independent equiprobable Rademacher signs eps_j (0<=j<M) set
    a(c+2j)=sqrt(L) eps_j,
    a(c+2j+1)=-sqrt(L) eps_j,
    b(m)=a(N0-m),
and zero elsewhere. Both sequences have positive support O(X), real coefficients of size sqrt(L), zero total sum EXACTLY, and squared coefficient norm 2ML. They are independent of p and t. The normalization 1/t in the original consumer is retained; no derivative of a or b is introduced. They satisfy generic divisor-envelope bounds X^eps (not a literal arithmetic divisor-factor identity).

The random Fourier polynomial is
    U_a(theta)=sqrt(L) e(-c theta)(1-e(-theta))
                              sum_(0<=j<M) eps_j e(-2j theta).
For a fixed theta, the real and imaginary parts are sums of independent mean-zero bounded random variables of total squared bounds O(X L). The elementary Rademacher exponential-moment bound follows from cosh v<=exp(v²/2) and Markov's inequality. Thus
    Pr{|U_a(theta)|>C_A sqrt(X)L} <= O(X^-A)
for any fixed A by choosing C_A sufficiently large. On a grid of mesh <=X^-3, union bound yields failure probability O(X^-A+3). The deterministic derivative cap is O(X² sqrt(L)) by differentiating the polynomial, so the same sup estimate up to an absolute additive negligible error holds on the entire torus. Choose constants so the exceptional probability is O(X^-8). Consequently with probability 1-O(X^-8),
    sup_theta |U_a(theta)| << sqrt(X)L,           (80.1.1)
and the same bound for U_b by the exact reflection identity. The same argument works for a fixed number of derivatives with respect to bounded slow additive shifts u/X, since each derivative inserts bounded powers of m/X; use a grid in theta and bounded u or just absorb theta shift, and apply the bound to each polynomial with inserted (m/X)^j. This can be simultaneously enforced by a finite union bound. For any fixed finite derivative orders, constants may depend on those orders. All t derivatives of the sequences are zero.

This is an elementary Salem–Zygmund-type construction (literature search returned Salem–Zygmund inequality for locally sub-Gaussian random variables, random trigonometric polynomials, and random circulant matrices, https://link.springer.com/article/10.1007/s40590-022-00437-4, and Aspects of the Kahane–Salem–Zygmund inequalities in Banach spaces, https://doi.org/10.1007/s13398-022-01369-4). Only search summaries consulted; the proof above uses the elementary exponential moment and grid, not an imported random-polynomial theorem.

### 3. The true normalization still permits a coherent point at one even N

Reflection is exact:
    U_b(theta)=e(-N0 theta)conj(U_a(theta)).
Therefore the diagnostic output using the ORIGINAL prime weights is
    Z_ab(N0)=sum_p nu_H(p)/(N0 p) sum_(r!=0)|U_a(r/p)|² >=0.
For every odd prime p in the actual modulus interval, independence gives E|U_a(r/p)|²=ML |1-e(-r/p)|², since cross terms vanish. By exact complete finite orthogonality, sum_(r!=0)|1-e(-r/p)|²=2p. Thus
    E Z_ab(N0)=(2ML/N0)sum_p nu_H(p) >> 1,
by prime number theorem and the positive weight subinterval (sum nu_H >>1/L). The deterministic trivial bound is O(X L) (or O(X) using the prime density); thus the exceptional event of probability O(X^-8) contributes o(1) to this expectation. The good event where (80.1.1) holds still carries expectation bounded below by a positive constant. Consequently there exists a choice of the real signs with BOTH (80.1.1) and Z_ab(N0)>>1. This is an existence proof for each sufficiently large X, not a claim of one fixed infinite sequence or an estimate from the finite tests.

It follows
    sum_(X<=N<=2X)|Z_ab(N)|⁴ >>1.                (80.1.2)
The phase cancellation at N0 is exact for every original row. It is due to the two-source reflection correlation, not a large individual Fourier spike or a nonzero global mean.

### 4. Stronger scalar and comb bounds are compatible with the obstruction

Under (80.1.1) the diagnostic row coefficient and its first slow derivative satisfy
    |c_pr|+|c'_pr| << H^-2 L².
There are O(H²) rows. Consequently
    sum_pr (|c_pr|²+|c'_pr|²) << H^-2 L^4 = X^-13/10 L^4,
    sum_pr |c_pr| << L².
The one-source global additive energy is O(H² X L²) by the sup bound. These are stronger power bounds than the R62 scalar gates. The first derivative here includes only the actual 1/t factor.

For ANY auxiliary reduced denominator q~H and fixed C/X tooth radius, define the nonzero comb selector exactly as in R70–72 (for composite q use its reduced numerators, and for q=p include its actual coincident centers). Each tooth has O(H²/X) original rows by spacing and there are at most q teeth. Thus |S_q|<<q H²/X, giving
    sup_N |Z_Sq(N)| << (q/X)L²,
    sum_N |Z_Sq(N)|² << (q/X)L^4,
    sum_N |Z_Sq(N)|⁴ << (q/X)^3 L^8.
The second uses the original additive large sieve (H² spacing cost) and slow bridge on the actual selected row coefficients; the first uses their absolute sum. These bounds are uniform for fixed q~H and arbitrary fixed row subsets therein. Hence every such comb, not merely density one, has fourth norm o(1). For q smaller the same count works if q/p centers are reduced and teeth count is <=q; the conclusion is not obtained by summing an unbounded collection of comb norms.

In particular the R75/76 finite union of paid auxiliary families is negligible also for this synthetic model: all their q<=O(X^.39), total possible teeth O(X^.78), row count O(X^1.08). With the flat cap, the union output sup and squared counting norm are respectively O(X^-.22 L²) and O(X^-.22 L^4), so its fourth moment is O(X^-.66 L^8). R77 large physical gcd deletion also applies to this model by the same generic coefficient envelope argument; its intersection with these teeth is paid by the R77 generic tooth-energy estimate. No claim that the R78 factor selector is defined on these synthetic inputs. The R79 centered zero projection argument can be applied to the common synthetic source before any undefined factor mask, but no claim of a counterexample satisfying all real arithmetic constraints. The purpose is to rule out a broad class of generic spectral-envelope deductions, not to repeat a proof about the actual source.

For the R67 minor-arc diagnostic gate: total integral |U_a|^4 >= (integral |U_a|²)^2=(2ML)^2>>X² L² by Parseval and Cauchy. R67 major arcs (denominators <=X^1/4, width X^-19/20) have total Lebesgue measure O(X^-9/20), so their |U_a|^4 integral is O(X^(2-9/20)L^4)=o(X²L²) by the flat cap. The minor energy of G=U_a U_b/t thus satisfies B_X>>X² L², still too large for the R67 sufficient B_X=o(X² sqrt(L)). This is a synthetic diagnostic lower bound only.

### 5. What was and was not achieved

R68 required a structured auxiliary character comb to create its obstruction. R80 shows it can persist with uniformly square-root-scale spectra, exact zero mean, and all individual large auxiliary combs negligible in counting ell4. Hence the lack of a single comb with large energy does not force real cross-source incoherence. A stronger single-source norm cap alone or a random-phase analogy is not a sufficient theorem. The actual remaining source has Lambda and Mobius factorization; this construction lacks it. No claim that the actual remaining source has a coherent point or that actual full fourth norm is bounded below.

STOP: do not construct further generic reflection countermodels or optimize scalar/comb caps as proxies for the full target. Need a genuine two-source signed arithmetic estimate (or original dense four-distinct correlation / historical SOURCE binding). NEW_ACTUAL_SECTORS_CLOSED=0. No actual asymptotic fourth norm closure this round. The synthetic result is a proved tool-limitation theorem; finite diagnostics are not its proof.

## 80.2 Ratios — equivalent original signed energy test using a true history pair with bounded expected changes

### 1. Original fixed-N source and existing product comparison

Retain R28–29/R36/R53–79 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, original actual fixed-N P_N(m), full small history x, actual v(m)=w_N(N-m)kappa_N(m), U(m)=v(m)mu(B_y(m)), F(x)=E_P[U|x], all selectors, ABS and V^- and signed-energy rate obligations. Zero-probability fibers coordinated by F=0. |F|<=1. R29 exact state TV d_TV(pi,Q)=e_N=o(1) and edge total variation Delta_edge=o(lambda_N) yield D_pi(F)=I_Q(F)+o(lambda_N), uniform for bounded F. Q is the original full product Bernoulli history, active coordinates C with probabilities q_i, lambda=sum_(i in C) q_i->infinity, max_active q_i->0. Nonactive coordinates retained, not averaged out. Read R28 and R29 directly: prior spectral gap, Efron–Stein, low individual influences, transport and independent coupling do not solve the original energy. This round gives a quantitative noise-loss equivalence at a single shrinking refresh probability and an exact true-history pair test. No arithmetic supply or independence is assumed, no new ABS payment.

### 2. Second active-degree moment controlled for every bounded original regression

Let E_i denote conditional expectation over only coordinate i under Q. The positive heat-bath generator L_C=sum_(i in C)(I-E_i) is diagonal on the finite orthonormal product Walsh basis of centered variance-one Bernoulli coordinates. For the Fourier-Walsh coefficient Fhat(S) on full history coordinates, eigenvalue k(S)=|S intersect C|. The original Q edge energy is exactly
    I_Q(F)=<F,L_C F> = sum_S k(S)|Fhat(S)|².
This normalization follows from E_Q Var_i(F)=sum_other Q_other q_i(1-q_i)(F1-F0)²; no factor 2 missing. Nonactive indices may occur in S and do not change k.

Put K(x)=sum_(i in C)x_i. At a point x the generator is a sum of differences F(x)-F(flip_i x) with rates q_i for x_i=0 and 1-q_i for x_i=1. Since |F|<=1,
    |L_C F(x)|<=2(lambda+K(x)).
The original Q product law gives E K=lambda, Var K<=lambda. Hence
    sum_S k(S)²|Fhat(S)|² = ||L_C F||²
                           <=16 lambda²+4 lambda.   (80.2.1)
This holds even if the number of active coordinates is much greater than lambda; no lower bound on their individual Bernoulli atom probabilities, and no Gaussian invariance principle needed. In particular normalized active-degree first moment has a uniformly bounded second moment; the high-degree tail contribution above k>M lambda is O(lambda/M) by k<=k²/(M lambda). Low degree k<=epsilon lambda contributes at most epsilon lambda since ||F||²<=1. These are bounds on the actual bounded regression in the original product comparison, not on an independent arithmetic model.

### 3. Equivalent single-scale noise loss

Draw X~Q. Independently refresh each active coordinate with probability alpha=1/(1+lambda) from its own original Bernoulli law, leaving all nonactive coordinates untouched, and call the new history X'. Both endpoints have Q marginal. The refresh operator P_alpha=product_(i in C)((1-alpha)I+alpha E_i) is diagonal with eigenvalue (1-alpha)^k. Define
    N_Q(F)=(1/2) E[(F(X)-F(X'))²]
          =sum_S [1-(1-alpha)^k(S)] |Fhat(S)|².
For lambda>=1, put x=k/lambda. Then 1-(1-alpha)^k<=alpha k<=x, while for x<=1 it is >=c x and for x>=1 it is >=c, with c=1-exp(-1/2)>0, since -log(1-alpha)=log(1+1/lambda)>=1/(2lambda). Consequently
    N_Q(F)<= I_Q(F)/lambda,
    I_Q(F)/lambda <= C [N_Q(F)+sqrt(N_Q(F))].       (80.2.2)
For the second inequality, sum x<=1 directly by the lower bound c x; for x>1 Cauchy bounds the first moment by the square root of the second moment (<=20 from 80.2.1) times the square root of the spectral mass there (<=N_Q/c). This is the missing uniform-integrability direction; simply using a fixed-time noise loss without degree control would not give it. Hence by R29,
    D_pi(F)=o(lambda) iff N_Q(F)=o(1).
This is an EQUIVALENT original energy test, not a stronger full distribution coupling or a proof of smallness.

### 4. Exact lift to actual histories and actual reflected-prime integers

Use a maximal coupling from Q to pi separately at each endpoint, conditional on that endpoint, to produce (Y,Y') with both marginals exactly pi. One may construct the maximal coupling by matching the minimum of the two finite history masses at each state and then coupling the disjoint leftover masses. Conditional endpoint coupling preserves original marginals. Union bound gives Pr{(Y,Y')!=(X,X')}<=2e_N. For the bounded contrast cost,
    |(1/2) E[(F(Y)-F(Y'))²]-N_Q(F)|<=4e_N=o(1).
Here F is the original regression even on the product side, not a redefined prime-free function.

Conditional on Y,Y', sample m1,m2 independently from the actual P_N given Y, and m1',m2' independently from actual P_N given Y', all four conditionally independent. These samples always retain the fixed N true reflected prime, squarefree coprime support and original w,kappa,chi. Exact conditioning gives
    C_N=(1/2)E[(U(m1)-U(m1'))(U(m2)-U(m2'))]
       =(1/2)E[(F(Y)-F(Y'))²]>=0.
Thus
    D_pi(F)=o(lambda) iff C_N=o(1).                (80.2.3)
Do NOT replace this two-replica product with E[(U(m1)-U(m1'))²]/2; that quantity includes conditional variances and need not be small even when the original regression is zero. Original arithmetic correlations remain in each conditional sample, and the artificial refresh operates only on histories, not on the actual m or prime.

The product-history number of changed active coordinates J=|X triangle X'| is a sum of independent Bernoulli variables of probabilities p_i=2alpha q_i(1-q_i). Thus E J=2alpha sum q_i(1-q_i)->2 and max p_i->0. Its generating function product prod_i(1+p_i(z-1)) tends to exp(2(z-1)) (for fixed bounded z, sum p_i²=o(1)); equivalently J converges in distribution to Poisson(2), or just use its elementary Markov bound Pr(J>M)<=2/M. On the matching event, Y,Y' differ in exactly those J active coordinates and have identical nonactive history. Mismatch costs O(e_N) in the bounded contrast. Consequently to prove C_N=o(1) it suffices to prove the actual two-replica signed expectation restricted to at most M changed active coordinates is o_M(1) for each fixed M, then let M->infinity (the omitted bounded cost O(1/M)+o(1)). J=0 gives zero conditional contrast on matched histories; no extra independence of the true primes is inferred. This provides a precise finite-change arithmetic test, possibly useful for genuine dilation estimates. It does not replace the original one-edge target by a proof that nearby histories automatically have nearly equal regression.

The reference to noise semigroups is a cross-domain transfer from Boolean Fourier analysis; equations above prove the necessary generator and spectral identities directly for this finite biased product. Checked shifted-prime parity literature: Lichtman–Teravainen, Averages of the Mobius function on shifted primes, https://arxiv.org/abs/2009.08969 (abstract states shifted-prime cancellation conjecture and averaged results). Search also returned recent binary Chowla claim (https://arcxiv.org/abs/2611.28392, secondary mirror; not independently validated or used). No such result was verified for the fixed growing N and original four conditioned observations. R79 necessary parity-resolved UNSELECTED supply, original V^-, ABS and signed arithmetic all OPEN; this noise test concerns the SELECTED regression only. No further abstract noise/degree/transport refinements unless actual finite-change signed arithmetic is supplied. NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: original actual weighted return lower bound or source lower and singleton upper with original losses, or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

376 finite reflected-source Fourier identities (maximum normalized complex discrepancy 5.56447476678772e-13); 72 active-degree generator/Walsh identities (max absolute error 2.6645352591003757e-15); 72 noise-loss spectral identities (max absolute error 2.886579864025407e-15); 72 expected-change identities. Total 592 finite checks. These test supporting identities with surrogate signs, finite product probabilities and bounded arbitrary test functions, not actual original asymptotic arithmetic or the existence of the asymptotic sign family (proved separately above). Reproduce in Node:

    let reflection=0,maxRefErr=0,walsh=0,maxWalshErr=0,noise=0,maxNoiseErr=0,rate=0;
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    for(const X of [400,800,1600])for(let seed=1;seed<=8;seed++){
      let M=Math.floor(X/40),c=Math.floor(3*X/4),L=Math.log(X),a=[],z=seed;
      for(let j=0;j<M;j++){z=(1664525*z+1013904223)>>>0;let s=(z>>>31)?1:-1;a.push(s*Math.sqrt(L),-s*Math.sqrt(L));}
      let H=Math.floor(X**.65);
      for(let p=H;p<=2*H;p++)if(prime(p)){
        let A=Array(p).fill(0),B=Array(p).fill(0);
        for(let j=0;j<a.length;j++){A[(c+j)%p]+=a[j];B[((c-j)%p+p)%p]+=a[j];}
        let lhs=0,rhs=0,im=0;
        for(let r=1;r<p;r++){
          let u=0,v=0,x=0,y=0;
          for(let j=0;j<p;j++){let th=-2*Math.PI*r*j/p;u+=A[j]*Math.cos(th);v+=A[j]*Math.sin(th);x+=B[j]*Math.cos(th);y+=B[j]*Math.sin(th);}
          let t=2*Math.PI*2*c*r/p,rr=u*x-v*y,ii=u*y+v*x;
          lhs+=rr*Math.cos(t)-ii*Math.sin(t);im+=rr*Math.sin(t)+ii*Math.cos(t);rhs+=u*u+v*v;
        }
        let err=(Math.abs(lhs-rhs)+Math.abs(im))/Math.max(1,rhs);maxRefErr=Math.max(maxRefErr,err);if(err>1e-8)throw Error("reflection");reflection++;
      }
    }
    for(let n=2;n<=7;n++)for(let seed=0;seed<12;seed++){
      let q=Array.from({length:n},(_,i)=>.05+((i*7+seed*3)%20)/40),active=n-1,lam=q.slice(0,active).reduce((a,b)=>a+b,0),alpha=1/(1+lam),size=1<<n,P=[],F=[],G=[];
      for(let x=0;x<size;x++){let p=1;for(let i=0;i<n;i++)p*=x>>i&1?q[i]:1-q[i];P[x]=p;F[x]=((x*17+seed*13)%29-14)/14;}
      let E=0,D=0;
      for(let x=0;x<size;x++){let g=0;for(let i=0;i<active;i++){let f=x>>i&1?1-q[i]:q[i];g+=f*(F[x]-F[x^(1<<i)]);D+=.5*P[x]*f*(F[x]-F[x^(1<<i)])**2;}G[x]=g;E+=P[x]*g*g;}
      let d2=0,e2=0,n2=0;
      for(let s=0;s<size;s++){let h=0,k=0;for(let i=0;i<active;i++)k+=s>>i&1;for(let x=0;x<size;x++){let t=1;for(let i=0;i<n;i++)if(s>>i&1)t*=((x>>i&1)-q[i])/Math.sqrt(q[i]*(1-q[i]));h+=P[x]*F[x]*t;}d2+=k*h*h;e2+=k*k*h*h;n2+=(1-(1-alpha)**k)*h*h;}
      let err=Math.max(Math.abs(D-d2),Math.abs(E-e2));maxWalshErr=Math.max(maxWalshErr,err);if(err>1e-9||E>16*lam**2+4*lam+1e-9)throw Error("Walsh");walsh++;
      let n1=0,flips=0;
      for(let x=0;x<size;x++)for(let y=0;y<size;y++){if((x>>active)!==(y>>active))continue;let p=P[x],k=0;for(let i=0;i<active;i++){let xi=x>>i&1,yi=y>>i&1;p*=(xi===yi?1-alpha:0)+alpha*(yi?q[i]:1-q[i]);k+=xi!==yi;}n1+=.5*p*(F[x]-F[y])**2;flips+=p*k;}
      let er=Math.abs(n1-n2);maxNoiseErr=Math.max(maxNoiseErr,er);if(er>1e-9)throw Error("noise");noise++;let f=2*alpha*q.slice(0,active).reduce((s,p)=>s+p*(1-p),0);if(Math.abs(f-flips)>1e-9)throw Error("rate");rate++;
    }
    console.log({reflection,maxRefErr,walsh,maxWalshErr,noise,maxNoiseErr,rate});

The attempted R23 archive path returned 404 and the index lookup did not identify an entry; no results from R23 admitted or relied on in this round. R79, R36, R28, R29 and R49 records read directly. No full external PDF analyzed, independent recertification, Lean or mathematical/peer review. R81 entry: actual joint arithmetic rather than any further generic norm countermodel, and true finite-change signed correlation or actual ABS/lower-deficit supply. Strong Goldbach NOT_PROVED.
