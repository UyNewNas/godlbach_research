# W15 — unique least-prime mark, vector-sieve lower coefficient and disjoint source certificate
2026-12-12. DESIGN_INCOMPLETE. Continues 1ab4b09c858c63add9a455d1c14b40b34dd09fa2 and 13bf4e946864031ec635f0c920790a00320178bd. Read W15/STATUS.md blob 50bfcbbeda60272e20d9289516ffdb7d0732dd94 and least-prime-feedback-and-marked-transfer.md, previous restricted-medium factorization reports. Original target every large even N=p+rq with r^2<=q unchanged. New results are CONDITIONAL on the audited but not accepted restricted-medium analytic estimate. No changes to sibling manuscript or shared STATUS.

## 1. Disjoint actual counting family
Take X=N even, fixed 0<eta<1/4, source ab and m=X-ab both in [eta X,(1-eta)X], source primes a,b with nu=log_X a in [.334,.499]. Then a<b<a² for sufficiently large X, unique source representation. This broadens prior restricted [.334,.444] band but stays within original bad source. Mark the unique least prime r=P^-(m), u=log_X r. Count cells u in [.1,t) and [t,.2], t=.499/3. Instead of counting all marks then dividing by six, use condition r|m and no other prime < X^u_h in a cell u in [u_l,u_h], with r itself excluded from the sieve alphabet. This is a subset of actual least-mark r, including allowed repeated r. m>=eta X ensures m>r, hence composite. A marked source in this subset belongs to exactly one least-prime cell and one source band; no squarefree restriction on m is needed. Boundary equality at fixed prime exponent endpoints is assigned to half-open cells; negligible endpoint contribution. The stronger cutoff X^u_h (rather than actual r) only decreases count, and permits fixed cutoff. All marks and sieve primes below X^.2 and both source primes above X^.334, so exact mean is source mass/phi(q) on primitive q; nonprimitive q cannot divide m. Omit marks dividing X, reciprocal mass O(log X/X^.1); uniform.

## 2. Valid lower coefficient: vector sieve, not product of signed lower weights
For small primes p<X^delta and rough primes X^delta<=p<X^u_h, excluding p|X or p=r, let indicators I_s,I_r. Pointwise choose lower/upper sieve polynomials L_s<=I_s<=U_s and L_r<=I_r<=U_r, U_s,U_r nonnegative. Then
L_s U_r + U_s L_r - U_s U_r <= I_s U_r + U_s I_r - U_s U_r
= I_s I_r - (U_s-I_s)(U_r-I_r) <= I_s I_r.
This avoids multiplying two possibly negative lower polynomials (invalid). Standard small-prime fundamental lemma with support X^e, e=1e-5, delta sufficiently small gives normalized upper/lower densities within arbitrary fixed epsilon of 1. Rough upper and lower Rosser weights at common residual physical level X^rho, rho=theta-u_h, give normalized densities bounded above F(s) and below f(s), s=rho/u_h. For the vector lower polynomial, the small normalized densities multiply the rough ones independently by the disjoint alphabets; the normalized main is >=f(s)-O(epsilon) for s in [2,4] using F(s) bounded there. For each admitted cell rho>2u_h+e, rho<=4u_l<=4u_h, hence f(s)=2 exp(gamma) log(s-1)/s. Finite family fixes all tolerances before X->infty. Do not multiply a negative lower polynomial by a positive upper polynomial and assert a lower bound without the correction term.
References: Tao linear sieve theorem and DDE https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/ ; Rosser cube supports at alternating parity as in frozen coefficient-appendix.tex 10f3e2efb2074a9b97148a5151956e1d450be13f and classical Iwaniec Rosser's sieve https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf= . Vector inequality above proved directly.

