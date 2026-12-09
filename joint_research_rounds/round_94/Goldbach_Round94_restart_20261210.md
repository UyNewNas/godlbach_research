# Round 94 — complete retained rank-one dual sector and actual weighted tail-count moment

Date 2026-12-10. Parent 591637515690a80d29505bcdd06e95f4af43c8af. NOT_PROVED.
Spectrum 60%, Ratios 40% research priority, not measured compute. Original goals and R37.3–37.5 frozen conditions unchanged. Standalone report; previous files/index untouched. Full retained Delta=0 subsource is now paid, but Delta!=0, original full fourth norm, Ratios original ABS, V^- and signed energy remain OPEN. No independent certification of inherited results.

## 94.1 Spectrum — complete R92 retained rank-one subsource, using actual Mobius cancellation and rational additive energy

Retain R32/R41/R42/R55–93 original complete common physical source lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20,t=N/X. Original U_i(theta;t)=sum_m lambda_i e(-m theta). Original p~H primes, nu_H(p)<<1/H without renormalization, original output Z=sum_(p,r!=0)nu_H(p)/(Np) U1(r/p;t)U2(r/p;t)e(Nr/p), counting ell4 on X<=N<=2X. Q/P4 separate; historical SOURCE/final positivity/external inputs OPEN. R93 directly read. R91/R92 complete-source dual truncation V0=X^7/50<|v_i|<=V1=X^67/200, v_i=p h_i+r D_i, D_i=d_i n_i. On Delta=v1 D2-v2 D1=0, D_i=g a_i, gcd(a1,a2)=1, v_i=j a_i, j nonzero integer. Then g>=G_min=c X^17/50 for a sufficiently small fixed c depending on support constants, because D_i~B and |j a_i|<=V1. g<=CB. No new threshold optimization of original v cutoffs. Both signs j retained.

### 1. Extended rank-one physical source and its exact coefficient identity

For fixed original d_i,n_i with D_i=g a_i, write W_i(s)=chi_i(s) f_i(D_i K_i s/(Xt)), with the same true smooth k weights as R91 (any fixed original comparable scale constants retained). Other original factors Lambda(d_i)mu(n_i)rho_i(d_i/T_i)eta_i(n_i/M_i) are outside W_i. Let F_i(x)=(K_i a_i)^(-1) W_i(x/(K_i a_i)), and F=F1*F2 on R. As R93, support x~X/g, sup |partial_x^k partial_t^j F| <<_(k,j) (g/X)^(1+k) for fixed derivative orders. Define F_g(x;t) as the sum of these F over ALL original d_i,n_i,a_i with D_i=g a_i,gcd(a1,a2)=1, multiplied by the actual outside factors of both sides. It is independent of p. All D_i units mod p (d_i,n_i<p), hence g and a_i units. On row r!=0, j=r g mod p. Extend j to all integers in this residue class, so no j=0 or p-divisible j is included. Poisson in this residue class gives exactly
    sum_(j=rg mod p) hat F(j/p) = sum_(x integer) F(x)e(-g r x/p).
The RHS uses the original Fourier convention; check by expanding the comb. Thus for any g interval I independent of p,t the extended rank-one output equals the original nonzero-row consumer for the p-independent physical sequence
    A_I(m;t)= K1 K2 sum_(g in I, g|m) F_g(m/g;t).
It is supported on m~X, and its coefficient is nu_H(p)/(Np) hat A_I(r/p;t). Equivalently its real return per p is nu_H(p)/N [sum_(m=N mod p) A_I(m;t) - p^-1 sum_m A_I(m;t)]. This retains the exact nonzero-row centering, not an extra Q projection. All first t derivatives have the same envelopes. The extension to all j is undone below for the ENTIRE rank-one domain.

### 2. Uniform actual Mobius cancellation in F_g for g<=X^9/20

