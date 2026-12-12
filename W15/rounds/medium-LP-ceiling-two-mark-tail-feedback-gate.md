# W15 — relaxed medium LP ceiling and preallocated two-mark feedback tail
2026-12-12. DESIGN_INCOMPLETE. Continues 81e8f0ae01e951e70c3d742368b0494af3850a13, fetched report blob 5d2aeb9faf12aed00a66838846e76ce54fb0a8d4. Source sibling frozen master argument.tex lines 633–735 (finite defects) and Proposition current-medium; blobs previously recorded 90234d94460f1d7d59982635d7bf54c9b19250da, 7cf3bbb16cd8924565eb439e474e0674f04631da, 10f3e2efb2074a9b97148a5151956e1d450be13f. Target unchanged. No unconditional positive credit, no Lean, no sibling/shared STATUS changes.

## 1. Exact relaxed LP dual certificate
Let nu=log_X a, b_i=log_X Q_i. For direct prime medium slot a, x~X, residue X, ignore vanishing scale constants for limiting exponents. Four size tests imply
b1<=nu-sigma; 2nu+b2+2b3<=1-8sigma;
vartheta+nu+b1+5b2+2b3<=2-15sigma,
with vartheta=7/32 and b_i>=0. Multiply the second displayed test by 3/8 and third by 1/8, then add 7/8 times b1<=nu-sigma. Exactly
b1+b2+b3 <= (5-vartheta-46sigma)/8.
Also b1+b2+b3 <=1-nu-9sigma by the first two tests and b3>=0. Thus the limiting zero-margin ceiling is T(nu)=min(153/256,1-nu). This is independent of placement and number of marked prime slots.
The zero-margin continuous relaxation actually attains T for the present nu band: if nu<=103/256 set b1=nu,b2=25/128,b3=103/256-nu; otherwise b1=nu,b2=1-2nu,b3=0. The second spectral test at the junction equals 7667/4096<2, constant on first piece and decreases on second. Positive strict reserves can be obtained by small inward perturbations in interior, but this does NOT establish actual prime-slot packing. No claim that all other convolution theorems or Heath-Brown choices obey this bound.

## 2. Exact stop signal for ordinary high lower sieve
Source nu in [.334,.499], least mark u in [499/3000,.2]. For ordinary linear lower f((theta-u)/u), positivity requires theta>3u. Even relaxed direct medium LP cannot do this if 3u>=T(nu). Entire u>=51/256=.19921875 blocked, as well as nu>=1-3u. Use exactly the old 128x128 high grid from 81e8f0a. Re-executed container Fraction (not simply copying old results): previous rule omitted 5349 cells; 4822 entirely blocked even by relaxed zero-margin LP, 276 have T(nu_h)>3u_h, 251 straddle the relaxed boundary. Thus only 276 fully optimistic and 251 crossing cells warrant any packing refinement, not all 5349. This is a necessary obstruction to positive ordinary f, not to all sieve inequalities.
On this same source/mark rectangle, the ideal ordinary high coefficient is at most
4 int dnu/[nu(1-nu)] int_{u:3u<T(nu)} log(T(nu)/u-2)/[u(T(nu)-u)] du.
Indeed for positive range s=(theta-u)/u <= T(t)/t-1<2.6, log((theta-2u)/u)/(u(theta-u)) increases in theta (differentiate, numerator 1+1/z-log z>0 for z in [1,1.6]) and decreases in u at fixed theta (numerator decreasing and denominator increasing for u<theta/3). Directed upper Riemann sum: on each cell use T(nu_l),u_l; if T(nu_l)<=3u_l discard zero; upper log via 16-term atanh + geometric tail; upper source integral via same log bound. Round each contribution UP at 1e-12. Actual output ceiling 190010411306/10^12=.190010411306. Therefore even optimistic ordinary high certificate improves .1711 by at most .018910411306 on same domain; it is NOT an upper bound on true C_high. Stop ordinary level tuning as primary route.

