# Round 87 — actual prime-shift cancellation for polylogarithmic multipliers and reflected-value collision payment

Date 2026-12-10. Parent 61aff4ceacf098024bed04081032176568a3ef76. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities, not measured compute. All original arithmetic targets and frozen R37.3–37.5 restart conditions retained. Previous archive unchanged. No full fourth norm, Type-II, ABS, V^- or signed-energy closure.

## 87.1 Spectrum: actual prime-weighted nonzero shifts, not a contiguous approximation

Keep R32/R41/R42/R55–86 complete common canonical source
lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, B_i~B=X^27/40, H=X^13/20, t in [1,2].
U_i(theta;t)=sum_m lambda_i(m;t)e(-m theta); D(j;t)=sum_(m1+m2=j)lambda_1(m1;t)lambda_2(m2;t).
Original nu_H(p)=c_H/H omega(p/H) under the recovered fixed smooth nonnegative compact-window interpretation in R42.1.1 (read directly this round), c_H bounded, no prime renormalization. Historical complete SOURCE binding remains open. This smooth-weight hypothesis is stronger than a generic bounded discrete extension used in R84–86; no claim for arbitrary irregular weights. Q/P4 separate. Counting fourth norm on X<=N<=2X unchanged.

For nonzero integer l put
    S_l(N;t)=N^-1 sum_(p~H)nu_H(p) D(N+l p;t).
This is an actual term of the R61/R81/R82 complete-row prime consumer, not a term of an arbitrary hard-masked or projected source. Claim, for every fixed A,C>0 and r=0,1,
    sup_(X<=N<=2X,t in [1,2],1<=|l|<=L^C) |partial_t^r S_l(N;t)| <<_(A,C) L^-A, L=log X. (87.1)
This is a pointwise statement, not counting fourth norm payment. We prove it below.

### 1. Exact Fourier identity and minor arcs

P_H(alpha)=sum_p nu_H(p)e(p alpha).
Exact Fourier inversion gives S_l=N^-1 integral_T U1 U2 P_H(l theta)e(N theta)dtheta. Derivatives use product rule. Actual squared l2 norm of lambda_i and derivative is O(X L^c) for a fixed absolute c: pointwise |lambda_i(m)|+|partial_t lambda_i(m)|<<log(2m) tau_3(m), and tau_3(m)^2<=tau_9(m) by the local binomial inequality (a pair of weak three-part compositions of exponent e can be encoded injectively by a 3 by 3 nonnegative integer matrix with the prescribed margins, selecting a deterministic such matrix). Standard sum_{m<=CX}tau_9(m)<<X log^8 X, obtained by summing eight divisors and bounding the ninth by X/product. Thus by Parseval and Cauchy integral |U1 U2|<<X L^c, also with fixed first derivative substitutions.

Fix R=L^J with J sufficiently large in terms of target A and c. Dirichlet approximation of alpha=l theta with denominator <=floor(H/R) gives reduced a/v with |alpha-a/v|<=2R/(v H), satisfying <=v^-2 by using the exact floor version. Define major arcs v<=R, width 2R/H (enlarged). Off those arcs the approximation satisfies R<v<=H/R. Classical Vinogradov–Vaughan exponential sum bound
    |sum_(n<=x) Lambda(n)e(n alpha)| << (x/sqrt(v)+x^4/5+sqrt(xv)) log^4(2x)
holds for reduced a/v and |alpha-a/v|<=v^-2. Verified theorem statement 4.1 in https://openmaths.org/courses/NT-DIRL/NT-DIRL-14.html this round (HTML, not PDF). Applies uniformly at all endpoints x comparable to H; small endpoints unnecessary since omega supported at comparable H. Remove prime powers by O(sqrt(H) log² H), then partial summation with c_H omega(p/H)/(H log p) gives |P_H(alpha)|<<_A L^(-A-c-2) on these minor arcs, increasing J. Total minor integral divided by N is O(L^-A). Both signs l allowed.

### 2. Actual physical Fourier integrals near small rational centers

Preimage under theta->l theta of the enlarged major arcs is a union of O(|l| R²) intervals, each centered at a reduced rational a0/w with w<=|l| R and circular radius W<=2R/H. The count and w are polylogarithmic uniformly for |l|<=L^C. Overlapping arcs may be summed positively in bounding the integral.

