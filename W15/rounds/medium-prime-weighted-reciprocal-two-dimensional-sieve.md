# W15 — prime-weighted reciprocal completion and two-dimensional sieve
2026-12-12. DESIGN_INCOMPLETE. Continues 596c1993118b3c2f6ac4a62afbbcbfaefafadb0a (joint modular hyperbola D13). Read archived report in full. Target unchanged. No Lean, no sibling/shared STATUS edit, no positivity credit. New unconditional restricted prime-weighted distribution interface using published Korolev theorem, independent of sibling current-medium. The numeric sieve cost still fails W2.

## 1. Keep the actual prime coordinate
Write X=N even, q fixed squarefree labelled mark product primitive to X, k=log_X q, a prime on individual interval I_a in [A,2A], A~X^nu, nu in [.4795,.480]; b integer in I_b in [B,2B], B~X^(1-nu), central product. Define n=(X-ab)/q on congruence ab=X mod q. Let P=#primes in I_a, Blen=|I_b|. All prime factors of q and sieve moduli d below A, so a is a unit; exclude a|X (negligible by PNT, or at most O(1) such a). For d squarefree, d|bn is the joint sieve event. At p|q only n=0 event, at p|X only b=0 event (n equivalent), otherwise b=0 and n=0 events disjoint. Exact local density g2(p)=1/p at p|Xq and 2/p otherwise. No independence assumption at a prime. For p=a the density would also be 1/p, but a is above all sieve primes. In fixed-a progression b=b0+qt, n=n0-at, where ab0=X mod q, the same formula follows by two linear roots: for p not dividing Xaq, their difference is X/(aq) mod p up to sign and hence nonzero; p dividing a or q makes one expression nonzero constant; p dividing X makes roots coincide. Executed exhaustive test on 3,210 finite cases including p=a confirmed the number of roots is 1 for p|Xaq and 2 otherwise. This gives a direct unconditional two-dimensional sieve at any k<1-nu: for each a, counting t in interval of length Blen/q gives error O(2^omega(d)), hence aggregate error O(P D X^eps); usable D<X^(1-nu-k-delta). Uniform strict margins required. Example actual D13 point u=.17365,v=.11, t1=.222,t2=.285,t3=.346 gives k=.48440355, 1-.480-k=.03559645, so h<.017798225 for Selberg support T=X^h with T²<=D. Finite boxes around this interior point are valid.

## 2. New prime-weighted reciprocal completion beyond the fixed-a progression
For the full d event, expand the mutually exclusive bad events at each p into at most 2^omega(d) assignments d_b d_c=d, gcd(d_b,d_c)=1, with d_b|b,d_c|n, p|X assigned to b and p|q assigned to c. Set b=d_b j,M=q d_c. The exact primitive congruence is j=X inv(d_b) inv(a) mod M. For the integer interval J=I_b/d_b, Fourier expansion gives count = P |J|/M plus nonzero frequency error (rounding integer interval size is O(P/M)); Fourier coefficients c_l=M^-1 sum_(j in J)e(-lj/M). For reduced denominator m=M/gcd(l,M)>1, l=(M/m)l', gcd(l',m)=1, we have
 sum_(l:denom m)|c_l| << (m/M) log(2m)
by the geometric-sum bound for nonzero l', even when J is longer than M. This explicit m/M factor is crucial; do not bound all imprimitive frequencies by the full-modulus estimate.
For m<=2A use trivial prime sum O(A); summing over divisors gives O(X^eps A²/M). For m>2A, apply Korolev's 2018 theorem to each endpoint A..2A:
 sum_(a prime in I_a)e_m(C inv(a)) << X^eps A (m^7/A^10)^(1/74), gcd(C,m)=1,
provided A>=m^(7/10+eps0), 2A<=m. Partial summation and removal of prime powers cost O(A^.5 polylog), smaller than displayed bound in this regime. Primitive residue holds since gcd(X,q d_c)=1 and gcd(d_b,M)=1; gcd(a,M)=1 since all constituent primes smaller than A. For m>2A theorem applies uniformly on the current ranges k<=.533,d<=X^.001: .4795>.7*.534. m<=M, so total large-denominator contribution O(X^eps A (M^7/A^10)^(1/74)). Published source M.A. Korolev, Sbornik Math 209 (2018), 652–659, DOI 10.1070/SM8939, theorem on p.653, https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=8939&wshow=paper ; English PDF extracted theorem at https://www.mathnet.ru/links/773516eb2c3834048a042453ddd33e9a/sm8939_eng.pdf . Screenshot attempt redirected to Math-Net homepage; relying on available extracted theorem text plus journal abstract, not claiming successful visual audit. This is a published unconditional theorem for pure reciprocal exponential sums, not a conjectural GRH input.
Therefore after summing squarefree d<=D and any fixed divisor-power weight,
 sum tau(d)^K |r_d| << X^eps [A² D/q + A^(64/74) q^(7/74) D^(81/74)].
Main term P Blen/q*g2(d); rounding and interval endpoint errors included. Relative power saving vs X/q when delta=log_X D satisfies
 delta<1-2nu and delta<(74-81k-64nu)/81.
For all nu in [.4795,.480], k<=.533 (and k>=.4829) the latter cap is >=.0013209876543; choose D=X^.001 uniformly, leaving strict reserve. For smaller k combine with stronger fixed-a elementary remainder from section1; for k>.52 this theorem gives genuinely new local distribution beyond the zero-length progression obstruction. In particular there is an unconditional two-dimensional sieve provider on entire D13 subdomain k<=.533. Do not confuse this with coverage of k>.533 or with an actual signed positive gain.

