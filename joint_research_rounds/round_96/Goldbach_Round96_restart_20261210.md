# Round 96 — rank-two lattice budget on the actual nonzero determinant and direct full-Mobius marked transfer

Date 2026-12-10. Parent d08408f78fe94563f2538d38b18421f62f1f3606. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis, not measured compute. Preserve original arithmetic targets, previous stops and R37.3–37.5 frozen restart conditions. Standalone archive; prior files/index untouched. No new full original fourth-norm closure, ABS, V^- or original signed energy closure.

## 96.1 Spectrum — rank-two lattice counting for the surviving actual dual determinant

Keep R32/R41/R42/R55–95 canonical complete common source
lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i~B=X^27/40, H=X^13/20, t=N/X.
U_i(theta;t)=sum lambda_i e(-m theta), original p~H primes, nu_H(p)<<1/H without renormalization. Original Z=sum_(p,r!=0)nu_H(p)/(Np) U1(r/p;t)U2(r/p;t)e(Nr/p), counting ell4 on [X,2X]. R95 read directly; R94 rank-one payment retained in its proved scope. Original historical SOURCE, Q/P4 (separate) and final positivity/external inputs OPEN. Do not reopen rank-one or optimize R95 small-conductor AP cutoff as a proxy for the actual original goal.

Retain R92 actual dual v_i=p h_i+r D_i, D_i=d_i n_i, with V0=X^7/50<|v_i|<=V1=X^67/200 and Delta=v1 D2-v2 D1!=0. The same argument below also bounds the extended nonzero domain after sufficiently decaying tails. Write g=gcd(D1,D2), h=gcd(|v1|,|v2|), D_i=g a_i and v_i=h b_i. Then a_i are positive, b_i nonzero signed, and original r requires
    b_i=(r g inverse(h)) a_i mod p.
In the retained domain p is coprime to g,h (g divides unit D_i; |v_i|<p). All original weights remain, including the true d,n factors and the smooth Fourier amplitudes. No artificial independent residues or arbitrary choice of r introduced.

### 1. A rank-two occupancy bound, rather than the rank-one-inclusive rectangle count

For fixed p,r,g,h consider the index-p lattice
    L_s={(a,b) in Z²: b=s a mod p}, s=r g inverse(h) mod p.
In any centered rectangle |a|<=A, |b|<=V, if the lattice points contain two linearly independent vectors, then their total number is O(AV/p), with absolute constant. Otherwise the number of ordered pairs of independent vectors is zero. Proof: rescale the rectangle to the square [-1,1]²; the lattice determinant is d=p/(AV). Take a shortest nonzero vector u of the rescaled lattice, primitive and extendible to an integer lattice basis. Its length is at most sqrt(2). If two independent vectors exist in the square, one has a nonzero perpendicular projection onto u-perp, so the spacing d/|u| between lattice lines parallel to u is at most sqrt(2). Count the parallel lines intersecting the square by O(1+|u|/d) and points on each by O(1+1/|u|). Both additive ones may be absorbed by the just-proved bounds; their product is O(1/d). This argument works even for highly skew lattices and does not overestimate a surviving rank-one line as independent pairs.

Thus the number of ordered nonzero-determinant pairs in the rectangle is O((AV/p)²). Apply with A~B/g and V~2^j p/(K h), where j>=0 is a dyadic envelope on the maximum of the two scaled dual amplitudes |K_i v_i/p|. If j>=1 one of those arguments is comparable to 2^j. The uniform original Fourier Schwartz bounds then supply O_D(2^(-jD)) on the product of the two W transforms, also for a first t derivative. This holds even though W depends on actual d_i,n_i: its scaled smooth derivatives are uniform. For each D_i, sum the absolute outside weights by sum_(d|D_i)Lambda(d)=log D_i, without asserting cancellation of Mobius. The total absolute actual signed-coefficient contribution for fixed p,r,g,h, after summing j and retaining only independent vectors, is bounded by
    O(L² (B/(K g h))²)
before the original prefactor nu_H(p) K1 K2/(Np). Here L=log X. The integer counts are only upper bounds; exact gcd requirements and all cutoffs retained in the actual output.

### 2. Original counting norm budget on content bands

Fix dyadic bands g~G, h~J, with G,J>=1. Sum over at most O(GJ) integer contents. The normalized actual row coefficient c_{p,r}^{G,J}(t) of this NONZERO determinant subsource and its first t derivative satisfy
    |c|+|c'| <<_eps X^eps B²/(X H² G J)
              = X^(-19/20+eps)/(GJ).
