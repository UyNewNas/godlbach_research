# Round 92 — actual retained-dual determinant switch, core-only selector obstruction, and growing-center conjugacy audit

Date 2026-12-10. Parent 46f354857357e657a1ede55ce7ba418456f99a7b. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not metered compute. Preserve original arithmetic goals and R37.3–37.5 frozen restart conditions. Standalone record; previous files/index unchanged. No new full original norm sector, ABS, V^-, signed energy or Goldbach closure.

## 92.1 Spectrum — actual two-side retained-dual determinant switch

Retain R32/R41/R42/R55–91 complete p-independent canonical lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i~B=X^27/40, H=X^13/20, t=N/X. U_i(theta;t)=sum lambda_i e(-m theta); original nu_H(p)<<1/H, no prime renormalization. Original Z=sum_(p~H prime,r!=0) nu_H(p)U1(r/p;t)U2(r/p;t)e(Nr/p)/(Xtp), counting ell4 on X<=N<=2X. Q/P4 separate, historical SOURCE/final positivity/external inputs OPEN. R91 and R66 read directly. R91 small dual deletion already paid; do not apply it without new proof after arbitrary physical masks or prior centered projections.

1. Actual retained Poisson terms. Define D_i=d_i n_i and v_i=p h_i+r D_i in the exact R91 k-Poisson formula. Each D_i is a unit mod p because d_i,n_i<p. Set V0=floor(X^7/50), V1=floor(X^67/200). Retain V0<|v_i|<=V1. The upper tail omitted here is negligible to any fixed power in the original counting norm: the actual Fourier transform of the smooth k weight has uniform Schwartz decay in K_i v/p, also for its first t derivative. For each d,n, the v values are spaced by p. The smallest omitted argument is >>X^1/100. Summing the tail by monotone integral comparison gives arbitrary power decay by choosing a sufficiently large fixed derivative order. Original d,n absolute weight sum O(B log X), row and derivative count O(H²), original normalizer O(1/(X H²)); all remaining factors have polynomial bounds, so union of either tail is negligible even after summing O(X) output centers. No hard physical cutoff inserted. Both signs of v retained.

Define a_i(D,v;p,t)=sum_(dn=D) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i) hat W_(i,d,n,t)(K_i v/p), with W the R91 true k window. These are actual signed, p-dependent coefficients, not independent sequences. Exact truncated retained output:
    Z_ret(N)=sum_(p~H) nu_H(p) K_1 K_2/(Np)
         *sum_(D1,D2,v1,v2: p not dividing D1 D2, v_i in retained ranges,
                 v1 D2 = v2 D1 mod p)
              a_1(D1,v1;p,t) a_2(D2,v2;p,t)
              e(N v1 inverse(D1 mod p)/p).
Indeed each tuple determines its unique r=v1 inverse(D1) mod p, a nonzero row since |v1|<p and v1!=0. No change to original arithmetic weights or multiplicities. R91 yields ||Z-Z_ret||_4=o(1). This representation is a two-side same-modulus determinant switch, distinct from R66's four-modulus CRT identity; it does not prove their remaining correlations.

2. Divide determinant content before selecting p. Put Delta=v1 D2-v2 D1, g=gcd(D1,D2), h=gcd(|v1|,|v2|). Then Delta=gh Delta0 with Delta0 integer, gcd(p,gh)=1. Since |Delta|<<B V1=X^101/100, and p~H, any nonzero Delta divisible by an original prime p has at most one such prime: two different primes would have product >>X^13/10>|Delta|. Also p divides Delta0 and Delta0!=0, so gh<<B V1/H=X^9/25. In the nonzero determinant case one can sum over tuples first and define p as the unique eligible prime factor of Delta0, setting coefficient zero if none or if the original unit and support constraints fail. This is an exact divisibility reindexing, NOT an independent prime average or a signed estimate. In particular the selected p varies with all four variables and the inverse phase and amplitudes retain that dependence.