For each i and fixed d_i with Lambda(d_i)!=0 let h_i=gcd(d_i,g), d_i'=d_i/h_i, g_i'=g/h_i. The identity d_i n_i=g a_i implies uniquely a_i=d_i' b_i,n_i=g_i' b_i. Then mu(n_i)=mu(g_i')mu(b_i)1_(b_i,g_i')=1, including the case mu(g_i')=0. The coprime a1,a2 condition for fixed d1,d2,b2 is empty if gcd(d1',a2)>1, otherwise requires (b1,a2)=1. Thus the free signed variable b1 is restricted by gcd(b1,g1' a2)=1. Its length Y_i~ B/(g d_i')=M h_i/g is >=c X^1/20 on this g range. The modulus-like excluded prime product g1' a2<=X^C for a fixed C.

We use the classical Mertens theorem with arbitrary log savings, uniformly with such coprimality restrictions, as follows. For q<=X^C, mu(n)1_(n,q)=1=(mu*1_{q-smooth})(n), where q-smooth means all prime factors divide q (including 1). On z~Y>=c X^1/20, split this convolution at smooth divisor s<=sqrt(z), using ordinary Mertens at z/s>=sqrt(z) and sum_s 1/s=prod_(p|q)(1-1/p)^-1 <=L^O(1), L=log X. For s>sqrt(z), the trivial bound z/s and Rankin with sigma=1/log L give sum_(s>sqrt(z))1/s <=z^(-sigma/2)prod_(p|q)(1-p^(-1+sigma))^-1. The product is L^O(1): for p<=L², p^sigma<=e² and use the prime reciprocal bound (or harmonic bound with fixed exponent); for p>L² there are O_C(L/log L) such primes and p^(-1+sigma)<=e²/L². Thus the tail is smaller than every inverse log power. This proves arbitrary log saving uniform in q and comparable endpoints z, without any GRH, prime AP estimate or short-interval Mobius theorem.

For fixed g,d1,d2,b2, apply smooth partial summation to b1 on its original comparable window. The exact F_i formula simplifies to (K_i a_i)^-1 chi_i(x/(K_i a_i)) f_i(gx/(Xt)); hence its mixed derivative with respect to b1 is controlled by the scale Y1 of b1, and the same for F=F1*F2, eta_i and fixed x,t derivatives. In particular the weight for the b1 sum has sup plus total variation O_(k,j)((g/X)^(1+k)), after extracting the fixed outside factors. This follows by differentiating the smooth scaled kernel and integrating the convolution on its O(X/g) support; b1 derivative costs O(1/Y1). All support constants independent of fixed g and d_i. Therefore the b1 sum saves L^-A for any fixed A relative to its length, also for any fixed x,t derivatives. The remaining b2 sum is bounded by O(Y2).

Summing d1,d2 with actual Lambda weights costs at most L² relative to (B/g)²: for each side
    sum_(d~T_i) Lambda(d)/d' << L.
Indeed for prime-power d with base not dividing g, d'=d, and sum Lambda(d)/d<<1 by Chebyshev. For each prime base dividing g there are O(1) powers in the fixed comparable interval, and Lambda(d)/d'<=log(base); sum over such bases <=log g. All n_i, d_i support constants retained. This proves
    |partial_x^k partial_t^j F_g(x;t)| <<_(A,k,j) (g/X)^(1+k)(B/g)^2 L^-A
uniformly G_min<=g<=X^9/20, all x,t, for any fixed orders and A. This is ACTUAL signed Mobius cancellation, not positive pair counting or a generic Fourier cap.

### 3. Rational direction grouping and counting fourth norm for all small-g bands

For g~G within [G_min,X^9/20], let c_(g,p,r)(t)=nu_H(p) K1 K2/(Xtp) sum_(x integer)F_g(x;t)e(-g r x/p). Poisson summation in x, using the derivative bound just proved and support X/g, gives for any fixed A,D
    |c_(g,p,r)|+|partial_t c_(g,p,r)| <<_(A,D) X/(H² G²) L^-A (1+(X/g)||g r/p||)^-D.