This bound takes no generic complete-product energy for a subsource whose mask breaks product structure. Sum the squared cap over O(H²) original distinct rows, then use dual additive large sieve and slow FTC/Minkowski on [X,2X] as R62:
    E_{G,J} <<_eps X^(-3/5+eps)/(GJ)²,
    sum_N |Z_{G,J}|² <<_eps X^(7/10+eps)/(GJ)².
Also Cauchy over O(H²) rows gives sup_N |Z_{G,J}|² with the same bound, so
    sum_N |Z_{G,J}|⁴ <<_eps X^(7/5+eps)/(GJ)^4.       (96.1)
An independent global absolute count gives the same amplitude scale: in each scaled dyadic dual shell the total integer tuples before choosing p are O(B² Vdual²/(GJ)), where Vdual~2^j H/K. For retained nonzero determinant each tuple can choose at most one original p by R92 (|Delta|<<X^1.01<H²), and r is uniquely determined. Multiply by K²/(X H²) and the decaying dyadic factor to get O_eps(X^(7/20+eps)/(GJ)) for absolute coefficient sum. No improvement of the signed estimate from this agreement.

Natural nonzero determinant size at bounded scaled dual arguments is gh<<B/K=X^7/20, since p divides (v1 D2-v2 D1)/(gh). At the full retained cutoff gh<<X^9/25, and Schwartz tails beyond the natural scale decay. Thus the elementary fourth-norm exponent in (96.1) reaches zero only at the natural content boundary, and is positive in the interior. For example GJ=X^1/4 gives exponent 2/5; GJ=X^3/10 gives 1/5; GJ=X^17/50 gives 1/25. These are upper-bound budgets, NOT lower bounds on actual error, and the complete-source R62 bound may be better in other ranges. No actual new original interior norm closure or claimed cancellation. Stop using more gcd/content cutoffs to seek the core saving; the problem is signed lattice-pair correlations in these interior bands.

### 3. R95 physical Kloosterman reindex: what standard trilinear savings would cost

In R95 physical harmonic form the phase is e(kappa inverse(a1) x/a2), since its Bezout v=-inverse(a1) mod a2. For g=1, typical scales a1,a2~X^27/40, |kappa|~X^7/20 and x~X. These are now independent variable ranges with gcd(a1,a2)=1; the smooth W convolution weight still depends on all three variables. The classical Bettin–Chandee trilinear estimate for separated coefficient sequences has terms (AMN)^(7/20)(M+N)^(1/4) and (AMN)^(3/8)(AM+AN)^(1/8), multiplied by the three l2 norms and (1+|theta|A/(MN))^1/2. Source statement displayed in the journal article https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=9681&wshow=paper; original abstract https://arxiv.org/abs/1502.00769. With A=X^.35, M=N=X^.675, theta=x~X the multiplier is O(1). Even if separation were fully paid, the l2 norms using the original divisor envelopes cost X^(.85+eps). The two terms then have exponents 1.61375 and 1.615625. The physical kernel prefactor K²/X=X^-.35 leaves a bound of size X^1.265625+eps, worse than the R81 physical convolution envelope O(X loglog X) (and R94 rank-one is paid separately in the output norm, not necessarily pointwise). This is a budget calculation for this attempted approach, NOT an application of the theorem to coupled coefficients or an assertion of an actual pointwise bound. The exponent is not a lower bound for any method. Pascadi arXiv:2611.34917 abstract https://arxiv.org/abs/2611.34917 and the KMS bilinear hyper-Kloosterman journal abstract https://annals.math.princeton.edu/2017/186-2/p02 were also retrieved; no matching uniform coupled original fourth moment admitted. No PDF analyzed. Cross-domain technique: rank-two geometry of numbers and operator budget, rather than counting all points of a rank-one-dominated rectangular lattice. NEW_ACTUAL_RANK_TWO_CONTENT_BOUND=1, NEW_FULL_ORIGINAL_NORM_SECTORS=0. Need actual signed joint moment in the interior, not just a better generic count.

## 96.2 Ratios — direct full-Mobius marked transfer, with a rigorously canceling unreflected baseline

