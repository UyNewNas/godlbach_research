# Round 65 — four-distinct product graph localization and direct adjacent-fiber transport

Date 2026-12-10. Parent 5cf534940a96bf835edaac564d3ce8322e02bdc6. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority (not measured compute). Preserve all original targets and R45–64 stopping signals, R37.3–37.5 frozen. Standalone restart record; no changes to prior archive index or files.

## 65.1 Spectrum — actual moving collisions on sparse arithmetic product graphs

### 1. Original source and accurate CRT pair inversion

Retain R32/R41/R42/R55–64 complete p-independent canonical smooth sequence
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~X^13/40, p~H=X^13/20. Original actual nu_H(p)<<H^-1 without prime renormalization; c_pr(t)=nu_H(p)U_1(r;t)U_2(r;t)/(Xtp), r!=0. Original Z_p(N)=sum_r c_pr(N/X)e(Nr/p), Z=sum_p Z_p; Q/P4 separate, historical SOURCE and final positivity OPEN. Use R64's FIXED nonnegative smooth majorant psi>=1 on [1,2] supported in (1/2,3), with t=N/X. R62's repeated-modulus classes already paid.

Use unordered distinct prime pairs p<q, product P=pq, which uniquely determines p,q by factorization. For 0<a<P with gcd(a,P)=1, write
    A_{P,a}(t)=c_{p,r}(t)c_{q,s}(t),
    r=a q^(-1) mod p, s=a p^(-1) mod q.
This is the exact unique CRT reindex of the pair frequency r/p+s/q=a/P mod 1. Both residues are nonzero. The two orders of each pair give factor 4 in full ordered four-distinct expansion, which is absorbed in bounds. Four distinct prime moduli exactly require gcd(P,Q)=1. For two pair frequencies a/P,b/Q, their signed difference is (aQ-bP)/(PQ) mod 1. Reduced h from R64 determines a=h Q^(-1) mod P and b=-h P^(-1) mod Q. This inversion produces actual coefficients, not a replacement by Kloosterman sums; no independence of them asserted.

### 2. An actual absolute weighted kernel bound with arbitrary fixed frequency selectors

Let G be a directed graph on these product moduli P~H², with edges restricted to gcd(P,Q)=1, and maximum in-degree and out-degree D_G (can depend on X). At each edge allow ANY fixed (N-independent) subset of the true a,b pairs, in particular the R64 middle collision mask or its intersection with other fixed conditions. We bound the smoothed contribution absolutely after doing the N sum, i.e. the sum of magnitudes of the true individual integrated terms; no cancellation or generic row independence is assumed.

For fixed integer A>=2 put
    C_i=sum_{j=0}^A sup_{1/2<=t<=3}|c_i^(j)(t)|,
where i=(p,r). By R64 fixed-order derivative energy bounds and the integral fundamental theorem of calculus in ell²(i),
    (sum_i sup_t|c_i^(j)(t)|²)^.5
      <= (sum_i|c_i^(j)(1)|²)^.5
         + integral_{1/2}^3 (sum_i|c_i^(j+1)(t)|²)^.5 dt
      <<_j X^-19/40 L^6.
Consequently Etilde=sum_i C_i²<<_A X^-19/20 L^12. No exchange of supremum and summed energy without this bridge. Let e_p=sum_r C_pr² and B_{P,a}=C_pr C_qs under the exact CRT mapping. Then
    sum_{a unit mod P} B_{P,a}²=e_p e_q.

R64's Poisson integration bound, product rule and fixed psi give
    |sum_N psi(N/X) A_{P,a}(N/X) conj(A_{Q,b}(N/X))
                e(N(a/P-b/Q))|
      <= C_A B_{P,a} B_{Q,b} K_X(a/P-b/Q),
    K_X(theta)=X(1+X||theta||)^(-A).
For fixed P,Q, sum over b mod Q of this kernel at any a/P is O_A(X+Q), using grid spacing 1/Q and summing decreasing shells, or integrate a decreasing envelope. Similarly columns have sum O_A(X+P). Because P,Q~H²>>X, both are O(H²). Unit restrictions and any fixed selector only reduce nonnegative kernel sums. Weighted Cauchy (Schur bound) gives for each graph edge:
    sum_{a,b allowed} B_{P,a}B_{Q,b}K_X(a/P-b/Q)
       << H² (e_p e_q e_r e_s)^.5.
Sum over directed graph edges, using Cauchy on the edge incidence relation and bounded degrees:
    sum_edges (e_p e_q e_r e_s)^.5
      <= D_G sum_{P=pq,p<q} e_p e_q <= D_G Etilde²/2.
Thus
    |T_G| <= sum of integrated magnitudes
       << D_G H² Etilde²
       << D_G X^-3/5 L^24.                         (65.1.1)
