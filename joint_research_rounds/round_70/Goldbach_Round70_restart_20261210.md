# Round 70 — joint rational-comb anti-concentration and original label-free coprime product consumer

Date 2026-12-10. Parent e004cdf4dcace3234a3302e8841376a5733f2ec0. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not measured compute. Preserve original arithmetic targets, R45–69 stops and R37.3–37.5 freezes. Standalone restart archive; old files/index unchanged.

## 70.1 Spectrum — a joint bound over ALL teeth of one actual rational frequency comb

### 1. Original source

Keep R32/R41/R42/R55–69 complete p-independent fixed smooth canonical sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20, t=N/X.
Original nu_H(p)<<H^-1, no prime renormalization, c_pr(t)=nu_H(p)U_i=1(r/p;t)U_i=2(r/p;t)/(Xtp), r!=0, where U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta). Z(N)=sum c_pr(N/X)e(Nr/p). Q/P4 separate; historical SOURCE, final negativity and external inputs OPEN. All fourth norms are original counting norms. R62 repeated classes remain paid. R68 common-source shifted Legendre example motivates the joint estimate; it is not actual Lambda mu. R69 single-character tests alone do not yield joint energy.

Let q be ANY auxiliary prime comparable to H, independent of the actual modulus index p. For fixed C>0 define the actual comb selector
    S_q={(p,r): r!=0, ||r/p-s/q||<=C/X for some 1<=s<q}.
The teeth are disjoint for large X. No assumed concentration of the full actual source in S_q. The following estimates concern the actual output Z_S obtained by selecting precisely these rows before any Q correction.

### 2. Actual multiplicative convolution and simultaneous additive energy

For real |u|<=C put V_i(s;u,t)=U_i(s/q+u/X;t). The sequence defining V has the original extra smooth factor e(-u m/X). By R57 Mellin separation the product of the original f_i and this factor separates on the log scale with a rapidly decreasing Fourier transform, uniformly for bounded u,t. A fixed number of u or t derivatives inserts bounded powers of m/X or derivatives of f_i, retaining fixed smooth compact support. For each Mellin variable v the multiplicative character transform on F_q^* factors into D_chi(v) M_chi(v) K_chi(v) (possibly conjugated characters, immaterial). D uses original Lambda(d), M original mu(n), K original smooth k factor, each times its log-phase. All d,n,k are positive and <q, hence no original m is divisible by q.

Let B=T_i M_i~X^27/40. The product D_chi M_chi is the multiplicative character transform of a common integer sequence supported on w=dn<=C' B. Its coefficients satisfy |a(w)|<<_eps X^eps by the divisor bound, uniformly in Mellin v. Group into residues mod q; each residue has O(1+B/q) actual integers. Multiplicative Parseval and Cauchy therefore give
    (q-1)^-1 sum_chi |D_chi M_chi|²
        <= C(1+B/q) sum_w |a(w)|²
        <<_eps X^(7/10+eps).
This uses actual prime powers in d and original mu(n), not a prime-only approximation.

For every nonprincipal chi the classical prime-modulus Burgess r=2 bound gives, by Abel on the smooth k weight times k^(iv),
    |K_chi(v)| <<_eps (1+|v|) K_i^1/2 q^(3/16+eps).
See https://arxiv.org/abs/1711.10582 (abstract explicitly states even stronger logarithmic refinement), or https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.12990. Only classical weaker estimate used. The Mellin transform decays rapidly enough to integrate the (1+|v|) factor in the ell² Minkowski inequality. In particular the ACTUAL complete residue vector A_i(a;u,t)=sum_{m≡a(q)}lambda_i(m;t)e(-u m/X), a!=0, has multiplicative nonprincipal energy
    sum_{a!=0}|A_i(a)-P_i/(q-1)|²
       = (q-1)^-1 sum_{chi!=1}|a_chi|²
       <<_eps X^(7/10+13/40+39/160+eps)
       = X^(203/160+eps).                         (70.1.1)