Keep original fixed even N, R28–29/R36/R53–95 Omega_N, omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, histories, ABS,V^-,T4^sep and D_pi(F)=o(lambda_N), stronger rates unchanged. R95 and original R24 ratios_round24.md directly read. R24 records the fixed-shift parity paper and its growing-shift limitations already, and original chi_N only as an inherited bounded selector from R23. No recovered extra regularity admitted. R91/R92 uniform-weight obstructions remain. Work on the true unselected R89/R90 subfamily C=A r q<=N^9/20, two distinct prime labels r,q>y, q>=alpha N^1/3, complete small part A, (C,N)=1, at most two ordered representations per C. True b=(N-P)/C in original central interval with rough squarefree coprime C N and original core cutoff, actual prime P=N-Cb. W(C,b)=log P f_delta(Cb) on this support, zero otherwise, M_C=f_delta(C)|I_C| V_C(y)/phi(C), M=sum_labels M_C. L=log N,t=16 log L,delta=t/L,y=exp(4 log(t)/delta),u=L/log y,ell=log u,Y1=exp(L/ell²), J1={prime s:y<s<=Y1,s not dividing N}. R1(b)=number of J1 factors. This route bypasses, rather than claims to close, the large-tail-divisor expansion; preserves full actual Mobius sign.

### 1. Actual mark extraction with error controlled on the true prime support

R89/R90 factorial prime AP calculation for h products of up to two marks, excluding divisors of C, gives the first two factorial moments of R1 on the enlarged rough prime-log support with weight f_delta(C). Their main terms are the elementary symmetric sums of 1/(s-1); B_C=sum_(s in J1,s not dividing C)1/(s-1)=ell-2log ell+O(1), uniformly. Sieve relative errors O(exp(-u/40)) times powers of B_C, and weighted endpoint BV errors O_A(N L^-A) after summing labels and marks (same modulus budget as R89, at most N^.45+.025+o(1); fixed divisor multiplicity). Expanding the nonnegative centered square (R1-ell)^2, the resulting main term is O(ell+(log ell)^2) M: model variance <=B_C and mean B_C. One may bound the actual nonnegative W-square sum by the enlarged rough prime-log support times f_delta(C) because f_delta(b)<=1, dropping squarefree and coprime masks only in this upper bound. Thus
    sum_C sum_b W(C,b)(R1(b)-ell)^2
        << M(ell+(log ell)^2)+O_A(N L^-A).
By Cauchy and R89 total positive supply bound, replacing the exact R1(b) by ell in a signed sum costs O(M/sqrt(ell))+O_A(NL^-A) after division by ell (log ell/sqrt ell tends zero). Mixed absolute errors absorbed by choosing a larger A since M<=N L^O(1). This also holds for an additional bounded selector in the error bound, but not the main-term comparison below.

For S_C=sum_b mu(b) W(C,b), use the exact squarefree identity
    R1(b) mu(b)=-sum_(s in J1,s|b) mu(b/s).
Write U_C(a)=sum_(s in J1,s not dividing C) W(C,s a), with W=0 unless ALL original constraints hold, including s not dividing a by squarefreeness. Then
    sum_C |S_C+ell^-1 sum_a mu(a) U_C(a)|
        << M/sqrt(ell)+O_A(N L^-A).                  (96.2)
This is full original Mobius on a (including the entire tail), not merely marked parity. No expansion with total variation 3^R_tail. The true mark prime s and reflected prime N-Csa both remain. This is the actual unselected medium-rough mark version of a Ramare transfer; unlike R24's original small-history auxiliary weight or R82's additional log label, it uses actual R89 rough marks with concentration on true support. No claim the identity alone supplies cancellation.

### 2. An unreflected positive baseline with the same summed first moments

For fixed C,s let L_{C,s}(a) be the indicator of original conditions on b=s a with the reflected-prime condition removed: a in the exact interval induced by I_C and core restrictions; a rough squarefree, coprime C s N; s in actual mark range and coprime C,N. Let V_rough(y)=prod_(p<=y)(1-1/p). Define
    v_{C,s}=f_delta(C) [C s/phi(C s)] [V_C(y)/V_rough(y)],
    V_C^*(a)=sum_s v_{C,s} L_{C,s}(a).
