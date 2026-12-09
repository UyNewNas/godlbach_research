# Round 69 — actual shifted-character anti-concentration and direct signed-energy coprime reduction

Date 2026-12-10. Parent c83b4bd827b5b7c9fd42ca8df1e554520a8f8175. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not measured compute. All original targets, R45–68 stops and R37.3–37.5 frozen restart conditions retained. Standalone restart archive; no prior file or index modification.

## 69.1 Spectrum — actual shifted-character correlations of the original triple product

### 1. Original source and domain

Retain R32/R41/R42/R55–68 fixed complete p-independent canonical physical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40,M_i~X^1/2,K_i~X^13/40,p~H=X^13/20,t=N/X.
Here chi_i is the fixed smooth k cutoff, distinct from a Dirichlet character denoted chi below. Original nu_H(p)<<1/H, no prime renormalization, c_pr=nu_H(p) U_1(r;t)U_2(r;t)/(Xtp) for r!=0, Z(N)=sum c_pr(N/X)e(Nr/p). Q/P4 separate, historical SOURCE/final positivity and external inputs OPEN. No change to the target full counting fourth norm. R68 synthetic countermodel motivates the actual estimate below, but is not an actual Lambda mu source. R57 Mellin separation and R54 character identities read directly.

For ANY auxiliary odd prime q~H, any nonprincipal multiplicative character chi mod q (extended by zero at 0), integer shift c mod q, fixed j>=0 and bounded slow additive frequency |beta|<=C/X, define
    C_i(c,chi;beta,t)=sum_m lambda_i(m;t) chi(m-c)e(beta m).
We prove the following for C_i and each fixed t derivative, uniformly in the stated parameters:
    |partial_t^j C_i(c,chi;beta,t)| <<_{j,C} X^73/80   if c!=0 mod q,
    |partial_t^j C_i(0,chi;beta,t)| <<_{j,C,eps} X^(307/320+eps).
The estimates are actual signed triple-factor estimates; neither claims arbitrary correlation against all bounded periodic templates. t in [1,2] or any fixed positive compact interval. The fixed beta may be selected per test, not differentiated in t.

### 2. Nonzero shifts: an exact finite-field Gram bound

For nonzero a,b,c mod prime q and nonprincipal chi, the complete Gram kernel is
    sum_{n mod q} chi(an-c) conj(chi(bn-c))
      = q-1 if a=b, and -chi(a/b) otherwise.      (69.1.1)
For distinct a,b, at the pole n=c/b the product is zero. On all other n, the quotient (an-c)/(bn-c) bijects onto F_q excluding a/b (nonzero determinant c(b-a)); chi of that quotient equals the product, including the zero numerator case. Sum of chi on F_q is zero, giving the formula. Thus for arbitrary complex coefficients v_a on any subset of F_q^*,
    sum_n |sum_a v_a chi(an-c)|²
      = q sum_a |v_a|² - |sum_a v_a chi(a)|²
      <= q sum_a |v_a|².                           (69.1.2)
This is exact, not a random-phase approximation. It crucially uses c!=0.

Use the R57 log-scale Fourier/Mellin separation on the ORIGINAL f_i(m/(Xt)) times e(beta m), or its j-th t derivative. For s=log(m/(Xt)), the factor f_i(exp(s))e(beta Xt exp(s)) is smooth of fixed compact support and uniformly bounded derivatives of every fixed order when |beta|X is bounded. For t derivatives apply the derivative to the original f_i before writing the log variable; the resulting finite smooth compact functions have the same property. Their Fourier transforms have uniformly bounded L1 by integration by parts. Each separated term consists of the original d,n,k weights with imaginary-power factors of modulus one, and a unit common multiplier. No t- or q-dependent hard cut inserted.

For fixed actual d and Mellin parameter, apply Cauchy in n, extend the nonnegative squared n sum to all residues mod q (n~M_i<q, no duplicate residue), then (69.1.2) with a=dk mod q. The supported k are positive and <q; d<q and nonzero, so k->dk is injective. The n coefficient has squared norm O(M_i) since |mu(n)|<=1, and the k coefficient squared norm O(K_i). Therefore
    |sum_{n,k} b_n v_k chi(dnk-c)| <= C sqrt(M_i q K_i).
Sum |Lambda(d)rho_i(d/T_i)|<<T_i by Chebyshev, and integrate the uniformly bounded Mellin L1 norm. This gives
    |C_i(c,chi;beta,t)| << T_i sqrt(M_i q K_i)
                        << X^(7/40+(1/2+13/20+13/40)/2)
                        = X^73/80.               (69.1.3)
