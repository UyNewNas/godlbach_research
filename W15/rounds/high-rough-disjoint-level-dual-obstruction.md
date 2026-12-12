# W15 — disjoint high-rough family: dual level ceiling and new signed-overlap gate
2026-12-12. Parent STATUS blob 106ece29b4c5f9fb7947789944f7dab7f036bbbc, commit a11fd03bfac7dcc7c6cf0e6876fb333a7598928f. Locked target unchanged: every sufficiently large even N=p+rq, p,q primes, r=1 or prime, r²<=q. DESIGN_INCOMPLETE. Read current W15 STATUS, previous restricted-source-medium-0555-overlap.md, and the frozen sibling current-medium ranges (argument.tex blob 90234d94460f1d7d59982635d7bf54c9b19250da, commit 3ffa2d159c9974e2ca6d5f930c0f2c16baa0135e). Do not count any new conditional gain as unconditional. Historical R09 and other routes unchanged.

## 1. Exact dual obstruction for the entire current-medium exponent region
Let x=UV~N, moving residue a=N. Write n=log_x U, b1,b2,b3=log_x Q_i, theta=b1+b2+b3, vartheta=7/32. The first three current-medium gates imply
 b1-n < -sigma,
 2n+b2+2b3 < 1-8sigma,
 n+b1+5b2+2b3 < 2-15sigma-vartheta log_x |a|.
Take respectively 7,3,1 times these strict inequalities. The left side is identically 8 theta: n cancels and each modulus exponent has coefficient 8. Hence
 theta < (5-vartheta log_x |a|-46sigma)/8
       = 153/256-(23/4)sigma+O(1/log x).
Thus asymptotic ceiling theta<=153/256=.59765625<.6 for moving residue comparable to x. This is a linear-programming dual certificate, valid for ANY allocation of the three modulus group lengths satisfying these hypotheses, not just the previous greedy packing template. The fourth gate cannot improve this ceiling upwards. It is NOT an impossibility theorem for other analytic estimates, a sharper spectral kernel, nonstandard weights or W15 itself. A numerical scipy.linprog over the four gates (sigma=1e-7, n,b_i>=0, ignoring further source/support restrictions) attained .597655675 on the relaxed non-strict boundary, matching the dual expression. Proof independent of numerical LP.

## 2. Disjoint target and exact ordinary Buchstab obstruction
Let X=N, m=X-ab in [eta X,(1-eta)X], a<b<a² primes. Define C_{>.2} as true composite m with P^-(m)>X^.2 (assign endpoints consistently; prior t<r<=.2 marks excluded). Disjoint from the prior .0207 certificate's actual high composites containing a mark <=X^.2. For any proper prime mark r=X^u, u>.2, remaining sieve level exponent R=theta-u. To get positive ordinary lower linear sieve after cutoff X^b, b=.2, require R/b>2, i.e. theta>u+2b>.6. The preceding dual ceiling blocks this for all current-medium factorizations.

Stronger exact standard-envelope check: define L_R(h)=f(R/h)/(2e^gamma h), U_R(v)=F((R-v)/v)/(2e^gamma v²) (R>v). By (s f(s))'=F(s-1) for s>=2 and f=0 for s<=2, for h<b<=R/2 the exact identity L_R(h)-int_h^b U_R(v) dv=L_R(b) holds. If b>R/2, subtracting only until min(b,R/2) already exhausts L_R(h); further nonnegative upper costs cannot help. For h>=R/2 the parent lower is zero. If R<=b, the stated direct residual sieve does not support the full cutoff; same zero-credit obstruction. In particular using an arbitrarily small starting cutoff and ordered least-old-mark Buchstab subtraction with the same ordinary level cannot get positive lower credit for high roughness. An unordered all-old-mark subtraction has standard envelope >= ordered least-mark envelope on this interval: (sF(s)) is nondecreasing for s>=1, since derivative f(s-1)>=0. Thus its kernel F((R-v)/h)/(2e^gamma h v) >= U_R(v) for h<=v<R/2. Raising the lower or upper distribution level improves its corresponding standard envelope (f increasing, F decreasing). Even allowing different levels both bounded by the ceiling cannot improve on taking both at the ceiling, so cannot give positive credit in this specific certificate architecture. Does not cover higher-order Bonferroni, switching to genuinely different arithmetic suppliers, parity-sensitive information or improved density functions. This avoids another routine scan of h, theta or mark windows. For reference standard linear sieve and Maynard moving residue distribution literature: https://arxiv.org/abs/2006.08250 ; https://arxiv.org/abs/2006.07088 latter prime input not direct for the two-prime source or moving residue. No external theorem supplies .67 here.

