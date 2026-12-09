# Round 88 — exact row-preserving filter and polynomial shift-packet fourth norm; actual unselected rough-cofactor supply

Date 2026-12-10. Parent 4056648a54ec4d4a9154fa2bb1af10d56757bf2b. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis, not metered compute. Original targets and R37.3–37.5 frozen restart conditions retained. Standalone report; previous records/index untouched. No full original fourth norm, ABS, V^- or signed-energy closure.

## 88.1 Spectrum: count fourth norm of polynomial-size packets of genuine prime shifts in an EXACT equivalent filtered representation

Keep R32/R41/R42/R55–87 complete canonical common physical source
lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i~B=X^27/40, H=X^13/20, t=N/X.
U_i(theta;t)=sum lambda_i(m;t)e(-m theta); original nu_H(p)<<1/H without prime renormalization. Original Z=sum_(p~H,r!=0) nu_H(p)/(Xtp) U1(r/p;t)U2(r/p;t)e(Nr/p). Counting ell4 on [X,2X]. Q/P4 separate; historical SOURCE/final positivity/external inputs OPEN. R87 read directly. This result requires only the bounded original weights, not their smooth extension. No new hard six-factor mask or reapplication of Q.

1. Exact row-preserving filter. Let V=floor(K), B0=floor(B). On the torus remove neighborhoods of all reduced a/v, 1<=v<=V, of radius 1/(v B0); use fixed smooth bump cutoffs equal to one inside that radius and zero outside 2/(v B0). These supports are disjoint eventually: distance of distinct reduced centers >=1/(vw), and sum of widths times vw <=2(v+w)/B0=o(1). Define J_X=1-sum of these bumps, a real smooth periodic function in [0,1]. It vanishes at 0. For original primitive r/p, p~H>V, distance from every center >=1/(pv)>2/(vB0) for large X. Hence J_X(r/p)=1 exactly (also valid for primitive composite moduli comparable to H). Define G_X(theta;t)=J_X(theta) U1(theta;t)U2(theta;t), and D_F(j;t)=integral G_X(theta;t)e(j theta)dtheta. This is a filter of the complete physical Fourier product, NOT a deletion of original factor tuples, and it changes individual physical shift values.

Poisson summation in smooth k gives inherited R82 cap |U_i|+|partial_t U_i| << L K sum_(D0<=C B)(1+K||D0 theta||)^(-A), A>1, D0=dn. If J_X(theta)!=0, Dirichlet approximation with denominator <=B0 gives reduced a/v, |theta-a/v|<=1/(v B0). It must have v>V. Thus v~at least K and v<=B0. On each consecutive v-integer block of D0, at most O(1) points D0 theta lie in any circular interval of length 1/v: the corresponding rational progression is a permutation of the v-point grid, and its perturbation over that block is <=1/v after subtracting a common shift. Integral comparison gives O(1+v/K) per block in the Poisson sum. Total <=C (1+B/v)(1+v/K), giving |U_i|+|partial_t U_i|<<B L. R87 divisor-envelope Parseval gives integral |U1 U2| and first t derivative absolute integral << X L^c for fixed c. Hence
    ||G_X||_infty + ||partial_t G_X||_infty << X^(27/20) L²,
    ||G_X||_1 + ||partial_t G_X||_1 << X L^c,
    ||G_X||_4 + ||partial_t G_X||_4 << X^(101/80) L^O(1).
The last inequality is elementary interpolation of the first two. No random phase assumed.

2. Exact full shift representation. By smooth Fourier series periodization,
    sum_(l integer) D_F(N+l p;t) = (1/p)sum_(r mod p) G_X(r/p;t)e(Nr/p).
The r=0 term is zero and other terms unchanged. Therefore Z(N)=N^-1 sum_p nu_H(p) sum_l D_F(N+l p;N/X) EXACTLY. Although D_F does not have compact support, for fixed derivative order a the disjoint bumps give ||partial_theta^a J_X||_infty<<_a X^a, because vB0<=O(X); derivatives of U are bounded by O_a(X^(a+1)) via the original absolute coefficient sum and support. Thus |D_F(j;t)|<<_a X²(X/|j|)^a for j!=0 (and the same for first t derivative). For any fixed 0<eta<3/10, the terms |l|>X^(7/20+eta) give O_D(X^-D) uniformly in N by taking a sufficiently large fixed integer. This also pays the counting fourth norm of that tail. In particular the filtered representation is an exact replacement of the original aggregate, up to an explicitly negligible tail, not an uncontrolled approximation of prime samples. The l=0 term has not been paid.

