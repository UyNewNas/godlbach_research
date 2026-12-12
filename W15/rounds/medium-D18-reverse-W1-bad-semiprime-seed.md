# W15-D18 — reverse W1 seed on actual bad-semiprime source, via joint hyperbola sieve
2026-12-12. DESIGN_INCOMPLETE. Parent fba2b295e9e167c5bf7b1071d0900e794f7d9c89 (fetched D17); reuses proof of joint modular-hyperbola sieve in 596c1993118b3c2f6ac4a62afbbcbfaefafadb0a (fetched). Target remains every sufficiently large even N=p+rq, r=1 or prime, p,q prime, r²<=q. Independent alpha=2/9 branch, no R09 credit. New small strict upper improvement of bad rank-two family using only classical convolution BV, Weil and Selberg. No Lean, no shared STATUS or sibling edits, no global positivity.

## 1. Actual source and ordinary half-level queries
X=N, H_N=C_N X/log²X, C_N=usual twin-product singular constant with corrections for odd prime divisors of N (as D17). Bad rank-two source is n=ab squarefree, a,b prime, a<b, a^3>ab, X/2<=ab<3X/4. Both a,b exceed X^(1/3) up to constants; a<=X^(1/2), b<=O(X^(2/3)). In particular alpha=2/9 roughness is automatic asymptotically. Want N-ab prime. Unsifted mass M~(X/4 log X)*log 2, meaning X log 2/(4 log X); follows by prime reciprocal partial summation and PNT on b, including the boundary a³>ab. The ordered a exponent integral is int_(1/3)^(1/2) dt/[t(1-t)]=log2. Use positive outer product-rectangle covers on fixed small relative mesh 1+eta, disjoint in ordered (a,b) pair space, then eta->0 after X->infinity. Their mass M_eta tends to this limiting mass coefficient, from above. This handles radial, a³=ab, and a=b boundaries without claiming BV for arbitrary N-adapted coefficient sets. For each fixed mesh there are O_eta(log²X) rectangles and uniform classical convolution BV for the prime interval indicators (D17; see also Lemma 3.1 in https://link.springer.com/article/10.1007/s40993-017-0089-3); choose log exponent before summing. Counts weighted by pair multiplicity throughout; all identities linear and nonnegative, including outer cover. Square factors in reflection above fixed positive power X^c cost O(X^(1-c)) with bounded source multiplicity and bounded number of polynomial-size marks. 
Set theta in [.499,.5) fixed, total level D=X^theta. All ordinary queries are on reflection m=N-ab, with actual selected prefix B of distinct small primes, each coprime to N, density 1/(p-1) for unselected sieve primes p not dividing N. These primes are smaller than both source factors. BV and divisor-power multiplicity give the ordinary marked lower/upper on aggregate queries, not individual high moduli. Normalize Theta_B=4 C_N M_eta/(phi(B) R log X), R=theta-log_X B; upper A(s), lower a(s) as in D17. Marks remain within the same D. All finite exponent cell realizations use one-sided extrema and strict margins before X->infinity; positive outer cover used consistently in all terms. Ordinary root upper at cutoff X^(theta/2) is 1 in root normalization; root/H_N tends to 2 log 2 as theta->.5 and mesh->0.

## 2. Unconditional switched triple cost for this actual bad-semiprime source
Use epsilon=1/1000, s0=3+epsilon, sl=3-epsilon, sh=3-.9epsilon, h=3/40=.075. Root-to-child mark p0 exponent t in [.14,.145]. Grandchild p1 exponent v=(theta-t)/(1+s), s in [sl,sh], remaining level R=theta-t-v. W1 triple additional primes q1<q2<q3 in band X^(R/s0)<=qi<X^(R/s), with residual quotient rough at q2. Complete actual mark product Q=p0 p1 q1 q2 q3. All mark primes are below the a,b exponents; gcd(Q,N)=1 for actual counts (otherwise a or b equals a mark, impossible). Exact Fraction endpoint check gives
 .4989102866372 <= log_X Q <= .5000900232563,
 R/s0>=.0884631354439, R<.27 (use R<=.3).
Bounds hold on all product vertices: k=theta+R(3/s_new-1) where s_new in [sl,s0], R=(theta-t)*s/(1+s); monotone or affine separately. Endpoints constants absorbed by strict reserve. In particular k+2h<2/3, h<R/s0.
Use the actual modular-hyperbola upper from 596c199, extending source range to the entire bad-semiprime area. For fixed Q and squarefree d, local densities on integer pairs ab=N mod Q, n=(N-ab)/Q are g(p)=1/p (p|Q), 2/p-1/p² (p|N), 3/p-2/p² otherwise, for event p|abn. CRT and inclusion-exclusion reduce every summand to primitive modular hyperbola over modulus M=Q d_c, d_c|d. Weil completion error O(X^eps sqrt(Qd)) still holds since the longest coordinate <=O(X^(2/3)), and (A+B)/Q <= X^(.168+o(1)) <<sqrt(Q). Summed sieve remainder for d<=X^(2h) power-small versus X/Q since Q X^(2h)<X^(2/3-fixed). Three-dimensional Selberg upper with support T=X^h and cutoff T majorizes both true primes a,b and rough quotient; per rectangle main bound (6+o(1))*2 C_N * area/(Q h³ log³X). Singular factor is 2C_N times prod_(p|Q)(1-2/p)^-1= (1+o(1))2C_N. This follows from same uniform Euler convolution proof in 596c199, not an assumption of primality independence.
For full bad region the integer area is (1/24+o(1)) X log X: integrate b window length X/(4a) over log_a exponent interval [1/3,1/2], endpoints contribute O(X). For sufficiently fine fixed outer mesh area <= X log X/16 for large X. Thus with strict reserve the switched count for each fixed Q is bounded by H_N/(Q h³) (and uniform power-small error absorbed in o(1)). No multiplicity factor omitted because the rectangles partition ordered pair space. This weaker coefficient 1 is safe (12/16=.75). Summing over true labelled marks uses harmonic prime sums; accumulated uniform power errors o(H_N) after q-summation with 1/Q. The unit quotient cannot occur because Q<<X^.51 while reflection m~X. 
For fixed prefix B=p0 p1, the upper triple cost after summing qi, in limiting normalized units and with the pointwise W1 factor 1/2, is <=
 R/(2 h³ log2) * log³(s0/s)/6.
Indeed Theta_B>= (1+o(1)) H_N log2/(B R) for positive outer mass, and ordered triple harmonic volume is log³(s0/s)/6. This comparison is aggregate over actual prefix marks; per-prefix ordinary sieve distribution not asserted. Use R<=.3, log2>=2/3, and log(s0/s)<= (s0-sl)/sl. This gives conservative cubic cost C_eps. Old W2 cost bottleneck is avoided by a narrow band, not solved.

## 3. Exact positive W1 defect (uniform in the narrow band)
The pointwise inequality 2*1_(k=0)<=2-k+(k-2)_+ applies on the actual rough quotient. The positive triple is precisely (k-2)_+ because first two chosen primes must be the least two. Ordinary singleton lower queries have parameter s0(1-w), w in [1/s0,1/s], so lower density a(s0(1-w))=log(s0(1-w)-1) on this band. It stays strictly above 2 in its argument. W1 gives U<=1-J. Define a=1/s0, b=1/sh, x(w)=s0(1-w)-2. On [a,b], 0<x<=epsilon, log(1+x)>=x/(1+epsilon), 1/[w(1-w)]>=4. Therefore the positive half integral is >= (b-a)(x(a)+x(b))/(1+epsilon). A(s0)-1<=epsilon²/4 by log(1+t)<=t and denominator >=2. Exact rational lower bound
 J >= (b-a)(x(a)+x(b))/(1+epsilon) - epsilon²/4 - [.3/(2h³*(2/3))]*((s0-sl)/sl)^3/6
 > epsilon²/100 = 10^-8.
Works for all s in [sl,sh], uniformly theta near .5, arbitrary sufficiently fine outer meshes. This is a genuine upper defect on the two-mark children of a semiprime source, not the D17 direct prime source. All numerical inequalities have strict reserve; use J0=10^-8 after taking fixed-cell realization errors to zero. 
Asymptotic explanation: ordinary gain is quadratic in narrow width, while switched triple expense is cubic. Therefore a finite cost supplier suffices for existence of some seed, even with a large coefficient. The result does not supply a useful macroscopic reduction automatically.

## 4. Reverse two Buchstab steps to bad-rank-two upper
Root target cutoff X^(theta/2), start X^(theta/4). Buchstab identity for each actual n=ab subtracts least-prime child at t0 between theta/4 and theta/2. For t0 up to theta/3, ordinary child lower parameter s_c=(theta-t0)/t0 between 2 and 3. Baseline root upper exactly A(4)-int_2^3 a(s_c) ds_c/s_c=1. Terms with s_c<2 are dropped as nonnegative. Select only t0 in [.14,.145], strictly within [theta/4,theta/3].
For each selected child, use its own Buchstab lower starting at physical cutoff X^((theta-t0)/4), same total D. Subtract grandchild upper counts up to t0; parameters span [s_c-1,3] with ordinary A=1, and include the entire s band [sl,sh]. Ordinary lower baseline is a(4)-int_(s_c-1)^3 ds/s=log(s_c-1) exactly. New upper defect J0 improves this child lower by J0 log(sh/sl) >= J0 epsilon/30. No double counting: unique least prime at each Buchstab step, root upper subtracts improved lower on exactly these children. Root normalization factor for t0 is theta/[t0(theta-t0)] dt0>=8 dt0. Width .005 gives >=.04. Hence improvement relative to root upper >=.04 J0 epsilon/30=1/75000000000000. Root/H_N ->2log2>1. Taking theta->.5 then mesh->0 gives
 limsup_(N even) B2(N)/H_N <= 2 log2 - 10^-14.
Can use smaller explicit reserve if desired; no effective N0. No overlap with prior D17 direct-root lower gain (different inequality); no claim of improving R3. This improvement is intentionally tiny. Actual current budget still very negative; even though a reverse positive seed exists, this is not a quantitative solution. Stop polishing such microscopic seeds unless a larger-depth switched supplier emerges.

## 5. Literature transfer rejection
Read Fouvry–Radziwill arXiv:1811.08672 p.3 (PDF screenshot inspected, Corollary 1.1). For dyadic Q>=x^.5, branch (i) short SW slot exponent <=17/36-11/24=1/72; (ii) <=7/90; (iii) <=101/630 with small residue. Actual factor group of rank2–4 at alpha=2/9 has smallest possible slot exponent >=2/9; even regrouping factors cannot meet these caps. Moreover branches (i),(ii) require |a|<=x/12, not the moving residue a=N on product scale x~N/2..3N/4. Do not directly import that corollary to bad semiprime or rank3. This is a precise transfer failure, not a claim against all beyond-half convolution results. https://arxiv.org/pdf/1811.08672

## 6. Actual execution, exact arithmetic
Executed container Python Fraction (second tighter area version):
```python
from fractions import Fraction as F
from itertools import product
e=F(1,1000);h=F(3,40)
sl=3-e;sh=3-F(9,10)*e;s0=3+e;a=1/s0;b=1/sh
benefit=(b-a)*(s0*(1-a)-2+s0*(1-b)-2)/(1+e)
cost=F(3,10)/(2*h**3*F(2,3))*((s0-sl)/sl)**3/6
J=benefit-e*e/4-cost
ks=[];ws=[];rs=[]
for th,t,sg,sn in product([F('.499'),F('.5')],[F('.14'),F('.145')],[sl,sh],[sl,s0]):
 R0=th-t;v=R0/(1+sg);R=R0-v
 ks.append(t+v+3*R/sn);ws.append(R/s0);rs.append(R)
assert J>e**2/100 and max(ks)+2*h<F(2,3)
assert min(ws)>h and max(rs)<F(3,10)
gain=e**2/100*e/30*F('.04')
assert gain>F(1,10**14)
print(float(J/e**2),float(min(ks)),float(max(ks)),float(min(ws)),float(max(rs)),gain)
```
Output J/e²=.011816824386139426, k range [.49891028663721915,.500090023256233], min rough exponent .08846313544397429, Rmax .26997974544272463, gain 1/75000000000000. Other epsilon tests e=.002 and .00125 gave respectively negative J and a smaller margin than adopted e=.001; not certified optimizations. Earlier crude area test with e=10^-7 also passed but superseded (not additive). No numerical prime distribution experiment. 
D17 lower A_rough/H_N>.44937, R4<=1/192 remain separate. R3 ordinary upper 2 I3/6 unchanged. No final positivity; no Lean. DESIGN_INCOMPLETE.