If Delta=0, write D1=g a1,D2=g a2 with positive coprime a1,a2. The equation v1 a2=v2 a1 implies v1=j a1, v2=j a2 for an integer j!=0, and h=|j|. Necessarily g>>B/V1=X^17/50. Thus the rank-one sector has actual shared physical D factor of at least this scale. It has not been paid in full counting norm: this lower bound is weaker than the large physical gcd cutoff X^9/20 in R77, and R77 was for a different physical mask, not a Poisson projection. No free transfer. The remaining nonzero determinant sector is genuinely constrained by the content inequality, but it is not small just because p is unique. Neither sector proved small in ell4. Do not claim they must individually be small for the original sum to vanish.

3. Literature applicability audit. Actual web reading: Pascadi, Sums of Kloosterman fractions and applications, arXiv:2611.34917, https://arxiv.org/abs/2611.34917, rendered HTML introduction, Theorems 1.1–1.2 descriptions and Corollaries 1.4–1.5. It reports N^(1/12-o(1)) saving in balanced fixed-numerator bilinear forms, uniform in |a|<<N^(4/3), and a trilinear small-numerator range A<<N^(1/14). Its unbalanced convolution AP Corollary 1.4 has residue range |a|<=x^(175/389). No independent proof review. The retained phase numerator N v1 has size at least order X^(1+7/50); even using B as the balanced length, B^(4/3)=X^9/10. More fundamentally the determinant condition couples D1,v1,D2,v2,p and the true amplitudes depend on p. Reciprocity or dividing Delta's content does not provide the independent coefficient factorization of these standard bilinear statements. The integer determinant equation corollary concerns two smooth weights and two arbitrary weights, not all four signed/coupled actual weights here. No theorem admitted for our remaining consumer. The same new paper is already recorded as an unverified lead in the frozen conductor file; this round does not investigate or restart that frozen route. The review here concerns only the spectrum route. HTML only, no PDF analysis. STOP treating unique prime-factor selection, determinant content or coordinate changes as a norm payment; need a real signed estimate on rank-one/nonzero determinant with actual weights, or the original dense consumer. NEW_DUAL_DETERMINANT_REINDEX=1; NEW_FULL_ORIGINAL_NORM_SECTORS=0.

## 92.2 Ratios — core-only parity selector obstructs a stronger uniformity strategy; fixed-shift parity paper and growing-center transfer

Keep original fixed sufficiently large even N, R28–29/R36/R53–91 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, histories and ABS,V^-,T4^sep,D_pi(F)=o(lambda_N) with stronger rates unchanged. Read R28/R29/R25 and R91, plus R25 archived source_INDEX. The reviewed older continuation records give w,chi in [0,1] with original masks, but no additional proven regularity or explicit constructive selector sufficient to admit a signed theorem. This is a bounded search of those files, not a claim that no such definition exists in any historical source. The source_INDEX also preserves the earlier original Ratios matrix target; no substitute goal or change to its status.

1. Strengthen R91 quantifier obstruction: fix w=1 and allow chi depending only on c. Work on the original squarefree source m=cq, q prime, eligible 1<c<=D; all other original support restrictions retained. Define two diagnostic selectors chi_s(P,c,q)=1_(mu(c)=s), s in {+1,-1}. They are fixed formulas, depend only on core c, and do not read P, q or N explicitly. They partition kappa_full of R91: kappa_++kappa_-=kappa_full. Not replacements of the original fixed selector. Assume original cutoff D>=beta N^13/20 as in R88/R91 (no assertion for smaller cutoff). R91 proves M_full=E_P kappa_full>=c_*>0. Let K_s(x)=E_P[kappa_s|X=x] in [0,1], zero on empty histories. On all selected terms mu(m)=-s, since c,q coprime and squarefree. Write A_x for complete small-factor history, B_y=m/A_x. Then mu(B_y)=mu(m)mu(A_x), hence with w=1,
    F_s(x)=-s mu(A_x) K_s(x).
This identity uses true arithmetic sign, no reference parity model. Under original product history law Q, flipping any active coordinate flips mu(A_x). Therefore exact product Dirichlet energy is
    I_Q(F_s)=sum_(i active) q_i(1-q_i) E_(Q_-i)(K_s(x0)+K_s(x1))².