3. Actual nonzero multiplier packets. Let Lset be any fixed set of J distinct nonzero signed integers with |l|<=X^(7/20+eta). Allow coefficients beta_l of absolute value <=1, independent of N,t,p. Define P_L(theta)=sum_l beta_l sum_p nu_H(p)e(l p theta). Since |l|<min p for large X, all signed products l p are distinct across (l,p): if p differs then p divides l' which is impossible. Parseval gives ||P_L||_2²=sum_l |beta_l|² sum_p |nu_H(p)|²<<J/H. No prime approximation or independence. For fixed t,
    Z_L(N;t)=1/N sum_l beta_l sum_p nu_H(p)D_F(N+l p;t)
            =1/N integral G_X(theta;t) P_L(theta)e(N theta)dtheta.
Hausdorff–Young for normalized Haar torus and counting integer Fourier coefficients, with exponent 4/3 and dual 4, and Holder (1/(4/3)=1/4+1/2), gives
    ||Z_L(.;t)||_ell4([X,2X]) <= X^-1 ||G_X P_L||_(4/3)
         << X^(-1/16) sqrt(J) L^O(1).
The same holds for partial_t Z_L. The slow parameter t=N/X is handled by writing Z_L(N;N/X)=Z_L(N;1)+integral_1^2 1_(N>=Xs) partial_s Z_L(N;s)ds and applying integral Minkowski in ell4. Hence
    sum_N |Z_L(N;N/X)|^4 <<_eps X^(-1/4+eps) J². (88.1)
For J<=X^1/10 this is O_eps(X^(-1/20+eps))=o(1). This is a polynomial-cardinality packet norm, not a mere optimization of R87 polylogarithmic pointwise shift thresholds. The filter preserves all original rows but the individual D_F shifts differ from R87 D. The new paid packets are only in this EXACT equivalent representation. No claims of simultaneous deletion of all packets, l=0, or independence. Full J~X^7/20 would give a fourth-norm upper bound X^9/80 (up to logs), not small. For the tail-truncated J~X^(7/20+eta) add eta/2 to this exponent. Need new signed arithmetic of the full packet or stronger actual product spectral norm, and pay l=0 or use original dense consumer. STOP further packet-size/filter-threshold tuning. NEW_FILTERED_PACKET_COUNTING_NORM=1; NEW_FULL_ORIGINAL_FOURTH_NORM_CLOSED=0.

External classical Hausdorff–Young inequality: https://encyclopediaofmath.org/wiki/Hausdorff-Young_inequalities (web result); alternatively derive by interpolation between Fourier L1->ell infinity and Plancherel. Cross-domain idea: exact frequency-preserving notch filter plus Lp operator interpolation; the square-root gain follows from actual unique prime products, not signal-model independence. No full PDF analyzed.

## 88.2 Ratios: actual unselected rough cofactor supply below the square-root distribution level

Keep original fixed even N; R36 directly read, R28–29/R53–87 original Omega_N, omega_m=log(N-m) f_delta(m), Z_N, A_c, B_c, A_c^kappa, D<=N^2/3, J_c,rho_c,w,chi, histories, original ABS,V^-,T4^sep,D_pi(F) targets and stronger rates. L=log N,t=16 log L,delta=t/L,v=4 log t,y=exp(v/delta),u=L/log y. This is a separate ACTUAL unselected positive supply estimate on a specified subset, not a modification of original selected regression or any of its masks. It does not assert cancellation for mu(b), nor make any arbitrary w/chi lower-bound assumption.

Use squarefree A composed of primes <=y, (A,N)=1, A<=N^1/20, distinct primes r,q>y, r>=N^eps for fixed eps>0, q>=alpha N^1/3, (rq,N)=1, C=A r q<=N^9/20. Retain true b rough, squarefree, coprime to C N, b>=N^eps, original c=A r b in (1,D], and alpha N<=C b<=beta N with P=N-Cb true prime. All such tuples are in original unselected A_c, with r a marked divisor of core. For each (A,r,q) let I_C denote the real interval of P values imposed by these inequalities, including b>=N^eps and c<=D, with endpoint conventions exact for counting integers. It is contained in [alpha N,beta N] since alpha+beta=1, and may be empty. Allow arbitrary subfamily of labels. Each integer C has at most two ordered label representations (complete small part A uniquely determined; distinct r,q>y). I_C may depend on the ordering, so sums below are over label tuples, not just distinct C.

Define actual unselected supply
    T_C=sum_(b valid,P=N-Cb prime) log P f_delta(Cb).