This holds uniformly even if nearest rational center is 0. It uses discrete Fourier summation of the true smooth F_g, not an assumed row-independent arbitrary mask.

For every (g,p,r) choose nearest integer numerator to g r/p (fix ties deterministically), and reduce the rational center alpha=a/g modulo 1 to a'/v, v|g. Set delta=r/p-alpha modulo 1 with signed representative corresponding to this nearest center. Then (X/g)||g r/p||=X|delta|. Group all g in this band and original rows assigned to alpha, and demodulate:
    b_alpha(t)=sum_(g,p,r assigned alpha) c_(g,p,r)(t)e(X t delta).
This is exact at t=N/X: original output for this g band=sum_alpha b_alpha(N/X)e(N alpha). No approximation of original row phase, no support truncation and no separation assumption between all rational centers needed. The derivative of e(X t delta) costs O(X|delta|), absorbed by increasing D.

For fixed g and alpha, the distinct original r/p have circular spacing >>H^-2. Therefore the sum of (1+X|delta|)^-D over these rows is <<1+H²/X<<H²/X, by monotone tail integral comparison; this holds for any fixed alpha including zero. Since v divides g, at most O(G/v) possible g in band (v<=2G), so
    |b_alpha|+|b'_alpha| <<_A (G v)^-1 L^-A.
All coefficients and first derivatives uniform t. Group reduced denominators in dyadic v~Q, including v=1; Q<=O(G). Write the corresponding output Z_GQ(N)=sum_alpha b_alpha(N/X)e(N alpha).

Here the required elementary additive energy estimate for the *full* rational family (not a sparse set): for denominator bound 2Q, count ordered quadruples alpha1+alpha2=alpha3+alpha4 mod 1. Fix denominators q_i<=2Q and let l=lcm(q1,...,q4). Even with all numerators allowed (not necessarily reduced), the homomorphism from product_i Z/q_i to Z/l, (a_i)->sum_i eps_i(l/q_i)a_i, eps=(+,+,-,-), is onto since gcd(l/q_1,...,l/q_4)=1. Thus number of solutions is exactly product q_i/l. For a fixed l at most tau(l)^4 denominator quadruples, l<= (2Q)^4, and product q_i<=(2Q)^4. Hence
    E_4 <= (2Q)^4 sum_(l<=(2Q)^4) tau(l)^4/l << Q^4 log^16(2Q).
The last bound uses tau(n)^4<=tau_16(n), elementary prime-power binomial inequality or the array encoding of four divisor choices, and harmonic divisor summation. This self-contained estimate suffices. Literature search found the much more general Bloom–Maynard rational additive energy theorem in "A new upper bound for sets with no square differences", https://ora.ox.ac.uk/objects/uuid%3A59b5fda6-93f9-4ed7-a378-53a9dfea57b2/files/stx31qj685#page=2 (search excerpt, full PDF inaccessible); we do not invoke their theorem or analyze that PDF.

