# Round 74 — first-accessible prime-denominator sector closed in counting fourth norm; actual ABS insertion deficit

Date 2026-12-10. Parent 9431eb5f1c9a28c8cce6dc8c039b6a10af884023. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not metered compute. Preserve original arithmetic goals, R45–73 stops and R37.3–37.5 frozen restart conditions. New standalone archive; no prior file/index modified.

## 74.1 Spectrum — pay the entire R73 first-accessible prime-denominator sector

### 1. Domain, unchanged original source and precise local target

Retain R32/R41/R42/R55–73 actual fixed complete p-independent canonical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40,M_i~X^1/2,K_i~X^13/40,p~H=X^13/20,t=N/X.
All factor windows are the original fixed smooth dyadic windows; nu_H(p)<<1/H, no renormalization on primes. U_i(theta;t)=sum lambda_i(m;t)e(-m theta), c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp) for r!=0, Z(N)=sum c_pr(N/X)e(Nr/p). Original Q/P4 separate, historical SOURCE/final negativity/external inputs OPEN. R62 full actual row cap and slow derivatives, R73 disjoint auxiliary teeth and exact phases inherited, not independently recertified.

Use exactly R73 sector Q=X/H=X^7/20, auxiliary primes q in [Q,2Q], all original rows within C/X of a nonzero s/q for fixed C. Teeth disjoint over all q,s for large X, count per tooth O(H²/X). Selected output Y(N)=sum_q Z_q(N), with Z_q(N)=sum_s a_q,s(N/X)e(Ns/q); a_q,s(t)=sum of original c_pr(t)e(Xt delta_pr,q), delta signed offset |delta|<=C/X. No truncation of the original full goal. We prove counting fourth moment of THIS WHOLE SELECTED SECTOR is o(1). Original full fourth moment remains OPEN. No claim of dominant coverage.

### 2. Exact removal of the constant additive residue component

For any q in the sector, |u|<=C, 1<=t<=2, let A_i(a)=sum_{m≡a(q)} lambda_i(m;t)e(-um/X), P_i=sum_{a!=0} A_i(a). Define
    C_i(q,u,t)=A_i(0)-P_i/(q-1),
    V_i(s;q,u,t)=U_i(s/q+u/X;t)-C_i(q,u,t), s!=0.
Then V_i is the Fourier transform on nonzero s of the nonunit-zero vector A_i(a)-P_i/(q-1) for a!=0, with entry 0 at a=0. Exact Parseval:
    sum_{s!=0}|V_i(s)|²
        = q/(q-1) sum_{chi mod q,chi!=1} |sum_m lambda_i(m;t)e(-um/X)chi(m)|².
Characters extended by zero on nonunits. This formula subtracts the principal term before applying any primitive-character estimate. It also accounts for the actual zero residue. Same identity for needed derivatives by linearity.

### 3. Global nonprincipal energy via multiplicative large sieve

For each fixed u,t and fixed-order mixed derivative, R57 Mellin separation of the original smooth window including e(-um/X) gives the primitive character transform as an integral of D_chi(v) M_chi(v) K_chi(v), with rapid Mellin decay uniform for u,t and derivatives. All factors have the original weights with imaginary powers. The product D_chi M_chi is the transform of ONE q-independent integer sequence on dn<=C' B_i, B_i=T_i M_i~X^27/40, with squared norm O_eps(B_i X^eps) by the divisor envelope. Its coefficients may depend on Mellin v but the bound is uniform. q prime implies every nonprincipal character is primitive. The classical multiplicative large sieve gives
    sum_{q~Q} q/(q-1) sum_{chi!=1}|D_chi(v)M_chi(v)|²
        <<_eps (Q²+B_i)B_i X^eps = X^(55/40+eps).
For completeness this version follows from the inherited additive large sieve on reduced fractions and primitive Gauss sums: for each q, multiplicative Parseval on nonzero r of the additive transforms gives a sum of squared character projections, and each nonprincipal projection is sqrt(q) times the corresponding integer character sum. The principal projection is dropped by positivity. Hence no new strong distribution hypothesis. The classical inequality is also explicitly stated in Kedlaya, Chapter 16, https://kskedlaya.org/ant/chap-largesieve2.html (web search excerpt checked).