Define g_C(p)=0 for p|N, 1/p for p|C (then p not dividing N), and 1/(p-1) otherwise; use only primes p<=y. Put V_C(y)=prod_(p<=y)(1-g_C(p)),
    M_C=f_delta(C) |I_C| V_C(y)/phi(C).
Then for every fixed K0>0,
    sum_labels |T_C-M_C| <= o(1) sum_labels M_C + O_(K0,eps)(N L^-K0). (88.2)
All estimates uniform in original D and subfamilies. This is actual single-reflected-prime supply, not a joint covariance asymptotic.

Proof: For p|N, p cannot divide b when P~N prime and p<=y; otherwise P divisible by p. For squarefree d composed of primes <=y not dividing N, the condition d|b on P=N-Cb is exactly P=N mod Cd, a reduced residue because (Cd,N)=1. The local ratio phi(C)/phi(Cd)=prod_(p|d)g_C(p) follows directly from the totient formula including primes dividing C. The local sieve dimension is uniformly at most one: g_C(p)<=1/(p-1) for odd p, g_C(2)=0 since N even, and Mertens bounds the product ratio over any prime interval by O(log z/log w). In particular V_C(y)>0.

Take sieve level D_s=N^1/40, so Cd<=N^19/40 below the classical BV level, and s=log D_s/log y=u/40->infinity. The dimension-one fundamental lemma with upper/lower coefficients bounded by 1 gives the sifted prime-log weighted count in I_C as |I_C|V_C(y)/phi(C) plus an absolute error bounded by o(1) times that main term plus sum_(d<=D_s) O(E(Cd)), where E(k)=max_(a,k)=1 max_(z<=N)|theta(z;k,a)-z/phi(k)|, theta is the TRUE prime log sum. Use endpoint differences, which cost at most 2E(k) and harmless endpoint convention O(log N), or define the intervals half-open and absorb the O(N^9/20 L) sum of endpoint errors after sifting. More precisely for an endpoint change on a sieve remainder use inclusive or exclusive theta maxima, each differs by at most log N; even all C,d pairs cost O(N^19/40 L). BV is uniform over reduced residue classes (therefore a=N is allowed) and endpoints. Each k=Cd appears at most 2 tau(k) times by the unique C representations; hence sum errors << sum_(k<=N^19/40) tau(k) E(k). Weighted BV follows from Cauchy: unweighted sum E<<_A N L^-A, and E(k)<<N L²/k from the positive residue count and phi lower bound, so sum tau(k)^2 E(k)<< N L^O(1) using the standard divisor harmonic estimate tau²<=tau_4. Therefore weighted error <<_K0 N L^-K0. No assumption of pointwise BV for every C.

Now restore squarefree b and coprimality to C N. On rough b, square divisors of primes p>y cost at most sum_(p>y) floor(N/(C p²))<<N/(Cy) candidates per label; exclude b divisible by r or q at cost <<N/C(1/r+1/q) <=O(N/(Cy)). Coprimality to N follows automatically: if a prime divisor p of N divides b, then P=p; since b<=beta N/C and C>=N^(1/3+eps) up to constants, this is impossible for P>=alpha N. All removed candidates weigh at most L. Sum over C using multiplicity <=2 and harmonic sum O(L), giving O(N L²/y)=O_K0(N L^-K0). On retained rough b, 1-f_delta(b)<= (L/log y)y^-delta=u t^-4=o(1). By multiplicativity on restored support, T_C equals f_delta(C) times the corrected prime-log count with relative error o(1); f_delta(C)<=1 allows summing all absolute errors. This proves (88.2).

Inputs: ordinary endpoint Bombieri–Vinogradov theorem, see https://openmaths.org/courses/NT-DIRL/NT-DIRL-15.html and https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/tlm3.12030 (search results); sieve fundamental lemma, Tao Notes 4 Lemma 17 https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/comment-page-1/ (search result). Both classical unconditional inputs; not independently re-proved. No PDF analyzed.

