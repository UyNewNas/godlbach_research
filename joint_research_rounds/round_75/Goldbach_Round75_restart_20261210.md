# Round 75 — extended paid auxiliary-denominator sector and actual label-deletion supply

Date 2026-12-10. Parent 873181dc69c5f73698f4721f234335874f5cd0a3. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not measured compute. Preserve original targets, all R45–74 stops and R37.3–37.5 frozen conditions. Standalone archive, no previous files/index modified.

## 75.1 Spectrum — extend R74 norm deletion into the genuinely complementary frequency region

Retain R32/R41/R42/R55–74 original complete p-independent canonical smooth lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X. Original nu_H(p)<<1/H with no prime renormalization, U_i(theta;t)=sum lambda_i(m;t)e(-m theta), c_pr=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z=sum c_pr(N/X)e(Nr/p). Original Q/P4 separate; historical SOURCE, final positivity, external inputs OPEN. R62 actual row cap X^27/40 log X and its slow derivatives inherited. R74 closed sector not optimized again: extend to NEW denominator scales, using uniform inequalities and paying recombination.

### Uniform dyadic extension

Fix original C>0, q prime in [X^7/20,X^39/100], select all actual r/p within C/X of a nonzero s/q. Across the entire extended range teeth are disjoint because distinct reduced fractions have spacing >> X^-78/100 >> 2C/X. Thus no multiple counting of original rows, and the previously paid R74 range is included for large X. Partition q into disjoint dyadic bands Q<=q<2Q, Q>=X^7/20, Q<=X^39/100 (last band truncated). There are O(log X) bands. Each tooth contains O(H²/X) original rows by spacing; no assumption of positive density of selected coefficients. Every estimate below permits a fixed subset of teeth/rows.

Use R74's exact decomposition U_i(s/q+u/X;t)=V_i(s;q,u,t)+C_i(q,u,t), with C=A_i(0)-P_i/(q-1), P_i=sum_{a!=0}A_i(a), and V Fourier transform of the nonzero-residue mean-subtracted vector, zero at residue 0. Then sum_{s!=0}|V|²=q/(q-1) sum_{nonprincipal chi}|sum_m lambda_i(m;t)e(-um/X)chi(m)|². All derivatives treated by linearity. The multiplicative large sieve applied to the original q-independent dn coefficients of length B_i~X^27/40 gives sum_q q/(q-1) sum_nonprincipal |D_chi M_chi|² <<_eps (Q²+B_i)B_i X^eps << Q² X^(27/40+eps). Q²>=X^.70 exceeds B_i. Primitive character Pólya–Vinogradov on the smooth k interval costs O((1+|v|) sqrt(Q) log X) for the Mellin variable v, integrable by R57 rapid decay. R71/R74 mixed-derivative supremum bridge yields
    sum_q sum_s sum_{j=0,1} sup_{|u|<=C,1<=t<=2}|partial_t^j V_i|²
         <<_eps X^(27/40+eps) Q³.
