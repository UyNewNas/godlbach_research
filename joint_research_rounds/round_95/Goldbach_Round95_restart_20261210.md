# Round 95 — nonzero-determinant quadrature defect, and actual tail-residue joint marked parity

Date 2026-12-10. Parent 70a7f91038d0e979844afc59a0613c39d196de61. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not measured compute. Original targets and R37.3–37.5 frozen restart conditions unchanged. Two independently described research routes in a standalone record; previous files/index untouched. No new full original fourth-norm sector, original ABS, V^-, or signed-energy closure.

## 95.1 Spectrum — exact nonzero determinant return as a lattice quadrature defect, and arbitrary-power cancellation in smooth small-modulus APs

Keep R32/R41/R42/R55–94 original complete common physical source lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20,t=N/X. Original U_i(theta;t)=sum lambda_i e(-m theta), original prime p~H and nu_H(p)<<1/H, no renormalization. Original Z=sum_(p,r!=0) nu_H(p)/(Np) U1(r/p;t)U2(r/p;t)e(Nr/p), original unnormalized counting ell4 on [X,2X]. Q/P4 separate; historical SOURCE/final positivity/external inputs OPEN. R94 directly read. Inherit the complete retained rank-one payment in its proved scope, not as independent recertification. Here return the ENTIRE nonzero determinant sector by extending the Poisson sums; carefully account for distinction between this and the retained truncations.

### 1. Exact two-dimensional integer change of variables, including actual coupled phases

For fixed original d_i,n_i, put D_i=d_i n_i=g a_i, g=gcd(D1,D2), gcd(a1,a2)=1. Use W_i(s)=chi_i(s) f_i(D_i K_i s/(Xt)), with original factors Lambda(d_i)mu(n_i)rho_i(d_i/T_i)eta_i(n_i/M_i) outside. Define F_i(x)=(K_i a_i)^(-1) W_i(x/(K_i a_i)), as R94. Choose Bezout integers u,v such that a2 u-a1 v=1. For original dual variables v1,v2, use the new symbol kappa for the determinant quotient, not the original smooth k slot:
    v1 D2-v2 D1=g p kappa.
All integer solutions for fixed kappa are exactly
    v1=p kappa u+a1 j, v2=p kappa v+a2 j, j integer.
This follows because the difference of any solution and the displayed particular solution is a multiple of (a1,a2). For row r!=0, actual congruences v_i=r D_i mod p are equivalent to j=r g mod p. All g,a_i units mod p since the original d_i,n_i<p. Thus no v_i=0 and no j divisible by p on actual rows. This parametrizes the complete double Poisson sum (no v_i cutoffs), retaining the signs and all coupled amplitudes.

For each kappa define a complex continuous convolution
    F_kappa(x;t)=int_R F1(z;t)F2(x-z;t)
                e(-kappa[u z/a1+v(x-z)/a2]) dz
       =e(-kappa v x/a2) H_kappa(x;t),
    H_kappa(x;t)=int_R F1(z;t)F2(x-z;t)e(-kappa z/(a1 a2)) dz .
Its Fourier transform at j/p is exactly the two actual shifted Fourier factors hat W1(K1 v1/p)hat W2(K2 v2/p). Poisson in j in its residue class gives
    sum_(j=rg mod p) hat F_kappa(j/p)=sum_(x integer)F_kappa(x)e(-g r x/p).
This is an exact reorganization of the original coupled inverse phase, without applying a bilinear inverse-sum theorem to nonseparated weights.

### 2. Interpret the whole nonzero determinant sector as the true quadrature defect

For integer x, a second Poisson identity in kappa gives
    sum_(kappa integer) F_kappa(x)
      =a1 a2 sum_(z integer: a1|z, a2|(x-z)) F1(z)F2(x-z).
Indeed the Dirac comb in z/a1a2+v x/a2 restricts z=a1 a2 m-a1 v x, m integer; the Bezout relation shows these are precisely the simultaneous congruences. Fourier series justification follows from the original compact smooth kernels; for each fixed x, H_kappa decays arbitrarily fast as |kappa| grows. The choice of Bezout representatives only changes the indexing and not the value at integer x. The kappa=0 contribution is exactly the continuous convolution F1*F2. Therefore after multiplying by K1 K2 the nonzero determinant physical coefficient is precisely
    Q_(D1,D2)(x;t) =
        sum_(k1,k2 integers:a1 k1+a2 k2=x) W1(k1/K1)W2(k2/K2)
         - K1 K2 (F1*F2)(x;t).