Executed exact Python:
```python
from fractions import Fraction as F
from collections import Counter
v=F(7,32);sig=F(1,10**7);e=F(1,10**5);t=F(499,3000);h=F(1,5);lo=F('.334');hi=F('.499');n=128
cap0=(5-v)/8
def old(nh,ul,uh):return min((1+ul-8*sig-8*e)/2-e,1-nh-5*e-8*sig-e,(2-15*sig-v-3*uh-7*e)/2-e,(2-15*sig-(3-4*v)*uh-(7+8*v)*e)/(2+2*v)-e,5*ul)
def top(nu):return min(cap0,1-nu)
def logs(x):
 assert x>=1
 r=(x-1)/(x+1);p=r;s=F(0)
 for j in range(16):s+=2*p/(2*j+1);p*=r*r
 return s,s+2*p/(33*(1-r*r))
dn=(hi-lo)/n;du=(h-t)/n;c=Counter();upper=0;Q=10**12
def ceil(x):return -((-x.numerator*Q)//x.denominator)
for i in range(n):
 nl=lo+i*dn;nh=nl+dn;I=logs(nh*(1-nl)/(nl*(1-nh)))[1]
 for j in range(n):
  ul=t+j*du;uh=ul+du;th=old(nh,ul,uh);T=top(nl)
  if th-uh<=2*uh+e:
   c['omitted']+=1
   if T<=3*ul:c['blocked_all']+=1
   elif top(nh)>3*uh:c['optimistic_all']+=1
   else:c['crossing']+=1
  if T<=3*ul:continue
  upper+=ceil(4*I*du*logs(T/ul-2)[1]/(ul*(T-ul)))
print(c,upper)
```

## 3. New preallocated two-mark upper tail interface
Consider compact source nu in [.4795,.480], unique least-mark r exponent u in [.1736,.174], theta=.519 and L=theta-u. This entire rectangle is excluded by relaxed ordinary lower sieve since 3*.1736=.5208>1-.4795=.5205. Fix source and mark cells before discrepancies. For Buchstab children with second mark s exponent v in [L/(16/5),u), both r,s are distinct and can be PREASSIGNED to group1. Capacities: A=nu-e, B=theta+2e-A=theta+3e-nu, group3 rough unit, then attach small-prime polynomial <=X^e to group3. Since u+v<=.348<.47949, both marks fit A with strict margin. This does not require initial full-square inequality u+2v<=theta for the two marked slots: after preallocation the remaining two capacities have product X^(theta+2e-u-v), and ordinary residual Rosser full squares at rho=theta-u-v ensure greedy insertion (if next slot does not fit either, product of residual capacities is smaller than its square). All later full squares follow from odd residual cubes in upper sieve. For upper bound of actual S_rs(s) sieve at cutoff w=min(v,rho/3); smaller cutoff is a pointwise upper comparison. On chosen v domain rho/v<=11/5, so w=rho/3 and F(3)=2e^gamma/3. This recovers exact ordinary upper coefficient 2 S(X)/(rho log X) after g(r)g(s), with arbitrary small fixed density error. No use of F(s) outside standard range or claim of stronger cutoff equality. In parent lower S_r(X^y0), y0=L/(16/5), preassign r only, then residual lower Rosser full squares at L: first square 2y0<L; even cube implies own and following square. Use signed vector sieve for small/rough alphabets as in 81e8f0a. The three factor gates at nu endpoints:
2nu+b2+2b3 in [.99855,.99905],
vartheta+nu+b1+5b2+2b3 in [1.37391,1.37541],
(1+2vartheta)nu+b1+(5-2vartheta)b2+(2+2vartheta)b3 in [1.34808875,1.34915125].
All strict at sigma=1e-7 and b1<=nu-e. Complete scale x~X, take small positive kappa and fixed endpoint reserves. Finite whole boxes with mesh refined below margins; exact tensor representation, remove modulus-slot collisions by reciprocal square tail and source boundary errors by fixed divisor moments as in previous reports. Source alpha=prime a satisfies auxiliary SW. Hence conditional on current-medium, both parent lower and ordinary child upper tail have constructive providers, INCLUDING children v>L/2 that failed initial marked square. This is a genuine new application interface, not a proof of medium theorem and not proof of a defect on the children.