Here P_i=sum_a A_i(a), a_chi=sum_a A_i(a)conj(chi(a)); same bound for the derivative vectors. This is a JOINT estimate over all nonprincipal characters at a fixed q, not an addition of R69 individual shifted-character bounds. In particular principal removed BEFORE applying Burgess; do not use it for the principal character.

Since A_i(0)=0, ordinary additive Parseval gives the exact bridge
    sum_{s=1}^{q-1}|V_i(s;u,t)|²
       = q sum_{a!=0}|A_i(a)-P_i/(q-1)|² + |P_i|²/(q-1).
Trivial |P_i|<<X^(1+eps) suffices for the last term O(X^(27/20+eps)). Consequently
    sum_{s!=0}|V_i(s;u,t)|² <<_eps X^(307/160+eps). (70.1.2)
Uniformly in auxiliary q, bounded u,t, and any fixed u/t derivatives. Compared with X², save 13/160. For sup over u in [-C,C], use fundamental theorem of calculus at u=0 and integral Minkowski in ell²(s) with the u derivative:
    sum_s sup_{|u|<=C}|V_i(s;u,t)|² <<_eps X^(307/160+eps).
Same for t derivative by the mixed derivative estimate. This does not exchange sup and sum for free.

### 3. Consumer on the original rows; actual pointwise exclusion of a single comb

All original r/p have spacing >>H^-2, so each individual C/X tooth contains O(1+H²/X)=O(H²/X) rows. Therefore (70.1.2) implies
    sum_{(p,r) in S_q}|U_i(r/p;t)|² <<_eps (H²/X) X^(307/160+eps)
                                      = H² X^(147/160+eps).
Apply Cauchy to the two real physical U_i and original normalization:
    sum_{S_q}|c_pr(t)| <<_eps X^(-13/160+eps).
Hence uniformly for ALL N in the original interval and ANY auxiliary q~H,
    |Z_S(N)| <<_eps X^(-13/160+eps).               (70.1.3)
This directly excludes a constant-size pointwise contribution of the actual sequence from one entire nonzero comb of the type used in the R68 synthetic construction. It permits simultaneous moving teeth and arbitrary phases; no assumption of independent frequencies or signs. It is not a statement that the full actual output has a small pointwise cap.