For each distinct pair frequency xi=alpha+beta mod 1, form B_xi(t)=sum_(alpha+beta=xi) b_alpha(t)b_beta(t). Then sum_xi(|B_xi|²+|B'_xi|²)<<_A G^-4 L^-A by the preceding energy count and b bound, absorbing fixed log powers. Each xi has denominator <=(2Q)^2, so distinct xi have spacing >>Q^-4. Dual additive large sieve with length O(X), applied to Z_GQ(N)^2 and its slow coefficient derivative via FTC and integral Minkowski in ell2, gives
    sum_N |Z_GQ(N)|^4 <<_A (X+Q^4) G^-4 L^-A <<_A L^-A.
Here G>=c X^17/50, so G^4>>X, and Q<<G. This is the ORIGINAL unnormalized fourth count, not normalized mean. Summing O(L²) g and denominator bands by ell4 Minkowski (take A arbitrarily large) pays the entire extended rank-one small-g output. No restrictions on prime versus composite reduced denominator, no artificial independence of rational teeth.

### 4. Independently pay the full extended large-g band and the actual truncation intersection

For g>=G_*=X^9/20 the unsigned envelope |F_g|+|F_g,t|<<(g/X)(B/g)^2 L² holds by grouping each D and sum_(d|D)Lambda(d)=log D. Hence for physical A=A_[G_*,CB] from step 1,
    |A(m)|+|A_t(m)| <<_eps X^(1+eps)/G_*,
    sum_m (|A|²+|A_t|²)<<_eps X^(3+eps)/G_*².
The sequence is common p-independent. Primal additive large sieve on original reduced r/p gives row energy of normalized coefficients E<<_eps X^(1+eps)/(H² G_*²); dual sieve with slow derivative gives counting squared norm <<_eps X^(1+eps)/G_*². R93 exact physical return and centering estimate applies verbatim at G_*: physical AP term bounded by X/(HG_*) times X^eps, since per p and shift l=O(X/H) g divides the nonzero m=N-lp, and each g contributes O(X^eps/g) after normalization; centering has same bound by sum_(g>=G_*) g^-2<<1/G_*. Thus fourth moment <<_eps X^(3+eps)/(H²G_*^4)=X^(-1/10+eps). This improves R93 by use of actual physical-source L2, not a free transfer of R77's unrelated hard mask.

Now undo the extended j-domain for all g>=G_min, not only large g. In dyadic g~G, a1,a2~B/G, and the union where either |j a_i|<=V0 has O(V0 B/G) triples (a1,a2,j) with j!=0 by grouping max(a1,a2), as R93. At fixed row p,r!=0 the congruence rg=j mod p fixes g modulo p, at most O(1+B/H) values. Thus uniform normalized coefficient and first derivative cap
    Cmax <<_eps X^eps K²/(XH²) V0 B/G_min (1+B/H)
         << X^(-23/20+eps).
For the GLOBAL absolute coefficient sum, count the same triples, now for every g in the band and each p (r uniquely determined if valid), giving
    C1 <<_eps X^eps K²/(XH²) H V0 B
        = X^(-37/200+eps)
per band; sum O(L) bands absorbed. Same cap for derivatives. Hence squared energy E<=Cmax C1<<X^(-267/200+eps); dual sieve gives counting squared norm X^(-7/200+eps). Uniform output amplitude <=C1 (and same slow derivative budget), so fourth moment <<_eps X^(-81/200+eps). This union of both low sides is paid exactly once. It is not inferred from the complete-product small-dual deletion, which need not commute with rank-one selection. The upper tail |j a_i|>V1 on either side is arbitrarily power small as R93, since smooth Fourier argument >=c X^1/100, number of outer tuples polynomial, j tail summable by sufficiently high Schwartz order, including t derivatives. The argument covers all g>=G_min. No retained rank-one term can have smaller g, as at start.

By Minkowski the entire R92 retained rank-one sector Z_(Delta=0) has counting fourth moment O_A(L^-A) for every fixed A, since the large-g and low intersection errors have power savings. Thus
    ||Z_original||_4=o(1) iff ||Z_ret,Delta!=0||_4=o(1).
This is a norm equivalence, not an uncontrolled difference of fourth powers, not a claim that all older masks commute, and not closure of the original four-distinct modulus correlation. NEW_FULL_R92_RETAINED_RANK_ONE_DOMAIN_PAID=1. Original nonzero determinant dual source (with all actual coupled amplitudes) remains open. STOP rank-one and threshold optimization; no extra credit for its overlapping subregions. Need genuine signed nonzero determinant estimate or original equivalent dense consumer and SOURCE/final positivity inputs.

## 94.2 Ratios — full tail divisor exponential-moment bound on actual reflected-prime source, and weighted low-mark deletion

Keep original fixed even N, R28–29/R36/R53–93 Omega_N, omega_m=log(N-m) f_delta(m), Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, histories and original ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), stronger rates unchanged. R93 read directly. L=log N,t=16 log L,delta=t/L,y=exp(4 log(t)/delta),u=L/log y,ell=log u,Y1=exp(L/ell²),V=N^1/100. R89/R90 actual unselected label family C=Arq<=N^9/20, central interval I_C, b=(N-P)/C true rough squarefree coprime C N, all original core restrictions, original multiplicity<=2 per C. W(C,b)=log P f_delta(Cb) on this actual source, zero otherwise; M=sum_labels M_C of R89 (nonnegative main mass). All conclusions uniform over label subfamilies. Original selection masks not changed. This is a new positive weighted estimate on the true unselected source; it does not give signed cancellation for arbitrary selectors.

