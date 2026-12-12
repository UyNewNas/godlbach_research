# W15-D17 — unconditional same-level W1 seed from classical convolution BV; rank-four supplier
2026-12-12. DESIGN_INCOMPLETE. Parent ca3ebefa986aa153b68a377c3180793fe17fe7db, fetched W15/rounds/medium-D16-buchstab-rank-decomposition-1plus1.5.md. Target unchanged: every sufficiently large even N=p+rq, p,q prime, r=1 or prime, r²<=q. Work only in independent alpha=2/9 direct shifted-prime branch, not the high-D13 semiprime-source branch. No Lean, no shared STATUS or sibling edits, no credit toward earlier R09 correction ledger. New classical unconditional asymptotic W1 improvement and rank-four upper; final positivity remains open. Proof design, not independent peer-reviewed/Lean acceptance.

## 1. Normalization and classical switched supplier
X=N, H_N=C_N X/log²X with C_N=prod_(p>2)(1-1/(p-1)^2) prod_(p|N,p>2)(p-1)/(p-2). Source p prime in (X/4,X/2], n=X-p in [X/2,3X/4); denote central interval length L_X=X/4 and P=li(X/2)-li(X/4)~L_X/log X. Fix theta<1/2 close to 1/2 and D=X^theta, no endpoint half-level assertion. Every factor used in a switched product has a fixed positive exponent lower bound c, with bounded number of factors. We will only use nonnegative, fixed-rank labelled prime product boxes and finite exponent regions with boundary of limiting measure zero.