## 3. A new conditional enhanced first moment on a disjoint source
Take source exponent n in [.334,.444], mark u in [.201,.22], initial cutoff h=.12, final b=.2. A counts true marked pairs with P^-(m)>=X^h and r|m; O counts those pairs with an extra distinct old mark ell|m of exponent v in [h,b], including multiplicity. Then for each m the per-mark contribution 1-K_old<=1_(K_old=0). If no old mark and all primes >=X^h, then P^-(m)>X^.2 (boundary assigned as above); m composite because r<<m, and there can be at most four distinct marked primes (5*.201>1). Therefore C_{>.2}>= (A-O)/4, with NO double count against earlier low-mark family.

For A alone, propose .555 LOWER sieve with small/rough split. Previous W15 .555 construction was upper O on DIFFERENT marks; do not assume the product of lower weights is a valid lower sieve. Use vector-sieve pointwise inequality, for disjoint alphabets and upper polynomials U_s,U_r>= indicators I_s,I_r>= lower polynomials L_s,L_r, U_s,U_r>=0:
 L_s U_r+U_s L_r-U_s U_r <= I_s U_r+U_s I_r-U_s U_r <= I_s I_r.
First inequality uses nonnegative U's and second difference is (U_s-I_s)(U_r-I_r)>=0. The principal term is U_s^main L_r^main-(U_s^main-L_s^main) U_r^main. By small beta-sieve fundamental lemma with e/delta fixed large, U_s^main>=V_s and U_s^main-L_s^main<=2eps_s V_s; rough lower f(s) uniformly positive on s in [(.555-.22)/.12,(.555-.201)/.12] subset (2,4), upper F bounded, so obtain lower relative tolerance as small as desired by fixing eps_s before X->infty. Every one of the three signed products has the same support budget and disjoint alphabets. This is a genuine pointwise construction.

For A mark u, upper/lower rough Rosser support has all full squares at total .555: 2u<=.44, u+2h<=.46; subsequent odd/even slots follow from previous odd-cube (upper) or even-cube (lower) condition and decreasing labels. Reserve largest mark in group2 if C=.555+2e-(n-e)-u>=0 and pack remaining slots into group1/group3; otherwise two-bin full-square packing as in prior .555 report. Append small divisor to group3. Previous universal inequalities with max mark .22 and min .201 give:
 b1<=n-e,
 2n+b2+2b3<=max(2*.555-.201+8e,.444+.555+5e),
 vartheta+n+b1+5b2+2b3<=vartheta+2*.555+3*.22+7e,
 (1+2vartheta)n+b1+(5-2vartheta)b2+(2+2vartheta)b3<=(2+2vartheta)*.555+(3-4vartheta)*.22+(7+8vartheta)e.
For e=1e-5,sigma=1e-7 all strict against current-medium gates. Whole atom and actual prime source gluing from previous reports apply. Conditional .555 A supplier now has explicit lower coefficient realization, not a newly accepted analytic distribution result. IMPORTANT: for O with extra mark v up to .2, full-square u+2v<=.555 may FAIL; do not transfer old O coefficient packing automatically to this new family. Both a uniform .555 O envelope and stronger .67 O envelope below are specified conditional targets, not existing suppliers.