## 4. Exact feedback gate beyond s=2
For actual central source and fixed r, define S_r(z) with r|m and no prime <z other than r; for z<=r exclusion of r irrelevant. Buchstab exact:
S_r(r)=S_r(X^y0)-sum_{X^y0<=s<r} S_rs(s), with s prime and s!=r.
Use common Q=X^theta and retain physical cutoff. Suppose a new same-source averaged upper-defect theorem on child v in [y0,L/2] supplies improvement J relative to ordinary upper coefficient 1/(L-v) (normalized A_+(s)=1 in 1<=s<=11/5). More precisely require aggregate weighted upper saving at least J log(11/5)/L in the normalized integral for each fixed small source/mark cell, not pointwise for individual s. The original Appendix-G seed J=2327/100000 is not imported: original source and switched product cost are different, and descendant full/selected squares must be rechecked. On the child interval y0<=v<=L/2, u+2v<=theta, u>=v, alpha=(1-u-v)/(theta-u-v)>=2; common Q retained. For tail L/2<v<u, ordinary upper from section 3 only, no seed required.
Parent lower coefficient log(11/5)/L; integrating child ordinary upper gives
int_y0^u dv/[v(L-v)] = [log(11/5)+log(u/(L-u))]/L.
Thus
C_rectangle/H_X >=4(1-2eta) int dnu/[nu(1-nu)] int du/[u L] [J log(11/5)-log(u/(L-u))] - arbitrarily small fixed density error - o(1).
This exact threshold identifies new sufficient signed arithmetic input. At J=.02327, worst u=.174 gives positive gap >.00095566; minimum required J over entire rectangle is <.022057937 (strictly require above worst threshold; not claim proved). This would give a real lower mass on a rectangle entirely outside ordinary positive f. Directed Fraction calculation:
```python
from fractions import Fraction as F
def logs(x):
 r=(x-1)/(x+1);p=r;s=F(0)
 for j in range(24):s+=2*p/(2*j+1);p*=r*r
 return s,s+2*p/(49*(1-r*r))
lo,hi=F('.4795'),F('.480');ul,uh=F('.1736'),F('.174');theta=F('.519');J=F('.02327')
margin=J*logs(F(11,5))[0]-logs(uh/(theta-2*uh))[1]
I=logs(hi*(1-lo)/(lo*(1-hi)))[0]
gain=4*I*(uh-ul)*margin/(uh*(theta-ul))
assert 3*ul>1-lo
assert margin>0 and gain>F('.00000002')
print(gain.numerator*10**15//gain.denominator)
```
Actual output floor 50967673 at 1e-15, i.e. 5.0967673e-8; safe conditional >4e-8 after density tolerance. Tiny proof-of-interface rather than R09 solution. Cannot add to old unrelated overlapping bounds. This rectangle is disjoint from old admitted ordinary certificate (indeed outside relaxed positive f), but no gain counted until medium AND same-source defect are proved. Do not call this an unconditional gain or assert the original Appendix G seed automatically applies. A new direct theorem would need lower child defect or same-source switched upper bound on reflected products, not just another ordinary sieve level.

## 5. Literature rejection and restart
Read unreviewed 2025-10-31 preprint "On Representations of Even Integers as a Sum of Two Semiprimes", https://www.preprints.org/manuscript/202510.2442, theorem 1 and proposition 1. It claims R(N) asymptotic to positive bounded-below multiple of N for smooth nonnegative bilinear weight, without required normalization; for bounded weights as allowed in statement, R(N)<=||W||inf² #semiprimes<=N = O(N loglog N/log N)=o(N), contradiction. Proposition 1 supplies no actual proof for claimed beyond-half maximal residue estimate. Do not import this as a fixed-N provider. This criticism is to the stated bounded-weight scope, not all possible logarithmically normalized variants.
Next target: same-source W2 upper defect on marked child, including actual positive switched cost with prime-product source and all descendant support. The tail beyond L/2 now has a conditional ordinary upper provider, so one can focus on actual signed defect rather than missing initial marked square. Full medium spectral kernel remains not independently accepted. R09 still needs 5.86, current ordinary joint 2.7868 conditional, no new numerical credit. DESIGN_INCOMPLETE.