Write theta=a0/w+beta. For all fixed first derivative substitutions use the original k-Poisson estimate (R82):
    |U_i(theta;t)| <<_D L K sum_(D0~B) (1+K||D0 theta||)^(-D)
for any fixed D>1, with actual D0=dn. Here D as decay exponent is unrelated to physical convolution. Partition D0 by residue modulo w. If c0/(B w)<=|beta|<=W, for sufficiently small fixed c0>0, each residue class has O(1+B|beta|) nearest integer cells, and the points in each such cell have spacing w|beta|. Integral comparison gives
    sum_(D0~B)(1+K||D0 theta||)^(-D)
          << w(1+B|beta|)(1+1/(K w|beta|)).
Since W<=1/K eventually, this gives |U_i|<<B w L. (For a negative beta use its absolute value.) Thus contribution of this part of each arc to integral |U1 U2| is O(W B² w² L²)=X^(7/10) times a fixed log power, o(X L^-A) for every fixed A.

For |beta|<=c0/(B w), take c0 small relative to both physical upper support constants. If w does not divide D0, distance to nearest integer is >=1/(2w); if w divides D0, distance is |D0 beta| comparable to B|beta|. Poisson gives
    |U_i| <<_D X L (1+X|beta|)^(-D) + O_D(X L (K/w)^(-D)).
For |beta|>=L^2/X integrate the product of these bounds, using sufficiently high fixed D and polylog w, to obtain O_A(X L^-A), including cross terms (or use Cauchy and the individual squared integrals). For |beta|<=L²/X, fix d,k and separate the phase e(-a0 dkn/w) into residue classes of n mod w. Use Siegel–Walfisz for Mobius in progressions, including nonreduced classes, in log-power form:
    sum_(n<=z,n=a mod w) mu(n) <<_(J',A') z (log z)^(-A') for w<=(log z)^J'.
Theorem statement 4.1 verified this round at https://openmaths.org/courses/NT-DIRL/NT-DIRL-11.html (HTML, not PDF). On the original n window n~X^1/2, the remaining smooth weight and twist e(-beta dkn) have bounded sup and variation O(1+X|beta|). Partial summation absorbs this, and w residue classes, by choosing A' larger. Summing d,k with original Lambda mean gives |U_i|<<_A X L^-A uniformly, including first t derivatives. The integral on this inner interval is O_A(X L^-A) after increasing log exponents. The tiny beta interval is within c0/(Bw) eventually. All estimates uniform in a0,w, t and the stated polylogarithmic bounds. Consequently the integral |U1 U2| on the union of all preimage major arcs is O_A(X L^-A) by summing the polylog number of arcs and enlarging savings. P_H bounded O(1) by original weights. Combined with minor arcs proves (87.1).

### 3. Actual meaning and remaining barrier

Summing (87.1) for 1<=|l|<=L^C costs only a fixed log power, so this portion of the original prime-sampled consumer is uniformly o(L^-A) for every fixed A. It is a genuine signed estimate using both prime and Mobius arithmetic, not a generic sparse-row cap, not another low-pass deletion, and not an assumption of statistical independence.
However even a uniform arbitrary log saving yields only O_A(X L^-A) for the counting fourth moment. This is not o(1). Original nonzero l extend up to O(X/H)=O(X^7/20), and exact coincidence l=0 and dense aggregation remain open. No implication for arbitrary bounded nu_H, masked physical source or artificial individual Vaughan blocks. Do not infer that the sum over all nonzero shifts is small or that this pointwise estimate excludes all coherent peaks. NEW_ACTUAL_PRIME_SHIFT_POINTWISE_ESTIMATE=1, NEW_FULL_NORM_SECTORS=0. Stop further polylogarithmic l or major-arc threshold optimization as proxy for full goal. Need actual long multiplier cancellation and counting norm or original dense four-distinct consumer. External inputs explicitly limited to classical prime exponential bound and Mobius SW; no new unverified theorem or full PDF analysis. Cross-domain technique is matched spectral filtering: retain actual sampling multiplier and separately bound its high-amplitude passbands.

## 87.2 Ratios: actual near-reflected-value collision in the conditional mean products

Keep original fixed even N, R28–29/R36/R53–86 all original histories, masks, selected A_c^kappa, unselected A_c and B_c, original ABS, V^-, T4^sep and D_pi(F)=o(lambda_N). Read R86 and R69/R85 definitions. Fixed eps>0 in R82 double-limit truncation and fixed residue modulus M in R86. Good histories A_x<=N^1/20, pi(x)>=Q_hist(x)/2, bad edge incidence o(lambda_N). Reference rho(b) on squarefree rough b, Rtot=O(1). Actual h_x,i(b)>=0, i=(r,q), g_x=sum_i h_x,i=O_eps(1), integral rho g_x<=1. Actual P=N-A_xrbq prime on valid support. Original a_x=f_delta(A_x)/(Z_N pi(x))<< A_x log y/(delta N). R85 normalized Lambda extension can also be used, with integrated difference e_pp and pointwise g^Lambda<<L²/delta; use actual prime kernel first.

### 1. True reflected-prime marginal in a short window

For fixed x and fixed reflected value P, the original integer m=N-P is unique. The sum of original positive label mass over all q,r and b giving m is <=a_x L, by the two log-mark partitions of unity (R85), dropping bounded weights only in this positive upper bound. More precisely each q divides squarefree m, sums log q/log m<=1; for each such q, each r divides the label-free rough cofactor d=rb, sums log r/log d<=1; b uniquely determined. It follows for ANY integer P0 and window radius W=N^4/5,
    sum_(i,b:|N-A_xrbq-P0|<=W) rho(b) h_x,i(b)
       << a_x L (2W+1)
       << N^-3/20 L log y/delta = e_N^near=o(1).
This is uniform in x good and P0, no prime density estimate needed. Same bound for a restriction to any residue cell or additional fixed labels, and for R85 extended kernel since normalized Lambda<=1 and squarefree eliminates label prime powers. This controls actual reflected values rather than shared prime labels, and does not rely on b and b' being independent.

### 2. Conditional mean products with independent b,b'

The R86 conditional covariance has raw shared-b product and mean term
    sum_(a:rho_a>0) (1/rho_a) sum_(b,b' in cell a) rho(b)rho(b') h_x,i(b) h_x',j(b').