## 3. Exact factorization gates for both upper and lower rough Rosser terms
Use fixed source band [nu_l,nu_h] and mark cell [u_l,u_h]. Let vartheta=7/32, sigma=1e-7, e=1e-5. Choose
theta=min((1+u_l-8sigma-8e)/2-e, 1-nu_h-5e-8sigma-e,
 (2-15sigma-vartheta-3u_h-7e)/2-e,
 (2-15sigma-(3-4vartheta)u_h-(7+8vartheta)e)/(2+2vartheta)-e,
 5u_l).
rho=theta-u_h; discard cells rho<=2u_h+e. Order the selected mark first, then descending residual rough slots. The mark need not be the largest actual prime since cutoff u_h exceeds r, but all rough slots have exponent <=u_h. The mark and first residual slot satisfy full squares 2u_h<theta and 3u_h<theta. Upper weights impose cubes at odd residual ranks; lower weights impose cubes at even residual ranks. Any cube implies its own square and the next square by decreasing residual order. For lower first residual slot the explicit 3u_h<theta handles missing cube. Thus all full squares at theta hold, and selected-complement squares with first slot selected coincide with full squares on residual slots. This is stronger than checking only the initial mark and crucial for vector lower term.
Use endpoint covering theta_c=theta+2e, A=nu-e, C=theta_c-A-u_h. If C>=0 select mark as group2 (capacity exponent u_h), pack all residual slots greedily into capacities A,C using selected-complement squares. If C<0 pack all slots into A,theta_c-A, group3 rough unit. In this case selected mark can occur before a slightly larger residual slot; greedy proof needs only full-square conditions in this order, not globally decreasing order. Append small factor <=X^e to group3. Actual group exponents satisfy
 b1<=nu-e,
 2nu+b2+2b3<=max(2theta-u_l+8e,nu+theta+5e),
 vartheta+nu+b1+5b2+2b3<=vartheta+2theta+3u_h+7e,
 (1+2vartheta)nu+b1+(5-2vartheta)b2+(2+2vartheta)b3<=(2+2vartheta)theta+(3-4vartheta)u_h+(7+8vartheta)e.
Both cases proven by substitution as in 5671f87. For C<0 use nu>theta_c+e-u_h. Small factor attachment works for each of the three signed vector terms. Strict caps below all medium thresholds by construction. Fixed exponent boxes refined to polylog mesh, all upper-endpoint reserves preserved, no adaptive decision based on discrepancy. Tensor normalize each residual prime-label multiplicity by factorial; mark has its own label/multiplicity. Excluding marked r from residual alphabet is exactly global collision exclusion; allow repeated rough primes in tensor expansion only, absolute total error O(X^(1-delta+o(1))+X^(theta+e+o(1))) as previous reports. Here collision refers to modulus slots, not m. Exact principal also controlled; source products distinct and central so divisor at zero never used. Nonprimitive moduli omitted separately in group sequences. Source cell/product wall and affine Rosser boundaries handled by polylog mesh and fixed divisor moments as in 13bf4e9. All conditional on current-medium (direct prime alpha auxiliary SW already checked), no general rough Mobius needed.