Here V_C(y) is R89's local prime sieve factor, distinct from V_C^*. Since s>y and s not dividing C,N, phi(Cs)=phi(C)phi(s). The reference count of integers a in that interval with roughness <=y removed is |I_C|/(Cs) V_rough(y), with relative o(1) and additive O(N^1/40) by the classical fundamental lemma at level N^1/40 (integer AP remainder <=1). Removing large square factors and extra primes dividing C,s,N costs O((N/(Cs))(1+u)/y) integers by the positive divisor count; this counts all a in the full comparable central interval, not just short truncated intervals. Multiply by v_{C,s}<<L^O(1); sum over C<=N^.45 and s<=Y1=N^o(1), so the additive sieve errors and large-divisor exclusions cost O_A(NL^-A), using harmonic sums for the exclusions. This proves
    sum_C |sum_a V_C^*(a)-M_C B_C|=o(ell M)+O_A(NL^-A).
The actual positive U_C has the same first moments to this accuracy by R89/R90 positive h=s prime AP sieve, restoration of actual rough squarefree masks and f_delta(b)=1+O(u t^-4). All those errors are summed over C and s before any asymptotic conclusion; no pointwise BV for each C claimed. Both profiles are supported on the same unreflected domain (U can vanish further). In particular
    sum_C |sum_a (U_C(a)-V_C^*(a))|=o(ell M)+O_A(NL^-A).
This is first-moment agreement, not an L2 claim or true pair correlation.

### 3. The unreflected baseline actually has full Mobius cancellation

We prove a uniform unreflected Mertens estimate at the needed length, rather than assume reference full parity independent of prime conditions. Fix C,s as above and let Z comparable to N/(Cs). Then Z>=N^.54 eventually, since C<=N^.45 and s<=Y1=N^o(1). For any endpoint Z in that comparable range, write
    mu(n) 1_(P^-(n)>y,(n,CsN)=1) = (mu * 1_E)(n),
where 1_E is the indicator of integers all of whose prime factors lie in the finite excluded prime set E={p<=y} union {p|CsN}. This exact convolution follows prime-power by prime-power. Split the convolution divisor w<=Z^.99 and w>Z^.99. Ordinary Mertens with arbitrary log saving on Z/w>=Z^.01 and sum_(w supported E)1/w<=L^O(1) pays the first part. For the second use trivial bound Z/w and Rankin parameter sigma=log u/log y. Its harmonic tail is bounded by
    Z^(-.99 sigma) prod_(p in E)(1-p^(-1+sigma))^-1.
Since sigma->0, the logarithm of the product over p<=y differs from the ordinary Mertens product logarithm by O(u): use prime reciprocal Mertens and partial summation on (p^sigma-1)/p (its integral against 1/(p log p) is O(u), including endpoint error O(u)); higher powers are bounded for sigma<1/4. Extra p>y dividing CsN cost O(u²/y). Thus the product is L^(1+o(1)), as u=o(log L). Moreover u log u=(4+o(1))log L by the original definitions. For Z>=N^.54 the Rankin tail is at most L^(1- .99*.54*4+o(1))=L^(-1.1384+o(1)). In particular
    |sum_(n<=Z,P^-(n)>y,(n,CsN)=1) mu(n)| << Z L^-11/10.
The squarefree restriction already follows from the Mobius coefficient. The same bound applies to the difference of two endpoints in the central comparable interval, regardless of its length. No claim of relative saving in an arbitrarily short interval.

Therefore the total absolute signed baseline error is at most
    O(L^-11/10 / V_rough(y) * sum_C M_C^full * B_C),
where M_C^full is the R89 main with the full central interval (only a positive envelope, not a change to actual cutoff). To make this explicit let T_N=delta N (N/phi(N)). Uniform V_C(y)<< (N/phi(N))/log y follows by comparison of local factors (p-1)^2/[p(p-2)]=1+O(p^-2) for p|C, and removing p|N factors. R88 Euler upper envelope gives sum_A f_delta(A)/phi(A)<<v0=4log t (drop A cutoff only positively), q>=alpha N^1/3 to N^.45 has bounded reciprocal-prime sum, r>y up to N^.45 costs O(ell). Thus sum_C M_C^full<<T_N ell. Since B_C<<ell and V_rough(y)^-1<<log y<=L,
    sum_C |sum_a mu(a) V_C^*(a)| << T_N ell² L^-1/10=o(T_N).  (96.3)
This is full reference Mobius, even after the true mark and original core cutoff, with a genuine uniform central-length estimate. It uses no fixed-shift prime parity theorem. It is a bound on the global explicit scale T_N, NOT necessarily o(M) for an arbitrary tiny label subfamily.

### 4. Remaining true prime-profile discrepancy, and why the original target is still open

Combining (96.2)-(96.3) gives
    sum_C |S_C| <= ell^-1 sum_C |sum_a mu(a) (U_C(a)-V_C^*(a))|
                  + O(M/sqrt(ell))+o(T_N)+O_A(N L^-A).