All actual coefficients, slow amplitudes and original prime weights remain in the true sum. The replacement by C_i is only in the final absolute upper bound. In contrast to R63, there is no need to hold either pair's frequency arc fixed, and the R64 middle mask is allowed simultaneously. The result is for the smoothed consumer, not automatically for the sharp original interval after selecting a signed subcollection.

### 3. Explicit arithmetic application and remaining obstruction

For fixed positive integers u,v and real J>=1, select the product relation |uP-vQ|<=J, gcd(P,Q)=1. Factorization uniquely identifies each product node; for each fixed P at most floor(2J/v)+1 integer Q satisfy the relation, and conversely at most floor(2J/u)+1 P. The graph maximum in/out degree is O(1+J) (no need for prime distribution). In particular at J=X^1/2:
    |T_{middle, |uP-vQ|<=X^1/2}| << X^-1/10 L^24.  (65.1.2)
This controls a true moving total frequency collision subset in the unresolved R64 middle window, including comparable close product denominators u=v=1. It requires no assumption about the relation between the individual frequency numerators. A fixed finite family of these product conditions can be unioned by summing degrees; arbitrary intersections/other fixed masks remain allowed because the kernel proof bounds integrated magnitudes. If combining with R63/R64 paid subsets, explicitly exclude overlap or use one partition; do not double count.

There is no proof that such graph relations cover the dominant arithmetic mass. The full graph has degree up to O(H²), for which (65.1.1) is O(X^7/10 L^24), not o(1). The R64 updated abstract coherent-spike counterexample is not defeated. Near equality a/P≈b/Q does not imply a low-degree relation on P,Q. A generic Diophantine approximation of P/Q with growing u,v has additional graph-degree cost, not a free reduction. Thus no complete new multiplicity class paid and no final proof. Remaining middle sector includes unrestricted product graph with actual coefficients.

Searched the actual web this round: Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums, https://link.springer.com/article/10.1007/s00039-026-00746-0 (search excerpt on bilinear Kloosterman bounds and modulus factorization); https://doi.org/10.1112/plms.12022 (dispersion and quintilinear Kloosterman estimates); https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12753 (bilinear Kloosterman bounds). These are literature leads only: the CRT inversion here gives coefficients depending on both prime factors of P and both factors of Q, not a verified trace-function bilinear form with admissible independent weights. None was invoked as a theorem in the derivation above. Stop low-degree graph cutoff optimization after (65.1.2); cannot close dense remainder by changing relation width alone. Original restart requires actual dense middle signed arithmetic or full historical SOURCE mapping with remaining consumers. NEW_FULL_MULTIPLICITY_CLASSES=0.

## 65.2 Ratios — directly compare original adjacent fibers rather than force absolute parity balance

### 1. Return to the precise original consumer

Fixed each sufficiently large even N. Retain original R28–29/R53–64 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, true P_N measure, full small history x, A_x, original v(m)=w_N(N-m)kappa_N(m) in [0,1], U=v(m)mu(B_y(m)), F(x)=E[U|X=x]. Original ABS and T4^sep/V^- unchanged. Read frozen R29 §1, §2 and §3 directly. Original active small prime coordinate ell0 belongs to P_C, ell0<=y, ell0->infty uniformly (lower end exp(1/delta)). Original edge e=(x0,x1) differs by this coordinate only: A_{x1}=ell0 A_{x0}. Actual heat-bath weight c_pi(e)=pi(x0)pi(x1)/(pi(x0)+pi(x1)); total mass Lambda_pi~lambda where lambda=sum_{ell0 in P_C}q_ell0->infty. Denote R count of marks in (y,z], z=floor(N^1/8); ell=log u, distinct from ell0 and lambda. R29.R11 R/ell->1 under true P_N. R28/R29 original energy D_pi(F)=sum_e c_pi(e)(F(x1)-F(x0))². No claim F itself must tend to zero; a constant F gives exactly zero energy.

R63/R64 compared one vs two marks INSIDE each fiber, a sufficient absolute parity balance route. Instead, use exactly normalized single mark in each of TWO ADJACENT original fibers. For every x define nonnegative measure
    Q_x(b)=E[ 1_{R>=1} v(m)/R * sum_{r marked prime |m} 1_{b=B_y(m)/r} | X=x ],
with zero summand when R=0. This auxiliary Q_x is distinct from original product comparison law Q on histories (call latter Q_hist below). Let M_x=sum_b Q_x(b)=E[1_{R>=1}v|x], F_*(x)=E[1_{R>=1}U|x]. Exact squarefree removal gives
    F_*(x)=-sum_b mu(b) Q_x(b).