In this mean term, even with four distinct labels and non-near proportional coefficients, reflected values can coincide or be close because b,b' may differ. R84 explicitly left this possibility open. Fix first label and b, hence P0. The second integrated mass with |P'-P0|<=W in that cell is <=e_N^near by step 1. Sum first labels and b within the cell and divide by rho_a: the cost is <=e_N^near sup_b g_x(b). Sum over at most M cells. Thus total absolute near-reflected-value mean-product cost is O_(eps,M)(e_N^near)=o(1). Empty cells omitted, no uniform lower bound on rho_a. The same proof works with the extension g^Lambda using the polylog cap, still o(1).
For raw common-b product, simultaneous nonzero terms require alpha N<=C b,C' b<=beta N with C=A_xrq, C'=A_x'sq'. If |P-P'|<=W then |C'/C-1|<=W/(alpha N)=O(N^-1/5), which lies in the already removed R84 ratio-1 band of radius N^-3/20 for large N. So no NEW raw-product credit. Expand actual edges into four signed endpoint terms before imposing the pair masks. The new payment is for cross-b mean-product summands within the remaining R86 label mask, not for deleting a whole covariance term merely because it has some near-reflection pairs. Exact reflected-value coincidence is included. The new sufficient gate is the R86 far conditional covariance with those mean-product summands removed, at total error o_(eps,M)(lambda_N). It can be slightly larger than the original gate because the signed mean terms can have either sign in the full edge expansion; only the asymptotic difference is proved small. All original target consumers and earlier mask fees retained.

### 3. Failed dense estimate and stop