Concrete nonvacuous supply: IF original D>=beta N^13/20, fix eps<1/50, use A<=N^1/100, r in [N^1/50,N^3/100], q in [N^7/20,N^9/25], all coprime to N, A squarefree with prime factors in [exp(1/delta),y]. Then C<=N^(.01+.03+.36)=N^.40, b~N/C>=N^.60, c=m/q<=beta N^.65, so I_C=[alpha N,beta N]. No modification of D if it is smaller; this particular lower bound is not claimed then. Uniform V_C(y)>> (N/phi(N))/log y: compare with product over odd p<=y of (1-1/(p-1)), which is comparable to 1/log y by Mertens, and remove factors for p|N; factors p|C only increase the product. Primes p|N exceeding y contribute 1+o(1) to N/phi(N). The factor 2 for p=2 is absorbed in a constant. The reciprocal-prime sums in the r,q polynomial ranges are bounded below by positive constants by prime Mertens, excluding divisors of N costs o(1), and f_delta(r),f_delta(q)=1-o(1). The A Euler product over exp(1/delta)<=p<=y,p not dividing N satisfies
    prod (1+ f_delta(p)/(p-1)) >> delta log y = v.
Indeed sum 1/p=log v+O(1), sum p^-delta/p=O(1) by partial summation, and removal of p|N costs o(1) since # such primes <=delta L and min prime exp(1/delta). Under the positive finite product expansion the mean log A is O(log y)=o(L) by Chebyshev partial summation, so the restriction A<=N^1/100 retains 1-o(1) of this product. Consequently sum_labels M_C >> (N/phi(N)) N v/log y = (N/phi(N)) delta N. The absolute error in (88.2) is negligible versus this lower bound. Thus the same lower bound holds for actual unselected tuple supply. Even if weighted by log q/log m and log r/log(rb), both ratios are bounded below by fixed positive constants on this chosen subset, so the lower order persists without artificial label multiplicity amplification. These weights partition at most unit mass across valid labels per m. This is a genuine aggregate positive supply estimate on a region of the original domain, conditional only on its cutoff including that region. It is NOT a lower bound for selected A_c^kappa, either parity class separately, or original B_c for each core. No claims about a lower bound when original masks w,chi vanish.

Remaining obstruction: classical sieve is nonnegative and does not control mu(b) sign. (88.2) cannot pay the R86/R87 conditional covariance (two prime forms in common b, original selectors) or the original lower deficit across c. Need new actual parity-resolved or signed input. No generic reference/overlap optimization. NEW_ACTUAL_UNSELECTED_AGGREGATE_SUPPLY=1; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0. No stronger original rate implied.

## Frozen routes unchanged
37.3 conductor: FROZEN_NO_ADMITTED_RESTART; original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or strict o(x) consumer with all costs.
37.4 P5/P7: FROZEN_NO_ADMITTED_RESTART; actual weighted return lower bound or source lower and singleton upper with original losses, or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph: FROZEN_NO_ADMITTED_RESTART; direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited unchanged. R88.2 unselected aggregate does not meet these restart conditions. Cancelled old 37–50 not inherited.

## Executed finite checks
4550 unique signed prime products, 4165 local totient and AP divisibility checks, 463964 row-preservation distance checks, total 472679; passed. These are supporting finite identities, not asymptotic verification. Reproduce in Node:
    let products=0,ap=0,filter=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true};
    const phi=n=>{let z=0;for(let a=1;a<=n;a++)if(gcd(a,n)===1)z++;return z};
    for(let H of [30,50,80,120]){
      let seen=new Set();
      for(let p=H;p<=2*H;p++)if(prime(p))for(let l=-Math.floor(H/2);l<=Math.floor(H/2);l++)if(l){
        let k=l*p;if(seen.has(k))throw Error("collision");seen.add(k);products++;
      }
    }
    for(let N=100;N<=500;N+=4)for(let C=1;C<=30;C++)if(gcd(C,N)===1)for(let p of [2,3,5,7,11]){
      if(N%p===0)continue;let x=phi(C),y=phi(C*p);
      if(y!==(C%p===0?p:p-1)*x)throw Error("density");
      for(let b=1;b<=20;b++)if(((N-C*b-N)%(C*p)===0)!==(b%p===0))throw Error("AP");ap++;
    }
    for(let B of [100,250,500])for(let p=10;p<=Math.floor(B/3);p++)if(prime(p))
      for(let r=1;r<p;r++)for(let v=1;v<=Math.floor(Math.sqrt(B));v++){
        if(v>=p)continue;for(let a=0;a<v;a++)if(gcd(a,v)===1){
          let d=Math.abs(r*v-a*p);d=Math.min(d,p*v-d);if(d*B<2*p)throw Error("filter");filter++;
        }
      }
    console.log({uniqueSignedProducts:products,localDensityChecks:ap,filterPreservationChecks:filter});

No independent recertification of inherited estimates, Lean or peer review. R89 entry: actual full long-shift aggregate or exact-coincidence counting norm, and actual parity-resolved fixed-N supply or original ABS/signed regression. Strong Goldbach NOT_PROVED.
