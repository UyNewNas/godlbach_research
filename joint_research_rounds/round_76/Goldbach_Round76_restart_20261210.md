# Round 76 — balanced semiprime auxiliary-denominator norm deletion and actual B-supply coverage bounds

Date 2026-12-10. Parent 4333d0761e634e36772929bc48bba6f0dc7e7f8d. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not measured compute. All original goals and R45–75 stops, R37.3–37.5 frozen conditions retained. Standalone new archive; previous files and index untouched.

## 76.1 Spectrum — a new composite denominator sector, with nonunits and shared factors paid

### 1. Domain

Retain original R32/R41/R42/R55–75 complete p-independent canonical smooth sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X.
Original nu_H(p)<<1/H, no prime renormalization. U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta), c_pr(t)=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0, Z(N)=sum c_pr(N/X)e(Nr/p). Q/P4 separate, historical SOURCE, final positivity/external inputs OPEN. R62 full actual row cap |U_i|+|partial_t U_i|<<X^27/40 L, L=log X, inherited.

NEW domain: R=X^9/50, auxiliary q=ab with distinct primes a,b in [R,2R], unordered a<b; Q=R²=X^9/25. To avoid confusion a,b here are primes, and j denotes a reduced numerator mod q. Select precisely original rows within circular distance C/X of j/q, (j,q)=1, for the same fixed C as R75. All teeth disjoint since reduced denominator spacing >>Q^-2, Q²=X^.72=o(X); also disjoint from R75's prime-denominator teeth since combined denominators <=O(X^.39) and spacing >>X^-.78. This is not extending a paid prime threshold. The original d<min(a,b), K_i<ab, while d,n,k can have nonunit residues. No assumption of positive coefficient mass. Each tooth has O(H²/X) actual rows. For large X, pq/X>>1 on actual p windows, so CRT h=1 gives accessible row pairs. 

### 2. Exact decomposition by gcd, and principal component

For |u|<=C, define U=U_i(j/q+u/X;t). Split the physical summands by gcd(m,q)=1,a,b,q, retaining their actual weights. The twist e(-um/X) is in all components. The unit part splits into its mean on the unit group and the Fourier transform of its centered residue vector (zero on nonunits). For a reduced j, the additive transform of the mean is P_unit/phi(q), since c_q(j)=1 for distinct prime factors. The gcd(m,q)=a part is an additive transform mod b of m/a restricted to units mod b; its mean term is -P_a/(b-1), since the nonzero residues sum to -1. Likewise gcd=b. The gcd=q part is independent of j, P_q. Define C_i(q,u,t) to be the sum of these four mean/constant contributions; V_i(j;q,u,t)=U-C_i exactly. Neither a primitive-character identity on nonunits nor an assumption A(0)=0 is used.

Actual principal bounds, also for all fixed u,t derivatives:
    |P_unit|<<_A X L^-A,
    |P_a|<<_A (X/a)L^-A, |P_b|<<_A (X/b)L^-A,
    |P_q|<<_A (X/q)L^-A,
hence |C_i|<<_A (X/q)L^-A.
Here is a direct proof including coprimality conditions. Since d<a,b, assign each required prime divisor of m to n if it divides n, otherwise to k. This partitions each gcd stratum into finitely many branches with n divisible by a product A of distinct assigned primes, n coprime to the excluded primes, and k divisible by a complementary product B (AB equals the required gcd). The k exclusions are harmless when summing n for fixed d,k. The branch where k divisible by ab is empty because k<ab eventually. Write n=A h, use mu(Ah)=mu(A)mu(h)1_{(A,h)=1}; h has a fixed smooth window of length comparable to M_i/A. Exclusion of either prime in h is handled by inclusion-exclusion and the exact recursion
    sum_{p|h} mu(h) W(h)=-sum_{(v,p)=1} mu(v)W(pv).
Applying this recursion to a forbidden prime removes the coprimality restriction as a finite alternating sum of unrestricted smooth Mobius sums with arguments multiplied by powers of a,b. All nonempty terms have total multiplier in n at most two prime factors counted with multiplicity: a^3,a²b,ab²,b³ >>M_i. The remaining n scale is therefore >=c X^(1/2-18/50)=c X^.14, and all fixed u,t derivatives and rescaled n-window variation bounded uniformly. Abel and classical Mertens log-power estimate give O_A((M_i/A)L^-A) for each branch n sum, even with exclusions. Summing actual d weights and k multiples of B (O(K_i/B), since nonempty B<=O(K_i), or B=1), gives O_A((X/(AB)) L^-A). This proves all four bounds. No uniform Mobius AP estimate required.