After this payment, remaining true raw shared-b products involve distinct well-separated reflected prime forms and the conditional mean terms compare far separated values. Neither uniqueness of factorization nor separation proves covariance cancellation. The original selectors w_N,chi_N are not assumed separable or smooth; the three normalized Lambda conversions in R85 cannot remove that obstacle. Search this round retrieved shifted-prime results and distribution of multiplicative functions in progressions (https://doi.org/10.1112/plms.12546); no matching result for fixed growing N with the two true reflected forms and original selectors was admitted. No new theorem used in this route beyond inherited actual envelope and label partition. This is a specific remaining collision payment, not a reopening of generic overlap optimization. Stop further reflected-distance/label-cutoff refinements. Need a genuine dense signed covariance, direct original regression or original ABS/actual lower deficit. NEW_REFLECTED_MEAN_COLLISION_PAID=1; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0.

## Frozen routes unchanged

R37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
R37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
R37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited unchanged. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

2340 rational-shell counting checks, 60 discrete Fourier prime-shift convolution identities (maximum absolute floating error 3.254285729781259e-12), 8793 finite reflected-prime window incidence checks with log label weights. Total 11193. These are supporting finite diagnostics, not asymptotic certification. Reproduce in Node:

    let shell=0,primeConv=0,near=0,maxErr=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let p=2;p*p<=n;p++)if(n%p===0)return false;return true};
    for(let B of [60,100,180])for(let K of [7,13,23])for(let v of [2,3,5,7])
      for(let a=1;a<v;a++)if(gcd(a,v)===1)for(let j=1;j<=20;j++){
        let dlt=j/(4*B*v),s=0;
        for(let D=1;D<=B;D++){let z=D*(a/v+dlt);s+=(1+K*Math.abs(z-Math.round(z)))**-3}
        let cap=v*(1+B*dlt)*(1+1/(K*v*dlt));
        if(s>8*cap)throw Error("shell");shell++;
      }
    for(let X of [40,70,100])for(let l of [-3,-1,1,3]){
      let H=Math.floor(X**.65),p=Array.from({length:H+1},(_,i)=>H+i).filter(prime),
        a=Array.from({length:X},(_,i)=>(i*7)%13-6),b=Array.from({length:X},(_,i)=>(i*3)%11-5),D=Array(2*X-1).fill(0);
      for(let i=0;i<X;i++)for(let j=0;j<X;j++)D[i+j]+=a[i]*b[j];
      let Q=8*X;
      for(let N=X;N<X+5;N++){
        let lhs=p.reduce((s,q)=>s+(D[N+l*q]||0),0),rhs=0;
        for(let k=0;k<Q;k++){
          let th=2*Math.PI*k/Q,ar=0,ai=0,br=0,bi=0,pr=0,pi=0;
          for(let j=0;j<X;j++){ar+=a[j]*Math.cos(j*th);ai-=a[j]*Math.sin(j*th);br+=b[j]*Math.cos(j*th);bi-=b[j]*Math.sin(j*th)}
          for(let q of p){pr+=Math.cos(l*q*th);pi+=Math.sin(l*q*th)}
          let r=(ar*br-ai*bi)*pr-(ar*bi+ai*br)*pi,im=(ar*br-ai*bi)*pi+(ar*bi+ai*br)*pr;
          rhs+=(r*Math.cos(N*th)-im*Math.sin(N*th))/Q;
        }
        let e=Math.abs(lhs-rhs);maxErr=Math.max(maxErr,e);if(e>1e-7)throw Error("conv");primeConv++;
      }
    }
    for(let N=300;N<=900;N+=30)for(let A of [1,2,3]){
      let w=new Map();
      for(let m=1;m<N;m++){
        if(m%A||!prime(N-m)||27*m<8*N||27*m>19*N)continue;
        let z=m/A;
        for(let r=5;r<=z;r++)if(prime(r)&&z%r===0)
          for(let q=5;q<=z/r;q++)if(q!==r&&prime(q)&&z/r%q===0&&gcd(r*q,z/(r*q))===1){
            let b=z/(r*q),h=Math.log(q)/Math.log(m)*Math.log(r)/Math.log(r*b);
            w.set(N-m,(w.get(N-m)||0)+h);
          }
      }
      for(let [P,mass] of w)if(mass>1+1e-9)throw Error("label mass");
      for(let P=1;P<N;P+=13)for(let R of [1,5,13]){
        let z=0;for(let [p,v] of w)if(Math.abs(p-P)<=R)z+=v;
        if(z>2*R+1+1e-9)throw Error("near reflection");near++;
      }
    }
    console.log({shell,primeConv,near,maxErr});

No independent recertification of inherited estimates, Lean or peer review. R88 entry: actual long multiplier prime-shift counting norm or original dense signed estimate; Ratios genuine noncollision signed estimate or original ABS/lower deficit. Strong Goldbach NOT_PROVED.