## 4. Density and directed certificate
Uniform primitive local g(p)=1/(p-1) at p not dividing even X; p|X omitted. For singular series S(X)=2 prod_{p>2}(1-1/(p-1)^2) prod_{p|X,p>2}(p-1)/(p-2), product V(X^u_h)=(e^-gamma S(X)+o(S(X)))/(u_h log X), uniformly since prime divisors of X above cutoff have reciprocal total O(log X/X^u_h). Excluding r changes by 1+O(X^-.1); g(r)=1/(r-1) and harmonic prime sums have standard du/u mass. Source mass (1-2eta) X/log X * I, I=int_{nu_l}^{nu_h}dnu/[nu(1-nu)], from PNT and reciprocal prime partial summation. With H_X=S(X)X/(2log²X), coefficient for each cell >=4(1-2eta) I du log(rho/u_h-1)/(u_h rho)-o(1), using 1/u>=1/u_h on mark cell. This is a lower bound, not a model of high mass. Density tolerances chosen inside final strict reserve for fixed eta. Use 128 source bands and 128 mark cells separately in low and high range. Actual Python Fraction execution produced:
low: 2.615786743130, 16384 admitted, 0 omitted; max gate values .9999892,.9999792,1.8835343041666666,1.7742601415364583.
high: .171122839148, 11035 admitted, 5349 omitted; max gates .9999892,.9999792,1.9999785,1.8714711829427084.
All exact floor sums at 1e-12. Floating printed gate values are diagnostics, actual gate assertions rational. Safe C_low>=2.6157(1-2eta)H_X-o(H_X), C_high>=.1711(1-2eta)H_X-o(H_X), joint >=2.7868(1-2eta)H_X-o(H_X) CONDITIONAL. Earlier .0286 restricted overlap superseded as standalone high lower bound, not summed; new source coverage wider and counting differs. Earlier .00045 independent Maynard seed also not added because source overlaps. Prior 2.7538/.2615 candidate Lichtman marked transfer would be stronger if accepted and remains independent.
Actual exact executed script (Python standard library):
```python
from fractions import Fraction as F
T=F(499,1000); t=T/3; beta=F(1,10); h=F(1,5); e=F(1,100000); sig=F(1,10000000); v=F(7,32); Q=10**12
N=128; M=128
lo=F('.334'); hi=F('.499'); dn=(hi-lo)/N
def floor(x): return x.numerator*Q//x.denominator
def loglo(x):
    assert x>=1
    r=(x-1)/(x+1); p=r;s=F(0)
    for j in range(16): s+=2*p/(2*j+1);p*=r*r
    return s
def cap(nh,ul,uh):
    return min((1+ul-8*sig-8*e)/2-e,1-nh-5*e-8*sig-e,(2-15*sig-v-3*uh-7*e)/2-e,(2-15*sig-(3-4*v)*uh-(7+8*v)*e)/(2+2*v)-e,5*ul)
def integrate(a,b):
    du=(b-a)/M; total=0; admitted=0; omitted=0; maxg=[F(0)]*4
    for i in range(N):
        nl=lo+i*dn;nh=nl+dn
        I=loglo(nh*(1-nl)/(nl*(1-nh)))
        for j in range(M):
            ul=a+j*du;uh=ul+du;th=cap(nh,ul,uh)
            rho=th-uh
            if rho<=2*uh+e: omitted+=1;continue
            assert rho<=4*ul
            g=[nh+th+5*e,2*th-ul+8*e,v+2*th+3*uh+7*e,(2+2*v)*th+(3-4*v)*uh+(7+8*v)*e]
            assert g[0]<1-8*sig and g[1]<1-8*sig and g[2]<2-15*sig and g[3]<2-15*sig
            val=4*I*du*loglo(rho/uh-1)/(uh*rho)
            total+=floor(val); admitted+=1
            maxg=[max(x,y) for x,y in zip(maxg,g)]
    return total,admitted,omitted,[float(g) for g in maxg]
for a,b in [(beta,t),(t,h)]:print(integrate(a,b),flush=True)
```

## 5. R09 budget and stop signal
R09 target 5.86 H_X. Even IF current-medium supplier and vector application are accepted, joint lower 2.7868 at eta->0 leaves 3.0732 H_X short of R09. The older .325739 gap is a comparison against high mass 3.293155 that was explicitly model-only (low seed 2.241106); it is not an independently proved remaining deficit. Do not subtract .1711 or .0286 from .325739. Under historical Chen lower 1.9728 and parent upper 7.798, this certificate yields illustrative budget 1.9728-7.798+2.7868=-3.0384, not positivity. Same-source least mark avoids cross-region double count exactly; cannot add to old source-overlapping bounds. No new unconditional credit. Next: on cells with rho<=2u_h, ordinary lower f=0; seek genuine parity-sensitive linked estimates or multi-mark Buchstab switching, not just smaller mesh. Even on admitted cells need new actual density gains. Medium spectral end-to-end still unaccepted; no Lean. DESIGN_INCOMPLETE.
