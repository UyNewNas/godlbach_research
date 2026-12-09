# Round 73 — first accessible prime-denominator sector and mixed core dilation contrast

Date 2026-12-10. Parent 2d36e4690eac6ec5a867a175e904cf99295c7196. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis (not metered compute). All original targets, R45–72 stops and R37.3–37.5 frozen restart conditions unchanged. New standalone archive only.

## 73.1 Spectrum — a whole actual frequency sector at the first accessible smaller prime denominator scale

### Original domain

Keep R32/R41/R42/R55–72 actual complete p-independent canonical smooth lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, original p~H=X^13/20, t=N/X, nu_H(p)<<1/H with no prime renormalization, c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z=sum c_pr(N/X)e(Nr/p). U_i(theta;t)=sum lambda_i(m;t)e(-m theta). Original unprojected counting fourth norm, Q/P4 separate, historical SOURCE, final negativity and external inputs OPEN. Inherited R62 full-source row and energy bounds, R70–72 slow-parameter bridges unchanged.

R72's scalar reconstruction stop is retained. Instead of claiming coverage from q~H combs, investigate a genuinely different actual sector: let Q=X/H=X^7/20, take auxiliary primes q in [Q,2Q], and select all original rows within C/X of any nonzero s/q, with fixed sufficiently large C (e.g. C>1/a where p>=aH). Since p>>q, reduced fractions differ and their circular distance is at least 1/(pq); no such rows for q=o(X/H) at fixed C. This is the first accessible smaller-denominator scale, not a claim that all original rows fall in this sector. In the selected sector, the auxiliary teeth across ALL q,s are disjoint for large X: their centers are spaced >>Q^-2, whereas 2C/X=o(Q^-2). Thus every selected original row has exactly one auxiliary tooth. C fixed large enough makes h=1 possible, so this is not a vacuous separation sector. Its size is at most O(Q² H²/X)=O(X), compared with ~H²/log H original rows in comparable prime windows; no claim of dominant coefficient mass.

### 1. Uniform true joint energy at smaller q including nonunits

Define J_q as in R71, sum over i=1,2, 1<=s<q, j=0,1 of sup over |u|<=C,1<=t<=2 of |partial_t^j U_i(s/q+u/X;t)|². For fixed u,t and needed mixed derivatives, R57 Mellin separation applies to the actual smooth product with e(-u m/X). D,M,K character factors are as R70. Here n may be divisible by q, and the zero residue must NOT be discarded. For nonzero residue A(a), a!=0, use characters extended by zero on nonunits. Let B_i=T_i M_i~X^27/40. The integer dn convolution has divisor-bounded coefficients uniformly in Mellin variable. Multiplicative Parseval on nonzero residues and Cauchy in each residue class imply
    (q-1)^-1 sum_chi |D_chi M_chi|²
       <<_eps (1+B_i/q) B_i X^eps << X^(1+eps).
Only nonunits removed from this Parseval; actual A(0) is separately handled below.

All nonprincipal chars mod prime q are primitive. Classical Polya--Vinogradov gives any interval sum O(sqrt(q) log q), with Abel summation for smooth k weight times k^(iv) costing O(1+|v|). This is better than the R70 Burgess r=2 exponent at Q. The Mellin transform decays sufficiently to integrate that cost via ell² Minkowski. The resulting nonprincipal residue variance of the actual vector is
    sum_{a!=0}|A(a)-P/(q-1)|² <<_eps X^(27/20+eps),
where P=sum_{a!=0}A(a). Uniform divisor envelope for actual m in support m<=C'X gives |A(0)|<<_eps (X/q+1)X^eps, and |P|<<_eps X^(1+eps). The exact additive Parseval identity, valid for complex coefficients including A(0), is
    sum_{s!=0}|U_i(s/q+u/X;t)|²
      = q sum_{a!=0}|A(a)-P/(q-1)|²
        + |(q-1)A(0)-P|²/(q-1).
The last term O_eps(X^(33/20+eps)) is smaller than X^17/10. Thus the joint energy, and the needed fixed-order u,t derivatives, satisfy O_eps(X^(17/10+eps)). R71's two-variable fundamental theorem/Minkowski bridge gives J_q<<_eps X^(17/10+eps) uniformly. The additive large sieve on auxiliary fractions at spacing >>Q^-2, now X dominates Q², applied to the common physical coefficients and same supremum bridge gives
    sum_q J_q << X² L^10, L=log X.                (73.1.1)