## 4. Quantitative new O gate and numerical exact checks
Let A0=int_.201^.22 log((.555-u)/h-1)/(u(.555-u)) du. For an independent enhanced upper level theta_O=.67, O0=int_.201^.22 int_h^b du dv/[u v(.67-u-v)]. The upper-sieve s lies in [2.0833,2.90834], so F(s)=2e^gamma/s is valid throughout (using .1 cutoff instead would invalidate it on part of region; h=.12 chosen explicitly). Lower s in (2,4). Source I=int_.334^.444 dn/[n(1-n)], H_X=S(X)X/(2log²X). Same exact density normalization as prior W15 gives C_{>.2}>= (1-2eta) I [A0-O0] H_X-o(H_X) (4 cancels by multiplicity). Actual executed Python Fraction 256x256 grid, 24-term positive atanh logarithm with geometric tail, outward 1e14 rounding:
 A0>=16413381143995/1e14,
 O0(.67)<=15349198424321/1e14.
I exact rational lower from log(.444*(1-.334)/(.334*(1-.444))). Allow relative tolerance eps=.0004 BOTH signs, gives I[(1-eps) A0-(1+eps)O0]>=.00489152620727>.0048. Even eps=.001 gives .00480286955264. Thus a hypothetical true .67 upper O supplier gives a small but genuinely disjoint conditional lower .0048(1-2eta) H_X. Not possible from unchanged current-medium by dual ceiling; not the preferred route by merely increasing level.

Alternatively define nominal .555 O0 kernel on same marks (s range (1,3), formula valid as numerical envelope; actual supplier not established). Actual executed exact same-grid bounds A0 in [.16413381143995,.16424315474815], O0(.555) in [.24892451770299,.25004271047298]. Thus for this certificate the relative reduction rho in O necessary for nominal positive gap lies between .34018892046 and .34357689881 (without tolerance). A true upper bound <=.65 times the nominal .555 kernel mass, independently established on this new arithmetic source, would give I[(1-.0004)A0-(1+.0004)*.65 O0]>=.00068635640037, safely .00068. At 36%,37%,40% reductions, certified coefficients .00185003274039,.00301370908041,.00650473810046 (rounded display). This is an explicit signed-overlap improvement gate, not a claim that real overlap is reduced. The proposed .67 level alternative and relative reduction are different certifications of SAME configurations, do not sum. No new unconditional gain. Numerical code:
```python
from fractions import Fraction as F
Q=10**14;n=256;lo=F('.201');hi=F('.22');h=F('.12');b=F('.2');ta=F('.555')
def logs(x):
 t=(x-1)/(x+1);p=t;s=F(0)
 for j in range(24):s+=2*p/(2*j+1);p*=t*t
 return s,s+2*p/(49*(1-t*t))
def fl(x):return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
du=(hi-lo)/n;dv=(b-h)/n
I=logs(F('.444')*(1-F('.334'))/(F('.334')*(1-F('.444'))))[0]
for to in [F('.555'),F('.67')]:
 Alo=Ahi=Olo=Ohi=0
 for i in range(n):
  ul=lo+i*du;ur=ul+du
  Alo+=fl(du*logs((ta-ur-h)/h)[0]/(ur*(ta-ur)))
  Ahi+=ce(du*logs((ta-ul-h)/h)[1]/(ul*(ta-ul)))
  for j in range(n):
   vl=h+j*dv;vr=vl+dv
   Olo+=fl(du*dv/(ur*vr*(to-ul-vl)))
   Ohi+=ce(du*dv/(ul*vl*(to-ur-vr)))
 print(Alo,Ahi,Olo,Ohi)
 eps=F(1,2500)
 fac=F('.65') if to==F('.555') else F(1)
 gain=I*((1-eps)*F(Alo,Q)-(1+eps)*fac*F(Ohi,Q))
 assert gain>(F('.00068') if to==F('.555') else F('.0048'))
```
The equivalent two scripts were actually executed, output values above. The combined listing is for reproducibility (not a claim of another run).

## 5. Restart
Stop ordinary same-level lower/overlap reoptimization for P^->X^.2 under current-medium; dual ceiling and exact Buchstab equality explain it. New disjoint research gate: actual 35% overlap reduction relative to specified .555 reference envelope (or a genuinely different switched lower bound for high composite counts). Seek factor-product-sensitive signed correlation, not generic marginal dispersion or merely larger exponent within same gates. Preserve original R09 target and previous .0207 conditional branch, no double counting. Full current-medium integrated external review still open. No Lean, no sibling edits, no unconditional numeric positivity. DESIGN_INCOMPLETE.