### 3. Joint centered energy for the unit part

R57 Mellin separation retains the actual smooth weights, and all bounded-order u,t derivatives (insert smooth factors before separating). For a character modulo q, the transform of the unit part is an integral of D_chi(v) M_chi(v) K_chi(v). The original dn sequence length B_i~X^27/40 has squared norm O_eps(B_i X^eps) by the divisor envelope, including imaginary-power weights. Additive Parseval for the centered unit vector, over ALL numerators mod q, is q/phi(q) times its nonprincipal multiplicative squared energy; restricting to reduced j only decreases it.

For primitive characters mod q=ab the multiplicative large sieve on all q<=4Q and Polya--Vinogradov for primitive K factor (Abel costs O(1+|v|)) yield, summing over all such q,
    J_unit,prim <<_eps (Q²+B_i) B_i Q X^eps
                 <<_eps X^27/40 R^6 X^eps = X^1.755+eps.
The q/phi(q) weights bounded and included in the standard large sieve. Primitive PV valid for composite modulus, not only prime. For imprimitive nonprincipal characters induced by a nonprincipal character mod a (or b), fix the other prime b. The dn sequence is restricted to (dn,b)=1, independent of a, of same length and squared norm. Large sieve on a~R costs (R²+B_i)B_i<<B_i². The K sum is a nonprincipal character sum mod a minus the sum over multiples of b, with both smooth windows and imaginary-power factors; each bounded by PV O((1+|v|) sqrt(R) L). Summing over the other prime gives
    J_unit,imprim <<_eps B_i² R² X^eps = X^1.71+eps.
All nonprincipal characters of squarefree two-prime modulus have conductor q, a or b. No principal character subjected to PV. In each displayed J, integrate the rapidly decaying Mellin transforms via ell² Minkowski. Bounds hold for the fixed mixed derivatives needed for the R71 two-variable supremum bridge.

### 4. Joint centered energy for the NONUNIT strata