Pointwise K0+K1>=(1-q_i)K0+q_i K1 since K nonnegative. Jensen over Q_-i gives each conditional expectation of squared sum >=(E_Q K_s)². Thus
    I_Q(F_s)>=(sum_i q_i(1-q_i))(E_Q K_s)².
State TV from R29 gives E_Q K_s=E_P kappa_s+o(1), and edge comparison transfers energies uniformly for |F_s|<=1 at error o(lambda_N). Since sum_i q_i(1-q_i)~lambda_N and M_++M_-=M_full>=c_*,
    max_(s=+/-) D_pi(F_s; w=1) >= (c_*²/4-o(1)) lambda_N.
At least one of the two fixed formulas has nonvanishing normalized energy along an infinite subsequence in the stated cutoff regime. No claim each sign separately does, or that either is the actual original selector. This strengthens R91: uniformity across all bounded core-only selectors is already false even with identically one, smooth, fixed w. Merely establishing regularity of w is not sufficient if chi remains arbitrary. This is a true-source obstruction to an enlarged strategy, not a disproof of original fixed-mask Ratios or Goldbach. STOP both arbitrary-bounded-w and arbitrary-core-selector uniform proof strategies in the stated regime; need actual original chi structure or estimate for the fixed pair. R91 nonvanishing mass depends on inherited R88 supply proof, not independently recertified.

2. Relevant recent preprint and scope check. Actual web reading: Guangshi Lu (Lü), Zhiwei Wang, Jie Wu, On the Hardy–Littlewood–Chowla conjecture, arXiv:2610.20242, https://arxiv.org/abs/2610.20242 (rendered HTML states Nov 20, 2026 version). It claims the unweighted fixed shift +2 Mobius-prime correlation is o(x) in log-prime normalization, with equal signs among squarefree shifted primes. Read introduction, Proposition 4.2 context, §4.1 determinant-square reduction (4.5),(4.8), and Proposition 4.3 conjugacy (4.18)–(4.26), not a full proof certification. Treat as an unverified research lead, not an accepted input. The paper factors selected prime products a,b from mn+2 and rs+2, so equality of quotients gives bmn-ars=2(a-b). For our actual reflected kernel P=N-Cda, the corresponding reflection with two extracted marked factors a,b and two Vaughan products mn,rs satisfying (N-mn)/(C a)=(N-rs)/(C b) gives
    bmn-ars=N(b-a).
This is the exact sign and coefficient; C cancels, but the integrality, positive quotient, original masks and P or artificial Vaughan weights must be retained. Conversely when gcd(a,b)=1, the determinant identity gives a|(N-mn), b|(N-rs), but divisibility of their quotients by C and other original masks are EXTRA requirements. Do not infer equivalence without them. The paper's coefficient 2 is replaced by the growing center N, not by a fixed shift. The marked factor scales, original rare weighting f_delta, conditional histories and selected core restrictions also differ. No direct application of fixed +2 theorem to the original R90 large-divisor signed subtotal or actual regression.

3. Exact partial generalization of the paper's parity conjugacy on unit-coordinate blocks. For integer primitive vectors P=(u,v), Q=(u',v') with gcd(u,N)=gcd(u',N)=1 and det(P,Q) divisible by N, equality of slopes v/u=v'/u' mod N follows. For any residue j mod N define lattice L_j={(u,v):v=j u mod N}, restricting to gcd(u,N)=1. On this lattice define the bijection
    T_j(u,v)=(u,(j u-v)/N).