Same for fixed t derivatives. This uses actual common multiplication structure and actual short supports; no assumed Möbius cancellation and no claim for unknown nonseparable historical masks. The power saving is 7/80 relative to X.

### 3. Zero shift: use the actual smooth k factor and Burgess

The previous Gram bound fails at c=0 because chi(dnk)=chi(d)chi(n)chi(k) is separable and the Gram becomes rank one. Instead fix d,n and sum over the smooth k window. For nonprincipal chi mod prime q, the classical Burgess estimate with r=2 for an interval of length O(K_i) gives
    |sum_{u<k<=u+V} chi(k)| <<_eps K_i^1/2 q^(3/16+eps), V<=C K_i.
This is a valid unconditional theorem for a primitive nonprincipal character modulo a prime. Source checked via the Burgess formula in the journal article On the existence of products of primes in arithmetic progressions, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.12990 (the search excerpt explicitly states general r), and A refinement of the Burgess bound for character sums, https://arxiv.org/abs/1711.10582 (search abstract via https://pith.science/paper/1711.10582). We use only the classical weaker q^eps version. No unverified recent stronger result used.

For fixed d,n the original k weight chi_i(k/K_i) f_i(dnk/(Xt))e(beta dnk), and each fixed t derivative, has bounded supremum and total variation O_{j,C}(1) by smooth fixed windows, dnk~X and |beta|X bounded. Abel summation thus gives the same Burgess bound for the weighted k sum. All original Lambda and mu retained, use |mu|<=1 in final upper bound. Summing over d,n yields
    |C_i(0,chi;beta,t)| <<_eps T_i M_i K_i^1/2 q^(3/16+eps)
       <<_eps X^(27/40+13/80+39/320+eps)
       = X^(307/320+eps).                          (69.1.4)
The saving is 13/320 (with arbitrary small eps loss). No use of RH/GRH or uniform Dirichlet character Möbius estimates.

### 4. Exact Fourier-template interpretation and limit

Write U_i(theta;t)=sum lambda_i(m;t)e(-m theta). By Gauss identity with tau(chi)=sum_{r!=0}chi(r)e(r/q),
    sum_{r!=0} U_i(r/q-beta;t) e(rc/q) chi(r)
       = tau(chi) sum_m lambda_i(m;t)e(beta m) conj(chi(c-m)).
Since conj(chi(c-m))=conj(chi(-1)) conj(chi(m-c)), the right side is a unit multiple of tau(chi) C_i(c,conj(chi);beta,t). Its modulus is bounded by sqrt(q) times (69.1.3) or (69.1.4). Thus the actual Fourier sample vector has quantitatively small correlation against each individual modulated character template, also within common O(1/X) frequency translations. In particular the R68 synthetic sequence sqrt(log X) w(m-c) chi_q(m-c) has shifted quadratic-character correlation of order X sqrt(log X) (triangle-window mass~X, removing multiples q costs O(X/q+1)); the original source cannot have that same near-linear single-template correlation. This conclusion applies even if the shift center is 0 mod q, using (69.1.4).

It does not exclude superpositions of many templates, arbitrary additive peak phase patterns, or a dense fourth moment not detected by any one such projection. The R67 minor-arc integral B_X=o(X² sqrt(log X)) is NOT proved. The R62 repeated-class ledger is unchanged; no new fourth-moment class or signed dense middle term paid. Stop optimizing individual shifted-character exponents as a proxy for the full source. Next actual need: exploit the product structure to bound a joint template energy or signed dense four-distinct term. No claim of a new historical SOURCE binding.

Other actual search lead this turn: Multiplicative functions in short arithmetic progressions, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12546 (search excerpt on large-character-sum frequency), and Character sums in short intervals and the multiplication table modulo a large prime, https://doi.org/10.1007/s00605-005-0351-y. These were not admitted as a joint-template or fourth-energy theorem. The nonzero-shift proof above is self-contained finite-field orthogonality plus inherited Mellin separation. No full PDF analyzed.

## 69.2 Ratios — delete ALL shared rough prime factors from the actual squared signed contrast

### 1. Preserve the actual original direct energy, not the auxiliary transport