Original weights and masks remain unaltered. By R29 concentration E_pi|F-F_*|<=P_N(R=0)=o(1). Both F,F_* bounded by 1, so R28/R29 bounded energy continuity gives D_pi(F)=D_pi(F_*)+o(lambda). No need to clip this exact per-m normalized extraction.

For adjacent edge e let C_e=sum_b min(Q_{x0}(b),Q_{x1}(b)), and L_e=M_{x0}+M_{x1}-2C_e=||Q_{x0}-Q_{x1}||_1. Here masses need NOT be equal; keep the total mass discrepancy exactly. Then
    |F_*(x1)-F_*(x0)|<=L_e<=2,
    D_pi(F)<=sum_e c_pi(e)L_e²+o(lambda)
           <=2 sum_e c_pi(e)L_e+o(lambda).         (65.2.1)
This is a direct sufficient bound for original signed fiber energy, weaker in purpose than demanding all F small; not a necessary condition, not a new target replacing ABS. For example if Q_x is independent of x the energy vanishes even if common signed mean is nonzero. On actual matched b, the one-mark original signs agree (-mu(b)), hence cancel in the adjacent DIFFERENCE. This is not R61's invariant graph at the same prime endpoint, nor R63 one-vs-two mark matching at the same history. Original small-coordinate history differs, so it compares genuinely different physical integers and exactly the original energy edges.

### 2. Exact arithmetic admission and negligible boundary obstruction

At a common b the two genuine integers and reflected primes have forms
    m0=A r0 b, m1=A ell0 r1 b, P_i=N-m_i in original central prime window,
    r0,r1 actual marked primes in (y,z], A=A_{x0}.
The central m window [alpha N,beta N], alpha=8/27,beta=19/27, forces
    alpha/beta <= r0/(ell0 r1) <= beta/alpha.
Since ell0 tends to infinity, r0!=r1 for sufficiently large N. Both r0,r1>y>=ell0, so gcd(r0,ell0 r1)=1 and gcd(N-P0,N-P1)=A b exactly. Original v and all chi/kappa selectors remain in Q_x; no artificial prime pairs. This is an actual weighted fixed-N prime pair problem with r0~ell0 r1. Comparing same b at fixed r0=r1 would be impossible; the multiplier must shift. The local history condition does not by itself create a matching.

We can pay the simple upper/lower mark-range obstruction in average edge mass without assuming relative concentration in EACH fiber. Put C=beta/alpha. Remove from the endpoint x0 the one-mark extraction with r0<=C y², and from x1 those with r1>=z/(C y). For r0>C y² we have r0/(C ell0)>y; for r1<z/(C y) we have C ell0 r1<z. These removals leave multiplicative windows for possible partner primes inside the original mark range (no claim those partners or reflected primes exist).

For the first removed set, J=(y,C y²] is within (y,z] eventually, and R29.R4 with s=2 plus prime Mertens gives E 2^{Omega_J}<<1 uniformly in N (sum_{q in J}1/q=O(1)). Thus E Omega_J=O(1). For the second, z/(C y)>=N^(1/9) eventually since y=N^o(1); at most 9 such distinct prime divisors can divide m<=N. Dividing either count by R on R>=1 gives o(1) in L1 under P_N by R/ell->1 and boundedness (split R>=ell/2, complement probability o(1)). Actual v<=1 does not worsen this. Let g(x) be the conditional mass of either discarded selection; 0<=g<=1, E_pi g=o(1). This g does not depend on ell0.

To transfer such a deletion to all original active edges, use R29.R12 Delta_edge=sum|c_pi-c_Qhist|=o(lambda), and original state TV e_N=o(1). Under the product Bernoulli law Q_hist, the weighted endpoint incidence equals
    sum_e c_Qhist(e)(g(x0)+g(x1))
      = E_Qhist[g(x) sum_{j active}(q_j 1_{x_j=0}+(1-q_j)1_{x_j=1})]
      <= E_Qhist[g(x)(lambda+K_C(x))],
where K_C=sum active x_j. Since E_Qhist K_C²<=lambda²+lambda and E_Qhist g=o(1) by TV, Cauchy gives o(lambda). Edge comparison adds at most 2 Delta_edge=o(lambda). Therefore the total true edge-incidence mass of the two rare boundary selections is o(lambda). Changes to the sum of L_e are at most this incidence mass by triangle inequality. This is a genuine average edge-weight deletion for the proposed adjacent-fiber consumer, not a payment of all L_e or of original signed energy.

### 3. What remains, and weight regularity warning