Keep the actual outside d_i,n_i factors and sum this expression at x=m/g over all such pairs with g|m. Call the resulting common p-independent physical sequence A_neq(m;t). It is supported on m~X. The full nonzero determinant extended output is exactly the original nonzero-row consumer of A_neq:
    Z_ext,neq(N)=sum_p nu_H(p)/N [sum_(m=N mod p) A_neq(m;t)
                                      -p^-1 sum_m A_neq(m;t)], t=N/X.
This is the discrete lattice quadrature error of the k convolution minus its continuous rank-one main term. It is not an approximation and does not remove the true Mobius or Lambda factors.

Relation to the R92 retained source: R91 pays the complete-source lower dual deletion, R92 the complete-source upper tail, and R94 pays the retained Delta=0 sector and its lower/upper extension errors for g>=G_min=c X^17/50. Choose c sufficiently small as in R94, so for g<G_min every nonzero rank-one j has at least one |j a_i|>V1. The same Schwartz argument for all those g applies: polynomial outer counts and summable j tails, argument >=c' X^1/100. Thus the entire extended rank-one sector, including g<G_min, has counting ell4 o(1) by R94 and this tail bound. Consequently the original full norm is o(1) iff the extended nonzero determinant norm is o(1), and extended and retained nonzero outputs differ by counting ell4 o(1). This transfers only an output-norm equivalence, NOT small-modulus AP estimates for the hard-truncated retained physical source. No old hard masks assumed to commute.

### 3. New actual small-conductor cancellation of this complete quadrature defect

Claim: for every fixed smooth compact window psi on the comparable m/X scale, for every A>0, uniformly in integer modulus 1<=q<=X^3/10 and any residue b, and t in [1,2],
    sum_(m=b mod q) A_neq(m;t) psi(m/X) = O_(A,psi)(X^-A).        (95.1)
Also for the first slow t derivative. This is a signed arithmetic estimate of the actual quadrature defect, not a generic low-amplitude row deletion. It is NOT the original p~H sampling estimate.

Proof. Put S=X/g, R_g=B²/(g X), so a_i~B/g and S/(a1a2)~1/R_g. For each fixed order s>=0 and decay order D, integration by parts in z in H_kappa and differentiation in x yield
    |partial_x^s partial_t^j H_kappa(x;t)|
       <<_(s,j,D) S^(-1-s) (1+|kappa|/R_g)^(-D).
The convolution has compact support x~S and the actual rescaled F_i have derivative bounds S^(-1-order). This formula is for H_kappa AFTER extracting the explicit modulation, not for F_kappa. Multiplication by psi(gx/X) retains the same derivative bounds. For |kappa|>X^(9/25)/g = X^(.36)/g the ratio to R_g is >>X^.01; summing that bound over integers, including when this cutoff is below 1, gives arbitrarily strong power savings after allowing polynomial outer counts and summing x. Specifically sum_(|kappa|>cut) (1+|kappa|/R_g)^-D << (1+R_g) X^(-.01(D-1)) up to fixed constants. All outside signed factors have polynomial absolute bounds, so the full upper tail is negligible uniformly in q,b and t.