To test sufficiency for the original stronger counting fourth norm, use R62 actual per-row bound |U_i|<<X^27/40 L and the above selected energy of the other side:
    sum_{S_q}(|c_pr|²+|c'_pr|²) <<_eps X^(-33/32+eps).
Original reduced-fraction additive large sieve and the slow-parameter integral Minkowski bridge give
    sum_N |Z_S(N)|² <<_eps X^(43/160+eps).
Using (70.1.3),
    sum_N |Z_S(N)|^4 <<_eps X^(17/160+eps).          (70.1.4)
This still has a positive exponent. Thus the POINTWISE gain is proved, but the comb has NOT been deleted in original counting fourth norm. It is not a disjoint payment in the signed four-distinct expansion; R62–69 ledger unchanged. No valid summation over arbitrary many auxiliary q. No proof of R67 restriction energy gate, no dense-sector closure. Stop further individual character/comb-width tuning. Next actual need: inter-comb correlations or an estimate paying the missing counting norm / original dense signed term; the 17/160 is a deficit of THIS estimate, not a lower bound on the true fourth moment.

### 4. Literature and cross-domain attempt

Web searches this round actually returned:
- Burgess formula https://arxiv.org/abs/1711.10582, journal formula https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.12990; classical r=2 admitted as above.
- Klurman/Mangerel/Teravainen-style short AP variance, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12546; search excerpt on multiplicative functions, not a ready-made theorem for the actual signed dyadic convolution.
- Multiband signal sampling, https://doi.org/10.1109/78.950786 and https://arxiv.org/abs/1003.2880: known-support reconstruction/stability motivates simultaneous comb treatment but does not furnish cancellation among actual arithmetic coefficients; no imported signal-processing theorem.
Only abstracts/search excerpts read; no full PDF analysis. The joint bound uses elementary finite Fourier identities, the classical Burgess estimate, and inherited fixed smooth Mellin and additive sieve. No new theorem about arbitrary coherent templates. NEW_FULL_MULTIPLICITY_CLASSES=0; actual comb pointwise gain proved, counting norm OPEN.

## 70.2 Ratios — remove the original selected large-prime labels and regroup the coprime signed consumer by the product of rough remainders

### 1. Actual unchanged source and exact selected-label mass

Fixed each sufficiently large even N. Retain R28–29/R53–69 original Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, true P_N, complete small history x with A=A_x, all original prime and support masks. F(x)=E[v(m)mu(B_y(m))|X=x], v=w_N(N-m)kappa_N(m), original ABS/T4^sep/V^- and signed edge energy unchanged. NEW_PAID_ABS=0. Use good states/edges of R69, A<=N^1/20, pi(x)>=Q_hist(x)/2, with o(lambda_N) bad edge budget. Denote original conditional positive mass P_x(b) as in R69, b=B_y(m). Original v<=1 and selected label q0 divides m, q0>=alpha N/D>=alpha N^1/3>y. Thus q0|b, and squarefreeness gives b=q0 d with (q0,d)=1, all d factors >y. The original selector is chi_N(P, A d,q0) and 1<A d<=D, P=N-A d q0 true prime.

Define the ACTUAL nonnegative selected-label pushforward
    H_x(d)=sum_{q0 true allowed prime}
        P_x(q0 d) w_N(N-A d q0) (log q0/log(A d q0))
                        chi_N(N-A d q0,A d,q0),
where every original label validity condition remains, including (q0,d)=1 and 1<A d<=D. All terms nonnegative by the original kappa selector. Here d is the label-free rough remainder, not the original c index or R65 marked b. Each labelled term is a real original contribution, and different labels of one m are counted with their original fractional weights. In particular
    sum_d H_x(d)=E[v|x]<=1,
    F(x)=-sum_d mu(d) H_x(d),                        (70.2.1)
exactly because mu(q0 d)=-mu(d). No R normalization, replacement label or artificial probability law.

For good histories R69 a_x<<A log y/(delta N) and P_x(b)<=a_x L. There are at most floor(beta N/(A d)) candidate integers q0 even if all prime and selector constraints are dropped in the upper bound. Hence
    H_x(d)<< L log y/(delta d).                     (70.2.2)
The pointwise cap is independent of the individual history normalizer; this is not a smoothness or independence estimate. Support 1<=d<=D/A. It follows also directly that sum_{d:r|d} H_x(d)<=P_x{b:r|b} for any rough prime r, because the total actual label weights at fixed b sum to v<=1. This permits the same shared-rough-prime bound as R69 for labelled pairs, with no multiplicity-of-label loss.

### 2. Coprime product regrouping of the original signed energy

For adjacent good edge e=(x0,x1), A1=l0 A0, put h_e(d)=H_x1(d)-H_x0(d) (signed real function), sum |h_e|<=2. The R69 coprime residual was on b=q0d and b'=q1d'. Replacing gcd(b,b')=1 by gcd(d,d')=1 changes only labelled pairs sharing some rough prime (possibly one of q0,q1); their total absolute mass is O(L²/(delta y)) by R69, since label weights sum to v<=1 at each b. No assumption that selected primes independent. Consequently the original squared contrast, with all surviving labelled weights unchanged, satisfies
    |F(x1)-F(x0)|²
      = sum_{gcd(d,d')=1} mu(dd') h_e(d)h_e(d')
        + O(L²/(delta y)).                         (70.2.3)
This is a different reindexing of R69's already paid shared-factor deletion, NOT another payment for it. It uses actual coprime squarefree remainders.

Group by t=d d'. Define
    K_e(t)=sum_{d|t, gcd(d,t/d)=1} h_e(d)h_e(t/d).
This is a signed unitary-divisor convolution, not an independent multiplicative test. It is supported on squarefree t with all prime factors >y and t<=(D/A0)². Exact bounds:
    sum_t |K_e(t)|<=4,
    |K_e(t)|<< (L log y/delta)² tau(t)/t.
First is absolute summation over ordered pairs, second follows (70.2.2) for each factor. Thus
    D_pi(F)=sum_{e good} c_pi(e) sum_t mu(t) K_e(t)+o(lambda_N).
                                                        (70.2.4)
This is an equivalent consumer of the original signed energy, not a claim each K_e nonnegative or smooth. The inner signed sum can have small negative error; actual energy is nonnegative. No generic Möbius estimate against arbitrary divisor-bounded weights is valid: e.g. a signed test proportional to mu itself can prevent cancellation. Even the special convolution form does not alone imply smallness: for a toy measure supported on one rough-parity class, the signed sum can be of constant size. This is not a counterexample to actual weights. The needed new input must use the two real prime conditions and original selectors in H_x.

### 3. Actual negligible tiny label-free remainders

The selected q0>=alpha N^1/3 is above the original R29 mark range z=N^1/8, so removing q0 leaves EVERY original mark unchanged: R(d)=R(m). Fix 0<a<1, define Y_a=exp((log y) u^a), u=log N/log y, ell=log u as in R64. Its local positive-moment consequence for the TRUE P_N is R_{Y_a}/ell -> a in probability, while R/ell ->1. If d<=Y_a then all marks of m are <=Y_a (none removed), hence R=R_{Y_a}. The P_N probability of this equality tends to zero since a<1. This is uniform over all actual selected labels, with no conditional per-history asymptotic. Thus
    E_pi sum_{d<=Y_a} H_x(d)=o(1).
The bounded conditional removed mass lies in [0,1]. R65 original edge-incidence comparison transfers it to o(lambda_N) over all true edges. In each product contrast the sum of absolute factors from the other side <=2, so deleting these d from (70.2.4) costs o(lambda_N) in the ORIGINAL energy. Can therefore restrict both d,d'>Y_a and t>Y_a² for a fixed a, without asserting a polynomial lower bound for d. No new closure of the remaining signed product kernel. This is the actual mark-count support result applied to original kappa labels, not a new truncation of the main arithmetic target. Do not optimize the threshold as a substitute for sign cancellation.

### 4. Actual attempted sign cancellation and stopping

Searched Lichtman–Teravainen https://arxiv.org/abs/2009.08969 (average over shifts, not fixed original N) and Friedlander–Iwaniec asymptotic sieve https://arxiv.org/abs/math/9811186 (additional axiom breaks parity); neither supplies the endogenous signed divisor-convolution kernel above. No imported new theorem. Coprime factorization turns the sign into ONE mu(t) but does not remove the original prime conditions N-A_i d_i q_i; cannot treat the kernel as independent of mu, nor infer cancellation by Mertens alone. No new ABS/B/T4^sep/V^- or signed-energy closure. Stop optimizing shared-factor deletion, tiny support thresholds or kernel envelope-only estimates; re-open only with actual weighted kernel cancellation, original dilation contrast, or original ABS/energy estimate. R28 all-w obstruction unchanged.

## Frozen routes unchanged

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative original conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

120 additive/multiplicative energy bridge tests, maximum relative floating error 2.641932245678798e-15; 1058 exact selected-label sign tests and 529 exact coprime product regroupings using small true prime reflections and surrogate integer weights. These are finite algebra tests, NOT certification of original asymptotic arithmetic, inherited TV or Burgess theorem. Reproduce in Node:

    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    const mu=n=>{let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}return n>1?-s:s};
    let energy=0,label=0,coprime=0,maxerr=0;
    for(const q of [11,13,17,19,23,29]){
      let gen=2;for(;;gen++){let S=new Set(),v=1;for(let j=0;j<q-1;j++){S.add(v);v=v*gen%q;}if(S.size===q-1)break;}
      let lg=[];for(let j=0,v=1;j<q-1;j++,v=v*gen%q)lg[v]=j;
      for(let t=0;t<20;t++){
        let d=Array.from({length:4},(_,i)=>(i*3+t)%7-3),
          n=Array.from({length:Math.floor(q*.8)},(_,i)=>(i*5+t*3)%11-5),
          k=Array.from({length:Math.floor(q*.5)},(_,i)=>(i+t)%5-2),A=Array(q).fill(0);
        for(let i=0;i<d.length;i++)for(let j=0;j<n.length;j++)for(let l=0;l<k.length;l++)
          A[(i+1)*(j+1)*(l+1)%q]+=d[i]*n[j]*k[l];
        const P=A.reduce((a,b)=>a+b,0);let add=0,mult=0;
        for(let s=1;s<q;s++){let x=0,y=0;for(let a=1;a<q;a++){let th=2*Math.PI*s*a/q;x+=A[a]*Math.cos(th);y+=A[a]*Math.sin(th);}add+=x*x+y*y;}
        for(let h=1;h<q-1;h++){let x=0,y=0;for(let a=1;a<q;a++){let th=2*Math.PI*h*lg[a]/(q-1);x+=A[a]*Math.cos(th);y+=A[a]*Math.sin(th);}mult+=x*x+y*y;}
        let rhs=q*mult/(q-1)+P*P/(q-1),err=Math.abs(add-rhs)/Math.max(1,add);
        maxerr=Math.max(maxerr,err);if(err>1e-10)throw Error("energy");energy++;
      }
    }
    for(let N=120;N<=1000;N+=2)for(let A of [1,5]){
      let ell=3;if(gcd(A*ell,N)>1)continue;
      let H=[new Map(),new Map()],M=[[],[]],sg=[-1n,1n];
      for(let i=0;i<2;i++){
        let a=A*(i?ell:1);
        for(let b=1;b*a<=19*N/27;b++){
          if(b*a<8*N/27||!mu(b)||gcd(b,30*N)!==1||!prime(N-a*b))continue;
          for(let q=7;q<=b;q++)if(b%q===0&&prime(q)&&a*b/q<=Math.floor(N**(2/3))){
            let c=b/q,w=BigInt(1+(b+q)%7);M[i].push({b,q,c,w});H[i].set(c,(H[i].get(c)||0n)+w);
          }
        }
      }
      for(let i=0;i<2;i++){
        let S=M[i].reduce((z,{b,w})=>z+w*BigInt(mu(b)),0n);
        let F=[...H[i]].reduce((z,[c,w])=>z-w*BigInt(mu(c)),0n);
        if(S!==F)throw Error("label");label++;
      }
      let C=new Map(),direct=0n,expanded=0n;
      for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let [c,w] of H[i])for(let [d,v] of H[j])if(gcd(c,d)===1){
        let t=c*d,z=sg[i]*sg[j]*w*v;C.set(t,(C.get(t)||0n)+z);direct+=BigInt(mu(c))*BigInt(mu(d))*z;
      }
      for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let x of M[i])for(let y of M[j])if(gcd(x.c,y.c)===1)
        expanded+=sg[i]*sg[j]*x.w*y.w*BigInt(mu(x.b))*BigInt(mu(y.b));
      let grouped=[...C].reduce((z,[t,w])=>z+BigInt(mu(t))*w,0n);
      if(grouped!==direct||expanded!==direct)throw Error("product");coprime++;
    }
    console.log({energyChecks:energy,maxRelativeError:maxerr,labelChecks:label,coprimeProductChecks:coprime});

No independent re-certification of inherited estimates, Lean, mathematical/peer review. R71 entry: actual inter-comb/dense signed correlation or restricted mixed fourth norm; actual original selected-label signed product kernel or original dilation contrast. Strong Goldbach NOT_PROVED.