This is an application of the classical multiplicative large sieve (Kedlaya, https://kskedlaya.org/ant/chap-largesieve2.html, search result checked this round) and inherited Pólya–Vinogradov, not an extra distribution theorem.

Throughout the whole range d,k<q, q|dnk iff q|n, n'=n/q~X^1/2/q between comparable positive powers of X and <q. Thus mu(qn')=-mu(n') and R74 actual smooth Mertens/Abel argument gives C_i and needed fixed derivatives <<_A (X/q)L^-A, L=log X, uniformly throughout the range. For total m sums use free smooth n as R74; no claim of uniform cancellation in arbitrary AP. All factor smoothness and actual signs retained.

With a_q,s(t)=sum_{tooth rows}c_pr(t)e(Xt delta_pr,q), delta the exact signed circular offset, split U1 U2=V1 U2+C1 V2+C1 C2. The normalization is O((XH²)^-1), the actual U or C factor cap O(X^27/40 L). Transfer V energy to selected rows and then to squared tooth amplitudes with two occupancy costs O(H²/X), including first derivatives and phase derivative O(C). Thus uniformly in t
    E_V <<_eps (H²/X)² (XH²)^-2 X^27/20 X^(27/40+eps) Q³
         = X^(-79/40+eps) Q³.
Absorb fixed logs in eps. For C1 C2, row cap O_A(X/(Q² H²) L^-A) times O(H²/X) rows per tooth, O(Q²) teeth, yields E_C<<_A Q^-2 L^-A. The same for derivative. Since Q<=X^39/100,
    Q² E_V << X^(-79/40+5*39/100+eps)=X^(-1/40+eps).
Choose eps<1/40. For every fixed A>0,
    E_Q=sup_t sum_{q,s}(|a_q,s|²+|a'_q,s|²)<<_A Q^-2 L^-A.
The exponent 79/200 is a threshold of THIS estimate; no endpoint assertion, no coverage of all original frequencies.

### Close the whole band without borrowing R73's specific repeated-class exponent

Set Z_q(N)=sum_s a_q,s(N/X)e(Ns/q), Y_Q=sum_q Z_q. Put e_q=sum_s(|a_q,s(1)|²+ integral_1^2 |a'_q,s(v)|² dv), so sum_q e_q<=2E_Q. Fixed-t Cauchy and fundamental theorem give sup_N |Z_q|² << Q e_q. Complete-period Parseval and slow integral Minkowski give sum_N |Z_q|² << X e_q (q<X). Thus sum_N |Z_q|⁴ << X Q e_q². For q!=q', exact CRT and complete periods of length qq'<X give sum_N |Z_q Z_q'|² << X e_q e_q'. For this last derivative bound one may use sup_t sum_s|a_q,s(t)|²<<e_q and integrate the derivative energies, or integral Minkowski on the product rule. Consequently
    sum_N |sum_q Z_q²|² <= sum_N (sum_q|Z_q|²)²
         << X Q E_Q².
For 2 sum_{q<q'} Z_q Z_q', the reduced rational pair frequencies are distinct by CRT and unique factorization of qq'; circle spacing >>Q^-4. Coefficient and derivative energies O(E_Q²) uniformly. Original counting interval additive sieve and slow bridge give the squared counting L2 bound O((X+Q⁴)E_Q²). Since Q³>=X^1.05, XQ<=Q⁴ eventually. Thus
    sum_N |Y_Q(N)|⁴ << Q⁴ E_Q² <<_A L^-A.
This applies to each band with uniform constants. Minkowski across O(L) bands gives ||sum_bands Y_Q||_4 <<_A L^(1-A/4)=o(1), choose A>4, and indeed any fixed logarithmic saving by increasing A. The combined selector is EXACT by disjoint teeth. Therefore the original full counting fourth norm is o(1) iff the complement of this extended sector has counting fourth norm o(1). This strictly extends the earlier paid sector as a domain; no assertion of how much real coefficient mass is deleted. Norm deletion not a claim that fourth powers differ by o(1) unconditionally, or a disjoint payment in original p-multiplicity ledger. NEW_EXTENDED_LOCAL_SECTOR_NORM_CLOSED=1; NEW_ORIGINAL_FULL_MULTIPLICITY_CLASSES=0.

STOP: the full stated denominator interval is paid; do not optimize its endpoint as a proxy for full-source dense cancellation. Need actual arithmetic input outside this range, or original signed four-distinct term / historical SOURCE. All previous stops retained. Literature check: Kedlaya multiplicative large sieve above; Friedlander–Iwaniec parity-sensitive sieve https://annals.math.princeton.edu/articles/13036, abstract only, not a spectral estimate. No new strong theorem or full PDF analysis.

## 75.2 Ratios — actual weighted deletion of one mark, bad-parent mass, and precise remaining transport comparison

Fixed each sufficiently large even N. Original R28–29/R36/R53–74 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, actual history and original ABS G_bad=sum_{B_c<eta A_c} A_c^kappa/J_c=o(Z_N/ell²), signed energy D_pi(F)=o(lambda_N), T4^sep/V^- unchanged. NEW_PAID_ABS=0. Inherit m_c and C_E from R36, 0<=A_c^kappa<=A_c<=C_E m_c on eligible cores c>1, squarefree coprime N, <=D; otherwise zero. a(c)=A_c^kappa/m_c, J_c=(k_c+2)(k_c+3)/2, k_c rough prime count. R72–74 J mark set y<r<=Y=exp(sqrt(L log y)), r not dividing N, w_r=f_delta(r)/r, B=sum w_r~ell/2, R(c)=#J primes dividing c. Write M=Z_N/ell² (not necessarily actual total label mass); nu(c)=A_c^kappa/J_c, mref(c)=m_c/J_c. Original fixed N throughout. R74 M_ref=sum mref=O(M).

### 1. Improved actual incidence without exchange factor

Any actual selected label q in A_{rc}^kappa satisfies q>=alpha N/D>=alpha N^1/3>Y eventually. Hence if r in J, q not in J. For eligible parent c, every allowed child rc<=D,r∤c yields a real B_c term at m=crq with r and q distinct and all original masks. The unordered pair {r,q} uniquely identifies the marked member r. The selector coefficient is <=1, and original weight omega is unchanged. Thus
    sum_{r in J, r∤c, rc<=D} A_(rc)^kappa <= B_c.
This sharpens R74's factor 2 on this precise mark band for large N. No arithmetic independence or asymptotic for B_c. Ta(c) as in R74 then <= B_c/(B m_c). No statement on child labels of other kinds.

### 2. Weighted mark concentration at original ABS scale

The R74 positive Euler bound proves for fixed s>0 sum_c m_c s^R(c)/Z_N <<_s exp((s-1)B), using local weights w_r( r-1)/(r-2), sum=B+o(1). Thus for fixed eps>0 tails |R/B-1|>eps have m_c/Z_N mass O(exp(-c_eps B)), and their first moment R/B is also exponentially small by the same positive exponential bound (use a slightly smaller tilt for the upper tail). In particular on R<B/2, the weighted mass with mref(c)/M is O(ell² exp(-cB))=o(1). On R>=B/2, J_c>>ell², so the remaining tails weighted by mref/M are likewise o(1). On the central region |R/B-1|<=eps the contribution is O(eps) by R74 M_ref. Let eps decrease:
    sum_c mref(c)|R(c)/B-1|=o(M).
Same for nu<=C_E mref. No uniform conditional asymptotic or lower total mass is claimed. This is concentration in the actual ABS weighted measure inherited by domination, not only under unweighted Euler law.

### 3. The actual parent pushforward is good, even without parity cancellation

From each child d with R(d)>0, allocate nu(d)/R(d) to each parent c=d/r for r in J dividing d. Discard parent 1, which requires R(d)=1 and is in paid low-mark tail. Call resulting parent measure Ddel(c) on eligible c. Exact finite mass accounting, plus low R tail, gives
    sum_c Ddel(c)=sum_c nu(c)+o(M).
For parents in original bad set B_c<eta A_c, separate low R children (<B/2), whose entire deletion mass is o(M). On the remaining children J_d>=J_c and R(d)>=B/2, so
    sum_bad Ddel(c)
      <= (2/B) sum_bad (1/J_c) sum_{r valid} A_(rc)^kappa+o(M)
      <= (2/B) sum_bad B_c/J_c+o(M)
      <= (2 C_E eta/B) M_ref+o(M)=o(M).
This is an actual fixed-N positive supply statement: the deletion pushforward gives negligible mass to original bad parents, with original selected labels intact. It is not the same as G_bad=nu(bad)=o(M). If total nu comparable to M, it is a statement about conditional deletion probability tending to zero; without that lower bound only the unnormalized statement is justified.

A related actual aggregate lower bound: sum_good B_c/J_c >= sum_{good parents} sum_{r valid} A_(rc)^kappa/J_c. The total valid incidence is >= sum_d R(d)nu(d)-o(BM)=(B+o(B))sum_d nu(d)+o(BM) in the sense B sum nu+o(BM), by mark concentration and J_parent<=J_child. Invalid parent1 costs o(BM), and bad parent incidence <=sum_bad B_c/J_c<= C_E eta M_ref=o(BM). Hence
    sum_good B_c/J_c >= B sum_c nu(c)-o(BM).
This is a lower bound on aggregate actual B supply at good parents, not at the original weighted child core locations. It gives no nontrivial positive lower bound if nu mass itself negligible.

### 4. Identify the R74 sufficient gate exactly as a transfer defect

For each valid child d=rc, m_d/m_c=w_r (r-1)/(r-2) log(N/c)/log(N/(rc))=w_r(1+o(1)) uniformly: r>y, log r<=log Y=o(L), rc<=D. Also J_d/J_c=(k_c+4)/(k_c+2)=1+O(1/B) when R(d)>=B/2 (and always <=2). Hence
    mref(c)Ta(c)=sum_{r valid} nu(rc)/B * (w_r m_c/m_(rc))*(J_(rc)/J_c).
Compare to Ddel(c)=sum_{r valid,R(rc)>0} nu(rc)/R(rc).
Summing absolute differences over c, the first step replacing 1/R by 1/B costs at most sum_d nu(d)|1-R(d)/B|=o(M). Replacing the ratio factor by 1 costs o(M) on R>=B/2 by the uniform ratio and sum_d nu(d) R(d)/B=O(M); low R costs o(M) by weighted concentration and bounded ratios. Thus
    sum_c |Ddel(c)-mref(c)Ta(c)|=o(M).
Since total nu and Ddel masses differ by o(M), the R74 one-sided sufficient deficit satisfies the exact asymptotic comparison
    sum_c mref(c)[a(c)-Ta(c)]_+
        = (1/2) sum_c |nu(c)-Ddel(c)| + o(M).
This is a useful diagnosis: the earlier sufficient gate is equivalent to approximate mass invariance under actual weighted mark deletion. It is stronger than necessary for ABS. We have proved Ddel(bad)=o(M), but NOT that nu and Ddel are close, or that nu(bad) is small. A bounded actual density relative to the reference does not imply such invariance; a toy parity-supported density can be moved onto the opposite parity class. Nor does aggregate B supply control a bad core at which actual label mass concentrates. The original R73 signed mixed-difference obligation remains independent.

Stop: no further reference concentration or transport identities as substitutes for actual arithmetic. Reopen on actual original bad-core mass bound, quantitative transfer on bad set (not necessarily full TV), or genuine signed arithmetic; preserve original stronger rate obligations, no o(M/t) inferred. R28 all-w obstruction retained. No new ABS/T4^sep/V^- or signed energy closure. The cross-domain pushforward/mass conservation viewpoint is proved by exact finite accounting; no probabilistic stationarity of original primes assumed. Checked Friedlander–Iwaniec asymptotic sieve abstract https://arxiv.org/abs/math/9811186 and polynomial parity-sensitive sieve https://pmc.ncbi.nlm.nih.gov/articles/PMC19742/; no matching arithmetic bilinear input established. No full PDF analysis, no external theorem invoked in Ratios.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: original actual weighted return lower bound or source lower and singleton upper with original losses, or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics
41 exponent checks (grid beta=.350,...,.390), 9296 exact actual finite prime-reflection incidence checks with q>Y and surrogate integer weights, 401 deletion mass accounting checks. Reproduce in Node:

    let tests=0,inc=0,transfer=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    const sf=n=>{for(let p=2;p*p<=n;p++)if(n%(p*p)===0)return false;return true};
    for(let N=200;N<=1000;N+=2){
      let D=Math.floor(N**(2/3)),A=new Map(),B=new Map(),marks=[7,11,13],Y=13;
      for(let c=2;c<=D;c++)if(sf(c)&&gcd(c,N)===1){
        let a=0n,b=0n,ps=[];
        for(let q=7;q<=N/c;q++)if(prime(q))ps.push(q);
        for(let q of ps){let m=c*q;if(q>Y&&sf(m)&&gcd(m,N)===1&&27*m>=8*N&&27*m<=19*N&&prime(N-m))a+=BigInt(1+m%17);}
        for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++){
          let m=c*ps[i]*ps[j];if(sf(m)&&gcd(m,N)===1&&27*m>=8*N&&27*m<=19*N&&prime(N-m))b+=BigInt(1+m%17);
        }
        A.set(c,a);B.set(c,b);
      }
      for(let [c,b] of B){let s=0n;for(let r of marks)if(c%r&&c*r<=D)s+=A.get(c*r)||0n;if(s>b)throw Error("incidence");inc++;}
      let Dm=new Map(),total=0n;
      for(let [c,a] of A){
        let rs=marks.filter(r=>c%r===0),k=rs.length;if(!k)continue;
        for(let r of rs.filter(r=>c/r>1)){let w=6n*a/BigInt(k);Dm.set(c/r,(Dm.get(c/r)||0n)+w);total+=w;}
      }
      if([...Dm.values()].reduce((a,b)=>a+b,0n)!==total)throw Error("mass");transfer++;
    }
    for(let j=350;j<=390;j++){let beta=j/1000,ev=-79/40+3*beta;if(ev+2*beta>-.0249999999)throw Error("gap");if(1-3*beta>=0||4*beta<1+beta)throw Error("pair");tests++;}
    console.log({scaleExponentChecks:tests,actualPrimeIncidenceChecks:inc,deletionMassChecks:transfer});

Diagnostics do not certify inherited asymptotic estimates, actual original label mass or signed correlation. No independent recertification, Lean or mathematical/peer review. Next R76: actual complementary full spectral source and genuine original bad-core coverage or signed mixed-difference; no more generic endpoint/transport optimizations. Strong Goldbach NOT_PROVED.