For the remaining kappa!=0 and a fixed g, gx=b mod q has no solutions unless gcd(g,q)|b; otherwise it is exactly one class x=b' mod q'=q/gcd(q,g). Because q'<=X^.30, |kappa| q'<=X^.66/g << a2~X^.675/g. In particular a2>1 for any such kappa and a2 does not divide q' kappa. Bezout gives gcd(v,a2)=1. Thus kappa v/a2 is separated from every frequency l/q' by at least 1/(a2 q'), modulo integers. The smooth AP sum
    sum_(x=b' mod q') H_kappa(x;t) psi(gx/X) e(-kappa v x/a2)
by Poisson in x on that progression is bounded to arbitrary power: its normalized Fourier distance is at least S/(a2 q') >> K/q' >= X^1/40. Fourier decay of the smooth unmodulated factor follows from the displayed derivative estimates, with L1 size O(1). Summing Fourier tails costs at most polynomial factors, or use spacing S/q' between arguments and nearest-integer decomposition. This estimate is uniform over a1,a2,g,kappa,b',t; multiplying by K1K2 and summing all outer tuples costs at most fixed polynomial factors, absorbed by increasing decay orders. This proves (95.1).

In signal-processing terminology this is an exact lattice-sampling aliasing identity: the zero determinant is the continuous quadrature term, the nonzero determinant is the oscillatory error. The estimate uses exact Bezout arithmetic and smooth Poisson, not assumed random errors. It eliminates small-conductor smooth moments of the entire extended nonzero source without estimating the two signed physical terms separately. But the needed modulus is H=X^.65, much larger than the proved X^.30 range, and the sharp local central output and full counting fourth norm do not follow from (95.1). The separation proof genuinely fails when q' kappa can be comparable to a2; even for prime original q~H, the argument S/(a2 q') no longer gives a growing lower bound. Do not optimize the conductor cutoff as a proxy for the actual remaining target.

External search this round returned the DFI-type bilinear forms with Kloosterman fractions paper arXiv:2601.00292 (https://arxiv.org/abs/2601.00292) and Bettin–Chandee trilinear forms (https://www.sciencedirect.com/science/article/pii/S0001870815304965). Their abstracts concern separated coefficient sequences; no applicable bound for this coupled defect at original prime moduli was verified or admitted. No PDF analyzed. STOP more rank-one or small-conductor projection work unless needed by a genuine H-scale estimate. NEW_EXACT_NONZERO_QUADRATURE_CONSUMER=1; NEW_ACTUAL_SMOOTH_SMALL_CONDUCTOR_ESTIMATE=1; NEW_FULL_ORIGINAL_FOURTH_NORM_CLOSED=0. Need the true H-scale signed quadrature-defect sampling or equivalent dense nonzero determinant consumer, and original SOURCE/final positivity.

## 95.2 Ratios — actual joint marked parity with tail-product residues, including all paid small tail divisors

Keep fixed sufficiently large even N, original R28–29/R36/R53–94 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, histories, original ABS,V^-,T4^sep and D_pi(F)=o(lambda_N), stronger rates unchanged. Read R94 and inherit R89/90 actual unselected reflected-prime source C=Arq<=N^9/20 with original distinct prime labels r,q>y, complete small part A, (C,N)=1, multiplicity<=2 per C. b=(N-P)/C rough squarefree coprime C N, original interval I_C and core restrictions. W(C,b)=log P f_delta(Cb) on actual support, zero otherwise; M_C=f_delta(C)|I_C|V_C(y)/phi(C). L=log N,t=16 log L,delta=t/L,y=exp(4 log(t)/delta),u=L/log y,ell=log u,Y1=exp(L/ell²),V=N^1/100. Mark set J1={prime p:y<p<=Y1,p not dividing N}; R1(b)=number of these factors; s1=(-1)^R1. Define actual tail product Btail(b)=prod_(p|b,p>Y1) p (including 1). Squarefree rough support gives b=Btail(b) prod_(p|b,p in J1)p. R90 pays small tail divisors for the signed unselected sum, R94 pays full absolute expansion on low-mark support. No fixed selector w,chi regularity is assumed. No claim about selected lower mass.

### 1. A genuine joint tail-arithmetic test, not a marginal parity count

Fix an integer M0>=2 independently of N, and residues a0,a1 modulo M0. For all actual b, both b and Btail are units modulo M0 eventually. For small tail divisor d as in R90, squarefree d<=V, P^-(d)>Y1, (d,CN)=1, define
    S_(C,d;a0,a1)=sum_(b valid,d|b,b=a0 mod M0,Btail(b)=a1 mod M0)
                         s1(b) W(C,b).
We prove uniformly over label subfamilies, for every fixed A0>0,
    sum_labels sum_(d admissible) 2^omega(d) |S_(C,d;a0,a1)|
       <= o_(M0)(1) sum_labels M_C + O_(A0,M0)(N L^-A0).        (95.2)
This controls the actual marked sign jointly with an arithmetic property of the full surviving tail product, which can be much larger than the BV level. It does not assume independent marks and tails. Nonunit residues give zero identically. No claim for growing M0 or for conditioning on the entire tail factorization.

### 2. Character expansion and exact prime AP conditions

Expand the Btail residue indicator using the finitely many Dirichlet characters modulo M0, with a1 unit. For a fixed character chi0, on b=a0 mod M0 the exact sign-character product is
    s1(b) chi0(Btail(b))=chi0(a0) prod_(p|b,p in J1)(-conj(chi0(p))).
Let z_p=1+conj(chi0(p)), |z_p|<=2. The product is prod_(p|b,p in J1)(1-z_p). This reduces to divisibility factorial moments for the actual marks, with possibly complex coefficients. For the auxiliary polynomial F(s)=prod_(p|b,p in J1)(1-s z_p), 0<=s<=1, each factor is a convex combination of 1 and -conj(chi0(p)), hence has modulus <=1. Taylor expansion at s=0 truncated at k=ceil(20ell) has remainder in absolute value <=sum_(subsets of size k+1) prod |z_p| <=2^(k+1) binom(R1,k+1). This is a valid remainder bound for complex products: bound the (k+1)-st derivative by (k+1)! times that sum and use the integral remainder. No probabilistic model for prime values.

For fixed C,d and a0 unit, the actual congruences b=a0 mod M0, d h e|b, with h a product of <=k+1 marked primes outside C and e a squarefree rough-sieve divisor of primes <=y outside M0,N, are CRT compatible in b because d,h,e are coprime to M0 and mutually coprime (d,h outside C; e may share C). They determine one residue of P=N-Cb modulo C M0 d h e. If N-C a0 is not coprime to C M0, no original P~N prime occurs for sufficiently large N: primes dividing C are coprime N and the obstruction then is a fixed prime dividing M0. Otherwise all these residues are reduced, since at primes dividing d h e one has P=N and they exclude N. No assumption C coprime M0 is needed. With sieve level e<=N^1/40, the total modulus is <=M0 N^(.485+o(1))<=N^.49 eventually. Excluding sieve primes dividing M0 is exact since b is a unit modulo M0. Relative sieve densities for other small primes are unchanged from R90, by phi ratios of C M0 d h e; for marked h and tail d the ratios are 1/phi(h) and 1/phi(d). Let V_(C,M0) be V_C with the primes dividing M0 omitted. Then V_(C,M0)<<_(M0) V_C, and the base main is
    |I_C| V_(C,M0)/(phi(C M0)phi(d)phi(h)).
The same quantitative fundamental lemma as R89/90 applies with relative O(exp(-u/40)), plus absolute endpoint BV errors. Moduli and coefficients are in exactly the previously justified level; fixed M0 introduces only a constant multiplicity loss.

### 3. The actual tail-residue sign main term is small

The complex model factor after summing the factorial main terms is
    prod_(p in J1,p not dividing C) [1-z_p/(p-1)].
Every factor has modulus <=1 as a convex combination of two unit complex numbers. For p=1 mod M0, chi0(p)=1 and factor 1-2/(p-1) has modulus <=exp(-2/(p-1)) for large y. By the classical fixed-modulus Mertens theorem in progressions,
    sum_(p in J1,p not dividing C,p=1 mod M0) 1/(p-1)
      = (ell-2log ell)/phi(M0)+O_(M0)(1).
The primes dividing N and the two rough primes of C cost o(1) as in R89. Hence the product is O_(M0)(exp(-c_M ell)) for some c_M>0. This statement is a calculation of the arithmetic AP main term, not the actual independence of the tail and the marks. The finite polynomial remainder, estimated with total B_C~ell as R90, is <=(2B_C)^(k+1)/(k+1)!, exponentially small in ell. Fundamental lemma error amplified by at most exp(2B_C). Sum these absolute relative errors with the R90 weight bound sum_(d<=V)2^omega(d)/phi(d)<<ell^4; exponential savings in ell dominate this fixed polynomial. If necessary take c_M smaller to include the remainder and sieve errors. The summed BV errors with h,d weights and the fixed factor M0 cost O_(A0,M0)(N L^-A0) by the identical fixed divisor-power multiplicity argument in R90, using only moduli <=N^.49 and maximum over reduced residues and endpoints. No new distribution level admitted.

Restore squarefree b and coprimality masks at the cost O_(A0,M0)(N L^-A0) as R90, since the added complex character has modulus <=1, the total absolute d weight per b <=3^omega(b), and removed b have positive count O(N/(Cy)). Restore f_delta(C)<=1 and f_delta(b)=1+O(u t^-4) on true rough support; the positive d-weighted supply is O_(M0)(ell^4 sum M_C)+O_A(N L^-A) by the h=1 upper bound, so relative cost u t^-4 ell^4=o(1). All masks in the unselected source restored. Character orthogonality, finite triangle inequality, and uniform absolute errors prove (95.2). Summing over b residues also proves the claim with no b-residue restriction.

### 4. What remains and stop

This is joint marked-tail-product residue cancellation for every fixed modulus, with all R90 small d costs paid, even though the tail product itself is not small. It rules out the need to treat a fixed finite residue dependence as an unexplained parity obstruction in this unselected consumer. But the function (-1)^omega(Btail) is NOT a function of any fixed residue class, and d>V still occurs in the original exact expansion. No control of the R93 small-gcd signed Type-II moment obtained, and no implication for arbitrary original selection masks or original ABS. Attempted to use the entire tail factorization through characters of a growing modulus, but the fixed-modulus Mertens input and the BV modulus budget do not give such a transfer, and finite residues would not determine parity anyway. Stop further optimizing M0, small tail cuts or marginal factor-count estimates. Need actual signed large-tail-divisor arithmetic or original fixed-selector/ABS/lower-deficit estimates. Original fixed w,chi provenance still not resolved from the reviewed historical records. R91/R92 uniform-selector obstructions retained.

External search actually returned the Lü–Wang–Wu arXiv:2610.20242 abstract (https://arxiv.org/abs/2610.20242), claiming fixed shift +2, and Lichtman–Teravainen averaged shifted-prime work (https://doi.org/10.48550/arXiv.2009.08969). Neither retrieved abstract supplies a fixed growing center with the original coefficients. No new full-text review, no assertion of independent certification, no new external theorem admitted. The new result uses classical fixed-modulus Mertens in progressions, inherited BV/fundamental lemma, and finite character Fourier analysis. NEW_ACTUAL_JOINT_TAIL_RESIDUE_PAYMENT=1; NEW_FULL_PARITY_CLOSED=0; NEW_SIGNED_ENERGY_CLOSED=0; NEW_PAID_ABS=0.

## Frozen routes unchanged
R37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
R37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
R37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json unchanged; no frozen route restarted or investigated, cancelled old 37–50 not inherited. No new restart condition satisfied.

## Executed finite diagnostics
15300 exact Bezout grid identities, 5581 integer modular separation checks, 440 finite complex Taylor remainder checks (floating tolerance 1e-7). Total 21321; passed. These support finite identities only, not actual asymptotic claims or independent proof certification. Reproduce in Node:

    let grid=0,sep=0,taylor=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a)};
    for(let a=1;a<=20;a++)for(let b=1;b<=20;b++)if(gcd(a,b)===1){
      let u=0;while((b*u-1)%a)u++;let v=(b*u-1)/a;
      for(let x=1;x<=60;x++){
        let lhs=[],rhs=[];for(let m=-2*x-2;m<=2*x+2;m++){let z=a*b*m-a*v*x;if(z>=0&&z<=x)lhs.push(z)}
        for(let z=0;z<=x;z++)if(z%a===0&&(x-z)%b===0)rhs.push(z);
        if(lhs.join()!=rhs.join())throw Error("grid");grid++}
      for(let q=1;q<=10;q++)for(let k=1;k<=10;k++)if(q*k<b){
        let d=((q*k*v)%b+b)%b;if(Math.min(d,b-d)<1)throw Error("separation");sep++}
    }
    for(let n=1;n<=10;n++)for(let k=0;k<n;k++)for(let s=0;s<8;s++){
      let z=Array.from({length:n},(_,i)=>1+Math.cos(2*Math.PI*(i+s)/7)),
        w=Array.from({length:n},(_,i)=>Math.sin(2*Math.PI*(i+s)/7));
      let re=[1],im=[0];for(let i=0;i<n;i++){re.push(0);im.push(0);
        for(let j=i+1;j>=1;j--){let r=re[j-1]*z[i]-im[j-1]*w[i],t=re[j-1]*w[i]+im[j-1]*z[i];re[j]+=r;im[j]+=t;}}
      let er=0,ei=0;for(let j=k+1;j<=n;j++){er+=(-1)**j*re[j];ei+=(-1)**j*im[j]}
      let c=[1];for(let i=0;i<n;i++){c.push(0);for(let j=i+1;j>=1;j--)c[j]+=c[j-1]*Math.hypot(z[i],w[i])}
      if(Math.hypot(er,ei)>c[k+1]+1e-7)throw Error("Taylor");taylor++;
    }
    console.log({grid,sep,taylor,total:grid+sep+taylor});

No independent recertification of inherited results, Lean verification or peer review. R96 entry: actual H-scale quadrature error fourth norm (or equivalent original dense consumer) and actual large-tail signed Type-II/selector-specific or ABS input. Stop repeating peripheral projection and residue tests. Strong Goldbach NOT_PROVED.