For gcd(m,q)=a, partition into n divisible by a (write n=a n') with unrestricted k, and n not divisible by a with k=a k'. Exclude b from the remaining m/a by using characters mod b extended by zero. In each case after fixing a, the new dn product has length <=C B_i, squared norm <=B_i X^eps (coefficients retain actual mu and possible a exclusion). The k or k' factor has smooth weight and PV bound O((1+|v|) sqrt(R)L) for nonprincipal characters mod b. Mellin separation includes factor a in the original product, no change to the support variable m/X. Thus, using multiplicative large sieve on b~R, the joint nonprincipal energy of the centered additive transforms mod b, for fixed a, is O_eps(B_i² R X^eps). For reduced j mod ab each nonzero numerator mod b is repeated exactly a-1 times; sum over a~R costs another O(R). Consequently
    J_nonunit,a <<_eps B_i² R³ X^eps = X^1.89+eps.
The symmetric gcd=b term has the same bound. The gcd=q term is already in C_i. This correctly includes the nonunit residue support and repetitions, not a primitive large sieve on arbitrary imprimitive characters mod q. All derivative and Mellin integrations as above.

Combine using squared triangle inequality and the bounded-rectangle R71 fundamental theorem/Minkowski bridge (up to second t derivative, first u derivative and mixed derivatives):
    sum_q sum_(j,q)=1 sum_{k=0,1} sup_{|u|<=C,1<=t<=2}
                   |partial_t^k V_i(j;q,u,t)|²
      <<_eps X^(189/100+eps).                     (76.1.1)
We use the larger of the exponents, without claiming independence of different strata.

### 5. Original tooth energies

Set a_q,j(t)=sum_{original rows in tooth j/q} c_pr(t)e(Xt delta), with exact signed offset |delta|<=C/X. Split U_1 U_2=V_1 U_2+C_1 V_2+C_1 C_2. The original full U and C factors have cap O(X^27/40 L), including first t derivatives. The selected-row energy transfer and tooth Cauchy cost O((H²/X)²), normalization O((XH²)^-2) in squared energy, phase derivative O(C). Therefore
    E_V<<_eps X^(-4+27/20+189/100+eps)=X^(-19/25+eps).
For C1 C2, coefficient cap O_A(X/(Q²H²)L^-A), O(H²/X) rows per tooth, O(Q²) teeth in total; gives E_C<<_A Q^-2 L^-A. Thus for every fixed A
    E=sup_t sum_q,j (|a_q,j(t)|²+|a'_q,j(t)|²)
        <<_A Q^-2 L^-A,                            (76.1.2)
since Q^-2=X^-.72 and E_V has exponent -.76. Output Y(N)=sum_q sum_j a_q,j(N/X)e(Nj/q) exactly retains all selected original rows.

### 6. Full counting fourth norm: shared composite factors require a separate ledger

Write Y² as ordered pairs of auxiliary teeth. For fixed t classify their frequencies by the reduced denominator; for derivative use product rule. Below all coefficient-energy estimates include squared first derivative with the same order by Cauchy (or apply to products a'_q,j a_v,k and a_q,j a'_v,k separately). The sum of squares of ungrouped ordered product coefficients <=E². For each class use additive large sieve for distinct reduced fractions and the standard slow integral Minkowski bridge. Denominator bound D gives cost O(X+D²). Include constant frequency separately. There are only finitely many classes.

* Coprime q,v: denominator qv is a product of four distinct primes ~R^4; there are O(1) ordered factorizations into two semiprimes, each numerator determined by CRT. Grouped energy O(E²), cost O(X+R^8).
* Distinct q,v sharing exactly one prime: q=ab,v=ac with distinct a,b,c. Denominator lcm=abc. For fixed numerator mod abc the b,c components are determined and the a components have at most a choices. If a component nonzero, reduced denominator abc determines the prime triple and shared prime up to O(1) choices; multiplicity O(R), energy O(R E²), cost O(X+R^6). If the a component cancels, reduced denominator bc; there are O(R) possible shared a, each O(R) component choices, multiplicity O(R²), energy O(R² E²), cost O(X+R^4). No cancellation at the unshared prime factors because original teeth reduced.
* Same q=v: for numerator with reduced denominator q, at most q choices of ordered first numerator, energy O(R² E²), cost O(X+R^4). For reduced denominator a, each fixed q=ab contributes coefficient at any specified numerator bounded by e_q(t)=sum_j |a_q,j(t)|², by Cauchy on the complementary numerator pair. For a fixed a, sum over all b gives coefficient cap sum_(q:a|q)e_q, and there are O(R) numerators. Squared energy over all a thus <=O(R) sum_a (sum_(q:a|q)e_q)² <=O(R E²) (each q counted twice). For derivative replace e_q by sum_j (|a|²+|a'|²) up to constants. Cost O(X+R²). Constant frequency from same q has coefficient <=sum_q e_q<=E (and derivative O(E)), so squared counting norm O(XE²).

Check all costs at R=X^.18: X+R^8~X^1.44, (X+R^6)R~X^1.26, (X+R^4)R²~X^1.36, (X+R²)R~X^1.18, X. All <=O(Q^4)=O(X^1.44). Thus
    sum_{X<=N<=2X}|Y(N)|^4
       << Q^4 E² <<_A L^-A = o(1).                 (76.1.3)
Use bounded number of class norms in triangle inequality; classes may have overlapping output frequencies but this upper bound needs no orthogonality between them. This closes the ENTIRE new balanced squarefree semiprime denominator sector, including shared-factor pair collisions. As Minkowski in original counting ell4 gives ||Y||_4=o(1), the original target is equivalent to that on the complement of the union of R75 and R76 disjoint sectors. This is a norm deletion, not a claim that fourth powers differ by o(1) without a complementary bound. No original four-distinct p class or full SOURCE closure. No assertion of dominant mass. NEW_LOCAL_COMPOSITE_SECTOR_NORM_CLOSED=1; NEW_ORIGINAL_FULL_MULTIPLICITY_CLASSES=0.

STOP: balanced q=ab sector in stated range is paid, not a license to apply primitive sieve to all composite moduli or optimize scales endlessly. Need actual input on complementary full source. Literature checked via web: Kedlaya multiplicative large sieve formula (16.2.1), https://kskedlaya.org/ant/chap-largesieve2.html; classical PV/primitive character discussion https://openmaths.org/courses/NT-DIRL/NT-DIRL-04.html. Use classical theorem only; inherited Mertens/R62/Mellin not independently recertified. Cross-domain multiband demodulation is exact here, with factor-sharing frequency multiplicities accounted for as a graph, no assumed statistical independence. No full PDF analyzed.

## 76.2 Ratios — actual uniform B envelope and quantitative lower-supply parent coverage

Fixed each sufficiently large even N; retain original R28–29/R36/R53–75 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3 and original histories/masks. Original G_bad=sum_{B_c<eta A_c} A_c^kappa/J_c=o(Z_N/ell²), original signed energy and stronger rate obligations unchanged. NEW_PAID_ABS=0. Use R36 m_c=a0 f_delta(c) S2(cN)(N/c)/log(N/c), a0=11/27, A_c<=C_E m_c. R75 nu=A_c^kappa/J_c, mref=m_c/J_c, M=Z_N/ell², sum mref=O(M). R75 Bmark=sum_{y<r<=Y,r not dividing N} f_delta(r)/r~ell/2, Y=N^o(1), R(c) actual mark count. Distinguish Bmark from B_c.

### 1. Uniform actual two-rough-prime upper supply

For each eligible c let x=N/c>=N^1/3, h=log x. Actual B_c is an unordered pair sum r<s, primes >y, crs in Omega_N. For r fixed it is necessary r<=sqrt(beta x). For eligible r, (cr,N)=1 and r∤c by squarefreeness. Use the same R36 finite two-root Selberg upper sieve on the variable s in [alpha x/r,beta x/r] with true prime s and N-crs, dropping other masks ONLY for positive upper bound. Its interval scale x/r>=c0 sqrt(x)>=c0 N^1/6 and log(x/r)>=h/2-O(1). The R36 proof uses squarefree local roots 1 if p|crN, 2 otherwise and root-class integer error <=1 independent of coefficients. With z=floor((x/r)^1/8) both primes >z eventually; R36 error O(z^4) absorbed. The proof does not require cr<=D: it only needs the interval scale polynomial and the given coprimality/parity, both verified here. Thus number of s <=C S2(crN) (x/r)/log²(x/r). Original weight omega_crs<=L f_delta(c) f_delta(r), since r,s∤c distinct and f_delta(s)<=1. S2(crN)=S2(cN)(r-1)/(r-2), and L/h<=3. Therefore
    B_c << f_delta(c) S2(cN) L x/h²
           sum_{y<r<=sqrt(beta x),r prime} (f_delta(r)/r)*(r-1)/(r-2)
        << ell m_c.                               (76.2.1)
Last step uses prime Mertens, f_delta<=1, sum 1/r<=log(log N/log y)+O(1)=ell+O(1), singular multiplier uniformly bounded for r>y. If r range empty B_c=0. This is actual unconditional positive upper bound on original B_c, given inherited R36 sieve. It does not claim asymptotic, pointwise lower bound or small fluctuations. Compared to R36 A envelope, this is the original B envelope. No prime powers mixed into true prime slots.

### 2. Quantitative actual supply of parents after deletion

Define L_kappa={eligible c:B_c<kappa ell m_c}, kappa>=0 (use <= if desired, identical bound). Original R75 selected q0>=alpha N/D>Y and one-mark deletion Ddel(c)=sum_{r valid}nu(rc)/R(rc). R75 sharp incidence sum_r A_(rc)^kappa_selector<=B_c; use a different letter for threshold kappa than original selector superscript. R75 mark concentration makes all low R children (<Bmark/2) total deletion mass o(M), independent of parent set. For any L_kappa, since J_child>=J_parent,
    Ddel(L_kappa) <= (2/Bmark) sum_{c in L_kappa} B_c/J_c +o(M)
                   << kappa M +o(M).              (76.2.2)
Uniform for nonnegative threshold, with error independent of threshold. In particular the statement holds for kappa_N->0. This strengthens the earlier result only for the original bad-parent threshold: almost all deletion mass is supported on parents with B_c/m_c not vanishing relative to ell, in the double-limit sense lim_{kappa->0} limsup_N Ddel(L_kappa)/M=0. A fixed positive kappa only gives O(kappa) error, not o(1). No claim of lower bound on total selected label mass.

R75 aggregate incidence gives sum_c B_c/J_c >= Bmark sum_c nu(c)-o(Bmark M). Write H_kappa as complementary high-supply set. Using (76.2.1) with fixed constant C_B and low threshold,
    C_B ell sum_{H_kappa}mref(c)
       >= Bmark sum_c nu(c) - kappa ell sum_c mref(c) -o(ell M).
Hence
    sum_{H_kappa}mref(c)
       >= (Bmark/(C_B ell)) sum_c nu(c)
           -(kappa/C_B) sum_c mref(c)-o(M).         (76.2.3)
If actual nu mass has positive liminf relative to M, sufficiently small fixed kappa gives positive reference-weight coverage by genuine large B supply. This is a quantitative fixed-N actual positive coverage statement, conditional only in that last nonvanishing-mass interpretation. It does not say that the original label distribution is supported on these parents. Neither bound gives nu(bad)=o(M).

### 3. Attempt at same-parity double deletion: exact failure

Two successive mark deletions from an actual selected labelled integer m=c r s q0 leave parent c with original TWO-rough-prime supply only if one of r,s,q0 can be absorbed into c or otherwise removed while preserving an actual prime reflection. For the fixed m and parent c the remaining quotient is r s q0, three distinct primes. Unique factorization forbids it from being an original B_c term. This gives triple-prime supply, not the original B_c. A second deletion preserves rough parity but provides no admitted comparison for B_c. R75 good-parent result cannot be iterated as though Ddel itself were the original selected-label measure. Do not introduce a triple-prime goal or claim stationarity. This is why same-parity mass transport alone does not resolve the ABS coverage gap. Actual original bad-core mass or real signed mixed difference still required. No new ABS/B lower-deficit/T4^sep/V^- or signed-energy closure. R28 all-w obstruction remains, stronger o(M/t) not inferred.

Literature checked: Friedlander–Iwaniec asymptotic sieve https://arxiv.org/abs/math/9811186, abstract explicitly requires additional axiom to break parity. No matching actual fixed-centre bilinear supply theorem admitted. Upper sieve proof inherited from R36, not a new external theorem; no full PDF analyzed. Cross-domain mass-coverage viewpoint used only for deterministic incidence/upper bound, no probabilistic stationarity. STOP: no further generic transfer identities or higher deletion counts as substitute for original arithmetic.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics
132496 pair-frequency checks, 36 modulus-pair fiber maximum checks, 90 nonunit CRT compression Parseval checks (max relative floating error 8.864110799005169e-15), 6030 small-factor orientation checks on true finite prime reflections. Last diagnostic checks orientation identity, not the asymptotic sieve bound. Reproduce in Node:

    let crt=0,shared=0,nonunit=0,maxerr=0,labels=0;
    const ps=[5,7,11,13],gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const mods=[];for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++)mods.push(ps[i]*ps[j]);
    for(let q of mods)for(let v of mods){
      let counts=new Map(),l=q*v/gcd(q,v);
      for(let a=1;a<q;a++)if(gcd(a,q)===1)for(let b=1;b<v;b++)if(gcd(b,v)===1){
        let h=(a*(l/q)+b*(l/v))%l;counts.set(h,(counts.get(h)||0)+1);
        if(gcd(q,v)===1&&gcd(h,l)!==1)throw Error("coprime");crt++;
      }
      if(Math.max(...counts.values())>gcd(q,v))throw Error("fiber");shared++;
    }
    for(let r of [5,7,11])for(let s of [13,17,19])for(let seed=0;seed<10;seed++){
      let q=r*s,A=Array.from({length:q},(_,m)=>(m*13+seed*7)%19-9),B=Array(s).fill(0);
      for(let n=1;n<s;n++)B[n]=A[r*n];let direct=0,compressed=0;
      for(let a=1;a<q;a++)if(gcd(a,q)===1){
        let x=0,y=0;for(let n=1;n<s;n++){let th=2*Math.PI*a*r*n/q;x+=A[r*n]*Math.cos(th);y+=A[r*n]*Math.sin(th);}direct+=x*x+y*y;
      }
      for(let b=1;b<s;b++){let x=0,y=0;for(let n=1;n<s;n++){let th=2*Math.PI*b*n/s;x+=B[n]*Math.cos(th);y+=B[n]*Math.sin(th);}compressed+=x*x+y*y;}
      compressed*=r-1;let e=Math.abs(direct-compressed)/Math.max(1,compressed);
      if(e>1e-10)throw Error("nonunit");maxerr=Math.max(e,maxerr);nonunit++;
    }
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    for(let N=100;N<=500;N+=2)for(let c=1;c<=30;c++){
      let pairs=0,by=0;
      for(let r=7;r*r<=19*N/(27*c);r++)if(prime(r))
        for(let s=r+1;c*r*s<=19*N/27;s++)if(prime(s)&&27*c*r*s>=8*N&&prime(N-c*r*s)&&gcd(c,r*s)===1&&gcd(c*r*s,N)===1){
          pairs++;if(r<=Math.sqrt(19*N/(27*c)))by++;
        }
      if(pairs!==by)throw Error("orientation");labels++;
    }
    console.log({pairFrequencyChecks:crt,modulusPairFibers:shared,nonunitCRTChecks:nonunit,maxRelativeError:maxerr,smallFactorOrientationChecks:labels});

Finite diagnostics do not establish asymptotic sieve or source bounds. No independent mathematical/peer review, Lean or independent recertification of inherited estimates. R77 entry: actual complementary full spectral source and original Ratios weighted bad-core mass or signed mixed-difference, not more generic threshold/transport optimizations. Strong Goldbach NOT_PROVED.