### 1. Control the entire tail count even when products of the tail factors exceed BV range

Let R_tail(b)=#prime divisors of b exceeding Y1; R1(b) the R89 marks in (y,Y1] excluding p|N. On true squarefree support R_tail<=L/log Y1=ell². Let B_tail=sum_(Y1<p<=N)1/(p-1)=2log ell+O(1). For any integer k>=0, the actual factorial-subset sum restricted to d<=V is
    H_k=sum_labels sum_(d<=V,squarefree,P^-(d)>Y1,omega(d)=k,(d,CN)=1) sum_(b valid,d|b) W(C,b).
Then
    H_k << M B_tail^k/k! + O_A(N L^-A)
uniformly in k. Proof: use the R90 positive h=1 sieve argument for every C,d, with roughness up to y and moduli C d e<=N^.485 (e<=N^1/40). On the actual squarefree support f_delta(Cb)<=f_delta(C) by multiplicativity and f_delta(b)<=1; thus for an upper bound drop squarefreeness of b and coprimality masks after factoring out f_delta(C), not after claiming an identity. Fixed d is coprime C,N and sieve primes. Sieve dimension one, upper main <=constant |I_C|V_C(y)/(phi(C)phi(d)); summed with f_delta(C) this is <=M B_tail^k/k!, by positive Euler expansion. BV errors summed over C,d,e bounded by fixed divisor-weight multiplicity O(tau(j)^2) and ordinary weighted endpoint BV via Cauchy as R90. Uniform in k because restricting omega(d)=k only reduces the positive error sum. No prime distribution theorem above square-root level, no assumption of actual factor independence.

Now use finite combinatorics rather than try to expand all large divisor products inside BV. If R_tail(b)=r0>=r, choose k=floor(r/400). For r>=800, k>=r/800. For a uniformly chosen k-element subset of the r0 actual tail prime divisors, the expected log of its product is (k/r0) sum_(p|b,p>Y1) log p <=L/400. Markov implies at least half of those subsets have product <=V=N^1/100. This is a deterministic counting argument on the fixed prime-factor set of each integer b, not an assumption about how primes are distributed. The number of such subsets is >=(1/2) binom(r,k), and their products are distinct by squarefreeness. Hence actual weighted tail event mass satisfies
    sum_labels sum_(b:R_tail>=r) W(C,b)
       <= 2 H_k/binom(r,k)
       << M (2 B_tail/r)^k + O_A(N L^-A).
Use binom(r,k)>=(r/2)^k/k!, since k<=r/400. This covers all r>=800; smaller r can use H_0<<M+O_A(NL^-A).

For each fixed z>1 choose fixed C_z sufficiently large that r>=C_z(1+B_tail) implies (2B_tail/r)^(1/800)<=1/(2z), and r>=800. Then the main-term bound in the tail event is O(M(2z)^-r). Sum the elementary tail series for z^R_tail. The lower range costs z^O_z(1+B_tail) M, the upper range a convergent geometric series. The absolute BV errors multiplied by at most O(ell² z^ell²)=L^o(1) can be absorbed by selecting larger A, because ell²=o(log L). We have proved for every fixed z>1
    sum_labels sum_b W(C,b) z^R_tail(b) <<_z M (1+ell)^O_z(1) + O_A,z(N L^-A).