R73 Polya--Vinogradov and Abel summation bound K_chi(v) uniformly by O((1+|v|)sqrt(q) log q) for nonprincipal characters. Multiply the preceding global squared energy by O(Q log²X (1+|v|)²), and integrate via ell² Minkowski using the rapidly decaying Mellin factor. For L=log X this proves
    sum_q sum_{s!=0}|V_i(s;q,u,t)|² <<_eps X^(69/40+eps).
The same holds for fixed mixed derivatives in u,t: insert bounded powers of m/X or derivatives of f_i before Mellin separation. Apply R71 two-variable fundamental theorem and Minkowski bridge to get
    sum_q sum_{s!=0} sum_{j=0,1}
      sup_{|u|<=C,1<=t<=2}|partial_t^j V_i(s;q,u,t)|²
          <<_eps X^(69/40+eps).                      (74.1.1)
No interchange of supremum with the summed bound without this bridge. This replaces R73's X² aggregate energy ONLY for nonprincipal pieces; does not apply to the principal term.

### 4. Actual Mobius cancellation controls the principal and zero-residue combination

For original q~Q both d~X^7/40 and k~X^13/40 are strictly smaller than q for sufficiently large X. Thus q|m iff q|n on all original summands. For n divisible by q, write n=q n', n'~M_i/q~X^3/20<q. Then mu(qn')=-mu(n') exactly, including nonsquarefree cases. For each fixed d,k the original smooth n' window (including e(-u d q n' k/X) and each fixed u,t derivative) has bounded supremum and total variation O(1) uniformly in original ranges, as the window scale is M_i/q and d q n' k~X. Classical Mertens estimate sum_{n<=v}mu(n)<<_A v log(v)^(-A) for every fixed A, used with Abel summation, gives
    |A_i(0)| <<_A T_i K_i (M_i/q) L^-A <<_A (X/q)L^-A.
For the total S_i=sum_{a mod q}A_i(a), the same argument on the original n~M_i without any congruence yields |S_i|<<_A X L^-A. Therefore |P_i|<=|S_i|+|A_i(0)|<<_A X L^-A. Hence uniformly in q,u,t, including needed fixed derivatives,
    |C_i(q,u,t)|<<_A (X/q)L^-A.                    (74.1.2)
This is actual signed arithmetic using the original free smooth n factor; not a bound for an arbitrary common sequence or unknown historical masks. No assertion of uniform Mobius AP cancellation at growing modulus required. Mertens is the same classical input as R54; no RH/GRH. Web search also returned known unconditional Mertens bounds in https://www.tandfonline.com/doi/full/10.1080/10586458.2025.2483942 (abstract/search extract only). Only the weaker log-power estimate is used.

### 5. Transfer to true auxiliary coefficients and close the local consumer

Each retained original row has unique (q,s) with theta=r/p=s/q+u/X, |u|<=C. Split U_i=V_i+C_i exactly there. For each of the original product coefficients, write
    U_1 U_2=V_1 U_2+C_1 V_2+C_1 C_2.
The first two terms involve at least one V, and the other factor has absolute value O(X^27/40 L) (R62 full actual cap for U_2 and (74.1.2) for C_1); same for first slow derivatives. The selected row energy of V_i is at most O(H²/X) times the energy (74.1.1) of auxiliary teeth, by tooth spacing. Original normalization nu_H(p)/(Xtp)<<1/(XH²). Product rule includes derivative of 1/t. When aggregating rows into a_q,s, Cauchy costs another O(H²/X); phase derivative X delta is bounded. Consequently the total squared slow coefficient and derivative energy of the V-containing pieces is
    E_V <<_eps (H²/X)^2 (XH²)^(-2) X^27/20 L² X^69/40+eps
        <<_eps X^(-37/40+eps).
Each C_1 C_2 original row coefficient and first derivative is O_A((X/q)^2/(XH²) L^-A)=O_A(X^-1 L^-A) since QH=X. A tooth has O(H²/X) rows, and O(Q²) teeth overall. Hence the squared auxiliary energy of the constant-component product is
    E_C <<_A Q² (H²/X)^2 X^-2 L^-A
        = X^-7/10 L^-A.
