# W15 — joint modular-hyperbola sieve, actual D13 upper and cost obstruction
2026-12-12. DESIGN_INCOMPLETE. Parent 93d3cf443fe938b2ff173f840e858ac1e1a599da; W2 numerical base and root from 4bded41d37dc3d6b2a25619fbf7ed07013bc5d85. Read live STATUS blob 50bfcbbeda60272e20d9289516ffdb7d0732dd94. Target unchanged. New unconditional local upper estimate via classical Weil and Selberg, NOT adequate for W2 budget. No Lean, no new positivity, no sibling or shared STATUS edits.

## 1. Exact three-variable local law
X=N even, q squarefree product of labelled fixed-positive-exponent primes, gcd(q,N)=1, q between X^.48 and X^.54 on the D13 domain below. Consider actual integer pairs a,b in rectangles, ab<N, ab=N mod q, n=(N-ab)/q. Sift the product abn to retain the necessary conditions a,b prime and P^-(n)>=X^w. For p|q, both a,b are units and n divisible by p with conditional probability 1/p (lift modulo qp, including p²). For p|N (p not dividing q), p|n iff p|ab, so bad density 2/p-1/p². For p not dividing Nq, the ab-zero event has density 2/p-1/p² and ab=N mod p event has density (p-1)/p²; disjoint. Thus
g(p)=1/p if p|q, 2/p-1/p² if p|N, 3/p-2/p² otherwise.
This is an exact multiplicative density on squarefree d by CRT, not an independence heuristic among a,b,n at the same p. Actual enumeration of 750 configurations (N=2,4,...,40; 1<=q<=17 coprime N; p=2,3,5,7,11) confirmed exact ratios on pairs mod qp. See section 5 for code.

## 2. Uniform remainder by modular hyperbola completion
Let a,b intervals have lengths A,B and endpoints O(X^.5206), their full scales comparable to X^nu and X^(1-nu) respectively. Denote base mass V=AB phi(q)/q². For squarefree d, expand union event d|abn via local inclusion-exclusion into at most 7^omega(d) signed conditions d_a|a,d_b|b,d_c|n, where d_a,d_b can share factors, but gcd(d_a d_b,q d_c)=1 for surviving terms. At p|q only n event retained; at p|N use only a,b events because n-event redundant. At p not dividing Nq the c-event is disjoint from either a,b event. Thus no nonprimitive residue enters. Put a=d_a i,b=d_b j,M=q d_c. The equation becomes ij=N*(d_a d_b)^-1 mod M, gcd(residue,M)=1. Classical Kloosterman completion for intervals, including complete period blocks, gives
 # = AB/(d_a d_b) * phi(M)/M²
     + O_eps(M^(1/2+eps) + M^eps(1+(A/d_a+B/d_b)/M)).
Proof: split into complete periods and remainder rectangles; full-full term exact, full-partial has unit-count error O(tau(M)) per complete period. On remainders use double finite Fourier expansion and Weil |S(h,k;M)|<=tau(M) sqrt(M gcd(h,k,M)); for both frequencies nonzero, sum Fourier absolute values over nonzero multiples of l is O(log M/l) in normalized measure, hence gcd-weighted sum O(log² M sum_(l|M)l^(-3/2)). Single nonzero axes are Ramanujan sums, O(tau(M) log M) by gcd expansion. This proves stated uniform error. For q>=X^.48, endpoint lengths <=X^.5206 imply (A+B)/M << X^.0406 << sqrt M. Main product ratios give exactly g(d), including when p|q and p|d_c (phi(qp)/(qp)² divided by phi(q)/q²=1/p).
Hence #d = V g(d)+ O_eps(X^eps sqrt(qd)), absorbing 7^omega(d) and divisor factors for polynomial moduli. In particular for D>=1, with any fixed divisor-power weight,
 sum_(d<=D,sf) tau(d)^K |r_d| <<_eps X^eps sqrt(q) D^(3/2).