The full tail parity is still in mu(a). This is a direct signed discrepancy consumer, not a statement that original selectors have become smooth. As a sufficient, not necessary, condition one can bound the first term by
    ell^-1 sqrt((sum_C,a V_C^*(a)) * E_N),
    E_N=sum_(C,a:V_C^*(a)>0) (U_C(a)-V_C^*(a))²/V_C^*(a).
The baseline is positive on the support of U, so no missed zero denominator. The first factor is O(ell M+O_A(NL^-A)); a new genuine weighted variance bound E_N=o(ell M) at nonvanishing M would suffice for o(M) discrepancy. This variance involves actual two reflected-prime forms with a common a and true prime marks s,s'; first-moment equality or classical one-prime BV cannot establish it. Even this would not automatically pay the stronger original scale o(T_N) when M~T_N ell: the extraction error O(M/sqrt ell) itself is not o(T_N) in that case. Need sharper actual signed analysis or exact mark weight, and actual fixed w,chi, ABS,V^- and rates. No original target replaced by the new sufficient condition. Stop further marginal count/residue/mark-threshold optimization.

Literature actually retrieved this round: Lichtman–Teravainen, https://academic.oup.com/qjmath/article/73/2/729/6446139, abstract and search excerpts emphasize averaged shifts; function-field Chowla/twin-prime work https://annals.math.princeton.edu/2022/196-2/p01 concerns F_q[T], not integer fixed N. Neither admits the required fixed-N prime profile covariance. R24 directly confirms that the LWW fixed-shift preprint was already audited and a growing-shift caveat recorded; no new primary full-text validation or new theorem admitted. Cross-domain method: exact marked transfer plus positive baseline / weighted variance decomposition, with full unreflected signed mean proved via the smooth-divisor Rankin tail. NEW_DIRECT_FULL_SIGN_MARK_TRANSFER=1; NEW_UNREFLECTED_BASELINE_FULL_PARITY=1; NEW_FULL_ACTUAL_PARITY_CLOSED=0; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited unchanged. No frozen restart conditions met, no frozen files changed. Cancelled old 37–50 not inherited.

## Executed finite diagnostics
4268 rank-two congruence lattice occupancy tests (max observed #points*p/(AV)=9.444444444444445, checked against a loose bound of 32); 7293 exact squarefree full-Mobius marked extraction identities. Total 11561. Finite diagnostics support the respective elementary ingredients, not asymptotic certification. Reproduce in Node:

    let tests=0,maxRatio=0,extraction=0;
    const primes=[11,17,23,31,43];
    for(const p of primes)for(let s=1;s<p;s++)for(let A=1;A<=10;A++)for(let V=1;V<=10;V++){
      let pts=[];
      for(let a=-A;a<=A;a++)for(let v=-V;v<=V;v++)if((v-s*a)%p===0)pts.push([a,v]);
      let rank2=false;
      for(let i=0;i<pts.length&&!rank2;i++)for(let j=i+1;j<pts.length;j++)
        if(pts[i][0]*pts[j][1]!==pts[i][1]*pts[j][0]){rank2=true;break}
      if(rank2){let ratio=pts.length*p/(A*V);maxRatio=Math.max(maxRatio,ratio);
        if(ratio>32)throw Error("occupancy");tests++}
    }
    function factors(n){let f=[];for(let p=2;p*p<=n;p++)if(n%p===0){
      let k=0;while(n%p===0){n/=p;k++}f.push([p,k])}if(n>1)f.push([n,1]);return f}
    for(let b=1;b<=12000;b++){let f=factors(b);if(f.some(([p,k])=>k>1))continue;
      let R=f.filter(([p])=>p>=5&&p<=31).length,mu=(-1)**f.length;
      let lhs=R*mu,rhs=0;
      for(let [p] of f)if(p>=5&&p<=31)rhs-=(-1)**(f.length-1);
      if(lhs!==rhs)throw Error("mark extraction");extraction++}
    console.log({rankTwoChecks:tests,maxRatio,markExtractionChecks:extraction,total:tests+extraction});

No independent recertification of inherited results, Lean or peer review. R97 entry: actual signed rank-two determinant correlations (no further content threshold tuning) and true full-sign mark-profile discrepancy with original scales/selector obligations; alternatively direct original ABS/deficit. Strong Goldbach NOT_PROVED.