All logs can be made arbitrary by starting with a sufficiently large fixed log-power in (74.1.2). Squared triangle inequality and fixed small eps in E_V imply for every fixed A
    E_aux=sup_t sum_q,s (|a_q,s(t)|²+|a'_q,s(t)|²)
            <<_A X^-7/10 L^-A.                     (74.1.3)
This is the actual improvement R73 required (old X^-13/20 L^12). The nonprincipal estimate supplies more than enough power; the constant component reaches the critical power and saves arbitrary logs.

Use the exact R73 expansion Y²=sum_q Z_q²+2 sum_{q<q'} Z_q Z_q'. The first term squared counting L2 norm <= sum_N (sum_q |Z_q|²)²=o(1) by R73.1.2 (unchanged for the actual Y). For the second, CRT gives distinct reduced rational frequencies of denominator qq' across all unordered q pairs; spacing >>Q^-4. At fixed t its squared coefficient energy and squared derivative energy are O(E_aux²); product rule and bounded t derivative, no cross-pair collisions. The additive large sieve and the same slow integral Minkowski bridge give
    sum_N|Y(N)|⁴ <<_A (X+Q⁴) X^-7/5 L^-A
                       + O_eps(X^-1/4+eps)
                  = O_A(L^-A)+O_eps(X^-1/4+eps)=o(1).   (74.1.4)
All N sums are original counting sums on [X,2X]. This closes the FULL R73 sector, including its four-distinct auxiliary terms, not just a scalar gate. Because ||Y||_4=o(1), Minkowski gives
    ||Z||_4=o(1) iff ||Z-Y||_4=o(1).
This is a legitimate norm deletion with all original selected coefficients intact. It is NOT an estimate that the difference of the fourth powers is o(1) without an independent complementary norm bound. It is NOT a disjoint payment of any original p-multiplicity class; auxiliary q and original p are different, and previous subsets may intersect. The full-source row/energy caps cannot automatically be assumed for arbitrary new hard-cut physical sequences. Here only frequency rows were deleted, not factor windows.

STOP: R73 first-accessible prime-denominator sector is paid; do not continue optimizing its threshold or improving a now-sufficient bound. Original remaining full-source dense signed correlation, other frequency sectors, historical SOURCE and final positivity remain OPEN. No proof of dominant frequency mass or overall fourth moment. NEW_ORIGINAL_FULL_MULTIPLICITY_CLASSES=0, NEW_LOCAL_SECTOR_NORM_CLOSED=1. Checked standard multiplicative large-sieve proof via primitive Gauss identity, and literature on sieve parity/short character sums; no extra unverified distribution theorem imported. No full PDFs analyzed.

## 74.2 Ratios — direct actual core insertion deficit in original ABS weight

### 1. Original source and actual positive incidence

Fixed each sufficiently large even N, all original R28–29/R36/R53–73 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, full small histories and original masks retained. Original ABS G_bad=sum_{B_c<eta A_c} A_c^kappa/J_c=o(Z_N/ell²) and original signed energy D_pi(F)=o(lambda_N) unchanged. NEW_PAID_ABS=0.
Use R36 original eligible squarefree cores c>1, (c,N)=1 and c<=D, m_c=a0 f_delta(c) S_2(cN)(N/c)/log(N/c), a0=11/27, original uniform envelope 0<=A_c^kappa<=A_c<=C_E m_c. Let a(c)=A_c^kappa/m_c as R73 and zero on ineligible cores. R36 B_c is the sum of actual omega_(crs) over unordered distinct primes r,s>y with crs in original Omega_N. J_c=(k_c+2)(k_c+3)/2 where k_c is the number of rough prime factors of c. Original eta=ell^-A0. R72–73 mark band J=(y,Y], Y=exp(sqrt(L log y)), exclude primes dividing N. Write w_r=f_delta(r)/r, B=sum_J w_r~ell/2 (B is marker normalization, not B_c).

For eligible c and r in J with r not dividing c and rc<=D, each term of A_(rc)^kappa has actual m=crq with q a distinct rough prime and the true reflected prime N-m. Forgetting selectors only in the nonnegative bound A_(rc)^kappa<=A_(rc), each unordered pair {r,q} in B_c is counted at most twice as r varies. Consequently
    sum_{r in J, r∤c, rc<=D} A_(rc)^kappa <= 2 B_c. (74.2.1)
This is the original actual incidence, no replaced prime or weight. It is a subset of all B_c incidences; it is not a lower bound for B_c. The original masks may remove arbitrary terms.

For each valid insertion exact m-reference ratio is
    m_(rc)/m_c = w_r * (r-1)/(r-2) * log(N/c)/log(N/(rc)) >= w_r.
All denominators positive, r∤cN, rc<=D. Define T a(c)=(1/B)sum_{r in J, r∤c, rc<=D} w_r a(rc), zero contributions on invalid insertions. This is an averaging operator with missing-domain weights set to zero, not a stochastic model for the true primes. From (74.2.1),
    0<=Ta(c)<=2 B_c/(B m_c).
On original bad c, B_c<eta A_c, so
    Ta(c)<=2 C_E eta/B.                            (74.2.2)
This directly connects the R73 real core function to the original B supply, not just a generic density bound. In particular weighted positive overlap of a with Ta on bad cores is
    sum_bad (m_c/J_c) a(c) Ta(c)
       <= (2 C_E eta/B) G_bad.
This is a true overlap upper bound, not a bound on G_bad itself.

### 2. Correct original ABS denominator budget

We need the reference sum M_ref=sum_{eligible c} m_c/J_c. It is O(Z_N/ell²), not simply O(Z_N). Proof: as in R71, using Z_N=h_N delta N S_2(N), h_N bounded below and log(N/c)>=L/3,
    m_c/Z_N << (1/t) (f_delta(c)/c) prod_{p|c}(p-1)/(p-2),
where t=delta L. The total reference mass is O(1) after division by Z_N by R71 Euler bound. Tilt this positive Euler majorant by s^R(c), R(c)=#prime factors of c in J, fixed s>0. The local weight in the product is w'_r=w_r(r-1)/(r-2). Since sum_J w'_r=B+o(1) and sum_J (w'_r)²=o(1), the tilted sum divided by Z_N is O_s(exp((s-1)B)). Choose s=1/2, then the weighted mass with R(c)<B/2 is O(exp(-c_1 B))=o(ell^-2) for some c_1>0 by Chernoff. On complement k_c>=R(c)>=B/2 and J_c>>ell². Thus
    M_ref << Z_N/ell².                             (74.2.3)
This uses the explicit deterministic reference envelope and not an assertion that actual B_c has the expected mean. It does not require positive lower reference mass.

### 3. One-sided core insertion consumer of the original ABS

For any bad c, positivity and (74.2.2) give
    a(c) <= [a(c)-Ta(c)]_+ + 2 C_E eta/B.
Thus (74.2.3) yields
    G_bad <= sum_bad (m_c/J_c)[a(c)-Ta(c)]_+
                        + O((eta/B) Z_N/ell²)
          <= sum_all (m_c/J_c)[a(c)-Ta(c)]_+
                        + o(Z_N/ell²).             (74.2.4)
Cauchy gives another sufficient gate:
    G_bad <= sqrt(M_ref * sum_all (m_c/J_c)[a(c)-Ta(c)]_+²)
                       + o(Z_N/ell²).
This is a new direct original ABS consumer using the same actual a_N as R73, with correct original J_c weighting and no unknown denominators. It is a ONE-SIDED average insertion loss, not the R36 full V or an estimate of each pairwise gradient. No regularity of a or uniform actual B lower bound is assumed. For the stronger original rate o(Z_N/(t ell²)), the displayed error must also be improved; eta/B need not be o(1/t). Do not claim that stronger rate.

The R73 mixed derivative smallness does not by itself imply (74.2.4) is small: a function depending on rough-prime parity but independent of the small history can have zero mixed derivative yet a large one-sided insertion deficit. This is a generic model limitation, not an assertion about actual original masks. Conversely the one-sided gate is not a proof of the actual signed energy. The original ABS and signed energy remain separate obligations. Need actual lower/overlap control for the marked neighboring core supply or direct original ABS, and genuine signed arithmetic for energy. Stop optimizing reference insertion scales or proving more abstract inequalities without actual supply estimates.

Literature search: Friedlander--Iwaniec, Asymptotic sieve for primes https://arxiv.org/abs/math/9811186 and parity-sensitive polynomial prime sieve https://pubmed.ncbi.nlm.nih.gov/11038598/. Additional bilinear arithmetic input is essential; neither supplies the actual fixed-N labelled core comparison. Cross-domain one-sided deficit/positive operator viewpoint used only for deterministic inequalities proved above, not as a statistical independence theorem. No full PDF analyzed, no new external arithmetic theorem admitted in Ratios. No ABS/B/T4^sep/V^- or signed energy closure. NEW_PAID_ABS=0.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

192 nonprincipal additive/multiplicative energy identities with zero residue included (max relative floating error 1.2774453888895574e-14); 116 exact Mobius factorization checks; 6513 true finite prime-reflection label incidence checks using surrogate integer weights. These are supporting finite identities, not asymptotic tests or independent proof verification. Reproduce in Node:

    let bridge=0,maxerr=0,muChecks=0,labels=0;
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const mu=n=>{let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}return n>1?-s:s};
    for(const q of [5,7,11,13,17,19,23,29]){
      let g=2,lg=[];for(;;g++){let s=new Set();for(let j=0,v=1;j<q-1;j++,v=v*g%q)s.add(v);if(s.size===q-1)break;}
      for(let j=0,v=1;j<q-1;j++,v=v*g%q)lg[v]=j;
      for(let z=0;z<24;z++){
        let a=Array.from({length:3*q},(_,i)=>(i*13+z*7)%23-11);
        let F=Array.from({length:q},(_,r)=>{let u=0,v=0;for(let n=1;n<=a.length;n++){let t=2*Math.PI*r*n/q;u+=a[n-1]*Math.cos(t);v+=a[n-1]*Math.sin(t);}return [u,v]});
        let A=Array(q).fill(0);for(let n=1;n<=a.length;n++)A[n%q]+=a[n-1];
        let P=A.slice(1).reduce((x,y)=>x+y,0),C=A[0]-P/(q-1),left=F.slice(1).reduce((x,[u,v])=>x+(u-C)**2+v*v,0),right=0;
        for(let h=1;h<q-1;h++){let u=0,v=0;for(let n=1;n<q;n++){let t=2*Math.PI*h*lg[n]/(q-1);u+=A[n]*Math.cos(t);v+=A[n]*Math.sin(t);}right+=u*u+v*v;}
        right*=q/(q-1);let er=Math.abs(left-right)/Math.max(1,right);maxerr=Math.max(maxerr,er);if(er>1e-9)throw Error("bridge");bridge++;
      }
      for(let n=1;n<q;n++){if(mu(q*n)!==-mu(n))throw Error("mu");muChecks++;}
    }
    for(let N=120;N<=800;N+=2)for(let c=2;c<=Math.floor(N**(2/3));c++)if(mu(c)&&gcd(c,N)===1){
      let D=Math.floor(N**(2/3)),B=0n,S=0n,ps=Array.from({length:Math.floor(N/c)},(_,i)=>i+2).filter(p=>p>5&&prime(p));
      const weight=m=>BigInt(1+m%17);
      for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++){let r=ps[i],s=ps[j],m=c*r*s;if(27*m>=8*N&&27*m<=19*N&&mu(m)&&gcd(m,N)===1&&prime(N-m))B+=weight(m);}
      for(let r of ps)if(r<=29&&c*r<=D&&gcd(c,r)===1)for(let q of ps){let m=c*r*q;if(27*m>=8*N&&27*m<=19*N&&mu(m)&&gcd(m,N)===1&&prime(N-m))S+=weight(m);}
      if(S>2n*B)throw Error("labels");labels++;
    }
    console.log({nonprincipalBridgeChecks:bridge,maxRelativeError:maxerr,mobiusFactorChecks:muChecks,actualPrimeLabelIncidenceChecks:labels});

No independent recertification of inherited estimates, Lean or mathematical/peer review. Next R75: actual complementary full spectral source (paid R73 sector no longer a target), and actual original Ratios insertion deficit/signed mixed difference or direct ABS. Strong Goldbach NOT_PROVED.