Fixed each sufficiently large even N. Retain R28–29/R53–68 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, true P_N, complete small history x, A_x, actual reflected prime and all masks. Original v(m)=w_N(N-m)kappa_N(m) in [0,1], U=v(m)mu(B_y(m)), F(x)=E[U|X=x]. Original signed energy and ABS/T4^sep/V^- unchanged. NEW_PAID_ABS=0. L=log N, delta=t/L, y=exp(v0/delta) as R29, y grows faster than every fixed power of L. Original active edge e=(x0,x1) with A0=A and A1=l0 A. Use ORIGINAL unmarked coarse cofactor b=B_y(m), not R65–68 marked-extraction b. No new requirement of transport or covariance smallness.

For a positive history x write actual conditional positive mass
    P_x(b)=a_x W(b) log(N-A_x b) 1_{all original positive conditions},
    a_x=f_delta(A_x)/(Z_N pi(x)),
    W(b)=mu²(b) f_delta(b) 1_{P^-(b)>y,(b,N)=1}.
Here Z_N pi(x) is original total fiber mass including f_delta(A_x); P_x sums to 1, and support alpha N<=A_x b<=beta N, alpha=8/27,beta=19/27. Write signed mass
    T_x(b)=P_x(b) v(A_x b) mu(b).
Then F(x)=sum_b T_x(b), |T_x(b)|<=P_x(b). All original w,kappa,chi retained. A zero-mass fiber has no positive original edge weight.

Take good states A_x<=N^1/20, pi(x)>=Q_hist(x)/2 (or intersect with R67 relative-good states). R55.2 supplies
    a_x << A_x log y/(delta N)
using the original Q_hist lower bound and Z_N>>delta N. Good-state complement pi mass o(1) by original history TV and the small-A bound. R65 incidence estimate plus R29 edge comparison imply original edge mass touching bad states o(lambda_N). Thus they contribute o(lambda_N) to original D_pi(F), since |F|<=1. This does not require a uniform pointwise relative approximation for all histories.

### 2. Uniform actual rough-divisor mass

Fix a good history x and any prime q>y. On actual support q|b implies b is among positive multiples of q up to beta N/A_x. Drop original prime and other conditions ONLY in this positive upper bound, and use W<=1, log(N-A_x b)<=L. Then
    P_x{b:q|b} <= a_x L floor(beta N/(A_x q))
              << L log y/(delta q).               (69.2.1)
This bound is uniform in q, including q near the largest possible b, and has no +1 cost because the integer count is on [1,beta N/A_x]. No positive lower bound or independence assertion.

