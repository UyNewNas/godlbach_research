# W15 — unconditional Type I and sub-root product cancellation for the signed Richert remainder
Date 2026-12-12. Parent STATUS blob 41daa310ed4c2bb274c4352209ca23ce8c3d43dc, parent commit 38e7e364ef0574f975253d65babfe0c002c040ee. DESIGN_INCOMPLETE. Locked target every sufficiently large even X=N=p+rq, p,q primes, r=1 or prime, r²<=q. Keep previous .58 Richert extraction and high-mark switching z=.405 (or z=.4 as alternative). This round proves a real unconditional cancellation of all short-factor terms and the entire below-root product region in an exact decomposition of the signed low-modulus error. It does not prove the remaining super-root Type II correlation or give a new positive representation lower bound.

## 1. Exact aggregate coefficient and source
Let I=[.01X,.99X], n=X-p for prime p in I, M=Li(.99X)-Li(.01X), H_X=S(X)X/(2log²X). In previous report R_z=sum_q w_z(q)(A_q-M/phi(q)+L_q), with A_q=#p in I prime, p=X mod q, L_q=sum lambda(X-p) over same primes. w_z aggregates the half lower Rosser coefficient at q=rd and negative half Richert marked upper at q=r ell d, h<=t<z, including weight c(1-t/y). It is supported on squarefree q<=X^.58, coprime X, with |w_z(q)|<=C tau(q)^C for an absolute fixed C. Multiplicity bound follows because r,ell are prime divisors of q and remaining d fixed; ordinary Rosser coefficients one-bounded. The results below hold for ANY X-dependent divisor-bounded w(q) supported on coprime q in low modulus range. No use of factorable signed modulus weights or prime-complement Liouville theorem. Keep full actual n in AP sums, NOT only rough n; cannot ignore small square factors in these expanded terms.

## 2. Classical analytic lemma with local factors
For arbitrary D coprime X and T>=X^c (fixed c>0), T<=X^C0, define
 F_{X,D}(T)=sum_{d<=T,(d,X)=1} mu(d) phi(D)/phi(Dd).