## 3. Normalization and common cutoff dimension-two upper
Classical Selberg square weights d<=T=X^h with T²<=D and h<=w=R t2 (rough cutoff). Since actual a is retained prime, only b,n are sifted. For g2, Euler singular factor C2=prod_p (1-g2(p))/(1-1/p)^2 = S(X) prod_(p|q)(p-1)/(p-2)=(1+o(1))S(X), q fixed rank all primes polynomially large. Dimension-two harmonic convolution as in previous dimension-three proof gives G(T)~(log T)^2/(2 C2), uniformly (Euler factor linear coefficient O(p^-2) outside Xq; exceptional divisors cost poly(loglog X)). Thus on each local rectangle actual count <=(2+o(1))S(X) P Blen/(q h² log² X) plus power-small error. At k<=.533 can use h=.00049 throughout; on smaller k use local larger support via section1 or section2. Central radial integration via PNT in a and positive outer rectangles yields total bound 2S(X)(1-2eta)X J_a/(q h² log² X), where J_a=int dnu/nu. Sum labelled mark primes by reciprocal prime partial summation; all analytic errors power-small after summing q tuples since error is uniform relative to X/q and reciprocal sums polylog. The old root normalization is 2S(X)(1-2eta)X I/(B_old R log² X), I=int dnu/[nu(1-nu)]. Normalized D13 upper formula for retained a is
 R*(J_a/I)*int dt1dt2dt3/[t1 t2 t3 h(t)^2].
Even OPTIMISTIC extension of this same common-cutoff template to all D13 with arbitrary distribution and h<=w gives a coefficient >=(1-.480)/(Rmax*a2²)*I_marks > .251667957891. Here Rmax=.2374625, a2=1/2.9, I_marks=log(a1/a0)log(a2/a1)log(b/a2). Similarly retaining b instead of a gives ideal lower bound on the upper formula >=.4795/(Rmax*a2²)*I_marks >.232066895786. Both exceed total W2 budget .140622547268 for 13 terms. These are bounds on a specific NUMERICAL UPPER CERTIFICATE, not true D13 mass. Asymmetric cutoffs or Selberg weights supported above rough cutoff with truncated prime alphabet do not fall under this formula and have not been ruled out. No claim of universal impossibility for dimension-two sieves. Actual new provider is much weaker (h at most .0005 near high modulus).

## 4. Exact primitive frequency exponent stop signal
Take actual interior u=.17365,v=.11 and normalized marks (.283,.344,.454), within D13 bands; k=.53806335. nu=.47975. For retained shorter prime, even with d=1, Korolev pointwise bound with absolute Fourier L1 has exponent error A^(64/74)q^(7/74); relative power-saving margin vs X/q is (74-81k-64nu)/74=-.003880153378... . Thus that estimate alone cannot provide required uniform asymptotic on this open region. This does NOT rule out stronger exponential sum results, averaging frequencies, cancellation in signed coefficients, or mark-product averaging. For retaining longer prime, exponent threshold even worse for k where theorem applicable. Literature search also found 2026 non-Abelian amplification for bilinear sums of Kloosterman sums at composite moduli (https://link.springer.com/article/10.1007/s00039-026-00746-0), but the normalized complete Kloosterman kernel is not our prime reciprocal phase and no direct theorem transfer established. Next try averaged reciprocal completion across structured q and Fourier frequencies, or different proof architecture; not only pointwise Korolev estimates or isotropic Selberg depth tuning.

## 5. Actual checks
Container Python Fraction and gcd: 3210 local linear-root cases passed. Initial numeric script hit a variable typo after the two isotropic cost calculations; corrected execution verified local roots and point exponents. Exact logs use 16 positive atanh terms as in earlier reports. Reproducible key code:
```python
from fractions import Fraction as F
from math import gcd
cnt=0
for N in range(2,42,2):
 for q in range(1,18):
  if gcd(N,q)!=1:continue
  for a in [3,5,7,11,13]:
   if gcd(a,N*q)!=1:continue
   b0=N*pow(a,-1,q)%q if q>1 else 0;n0=(N-a*b0)//q
   for p in [2,3,5,7,11,13]:
    assert sum((b0+q*t)*(n0-a*t)%p==0 for t in range(p))==(1 if (N*a*q)%p==0 else 2)
    cnt+=1
def loglo(x):
 z=(x-1)/(x+1);return sum(2*z**(2*j+1)/(2*j+1) for j in range(16))
a0=1/F('4.54');a1=1/F('3.53');a2=1/F('2.9');b=1/F('2.2');Rmax=F('.2374625')
I=loglo(a1/a0)*loglo(a2/a1)*loglo(b/a2)
for c in [F('.520'),F('.4795')]:
 val=c*I/(Rmax*a2*a2);print(val.numerator*10**12//val.denominator)
assert (74-81*F('.533')-64*F('.480'))/81>F('.001')
u=F('.17365');v=F('.11');R=F('.519')-u-v
k=u+v+R*sum(map(F,['.283','.344','.454']))
assert (74-81*k-64*F('.47975'))/74<0
print(cnt,float(k))
```
Computed outputs 251667957891,232066895786,3210,.53806335. No new unconditional lower estimate or positivity credit. R09=5.86 and prior ordinary joint 2.7868 conditional unchanged. DESIGN_INCOMPLETE.