For q=X^k, qD<=X^(2/3-delta) gives power saving compared with X/q. This works uniformly for every fixed even X and primitive q, not a fixed-residue extrapolation. No conjectural medium or prime AP theorem needed. Sources for standard modular hyperbola technique: Shparlinski arXiv:1103.2879 (https://arxiv.org/abs/1103.2879); Selberg quadratic sieve standard formulation https://kskedlaya.org/ant/chap-selberg.html. Above gives details independently.

## 3. Actual Selberg upper with explicit dimension-three coefficient
Use square Selberg weights supported on squarefree d<=T=X^h, with h>0 fixed and h<min(w, (2/3-k)/2), also h<min(nu,1-nu), with strict uniform margins on fixed boxes. The sieve modulus support is T²; weights bounded by a fixed divisor power (standard minimizing weights, |lambda_d|<=prod_(p|d)(1-g(p))^-1). Pointwise majorizes actual prime a,b and rough n since all their factors exceed T. Main minimized quadratic form is 1/G(T), G(T)=sum_(d<=T)mu²(d)prod_(p|d)g(p)/(1-g(p)). It suffices to use primes <=T; all prime divisors of d<=T automatic. Error O(X^eps sqrt(q) T³) is power-small against X/q log^-3 X.
Write f(d)=mu²(d)prod g/(1-g); f=kappa*(tau_3/id), i.e. Euler polynomial K_p(z)=(1+g(p)/(1-g(p)) z)(1-z/p)^3. Outside Nq linear term O(p^-2), higher coefficients O(p^-j) at degree j>=2. At p|Nq linear term O(1/p). For alpha=1/loglog X, sufficiently large X, product sum_n |kappa(n)| n^alpha << (loglog X)^C uniformly: at primes outside Nq, absolute product converges uniformly (alpha<1/4); at primes dividing Nq and p<=log² X, p^alpha<=e² and reciprocal prime sum O(logloglog X); at larger prime divisors use at most O(log X) such primes and p^(-1+alpha)<= (log² X)^(-1+alpha). Finite small primes bounded. Thus log-moments of kappa of fixed orders cost poly(loglog X). Elementary repeated harmonic sums yield sum_(d<=y) tau_3(d)/d=(log y)^3/6+O((1+log y)^2). Extend main convolution to infinity with power-log tail from alpha, obtaining uniformly
 G(T)=(log T)^3/(6 C_Nq)+O((log X)^2 (loglog X)^C),
 C_Nq=prod_p (1-g(p))/(1-1/p)^3
 =S(N) prod_(p|q)(1-2/p)^-1.
Indeed outside Nq the factor is 1-1/(p-1)^2; at p|N multiply by (p-1)/(p-2) for p>2, p=2 gives 2; at p|q multiply baseline by (1-2/p)^-1. Since q is a fixed-rank product of polynomially large primes, C_Nq=(1+o(1))S(N); S(N)<<loglog X, so relative asymptotic uniform. Consequently actual bound on each full-scale rectangle:
 # {a,b primes, ab=N mod q, P^-(n)>=X^w}
 <= (6+o(1)) S(N) AB/(q h³ log³ X) + power-small error.
For rectangles crossing radial wall use positive outer cover with mesh tending to zero after X->infty; power-small error uniform over O(log X) dyadic source scales and fixed fine subdivisions. On central source with nu in [nu_l,nu_h] the total integer area is (1-2eta) X (nu_h-nu_l) log X, up to boundary reserve. Thus actual bound for q fixed in this domain is (6+o(1)) S(N)(1-2eta) X Delta_nu/(q h³ log² X), with h fixed below worst cap on each cell. Sum over finite labelled mark bands via reciprocal prime partial summation, no additional log-factor. This is an unconditional correct-order upper estimate for the actual D13 positive term, though the coefficient is very large. No claim for all D9–21, some of which have q>=X^(2/3).

## 4. Exact W2 comparison and separate FI import audit
Root B0 exponent b0=u+v; theta=.519; R=theta-b0. u in [.1736,.1737], v in [(theta-u)/3.2,(theta-u)/2], nu in [.4795,.480]. D13 new normalized marks t1 in [a0,a1], t2 in [a1,a2], t3 in [a2,b], where a0=1/4.54,a1=1/3.53,a2=1/2.9,b=1/2.2. q exponent k=b0+R(t1+t2+t3); required rough cutoff w=R*t2. Exact affine vertex calculation gives R in [.17265,.2374625], k in [.48299546613648,.53862845071799], so the new upper supplier is available on entire D13 (use finite cellwise h>0 below caps). Let I=int_(nu_l)^nu_h dnu/[nu(1-nu)]. Divide upper formula by ordinary root normalization Theta_B =2 S(N)(1-2eta)X I/(B R log² X), with B the actual integer old marked product (phi(B)~B). This yields the returned dimension-three upper certificate coefficient
 3 R (Delta_nu/I) int_D13 dt1dt2dt3/[t1 t2 t3 h(t)^3].
Even allowing ideal h<=R*t2<=R*a2, it has numerical value at least
 3 nu_l(1-nu_l)/(Rmax² a2³) log(a1/a0)log(a2/a1)log(b/a2)
 >4.425457188.
Used Delta_nu/I>=nu_l(1-nu_l) since nu<1/2, 16-term positive atanh logs and rational endpoint comparison. This is a LOWER bound on the NUMERICAL UPPER-BOUND FORMULA, NOT a lower bound on actual D13. Entire previous switched budget for ALL 13 terms is .140622547268. Thus standard joint Selberg formula cannot achieve current W2 budget even for D13 alone. Stop this fixed-Weil plus dimension-three sieve template as a quantitative solution; improving only the modulus range will not fix the h<=w bound. Possible next direction retain primality of one coordinate without resieving it and prove a prime-weighted Kloosterman estimate, or a genuine signed/dispersion estimate across mark products; no such estimate proved here.
Separately read Friedlander–Iwaniec arXiv:math/9811186 PDF pp.3 and 5 (screenshots; https://arxiv.org/pdf/math/9811186). Its axiom (R1) requires absolute squarefree distribution D>x^(2/3) on the actual sequence scale; axiom (B) is a signed Möbius bilinear bound, not ordinary distribution. For root quotient n~X^(1-b0), even optimistic direct-source complete level .5205 yields relative exponent (.5205-b0)/(1-b0)<=.3326026063 (max at min b0). This is far below 2/3, and actual medium only supplies certain signed coefficients rather than full absolute remainder. Cannot invoke FI theorem as a black box even if its bilinear axiom were proved; a localized argument or different theorem is needed. This is a transfer failure, not a limitation on all parity-sensitive sieves.

## 5. Executed regression and rational check
Actual container Python:
```python
from fractions import Fraction as F
from math import gcd
cnt=0
for N in range(2,42,2):
 for q in range(1,18):
  if gcd(q,N)>1:continue
  for p in [2,3,5,7,11]:
   M=q*p;total=bad=0
   for a in range(M):
    for b in range(M):
     if (a*b-N)%q==0:
      total+=1
      bad+=(a*b%p==0 or (N-a*b)%(q*p)==0)
   g=F(1,p) if q%p==0 else (F(2,p)-F(1,p*p) if N%p==0 else F(3,p)-F(2,p*p))
   assert F(bad,total)==g
   cnt+=1
print('local',cnt)
th=F('.519');ul=F('.1736');uh=F('.1737');nl=F('.4795');nh=F('.480');S=F('2.2')
a0=1/F('4.54');a1=1/F('3.53');a2=1/F('2.9');bb=1/S
verts=[(u,v) for u in [ul,uh] for v in [(th-u)/F('3.2'),(th-u)/2]]
Rmax=max(th-u-v for u,v in verts);Rmin=min(th-u-v for u,v in verts)
kmin=min(u+v+(th-u-v)*(a0+a1+a2) for u,v in verts)
kmax=max(u+v+(th-u-v)*(a1+a2+bb) for u,v in verts)
def loglo(x):
 z=(x-1)/(x+1);return sum(2*z**(2*j+1)/(2*j+1) for j in range(16))
val=3*nl*(1-nl)/(Rmax**2*a2**3)*loglo(a1/a0)*loglo(a2/a1)*loglo(bb/a2)
print('R',float(Rmin),float(Rmax),'k',float(kmin),float(kmax),'formula lower',float(val),'floor',val.numerator*10**9//val.denominator)
print('FI max',float((F('.5205')-min(u+v for u,v in verts))/(1-min(u+v for u,v in verts))))
```
Output 750, .17265 .2374625, .482995466136486 .5386284507179838, floor 4425457188, FI .33260260625989524. Float display diagnostic only; exact Fraction comparisons. R09=5.86 and existing conditional ordinary joint 2.7868 unchanged. No new lower bound or positivity credit. DESIGN_INCOMPLETE.