Unlike R64 uniform one-vs-two marks, the present comparison has no intrinsic different mark-count extraction size: both sides remove one mark, with multiplicative shift ell0 in the required partner range. But the necessary range deletion does not provide actual matching. Need an actual bound on the original weighted overlap C_e or directly on signed differences in (65.2.1). The arbitrary fixed w_N and chi_N have no established regularity (R29 §1). One cannot assert that a true prime pair permits similar weights, or that a positive prime count implies an L1 transport estimate. In fact an arbitrary bounded weight that encodes parity can defeat an absolute parity-balance assertion; such an alternative weight is NOT asserted to be the original fixed w_N. The present target is the original adjacent energy, not a new universal balance theorem.

Actual literature search this round: Friedlander–Iwaniec, Asymptotic sieve for primes, https://arxiv.org/abs/math/9811186 (abstract states an additional axiom beyond the classical sieve is used to overcome parity). No matching bilinear axiom proved for these actual weighted neighboring fibers. No external theorem beyond inherited R29 local moments and edge comparisons used. Stop R63 uniform cross-parity matching per R64. R64 maximum-mark calibration remains a candidate only; do not further optimize its macroscopic marginals. Continue direct adjacent-fiber arithmetic only if genuine weighted overlap or signed difference estimate is obtained. No new ABS/B/T4^sep/V^- or signed-energy closure, NEW_PAID_ABS=0. All original restart conditions retained.

## Frozen routes (unchanged)

37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination. Restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: only direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Full authoritative original conditions: ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

1344 degree checks (414 counted graph edges), 232560 reduced CRT numerator checks, 2402 adjacent-fiber transport checks with true finite prime reflections and surrogate unnormalized positive weights (2684 common-cofactor occurrences, 1131 nonzero overlap cases). These are finite integer/measure identities, not tests of original asymptotic weights or actual o(lambda) overlap. Reproduce in Node:

    let graphs=0,edges=0,crt=0,transport=0,matched=0,central=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
    const mu=n=>{let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}return n>1?-s:s};
    const ps=[11,13,17,19,23,29,31],products=[];
    for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++)products.push(ps[i]*ps[j]);
    for(let u=1;u<=4;u++)for(let v=1;v<=4;v++)for(let D of [0,10,30,80]){
      for(let P of products){
        let deg=0;
        for(let Q of products)if(gcd(P,Q)===1&&Math.abs(u*P-v*Q)<=D){deg++;edges++;}
        if(deg>Math.floor(2*D/v)+1)throw Error("degree");graphs++;
      }
    }
    for(let P of products)for(let Q of products)if(gcd(P,Q)===1){
      for(let b=0;b<Q;b++)if(gcd(b,Q)===1){
        for(let a of [1,2,3])if(gcd(a,P)===1){
          let h=a*Q-b*P;if(gcd(Math.abs(h),P*Q)!==1)throw Error("CRT reduced");crt++;
        }
      }
    }
    for(let N=100;N<=2500;N+=2)for(let ell of [3,5]){
      let Q0=new Map(),Q1=new Map(),F0=0,F1=0,M0=0,M1=0;
      const inc=(q,b,w)=>q.set(b,(q.get(b)||0)+w);
      for(let m=Math.ceil(8*N/27);m<=19*N/27;m++){
        if(!mu(m)||gcd(m,N)!==1||!prime(N-m))continue;
        let has=m%ell===0?1:0,A=has?ell:1,B=m/A;if(gcd(B,30)!==1)continue;
        let rs=[7,11,13,17,19,23,29].filter(r=>B%r===0);if(!rs.length)continue;
        let w=420*(1+m%3),q=has?Q1:Q0;
        if(has){M1+=w;F1+=w*mu(B)}else{M0+=w;F0+=w*mu(B)}
        for(let r of rs)inc(q,B/r,w/rs.length);
      }
      let C=0,L1=0,S0=0,S1=0;
      for(let b of new Set([...Q0.keys(),...Q1.keys()])){
        let a=Q0.get(b)||0,d=Q1.get(b)||0;
        C+=Math.min(a,d);L1+=Math.abs(a-d);S0+=mu(b)*a;S1+=mu(b)*d;
        if(a&&d){matched++;if(!mu(b))throw Error("squarefree");}
      }
      if(S0!==-F0||S1!==-F1||L1!==M0+M1-2*C||Math.abs(F1-F0)>L1)throw Error("edge transport");
      transport++;if(C)central++;
    }
    console.log({degreeChecks:graphs,graphEdges:edges,crtChecks:crt,edgeTransportChecks:transport,commonCofactorOccurrences:matched,nonzeroOverlapCases:central});

No Lean, independent mathematical review or peer review. Inherited R29/R62/R64 inputs not independently re-certified. No proof of full historical SOURCE or of Goldbach. Next R66: dense product-graph middle sector using true arithmetic, and actual adjacent-fiber weighted overlap or signed difference, without revisiting low-degree cutoffs or marginal-only arguments. NOT_PROVED.