For any b on any actual support, all its prime divisors exceed y and b<=N, so #prime divisors <= L/log y. Hence for ANY two good histories x_i,x_j, even distinct,
    sum_{b,b':gcd(b,b')>1} P_xi(b) P_xj(b')
      <= sum_b P_xi(b) sum_{q|b} P_xj{q|b'}
      << L²/(delta y)=o(1).                       (69.2.2)
The summation over q uses only actual prime factors of b. The product P_xi P_xj here is the EXACT product of masses arising in a squared finite sum, not an assumption of independence of real prime endpoints. Same bound holds in absolute value with signed T_xi T_xj and any extra bounded selector. It removes every shared rough prime, not just repeated marked primes, and holds uniformly on good edges.

### 3. Direct consumer and actual arithmetic residual

Let eps_0=-1, eps_1=+1. For every good original edge define
    R_e^cop = sum_{i,j in {0,1}} eps_i eps_j
              sum_{b,b':gcd(b,b')=1} T_xi(b) T_xj(b').
Then exact square expansion and (69.2.2) give
    (F(x1)-F(x0))² = R_e^cop + O(L²/(delta y)).
No nonnegativity asserted for R_e^cop; it is >=-O(L²/(delta y)) by this identity. Summing true original edge weights of total O(lambda_N) and adding the bad-edge cost,
    D_pi(F) = sum_{e good} c_pi(e) R_e^cop + o(lambda_N).   (69.2.3)
This is an EQUIVALENCE for the original signed energy, with an actual disjoint shared-rough-prime cost removed, not merely a sufficient covariance inequality. It does not pay the remaining coprime signed sum. For typical x, b>=alpha N^(19/20)>1 eventually, so the equal-b diagonal is included in the deletion.

For i=j, the coprime residual has gcd(m,m')=A_i; for i!=j, gcd(m,m')=A, because all b,b' prime factors exceed y and the histories have exactly the stated small factors. Distinct actual m imply distinct reflected primes P=N-m, P'=N-m'; even within a history they are distinct in the coprime residual because b,b'>1. The original kappa-selected label primes (q_sel>=m/D>=alpha N^(1/3)>y) belong to the respective rough cofactors, so in the residual the two actual selected label primes are distinct. This applies to EVERY term in original kappa label expansions; no modification to their weights or selectors. It does not imply arithmetic independence of the remaining genuine primes.

Relation to R67: if using its explicit G(x)=(pi/Q_hist)F(x), replace each T_x by (pi/Q_hist)T_x on the relative-good endpoints, which multiplies the absolute costs by <=(1+tau_N)^2. The same argument therefore deletes shared rough primes directly in the good-edge explicit normalized dilation contrast, with o(lambda_N) error after the R67 transfer (using its exact k_l0 coefficient or its l0 approximation with the paid uniform error). The per-fiber denominators need not be separately estimated beyond the already inherited comparison. No double count: this is an alternative direct expansion of the original energy, not an extra disjoint payment in R66/R68 paired covariance or R36 T4. Read R36 §4: it paid overlap of two rough semiprime factors in a DIFFERENT positive B_c² consumer; our current expansion uses arbitrary full rough cofactors, signed U and original adjacent-history weights. No new ABS, B, T4^sep/V^- payment.

The remaining target is genuine fixed-N coprime signed pair correlation with both actual reflected primes, original small histories, original amplitudes and signs. Mere coprimality or standard positive upper sieve does not supply cancellation of the three signed pair classes. Stop optimizing shared-divisor thresholds or treating coprimality as independence; only actual remaining signed correlation/energy or original ABS/deficit bound qualifies as core progress. No new external theorem needed here. The prior R28 uniform-weight obstruction is retained.

## Frozen routes

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

45472 exact quadratic-character Gram identities, 148468 rough-divisor mass checks, 660 exact coprime signed contrast decompositions on small true prime-reflection examples with surrogate integer weights. The latter are not original normalized asymptotic measures; tests verify only finite identities/bounds. Reproduce in Node:

    let gram=0,rough=0,contrast=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const isPrime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    const leg=(n,p)=>{n=((n%p)+p)%p;if(!n)return 0;
      for(let k=1;k<p;k++)if(k*k%p===n)return 1;return -1};
    for(const p of [7,11,13,17,19,23,29])for(let c=1;c<p;c++)
      for(let a=1;a<p;a++)for(let b=1;b<p;b++){
        let s=0;for(let n=0;n<p;n++)s+=leg(a*n-c,p)*leg(b*n-c,p);
        let expected=a===b?p-1:-leg(a,p)*leg(b,p);
        if(s!==expected)throw Error("Gram");gram++;
      }
    const mu=n=>{let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){
      n/=p;s=-s;if(n%p===0)return 0;}return n>1?-s:s};
    for(let N=100;N<=1200;N+=2)for(let A of [1,3,5]){
      let B=[[],[]],y=5,ell=3;
      if(A%ell===0||gcd(A*ell,N)>1)continue;
      for(let i=0;i<2;i++){
        let D=A*(i?ell:1);
        for(let b=1;D*b<=19*N/27;b++){
          if(D*b<8*N/27||!mu(b)||gcd(b,30*N)!==1||!isPrime(N-D*b))continue;
          B[i].push([b,BigInt(1+(b%7)),BigInt(mu(b))]);
        }
        for(let q=7;q<=N;q++)if(isPrime(q)){
          let z=B[i].filter(([b])=>b%q===0).reduce((s,x)=>s+x[1],0n);
          if(z>7n*BigInt(Math.floor(19*N/(27*D*q))))throw Error("rough mass");rough++;
        }
      }
      let F=[0n,0n],cop=0n,shared=0n;
      for(let i=0;i<2;i++)for(const [b,w,s] of B[i])F[i]+=w*s;
      for(let i=0;i<2;i++)for(let j=0;j<2;j++)
        for(const [b,w,s] of B[i])for(const [d,v,t] of B[j]){
          let z=(i===j?1n:-1n)*w*v*s*t;
          if(gcd(b,d)===1)cop+=z;else shared+=z;
        }
      if((F[1]-F[0])**2n!==cop+shared)throw Error("contrast");contrast++;
    }
    console.log({shiftedCharacterGramChecks:gram,roughDivisorMassChecks:rough,signedCoprimeContrastChecks:contrast});

No independent recertification of inherited estimates, Lean or mathematical/peer review. R70 entry: actual joint shifted-character/template energy or dense signed arithmetic, and genuine remaining coprime signed adjacent-fiber correlation. Strong Goldbach NOT_PROVED.