Then F_{X,D}(T)=O_{c,C0,A}(log^-A X) for every fixed A, uniformly in D (in fact D's size is not needed beyond the local cases), X even. Proof: squarefree d has multiplicative coefficient with prime weight -ell_p, where ell_p=0 for p|X, ell_p=1/p for p|D, and ell_p=1/(p-1) otherwise. Dirichlet series factors as (1/zeta(1+s)) H_{X,D}(s), H local ratio (1-ell_p p^-s)/(1-p^-1-s). Its local coefficients h(p^j)=(1-p ell_p)p^-j, j>=1. For p|X, h=p^-j; for p|D, h=0; otherwise h=-p^-j/(p-1). Hence sum|h(m)| << loglog(3X) and sum|h(m)|m^(1/4) <=X^o(1) uniformly: nondivisor Euler products converge, divisor-prime product bounded by exp(O(sum_{p|X}p^-3/4))=X^o(1) splitting p at log X. This gives absolute convolution of h with mu(n)/n. Classical zeta zero-free region/PNT with error yields sum_{n<=t}mu(n)/n=O_A(log^-A(2t)) (partial summation of Mertens bound and limiting sum 0). Split h convolution at sqrt T: first range has arbitrary log saving times O(loglog X); tail is O(T^-1/8 X^o(1)) times bounded harmonic Mobius sum. This proves claim, also for interval sums whose two endpoints are >=X^c. No assumption about L-function zeros beyond the classical zeta zero-free region. Reference for Mertens estimate: NIST DLMF 27.11.12 https://dlmf.nist.gov/27.11 . This local-factor lemma is essential; a bare claim mu has zero mean would not justify replacing phi(Dd) by phi(D)phi(d).

Weighted BV: for m<=X^B, B<1/2 fixed, let E(m) be the max primitive AP error for prime counts in I relative to M/phi(m). Standard BV yields sum E(m)<<_A X/log^A X. Trivial E(m)<<X tau(m)/m. Thus for fixed K, sum tau(m)^K E(m) <=(sum E)^(1/2)(sum tau^(2K)E)^(1/2)<<_A X/log^A X by standard divisor-power harmonic bound. All product-modulus representations below cost only a fixed divisor power, not an unbounded multiplicity. If (m,X)>1 and m<=X^B then no central p with p=X mod m is possible, since a prime factor of gcd would have to equal p. All main sums restricted to primitive moduli.

## 3. Exact Liouville opening, including square factors
Fix eta=1/200=.005, B=1/2-eta=.495, Q0=1/2-2eta=.49 (these are exponent labels, physical Q remains X^.58). For q<=X^Q0 set v=log_X q, sigma=eta/8=1/1600, S=X^sigma, U_q=X^((B-v-2sigma)/2). Then U_q>=X^(3eta/8)=X^(3/1600), U_q<=X^(79/320), q S² U_q²=X^B, and n/(q s²)>U_q for s<=S in central I for all large X.
Use complete multiplicativity lambda(n)=lambda(q)lambda(n/q), and exact identity lambda(k)=sum_{s²|k}mu(k/s²), from local prime-power parity. With mu_<=U and mu_>U denoting restrictions, the Mobius Vaughan identity is
 mu=mu_<=U+mu_<=V -mu_<=U*mu_<=V*1+mu_>U*mu_>V*1,
where 1 constant-one under Dirichlet convolution. It follows from mu*1=delta_1 and expanding (mu-mu_<=U)*(mu-mu_<=V)*1. In this round take V=U_q. More generally any q-dependent U_q,V_q of uniformly positive power lower bounds, with q S² U_q V_q<=X^B and n/(qs²)>max(U_q,V_q), works. See Green–Tao, Quadratic uniformity of the Mobius function, Vaughan identity lemma, https://aif.centre-mersenne.org/item/10.5802/aif.2401.pdf (search excerpt only; identity here proved algebraically).

For weighted sum over q<=X^Q0, remove s>S at cost O(X^(1-sigma+o(1))) because s²|n, n<=X, and each n has at most divisor-power total multiplicity from q and weights. Sum_{s>S} floor(X/s²)<<X/S. No restriction to squarefree n used. The two short standalone mu terms vanish by central scale n/(q s²)>U_q. Therefore
 sum_{q<=X^Q0} w(q)L_q = -I_1 + II + O(X^(1-sigma+o(1))),
 I_1=sum_{q,s,d,e} w(q)lambda(q)mu(d)mu(e) A_{q s² d e}, s<=S,d,e<=U_q,
 II=sum_{q,s,d,e,m: d,e>U_q, s<=S} w(q)lambda(q)mu(d)mu(e) 1_{X-q s² d e m prime in I}.
All ranges q<=X^Q0,(q,X)=1; d,e,s,m positive integers. q s² d e may have repeated primes; ordinary BV for general moduli applies. All coefficients exact and same w(q), no model parity balance inserted.

## 4. Actual unconditional cancellation of short rectangle and low product triangle
For I_1 all combined moduli <=X^B. Weighted BV replaces A_m with M/phi(m) on primitive classes at O_A(X/log^A X), as each m has only divisor-power many representations (q,s,d,e), and w(q) divisor-bounded. For fixed q,s,e with (qse,X)=1, sum over d<=U_q gives (1/phi(qs²e)) F_{X,qs²e}(U_q). By section2 arbitrary log saving. Remaining absolute harmonic sums over q,e,s are polylogarithmic: phi(qs²e)>=phi(q)phi(s²)phi(e); sum_{s>=1}1/phi(s²)<infinity, sum_{e<=X}1/phi(e)<<log^O(1) X, sum_{q<=X}|w(q)|/phi(q)<<log^O(1) X. Thus I_1=O_A(X/log^A X) uniformly, not merely a formal cancellation.

Now split II according to actual product P=q s² d e <=X^B or >X^B. In the <= part the m-sum is EXACTLY A_P. Same weighted BV and principal replacement. For fixed q,s,d with (qsd,X)=1, e lies in U_q<e<=X^B/(q s² d), an interval either empty or with both endpoints >=X^(3eta/8). Apply section2 to difference of two sums. Again absolute harmonic sums over q,s,d polylog. Hence the ENTIRE low-product Type II region is O_A(X/log^A X), including its ordinary principal contribution. This is not just removing the initial small rectangle. It proves the exact reduction
 sum_{q<=X^Q0} w(q)L_q = T_{>B}(w)+O_A(X/log^A X),
 T_{>B}(w)=sum_{q<=X^Q0,s<=S,d,e>U_q,m>=1: q s²de>X^B} w(q)lambda(q)mu(d)mu(e) 1_{X-q s²dem prime in I}.
All weights, endpoint I, and actual moving residue X preserved. In every nonzero term m<=X^(1-B)=X^.505 (strict upper), d,e both >=X^.001875, their product exceeds X^B/(qs²). Diagonal d=e may additionally be removed at O(X^(1-3eta/8+o(1))), since d²|n and divisor-power multiplicity. No claim that general gcd(d,e)>1 can be removed. Folding m into e yields a genuine two-long-factor convolution with divisor-bounded coefficients, but the super-root product condition must be kept: do not accidentally drop it by folding m into e. Asymmetric positive-power thresholds described in section3 are equally valid; they give alternative representations of SAME signed sum up to log savings, not additive gains.

## 5. Consequence for exact .58 Richert remainder
For w=w_z, previous ordinary BV already removes sum_{q<=X^.49} w(q)(A_q-M/phi(q)) at o(H_X). Section4 now removes all short and below-root-product signed terms on precisely this entire low modulus range. Thus
 R_z=T_{>.495}(w_z)+sum_{X^.49<q<=X^.58} w_z(q)(A_q-M/phi(q)+L_q)+o(H_X).
This is an unconditional equality of weighted remainders (uniform even X), NOT a lower bound on either surviving term. The original target for z=.405 stays R_z>=(-.05-o(1))H_X, with G>=.0008 H_X-o under that condition; z=.4 alternative stays -.025 H_X. For example separate sufficient allocations T>=-.025 H_X-o and high modulus sum>=-.025 H_X-o, but joint cancellation allowed and no reason either holds individually. Nominal positive margin unchanged; no positive credit booked. This is a classical Type I elimination and genuine Type II isolation at fixed N. It is not a claim that shifted prime Liouville cancellation follows from BV or GRH.

## 6. Actual checks and supplier audit
Executed Python/SymPy/Fraction: all 300 n<=300 satisfy lambda-square identity, and 1800 pairs of thresholds (including asymmetric U,V) verify the Mobius convolution identity. Exact exponent endpoints v=0,.49 give U exponents 79/320,3/1600 and square exponent 1/1600. Checked local factor h(p^j) formula for primes p<50 and j<=4 in all three cases. Initial SymPy liouville import unavailable; reran using (-1)^sum factorint exponents, all assertions pass. These are regression checks, not proof of asymptotic estimates. 
Reproduce:
from sympy import mobius,factorint,divisors,primerange
from fractions import Fraction as F
from math import isqrt
mu=[0]+[int(mobius(n)) for n in range(1,301)]
for n in range(1,301):
 assert sum(mu[n//s**2] for s in range(1,isqrt(n)+1) if n%s**2==0)==(-1)**sum(factorint(n).values())
 for U,V in [(1,1),(2,5),(5,2),(7,11),(13,13),(n,n+1)]:
  I=sum(mu[d]*mu[e] for d in divisors(n) for e in divisors(n//d) if d<=U and e<=V)
  II=sum(mu[d]*mu[e] for d in divisors(n) for e in divisors(n//d) if d>U and e>V)
  assert mu[n]==mu[n]*(int(n<=U)+int(n<=V))-I+II
eta=F(1,200);B=F(1,2)-eta;Q0=B-eta;sig=eta/8
for v in [F(0),Q0]:
 u=(B-v-2*sig)/2
 assert u>=3*eta/8 and v+2*u+2*sig==B and 1-v-2*sig>u
for p0 in primerange(2,50):
 p=int(p0)
 for ell in [F(0),F(1,p),F(1,p-1)]:
  for j in range(1,5):
   assert F(1,p**j)-ell*F(1,p**(j-1))==(1-p*ell)*F(1,p**j)
Actually retrieved sibling frozen argument.tex blob 90234d94460f1d7d59982635d7bf54c9b19250da, current-PP paragraph: product-source progression distribution with no additional arithmetic filter. T_{>B} instead has prime indicator X-q s² d e m and two long Mobius coefficients. Cannot invoke sibling product distribution directly; switching to a genuine admissible product congruence would require new proof. Literature: Friedlander–Iwaniec Asymptotic sieve for primes, https://arxiv.org/abs/math/9811186 abstract (additional bilinear axiom); Averages of the Mobius Function on Shifted Primes, https://academic.oup.com/qjmath/article/73/2/729/6446139 (averaged shift method, not a fixed-N uniform bound). No full PDF audit claimed. Next focus actual super-root Type II sum, possibly adapt bilinear asymptotic-sieve input or develop a fixed-residue averaged coefficient estimate; high-modulus part remains separate. No independent Lean verification or final unconditional W15 proof. DESIGN_INCOMPLETE.