This genuinely bounds all tail divisor weights on actual true prime support even when many individual divisor products exceed BV, with no factorability requirement on the actual prime indicator. It uses factorial moments only for subproducts <=V and a deterministic subset argument. No claim of signed independence.

### 2. Actual low-mark mass and weighted deletion in the full R90 tail expansion

For the same actual labels, R89 factorial moments of R1 can be used to bound sum W 2^-R1, with the identical h-products of <=ceil(20ell)+1 marked factors and the same BV error estimates. To be explicit, expand (1-z0)^R1 at z0=1/2 to order k=ceil(20ell). Remainder bounded by (1/2)^(k+1) binom(R1,k+1). Before restoring weights, rough prime-log counts for h|b have main |I_C|V_C(y)/(phi(C)phi(h)) times 1+O(exp(-u/40)) and endpoint error. On these rough counts take the positive function 2^-R1; as above drop squarefree/coprime restrictions only in the upper bound, and factor f_delta(C) on actual source. Model finite product <=exp(-B_C/2), B_C=ell-2log ell+O(1) as R89. Factorial truncation errors <=(B_C/2)^(k+1)/(k+1)!, sieve amplification <=exp(B_C/2), and the BV error weights <=1 or fixed divisor multiplicities. All these errors are smaller than exp(-ell/2) up to a fixed ell power in the relative main term, and O_A(NL^-A) absolute. Markov at R1<=ell/2 gives actual positive mass
    sum_labels sum_(b:R1<=ell/2) W(C,b)
      << M exp(-(1-log 2)ell/2+O(log ell)) + O_A(N L^-A).
In particular this mass is << M exp(-c ell)+O_A(N L^-A) for some absolute c>0. No signed estimate on selected masks used.

The R90 exact tail expansion has total absolute coefficient per b equal to sum_(d|b,P^-(d)>Y1)2^omega(d)=3^R_tail(b). It is NOT bounded by 1 after splitting the divisor sum. Apply weighted Cauchy to the actual nonnegative measure W:
    sum_labels sum_(b:R1<=ell/2) W(C,b) 3^R_tail(b)
      <= (sum W 9^R_tail)^(1/2) (sum_(R1<=ell/2) W)^(1/2)
      = o(M)+O_A(N L^-A).
Here exponential decay in ell dominates any fixed ell polynomial from the full tail moment theorem, and mixed absolute errors are absorbed by taking larger A, since M<=N L^O(1) (use M_C<=N/phi(C), multiplicity<=2, harmonic bound). This is a new genuine payment of the ENTIRE weighted large-tail divisor expansion on mark-poor b, not merely the unweighted mass or a marginal estimate of a model. It applies to any further bounded actual selector in this positive cost, but R90's signed small-divisor payment remains unselected. Since R1(da)=R1(a) on actual tail d, one can restrict the remaining R93 large-divisor Type-II input to a with R1(a)>ell/2 (in particular a>y^(ell/2)), at error o(M)+O_A(NL^-A), before forming the second moment. Do not assert that the discarded error is small for each C relative to its M_C, or that it proves the remaining moment small. R93's large-gcd collision estimate still applies under this extra actual mask because it was a positive upper bound for absolute terms. No payment of actual small-gcd non-diagonal signed sum; original fixed selector, original ABS and V^- remain open. STOP further marginal count/threshold optimization; use this weighted support bound only to target actual surviving signed large-divisor arithmetic.

### 3. External Type-II review: reopened v2, but no growing-center theorem admitted