Important cutoff issue and resolution: the switched source n is a product of polynomially large primes, but some factors may be smaller than X^(theta/3) (W1 new marks ~X^.09). For the upper sieve on X-n take z_sw=X^(theta/2) (so s=2). The source may not be coprime to all sieve moduli. Use the classical convolution Bombieri–Vinogradov theorem with the actual coprime main term, not a blanket assumption of unit source. It applies to finite convolutions of prime interval indicators (Motohashi convolution principle, see e.g. https://link.springer.com/article/10.1007/s40993-017-0089-3 and https://link.springer.com/article/10.1007/s40687-014-0012-7). On product rectangles the mean for a modulus d coprime to N is sum_(n,(n,d)=1) w(n)/phi(d). We justify replacing that numerator by total mass M as follows. For a given source factor p>=X^c dividing d, the number of n in its product box divisible by p is O(X/p) with bounded representation; the union bound therefore yields sum_(d<=D) tau(d)^K /phi(d) * sum_(n,(n,d)>1) w(n) << X log^C X sum_(p>=X^c) 1/p² << X^(1-c+o(1)). This proof works even if n product boxes include repeated primes, since representation multiplicity bounded by fixed factorial. For d not coprime N, omit primes dividing N from sieve; actual prime X-n in central interval is unaffected. Thus standard dimension-one linear sieve with density 1/(p-1) at p not dividing N supplies
  # {n in switched family : X-n prime} <= (4/theta+o(1)) C_N M/log X + o(H_N).
Here V(z)=(2+o(1)) C_N exp(-gamma)/log z uniformly in N (Mertens, primes dividing N beyond polynomial cutoff have negligible product). s=2, F(2)=exp(gamma), so coefficient 4/theta. The limiting K=8 is reached by theta increasing to 1/2 after taking limsup or liminf; no use of a distribution theorem at the exact endpoint.

Convolution BV hypotheses: ordinary prime interval functions, divisor bounded, Siegel–Walfisz for nonprincipal small conductors with arbitrary log saving and coprimality filter (at most O(log X) prime deletions), BV for prime interval factors by taking differences of endpoint sums. The classical finite-convolution form for prime products in prescribed polynomial ranges is the input. For weighted absolute remainder sums, use Cauchy with the unweighted BV estimate and the trivial pointwise bound O(X/d+1+X/phi(d)) for the bounded-multiplicity product, so sum tau(d)^(2K)|r_d|<<X log^C X. Choose larger BV log exponent. For product regions cut by ordering, exponent and central radial walls, use a positive outer cover by product boxes of relative mesh 1+eta0 (O(log^k X) boxes for fixed eta0), and approximate the actual limiting geometric mass, first X->infinity then eta0->0; boundary walls have zero limiting measure. Use enough log savings to sum polylog boxes. Ordered labels count with correct factorial weight for interchangeable residual factors; do not include copies in the mass. Repeated prime factors cost O(X^(1-c)) for fixed-rank labelled products. The compact exponent domains here have positive lower bounds, and the box constants can be chosen uniformly: all factors polynomial and bounded rank. This is classical convolution-BV switching, not an import of beyond-half Maynard/Lichtman/Pascadi or of the unaccepted sibling medium.
Related literature reviewed at abstract/text level this turn: Matomaki–Zuniga-Alterman, Weighted sieves with switching, https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C; Terry Tao linear sieve notes https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/ . No PDF analyzed in this round. The above K=8 is the ordinary classical constant; not claiming any stronger constant.

## 2. Ordinary marked source and root Buchstab identity
For prefix B (in this section B is a marked product, not interval length) define normalization Theta_B=4 C_N P/(phi(B) log(D/B)). Write normalized upper A(s)=sF(s)/(2 exp(gamma)), lower a(s)=sf(s)/(2 exp(gamma)). A(s)=1 for s<=3, a(s)=log(s-1) for 2<=s<=4, zero below 2. For 3<=s0<=4,
 A(s0)=1+int_3^s0 log(t-2)/(t-1) dt.
All marked lower/upper queries are aggregate queries on actual shifted-prime source and use the SAME total level D. Fixed mark exponent v changes remaining level R=theta-v. BV for primes and divisor weights controls all moduli total <=D: each mark assignment is bounded by a fixed divisor-power multiplicity, and all sieve errors with those weights absorbed by arbitrary log saving as above. Not asserting AP estimates for each individual large prefix. Partition exponent intervals into finite sufficiently small boxes and take one-sided extrema of continuous kernel and level, with a strict reserve; after X->infinity refine. This is the same finite positive realization as in Appendix G, with new coefficients.

Root cutoff z=X^(2/9), start z0=X^(theta/4). Buchstab S(z)=S(z0)-sum_(z0<=p0<z) S_(p0)(p0) exactly (least prime). Write v=log_X p0 and u=v/theta; child parameter s=(theta-v)/v=1/u-1. Over root integration u in [1/4,(2/9)/theta], s<=3; hence A(s)=1. Parent lower normalization Theta_1=4 C_N P/(theta log X)~H_N/theta. With ordinary child upper the normalized lower is
 a(4)-int_(1/4)^((2/9)/theta) du/[u(1-u)] = log(theta/(2/9)-1).
Select subintervals s in [2.25,2.85], u=1/(1+s), strictly inside the root Buchstab integral for all theta sufficiently near .5. We now improve the upper on these actual one-mark children only.

## 3. One-step W1 with real switched triple cost
On child prefix p0 with remaining level exponent R, let y=X^(R/s0) and z_child=X^(R/s)=p0, 2.25<=s<=2.85, 3.32<=s0<=3.80. For squarefree y-rough quotient, k=#prime factors in [y,z_child), use
 2*1_(k=0)<=2-k+(k-2)_+.
The positive triple sum is exactly (k-2)_+: choose the first two smallest primes q1<q2 in the band and any later q3 in band, with remaining quotient rough at q2. This is a pointwise upper bound after summation. Outside y-rough support all terms are zero; repeated factors cost o(H_N) in this compact query family (bounded rank and polynomial cutoff). The negative singleton queries have residual level R(1-w) and physical cutoff y, w=log_X q/R, giving a(s0(1-w)). Both old and new marks remain in total D. For the positive triple switched term n=p0 q1 q2 q3 m, m rough at q2, its physical limiting unsifted mass in the normalized coordinates is given by Buchstab prime-product integration:
 I(s,s0,alpha_B)=int_(a<w1<w2<w3<b) omega((alpha_B-w1-w2-w3)/w2) dw1 dw2 dw3/(w1 w2² w3),
 a=1/s0, b=1/s, alpha_B=(1-v)/R.
The mass per prefix has factor L_X/(p0 R log X); then sum p0 by reciprocal prime measure. This follows either from standard rough-number Buchstab asymptotic or expansion of m into its bounded number of ordered prime factors with the factorial for unordered m. Radial length is L_X; log of n differs from log X by O(1), so the exponent limit is uniform on compact cells. m=1 impossible: v<=theta/3.25<=2/13, all three q_i exponent<=v, total <=8/13, whereas n~X. Indeed quotient Buchstab argument >=(1-4v)/v>=2.5 uniformly. Thus no unit surface. For t>=2, omega(t)<=3/5: on [2,3] omega=(1+log(t-1))/t, inequality follows by maximizing log x-(3/5)x+2/5 on [1,2] at x=5/3 and log(5/3)<3/5; after t=3 delay equation (t omega)'=omega(t-1) propagates the bound. No high-precision Buchstab certificate imported. Bound I by
 I_hi=(3/5) int_a^b log(w/a)log(b/w)/w² dw
 =(3/5)[(s0+s)log(s0/s)-2(s0-s)].
Switched upper count normalized by Theta_B has factor K I/4, because switched source mass times K C_N/log X divided by 4 C_N L_X/(p0 R log² X) equals K/4 (phi(p0)/p0=1+o(1)). The pointwise inequality has factor 2, so final cost K I/8, tending to I when theta->1/2. No missing 2 or radial interval factor. Therefore limiting child upper defect
 J(s;s0)>=1-A(s0)+(1/2)int_(1/s0)^(1/s) a(s0(1-w)) dw/[w(1-w)] - I_hi.
Here a(s0(1-w))=max(0,log(s0(1-w)-1)) and is within the first explicit lower-sieve branch. At finite theta use cost 1/(2theta) times I_hi instead of I_hi. All strict positive numerical margins below are stable for theta sufficiently close to .5. There is no use of old feedback arrays. Use ordinary A=1 whenever the new bound is not selected.

## 4. Exact rational certificate, executed in container
60 subcells, six bands of width .1 with fixed s0 each:
 [2.25,2.35] 3.80; [2.35,2.45] 3.72; [2.45,2.55] 3.65; [2.55,2.65] 3.56; [2.65,2.75] 3.45; [2.75,2.85] 3.32.
On each subcell [sl,sh], use upper integration endpoint 1/sh for the positive lower term (clamp to 1-2/s0), and use 1/sl for the switched positive cost, because the integral I_hi is increasing with b. Numerator of positive integral decreases and w(1-w) increases on this interval w<1/2, so right-endpoint lower Riemann sums valid. For A(s0) use right numerator and left denominator upper Riemann sum. 128 substeps each. Log(x) directed via 18 positive atanh terms and geometric tail; exact rational rounding to 10^-15 outward. Code actually run /tmp/w15_d17.py:
```python
from fractions import Fraction as F
from functools import lru_cache
S=10**15
def down(x):return F(x.numerator*S//x.denominator,S)
def up(x):return -down(-x)
@lru_cache(None)
def logbounds(x,n=18):
 assert x>=1
 y=(x-1)/(x+1)
 v=2*sum(y**(2*j+1)/F(2*j+1) for j in range(n))
 return down(v),up(v+2*y**(2*n+1)/((2*n+1)*(1-y*y)))
@lru_cache(None)
def Aup(s0,n=128):
 h=(s0-3)/n
 return 1+h*sum(up(logbounds(1+i*h)[1]/(2+(i-1)*h)) for i in range(1,n+1))
def Jlo(sl,sh,s0,n=128):
 a=1/s0;b=min(1/sh,1-2/s0);h=(b-a)/n
 assert b>=a
 low=h*sum(down(logbounds(s0*(1-(a+i*h))-1)[0]/((a+i*h)*(1-a-i*h))) for i in range(1,n+1))/2
 I=F(3,5)*((s0+sl)*logbounds(s0/sl)[1]-2*(s0-sl))
 return 1-Aup(s0)+low-I
bands=[('2.25','2.35','3.80'),('2.35','2.45','3.72'),('2.45','2.55','3.65'),('2.55','2.65','3.56'),('2.65','2.75','3.45'),('2.75','2.85','3.32')]
G=F(0);npos=0
for l,r,c in bands:
 l,r,c=map(F,(l,r,c));local=F(0);mins=[]
 for i in range(10):
  a=l+(r-l)*i/10;b=l+(r-l)*(i+1)/10
  J=Jlo(a,b,c);mins.append(J)
  if J>0:
   npos+=1;local+=down(J)*logbounds(b/a)[0]
 G+=local
 print(str(l),str(r),str(c),'min',float(min(mins)),'gain root H',float(2*local))
print('positive cells',npos,'gain root H',float(2*G),'exact',2*G)
```
Output per band minimum J: .0037154983326,.0076917900154,.0082996153058,.0065244270356,.0041080622142,.0016830240563.
Output per band limiting H_N gain: .00049384548486,.00070245296979,.00070388909886,.00058289211378,.00040038428459,.00020815055743.
All 60 positive. Exact directed total 2G=772903627325669953801364229/250000000000000000000000000000 = .00309161450930268 >.00309. Root integration du/[u(1-u)] = -ds/s, Theta_1/H_N->2, hence factor 2 in the code. Because we have an exact finite strict lower bound at limiting theta, for each theta<.5 close enough the same formulas with finite-theta constants and finite realizations hold, then take supremum over fixed theta. Therefore for squarefree rough central candidate count A_rough
 liminf A_rough/H_N >= 2 log(5/4)+.00309161450930268... >.44937.
A nonnegative gain .00309H_N is proven in the asymptotic bound; no effective N_0. No claim of a W2 seed or whole feedback DAG closure. Earlier attempted streaming container call failed and did not create file; successful separate execution produced the numbers above. Independent SciPy numerical integration of D16 I3,I4 gave 1.6287977321793536,.05936944699091682, agrees with parent; not a rigorous interval certificate for those integrals.

## 5. Independent rank-four bound
For actual squarefree n with four primes >=X^(2/9), n~X in the central window, total unsifted product mass M4~ L_X/log X * I4/24, where I4 is the full ordered exponent simplex integral prod 1/t_i, t_i>=2/9, sum t_i=1. Dividing by 24 counts each squarefree integer once. The proof is PNT on factor boxes and partial summation (or fixed first three factors and PNT for last factor), with fixed exponent and radial mesh then limiting. Concavity of sum log t_i gives minimum product at a simplex vertex (2/9,2/9,2/9,1/3), so prod t_i>=8/2187. Three-dimensional coordinate-simplex volume is (1-8/9)^3/6=1/4374. Therefore I4<=1/16 exactly. Apply switched upper K->8 with rank-four source, then
 limsup R4/H_N <= 8*(1/4)*I4/24=I4/12<=1/192=.005208333333...
This is an actual unconditional upper, not the D16 .00123686 heuristic. No overlapping count with bad rank2 or rank3. Similarly ordinary switched K=8 gives B2 upper 2 log 2~1.3863 and R3 upper 2 I3/6~.54293 (integral diagnostic; formula itself exact limiting upper, numeric not directed), far too large for current lower. Thus even the small new W1 gain does not imply actual remaining gap .034: the .03726 previous gap was heuristic assuming ideal invalid upper. If only using this ordinary switched supplier, the budget remains very negative. Need genuinely improve B2 and R3 or avoid independent full-rank subtraction. Do not spend many rounds just polishing W1 seeds unless quantitative coupled invalid-family progress occurs.

## 6. Restart
Continue D17 by exploiting the same-level seed in lower/upper coupled identities; next D18 priority is the bad-semiprime upper (exponents 1/3..1/2), using direct source and switched upper intersection, or derive a joint signed cancellation with rank3. R4 already has a useful explicit unconditional budget. Need new substantial estimates; earlier high-D13 annulus remains open and is not solved by this independent branch. Original global R09 target 5.86 H_N and earlier conditional ordinary 2.7868 unchanged. No final positivity certificate, no Lean. DESIGN_INCOMPLETE.