No application of character bounds to a principal char. No change to original k smoothness, signs, prime weights or physical input.

### 2. A genuine entire sector bound and disjoint auxiliary multiplicity bookkeeping

As R72, write Z_q(N)=sum_s a_q,s(N/X)e(Ns/q) with the exact original offsets in [-C/X,C/X] absorbed into slow amplitudes. Each tooth contains O(H²/X) original rows. R62 full actual row cap and (73.1.1) yield as in R71/72
    sum selected (|c|²+|c'|²) << X^-33/20 H^-2 J_q L²,
    sum_s (|a_q,s|²+|a'_q,s|²) << X^-53/20 J_q L²,
    sup_N |Z_q(N)| << J_q/X².
In particular E_aux=sum_q sum_s (|a_q,s|²+|a'_q,s|²)<< X^-13/20 L^12, uniformly t. All derivative estimates include phase derivative cost O(C). The union output Y(N)=sum_q Z_q(N) is exactly the original row-selector output, by disjointness.

Single q slow additive sieve at spacing 1/q gives sum_N|Z_q|²<< X^-33/20 J_q L². Therefore summing actual single-comb fourth norms, using max J_q² times sum J_q,
    S4=sum_q sum_N|Z_q|⁴
        <<_eps X^(-113/20+34/10+2+eps)=X^(-1/4+eps).
For q!=q', product CRT frequencies distinct modulo 1 with period qq'~Q²=o(X). Over O(X) integers the fixed-t complete-period bound costs O(X) (partition into full periods and one partial, not merely qq'). Slow integral Minkowski as R72 gives
    sum_N|Z_q Z_q'|² << X^(-43/10) J_q J_q' L^4.
Summing over ALL ordered distinct auxiliary pairs gives O(X^-3/10 L^24) via (73.1.1). Hence for V(N)=sum_q|Z_q(N)|²,
    sum_N V(N)² <<_eps X^(-1/4+eps).              (73.1.2)
This is a whole-family mixed square-function payment in this new disjoint sector; at the former q~H it was not small.

For the full Y fourth norm, write
    Y²=sum_q Z_q² + 2 sum_{q<q'} Z_q Z_q'.
The first term squared counting L2 norm is <=sum_N V². The second is a slow Fourier polynomial on distinct reduced rational frequencies of denominators qq'~Q²: for a pair q<q' the numerator is coprime to qq', and across different pairs denominators differ by unique prime factorization. Each pair's CRT mapping is injective. All these fractions have circle spacing >>Q^-4. At fixed t the squared coefficients and first derivative squared coefficients sum to O(E_aux²), by product rule and disjoint indexing. The additive large sieve and slow integral Minkowski thus give
    sum_N |Y(N)|⁴ << (X+Q^4) X^-13/10 L^24
                        + O_eps(X^-1/4+eps)
                     << X^1/10 L^24 + O_eps(X^-1/4+eps).
                                                        (73.1.3)
This is an improvement for the entire first-accessible prime-denominator sector compared to the full-source crude X^7/20 bound, but it still has a positive exponent and does NOT close even this sector.

### 3. All repeated AUXILIARY modulus classes paid, remaining four distinct

In the expansion of |Y|^4, all-same and 2+2 absolute subtotals are bounded by constant times (73.1.2). The signed 3+1 class, with the singleton summed by Y minus the repeated component, has absolute value bounded by C sum_N(V^(3/2)|Y|+V²). Holder gives O_eps(X^(-13/80+eps)) using (73.1.2–3). For 2+1+1, at a repeated q the remaining distinct singleton pair sums to the product of Y-Z_q (or its conjugate) minus the remaining same-index terms, exactly as R62; its absolute value is <=C(|Y|²+V). This yields C sum_N(V |Y|²+V²) <<_eps X^(-3/40+eps) by Cauchy and (73.1.2–3). All orientations covered with fixed combinatorial constants. Therefore
    sum_N |Y|⁴ = T_aux1111 + O_eps(X^(-3/40+eps)).  (73.1.4)
T_aux1111 is the original signed sum of Z_q1 Z_q2 conj(Z_q3 Z_q4) over pairwise distinct AUXILIARY primes of the sector, not the original p1,p2,p3,p4 multiplicity ledger. The bounds need not hold termwise after removing arbitrary signs in the 3+1 or 2+1+1 contraction. This does not claim a new disjoint payment of original R62 T1111, or any coverage of its dominant mass. The new remaining sector-specific gap is X^1/10 in (73.1.3); a saving >X^1/20 in E_aux would suffice via this particular pair sieve, but is not proved. Stop smaller-scale threshold optimization or generic pair spacing as proxy for the full source. A next actual input must improve true physical mixed energy, this sector's dense signed four-distinct term, or the original full dense signed correlation. Historical SOURCE remains open.

Literature: actual searches returned Polya--Vinogradov notes https://openmaths.org/courses/NT-DIRL/NT-DIRL-04.html and Montgomery--Vaughan large sieve https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED; classical bounds only (inherited large sieve, primitive prime-modulus PV). No full PDF analyzed. Also looked at Burgess-strength recent work and found no admitted theorem giving the missing signed four-distinct correlation. No conditional external result invoked. Cross-domain idea of exact separated subband demodulation used as an elementary identity, not an assumed statistical independence. NEW_ORIGINAL_FULL_MULTIPLICITY_CLASSES=0.

## 73.2 Ratios — actual core mixed dilation difference from reference insertion

### 1. Original source and uniform bounded common density

Fixed each sufficiently large even N. Preserve original R28–29/R36/R53–72 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, actual history x with A_x, full prime and weight masks, original F(x)=E[w_N(N-m)kappa_N(m)mu(B_y(m))|X=x], ABS/T4^sep/V^- and signed edge energy. R72 proved H_x(d)=A_(A_x d)^kappa/(Z_N pi(x)) on allowed label-free rough d, F(x)=-sum mu(d)H_x(d), with H_x<=C rho_N(d) on good histories, where rho_N(d)=(1/u) mu²(d) f_delta(d)/d on y-rough (d,N)=1, 1<=d<=N^2/3. Let Rtot=sum rho_N=O(1). Define g_x=H_x/rho_N on support and zero otherwise. Use R67 relative-good endpoints |pi(x)/Q_hist(x)-1|<=tau_N=o(1), A_x<=N^1/20. Original bad-edge mass o(lambda_N) by R29/65/67. Original c_pi(e), lambda_N unchanged. For edge e=(x0,x1) with A0=A, A1=l0 A, put h_e=g_x1-g_x0. Uniform |h_e|<=2C. Let I(h)=sum mu(d)rho_N(d)h(d); original F1-F0=-I(h_e).

### 2. Transfer of reference insertion to actual contrast, not just the reference mean

Use R72's mark set J=(y,Y] prime r not dividing N, Y=exp(sqrt(L log y)), w_r=f_delta(r)/r, B=sum_J w_r~(log u)/2, R(d)=number of J marks. R72 actually proved sum rho_N |R-B|=o(B) and reference boundary estimates. For ANY bounded h with a fixed sup cap, exact squarefree extraction gives
    sum_d mu(d)rho_N(d)h(d)R(d)
       = -sum_r w_r sum_{b<=N^2/3/r,(b,r)=1}
                              mu(b)rho_N(b)h(rb).
All sums additionally use positive rho support; rb remains in support on the right. The left is B I(h)+o(B) uniformly over such h. For the valid-domain sums on the right, replacing h(rb) by h(b) would give B I(h)+o(B) before the minus sign: shared r deletion costs O(sum_r w_r/r), boundary cost O(B(1+log Y)/L)=o(B) by the R72 one-dimensional sieve at V=N^2/3. Uniform bounded h makes both errors valid without regularity. Hence the actual identity
    2 I(h) = -1/B sum_r w_r sum_{b valid(r)}
                        mu(b)rho_N(b)[h(rb)-h(b)] + o(1). (73.2.1)
It holds uniformly on true relative-good edges. This extends R72 reference-only identity to the REAL h_e, and does not assume its variation small.

In particular, by weighted Cauchy over (r,b), total positive mass <=B Rtot,
    D_pi(F) <= (Rtot/(4B)) sum_{e good} c_pi(e)
                   sum_r w_r sum_{b valid(r)}rho_N(b)|h_e(rb)-h_e(b)|²
                + o(lambda_N).                           (73.2.2)
Uniform errors since h_e bounded and original edge mass O(lambda_N). This is a new sufficient mixed-gradient consumer, not a proof of smallness. Unlike R72 finite-interval projection it does not require each contrast to approximate a piecewise smooth function. Neither condition is claimed logically necessary.

### 3. Recover a single actual normalized core function, with original masks

Define a_N(c)=A_c^kappa/m_c on original eligible core 1<c<=D, zero elsewhere, including c=1. m_c is R36's explicit positive reference
    m_c=a0 f_delta(c) S_2(cN) (N/c)/log(N/c), a0=11/27,
and R36 gives uniform 0<=a_N<=C_E. For b in reference support and good x, c=A_x b is squarefree and coprime to N, with exact complete small history. Original Q_hist(x)=C_y^-1 f_delta(A_x) R_sing(A_x)/A_x where R_sing(a)=prod_{p|a}(p-1)/(p-2). Actual Z_N=h_N delta N S_2(N) as inherited. Substitution in g_x gives exactly for eligible c (and zero for ineligible),
    g_x(b) = (Q_hist(x)/pi(x)) R_sing(b) gamma_N(c) a_N(c),
    gamma_N(c) = k_N L/log(N/c),
    k_N = a0 C_y u/(h_N delta L).
R72 C_y<<delta log y and u=L/log y imply k_N=O(1). On support R_sing(b)=1+O(u/y)=1+o(1) uniformly. On relative-good states Q_hist/pi=1+o(1) uniformly. Extend gamma_N(c)=k_N L/log(N/c) to all relevant c up to N^4/5; all four arguments A b, l0 A b, r A b, r l0 A b in the valid domain are <=N^4/5 eventually (A_x<=N^1/20 at both endpoints and b,rb<=N^2/3). No extension beyond this domain needed. Define gamma_N a_N=0 wherever a_N=0. Therefore uniformly
    h_e(rb)-h_e(b)
      = Delta_r Delta_l0 [gamma_N a_N](A b)+o(1),
    Delta_s a(c)=a(sc)-a(c).
This is the actual mixed small-history/rough-prime finite difference of ONE original core function, not a chain preserving the same reflected prime or same m. The smooth gamma factor can be frozen at c=A b: derivative with respect to log c is O(1/L) on c<=N^4/5, while log r<=log Y=o(L) and log l0<=log y=o(L). Since a_N bounded even across D cutoff, exact four-term expansion shows
    h_e(rb)-h_e(b) = gamma_N(A b) Delta_r Delta_l0 a_N(A b)+o(1)
uniformly. The cutoff D and ALL w_N and chi_N masks remain inside a_N, not differentiated or declared smooth.

Thus original signed contrast is
    F(x1)-F(x0) =
       1/(2B) sum_r w_r sum_{b valid(r)} mu(b)rho_N(b)
                      gamma_N(A b) Delta_r Delta_l0 a_N(A b)+o(1).
                                                        (73.2.3)
Squaring and summing original c_pi yields an equivalent original energy consumer with o(lambda_N) error, as both the true contrast and the displayed sum are uniformly bounded. In particular it suffices to bound
    sum_{e good} c_pi(e) (1/B) sum_r w_r
         sum_{b valid(r)} rho_N(b)|Delta_r Delta_l0 a_N(A b)|²
          = o(lambda_N).                                (73.2.4)
This is a real arithmetic mixed-dilation gate on the R36 original selected-label supply; no unknown fiber normalizers, no extra per-state asymptotic, no replacement of labels. The new signed formula (73.2.3) is less restrictive than the squared gradient gate. It does not prove a_N is regular or that mixed differences small. In fact an arbitrary bounded core function can depend on both small and rough parity; boundedness and smooth normalization alone cannot imply (73.2.4). This is not a claim about actual original masks. R28 all-w obstruction unchanged.

### 4. Literature and stopping

Actual web search returned Tao, The logarithmically averaged Chowla and Elliott conjectures for two-point correlations https://arxiv.org/abs/1509.05422 and Tao/Teravainen blog on logarithmic correlations https://terrytao.wordpress.com/2017/08/09/the-structure-of-logarithmically-averaged-correlations-of-multiplicative-functions-with-applications-to-the-chowla-and-elliott-conjectures/. Prime dilation and entropy-decrement ideas motivate (73.2.1), but their hypotheses do not pay the actual fixed-N prime-pair label supply a_N(c), with arbitrary original fixed selectors and central support. Friedlander--Iwaniec parity-sensitive sieve https://arxiv.org/abs/math/9811186 has additional bilinear axiom, not verified here. No new external arithmetic theorem admitted in Ratios. Only original R72 reference estimates and R36 upper sieve and R29 edge comparison used. No full PDF analyzed. Stop optimizing insertion scales or proving further reference-only parity identities; proceed on actual signed mixed difference, original dilation contrast or ABS supply. NEW_PAID_ABS=0, no closure of B/T4^sep/V^- or original energy.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier, recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

2345 first-accessible-scale CRT matches, 876 distinct reduced pair frequency checks, 100 nonunit-inclusive Parseval checks (max relative floating error 1.5535536633505363e-15), 240 exact unweighted rough insertion identities, 3060 mixed difference identities. Surrogate finite tests only, no proof of true asymptotic correlation or actual regularity. Reproduce in Node:

    let crt=0,pair=0,energy=0,insert=0,mix=0,maxerr=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    for(const X of [1000,2000,4000,8000]){
      let H=Math.floor(X**.65),Q=Math.floor(X**.35),
        P=Array.from({length:H+1},(_,i)=>i+H).filter(prime),
        qs=Array.from({length:Q+1},(_,i)=>i+Q).filter(prime);
      for(const p of P)for(const q of qs)if(p!==q)
        for(let h=1;h<=Math.floor(2*p*q/X);h++){
          if(h>=Math.min(p,q))continue;
          let r=1;while((r*q-h)%p!==0)r++;
          let s=1;while((r*q-s*p-h)%(p*q)!==0)s++;
          if(r>=p||s>=q||Math.abs(r*q-s*p-h)%(p*q)!==0)throw Error("CRT");crt++;
        }
    }
    const ps=[5,7,11,13,17];let seen=new Set();
    for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++){
      let q=ps[i],v=ps[j];
      for(let s=1;s<q;s++)for(let t=1;t<v;t++){
        let a=(s*v+t*q)%(q*v),key=a+"/"+(q*v);
        if(gcd(a,q*v)!==1||seen.has(key))throw Error("pair");seen.add(key);pair++;
      }
    }
    for(let q of ps)for(let seed=0;seed<20;seed++){
      let A=Array.from({length:q},(_,i)=>(i*11+seed*7)%19-9),P=A.slice(1).reduce((a,b)=>a+b,0),lhs=0;
      for(let s=1;s<q;s++){let a=0,b=0;for(let i=0;i<q;i++){
        let t=2*Math.PI*s*i/q;a+=A[i]*Math.cos(t);b+=A[i]*Math.sin(t);}lhs+=a*a+b*b;}
      let rhs=q*A.slice(1).reduce((a,b)=>a+(b-P/(q-1))**2,0)+((q-1)*A[0]-P)**2/(q-1);
      let err=Math.abs(lhs-rhs)/Math.max(1,rhs);maxerr=Math.max(maxerr,err);
      if(err>1e-10)throw Error("nonunit");energy++;
    }
    for(let D of [50,100,200,400])for(let l of [2,3,5])for(let seed=0;seed<20;seed++){
      let mu=Array(D+1).fill(0n);
      for(let b=1;b<=D;b++){let n=b,sgn=1n,ok=true;
        for(let p=2;p<=n;p++)if(n%p===0){n/=p;if(n%p===0||p<=5){ok=false;break;}sgn=-sgn;}
        if(ok)mu[b]=sgn;}
      let A=Array(5000).fill(0n).map((_,i)=>BigInt((i*13+seed*7)%19)),f=d=>A[l*d]-A[d];
      for(let r of [7,11,13])for(let b=1;b*r<=D;b++)if(mu[b]!==0n&&gcd(b,r)===1){
        if(mu[b*r]!==-mu[b])throw Error("sign");
        if(f(b*r)-f(b)!==A[l*b*r]-A[b*r]-A[l*b]+A[b])throw Error("mixed");mix++;
      }
      let marks=[7,11,13],left=0n,right=0n;
      for(let b=1;b<=D;b++)left+=mu[b]*BigInt(marks.filter(r=>b%r===0).length)*f(b);
      for(let r of marks)for(let b=1;b*r<=D;b++)if(gcd(b,r)===1)right-=mu[b]*f(b*r);
      if(left!==right)throw Error("insertion");insert++;
    }
    console.log({firstScaleCRTChecks:crt,uniquePairFrequencies:pair,nonunitParsevalChecks:energy,maxRelativeError:maxerr,insertionChecks:insert,mixedDifferences:mix});

No independent recertification of inherited estimates, Lean or mathematical/peer review. R74 entry: actual dense arithmetic at original or first-accessible sector, and actual core mixed signed difference or original ABS/energy. No final positivity proof, NOT_PROVED.