Actual web access succeeded for Lu, Wang, Wu, arXiv:2610.20242v2, https://arxiv.org/html/2610.20242v2 (HTML title/date Nov 19, 2026). Read abstract, equations (4.35), (4.38) context, slope localization around (4.58)–(4.62), Proposition 4.4 and Appendix A.1 statement and proof portions. This corrects R93's access limitation, not an independent certification of their claimed fixed +2 theorem. The fixed determinant coefficient gives bounded slope-neighborhood width in their localization; the exact indicator in their operator and its major-arc subtraction both must transform, along with weights, local congruences and high moments. Replacing 2 by N in the determinant enlarges the crude determinant support by N, losing the bounded-neighborhood argument unless one proves a new uniform estimate. Their Appendix A.1 is a rectangular primitive-vector counting theorem with squarefree congruence modulus S and explicit error proportional to S² times min(coordinate scales)^(-1/100) in normalized form. Plugging in a modulus comparable to N to handle R92's slope classes gives no saving at comparable polynomial coordinate lengths, and N need not be squarefree. Neither the line mapping R93 nor the theorem statement permits this uniform transfer. A source-specific different proof may avoid that modulus, but not obtained. No new external parity theorem admitted. The weighted tail moment above relies solely on inherited classical BV/fundamental lemma and finite combinatorics. NEW_ACTUAL_FULL_TAIL_EXPONENTIAL_MOMENT=1; NEW_ACTUAL_WEIGHTED_MARK_POOR_TAIL_COST_PAID=1; NEW_FULL_PARITY_CLOSED=0; NEW_SIGNED_ENERGY_CLOSED=0; NEW_PAID_ABS=0.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited unchanged; no frozen route restarted or investigated, cancelled old 37–50 not inherited. Rank-one payment is on retained spectrum source, not an admitted conductor restart.

## Executed finite diagnostics

44971 actual integer factor reparametrizations, 6561 exact finite modular numerator quadruple counts, 1470 finite subset expectation and Markov checks. Total 53002, all passed. These are supporting finite ingredients only, not proof certification or actual asymptotic signed estimates. Reproduce in Node:

    let reparam=0,energy=0,subset=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const lcm=(a,b)=>a/gcd(a,b)*b;
    for(let g=1;g<=60;g++)for(let d=1;d<=60;d++)for(let a=1;a<=80;a++)if(g*a%d===0){
      let h=gcd(g,d),dp=d/h,gp=g/h;
      if(a%dp||g*a/d!==gp*(a/dp))throw Error("factor");reparam++;}
    for(let q1=1;q1<=9;q1++)for(let q2=1;q2<=9;q2++)for(let q3=1;q3<=9;q3++)for(let q4=1;q4<=9;q4++){
      let l=lcm(lcm(q1,q2),lcm(q3,q4)),cnt=0;
      for(let a=0;a<q1;a++)for(let b=0;b<q2;b++)for(let c=0;c<q3;c++)for(let d=0;d<q4;d++)
        if((a*l/q1+b*l/q2-c*l/q3-d*l/q4)%l===0)cnt++;
      if(cnt!==q1*q2*q3*q4/l)throw Error("energy");energy++;}
    for(let r=2;r<=14;r++)for(let s=0;s<30;s++){
      let w=Array.from({length:r},(_,i)=>1+(i*13+s*7)%37),sum=w.reduce((a,b)=>a+b,0);
      for(let k=1;k<=Math.floor(r/2);k++){let n=0,good=0,tot=0;
        for(let m=0;m<1<<r;m++){let c=0,z=0;
          for(let i=0;i<r;i++)if(m>>i&1){c++;z+=w[i]}
          if(c===k){n++;tot+=z;if(z*r<=2*k*sum)good++;}}
        if(tot*r!==n*k*sum||2*good<n)throw Error("markov");subset++;}}
    console.log({reparam,energy,subset,total:reparam+energy+subset});

No independent recertification of inherited inputs, Lean verification or peer review. R95 entry: actual nonzero determinant retained-dual kernel with p uniquely dividing primitive determinant; original SOURCE and final positivity still open. Ratios actual signed large-tail Type-II on mark-rich a and small-gcd d,d', or original selector-specific/ABS/deficit input. Strong Goldbach NOT_PROVED.