Its inverse is (u,w)->(u,j u-N w). For unit u mod N, gcd(u,v)=gcd(u,w), so primitivity is exactly preserved. For P,Q in same L_j, det(T_j P,T_j Q)=-det(P,Q)/N. Thus in the corresponding unit-coordinate determinant blocks one may normalize a coefficient +/-N to a unit by this exact integer lattice change. However the actual state space is split into up to N slope classes, rather than the single odd-coordinate parity class used for coefficient 2 in Proposition 4.3. The transformed domains are N-dependent thin skew regions; weights, congruences and actual masks must also be transformed, and nonunit first coordinates need their own accounting. No uniform moment bound or good-state estimate for this split has been proved. Cannot transplant the fixed coefficient theorem by just rescaling. This provides a precise possible research bridge with a real outstanding cost, not an admitted new analytic input. No full PDF analysis or assertion of peer review/validity of the new preprint. Other shifted-prime average work (Lichtman–Teravainen https://arxiv.org/abs/2009.08969, journal https://academic.oup.com/qjmath/article/73/2/729/6446139) explicitly requires an average over the shift entering mu; it also does not supply the fixed growing center. No new R90 large-divisor signed estimate, original selected energy or ABS/V^- closure. STOP asserting that fixed-shift sign cancellation or generic lattice conjugacy supplies the original fixed-N weighted parity. Reopen on actual uniform growing-center Type-II moment with full original masks, or original fixed-selector signed/ABS input.

## Frozen routes unchanged
Read authoritative joint_research_rounds/round_37/stopping_signals_round37_3_5.json directly at parent.
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Cancelled old 37–50 not inherited. No frozen restart condition met or frozen file modified.

## Executed finite diagnostics
239500 integer dual determinant/content/eligible-prime tests, including 1774 rank-one and 237726 nonzero cases (subcounts, not additional tests), and 140 finite product probability energy lower bound tests. Total 239640. All passed. The unique-prime assertion is tested when |Delta|<H². No asymptotic or external theorem verification. Reproduce in Node:

    let checks=0,rank=0,unique=0,energy=0;
    const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true};
    for(let H of [17,23,31]){let B=H+4,V=5;
      let ps=Array.from({length:H+1},(_,i)=>H+i).filter(prime);
      for(let D1=1;D1<=B;D1++)for(let D2=1;D2<=B;D2++)
        for(let v1=-V;v1<=V;v1++)if(v1)for(let v2=-V;v2<=V;v2++)if(v2){
          let g=gcd(D1,D2),h=gcd(v1,v2),delta=v1*D2-v2*D1,nn=0;
          for(let p of ps)if(D1%p&&D2%p&&v1%p&&v2%p&&delta%p===0){
            nn++;if(delta%(g*h*p)!==0)throw Error("divisibility");
            if(delta&&g*h*p>2*B*V)throw Error("bound");
          }
          if(delta&&Math.abs(delta)<H*H&&nn>1)throw Error("unique");
          if(!delta){if(v1%(D1/g)||v2%(D2/g)||v1/(D1/g)!==v2/(D2/g))throw Error("rank");rank++;}
          else unique++;checks++;
        }
    }
    for(let n=1;n<=7;n++)for(let seed=0;seed<20;seed++){
      let q=Array.from({length:n},(_,i)=>(1+(i+seed)%8)/10),N=1<<n,
        K=Array.from({length:N},(_,x)=>((x*7+seed*11)%31)/30),
        prob=x=>q.reduce((s,p,i)=>s*((x>>i&1)?p:1-p),1),
        m=K.reduce((s,k,x)=>s+k*prob(x),0),lam=q.reduce((s,p)=>s+p*(1-p),0),E=0;
      for(let i=0;i<n;i++)for(let x=0;x<N;x++)if(!(x>>i&1)){
        let pr=prob(x)/(1-q[i]),y=x|(1<<i);E+=q[i]*(1-q[i])*pr*(K[x]+K[y])**2;
      }
      if(E+1e-10<lam*m*m)throw Error("energy");energy++;
    }
    console.log({checks,rank,nonzero:unique,energy});

No independent recertification of inherited results, Lean or peer review. R93 entry: actual signed determinant-domain estimate with original amplitudes; Ratios recover actual fixed chi and w provenance and attempt growing-center Type-II transfer with unit and nonunit classes and explicit full costs. No further auxiliary identity work credited as closure. Strong Goldbach NOT_PROVED.
