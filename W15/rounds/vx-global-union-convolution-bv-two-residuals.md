# W15 — V_X global four/five-prime criterion: convolution-BV reduction to two residuals
2026-12-12. Parent STATUS blob 95a130ebd937ffc2759b5fe26fd13409ae47c2a1, commit 1cb5eca3ef5d048a9864b08d424099fb4773a689. DESIGN_INCOMPLETE. User explicitly changes primary W15 target to V_X >= (1.929-o(1)) H_X with V_X counting both uv+ab and uv+abc at central J=[X/4,3X/4], u>=X^.18, u<v, a>=X^.17, a<b<a² in rank2, a<b<c in rank3, all prime. H_X=S(X)X/(2log²X). Their stated bridge D_.5>=V_X-(1.92827+o(1))H_X is an input pending independent audit, not a proved theorem of this report: local E: drive W15-proof-attempt-20261212.md and w15_1212_check.py were not found in accessible file search; only the user's explicit summary is available. Do not claim verification of their Lichtman/Wu applications or latest papers. Global target unchanged, every sufficiently large even X. This report works on a large subfamily of the new V_X, NOT the old .0207 narrow overlap route; don't add incompatible prior lower bounds.

## 1. Independent major coefficient check
Put I_u=integral_.18^.5 du/[u(1-u)]=log(.82/.18); I_2=integral_(1/3)^.5 da/[a(1-a)]=log2; I_3=integral_.17^(1/3) log((1-2a)/a)/[a(1-a)] da. In rank3, fix smallest exponent a and integrate middle b in [a,(1-a)/2], largest exponent 1-a-b, with integrand 1/[a b(1-a-b)]. Ordered variables ensure no factorial multiplicity. Central product endpoints move exponent walls by O(1/log X), so these are limiting continuous constants. PNT supplies one-sequence densities; the fixed-target convolution major term has coefficient I_u I_2+I_u I_3 under H_X. Actual scipy quad: I_u=1.5163474893680884, I_2=.6931471805599453, I_3=.65102842228477, V4 major=1.051051987004642, V5 major=.9871853136387786, total=2.038237300643421. This confirms user's numerical scale, not their pointwise lower or entire bridge.

## 2. Whole-product distribution rather than fixed-short-prime BV
Use classical generalized BV (Motohashi convolution theorem, e.g. https://link.springer.com/article/10.1007/s40993-017-0089-3 Lemma 3.1 and Theorem 3.2; also https://link.springer.com/article/10.1186/s40687-014-0012-7 Theorem 14). Actual opened Theorem 3.2 for restricted prime-product sequences; use strict power margins rather than an enhanced level. On rectangular dyadic supports, ordinary prime SW including auxiliary coprimality gives the needed hypothesis, and grouping a short product with the remaining prime preserves bounded multiplicity. The product interval J is an endpoint restriction. For max endpoints in J, either use standard maximal convolution BV or split J into polylog mesh: errors for moving endpoints dominated by interval length/q+1, sum q<=X^.4992 and divisor weights. Choose mesh and input log precision large. For ordered triple of primes >=X^.17, take 1/6 of the threefold convolution, correcting repeated prime tuples. Absolute repeated-factor discrepancy summed over q<=X^.4992 is O(X^.83 log^C X + X^.9992 log^C X): for reduced residue classes p²|m implies p coprime q and count <=X/(qp²)+1, p<=sqrt X. Principal correction analogous. Thus no use of an unproved >1/2 estimate. Divisor-weighted BV via Cauchy applied to unweighted max errors and trivial progression/reciprocal-totient estimate; fixed powers of tau summed harmonically give polylogs. All actual sequence indicators bounded, or fixed multiplicity in intermediate convolutions.

## 3. Selected family and rank partition
Set epsilon=.001, cutoff D=floor(X^.0002), J=[X/4,3X/4]. Short prime u ranges X^.18<=u<=X^.499, gcd(u,X)=1; long v=(X-m)/u lies in J/u, necessarily v>u for large X. Denote true A(n)=count of these u times prime v=n/u on n in J.
B2(m) counts short prime a with X^(1/3)<=a<=X^.499, gcd(a,X)=1, times prime b=m/a on J. For large X b>a; also b<=.75X/a<a² so this is an actual subfamily of user's B2. B3(m) counts all distinct ordered prime triples a<b<c, a>=X^.17, abc=m in J. Divide B3 into T (short product s=ab<=X^.499, gcd(s,X)=1) and balanced B (s>X^.499, plus any omitted s sharing X). For clarity remove from B3 all prime factors dividing X at start, also optionally from A,B2 true prime sequences; such deletions cost O(X^.83) true tuples since finitely many p>=X^.17 divide X and unique ordered factorizations. In mixed terms allow long prime factors dividing X if preferred; they do not affect actual primitive progressions except a negligible coprime-mean correction, and the proof below uses the convention: short factors coprime X, B3 restrict all factors coprime X, true A/B2 long prime factors unrestricted. For T long prime c may be left unrestricted at O(X^.83) actual and weighted discrepancy cost (alternatively keep it coprime X in BV and count it as an explicit correction to surrogate). To avoid asymmetric long-variable predicates, use B3 with only its short product coprime X; all-prime convolution minus those sharing a short prime with X can be controlled by trivial weighted AP counts or exact finite prime-factor decomposition; simpler use unrestricted B3, define T by short product coprime X, and B=B3-T. B is nonnegative, and B3/T both satisfy classical BV (T is short-product bounded coefficient convolved with prime). This last convention is the one used here. B4/B5 are disjoint true sequences; no double counting. Let V_sel=sum_{m in J} A(X-m)(B2(m)+B3(m)), so V_X>=V_sel. V_core uses B2+T, V_bal uses B.

For T, s is a uniquely factored product of two distinct primes each >=X^.17; their exponents sum <=.499, hence each <=.329; c=m/s>=.25X^.501 and is automatically larger. Thus T really is a convolution of short-product indicator and prime, with only a central interval and independent supports. No arbitrary curved coupling needed. B3-T has the same BV range by subtraction. Every prime in true sequences >=X^.17 >>D, and every short-product s<=X^.499. Prime factors dividing X in short supports removed at negligible harmonic cost.

## 4. Global one-sided surrogate: ALL of selected V2 and V3
Define P_D(t)=sum_{d|t,d<=D} mu(d)log(t/d)/log t and E_D(t)=1_prime(t)-P_D(t), for t in long ranges >D. E_D=0 on primes. Let P_A(n)=sum_{u in short A,u|n}P_D(n/u) on J. Exact
 V_sel = sum_m P_A(X-m)(B2+B3)(m) + sum_{m,u:u|(X-m)} E_D((X-m)/u)(B2+B3)(m).
For each u,d expand P_D into progression m≡X mod ud. Since u>X^.18>D, modulus factorization unique, ud<=X^.4992, within ordinary convolution BV at SCALE X (not X/u). For (d,X)>1 actual prime-product sequence has no terms in this class since any prime divisor of d is <=D and no such factors occur. Weight log((X-m)/(ud))/log((X-m)/u) has bounded supremum and total variation on J. Replace by exact coprime mean via weighted BV with arbitrary logarithmic savings. In the principal mean, d cannot share factors with B2/B3, and the u exclusion changes the mean by O(X/u) unweighted; sum over u,d with reciprocal phi gives O(X^.82 log^C X). This is o(H_X) (fixed lower exponent for u). For all short prime u coprime X, phi(ud)=phi(u)phi(d). Apply uniform harmonic identity from preceding double-Mobius report (rederive by Euler quotient): sum_{d<=D,(d,X)=1} mu(d)log(t/d)/phi(d)=S(X)+O_A(log^-A X). The quotient to 1/zeta(1+z) has local coefficients p^-j at p|X, -p^-j/(p-1) otherwise. Its absolute fractional moment of any sufficiently small fixed positive order is X^o(1) uniformly, and classical zeta zero-free estimate gives sum mu(m)/m=o(log^-A) and logarithm-weighted sum=1+o(log^-A). Splitting divisor convolution at sqrt D proves identity without RH. Uniform in polynomially sized t. Replace phi(u) by u at negligible cost. PNT/partial summation in the actual B2/B3 sequences (ordered-factor integrals, central interval length X/2) and harmonic sum over u yields
 sum P_A(B2+B3) = C_sel H_X+o(H_X),
 C_sel=I_U(I_A+I_3), I_U=log(.499*.82/(.501*.18)), I_A=log(2*.499/.501).
This evaluates only the truncated mixed term; NOT the true V_sel. The improvement over the previous narrow double-Mobius route is that averaging moduli over the entire opposite prime-product sequence removes the length restriction 2 short exponent + opposite short exponent<1.

## 5. Two-sided elimination on large core
On B_core=B2+T define P_B(m)=sum_{s|m,s in actual short B2 or T}P_D(m/s), where s prime in B2 or product of two distinct primes in T. Keep each family separate in linear identities (s different ranks, supports independent). For <A,P_B> expand modulus sd, <=X^.4992; now classical BV for A on full scale X. Multiplicity of (s,d) per modulus is unique (all prime factors of s >=X^.17, d<=D), or bounded by fixed divisor powers; no loss. Same bounded weight variation. If gcd(s,X)=1 and gcd(d,X)>1 actual A is zero. Principal removal of prime factors of s costs O(X^.83 log^C) after summation, using at most two prime factors and counts <=X/p. Harmonic identity and PNT give the same main as <P_A,B_core>.
For <P_A,P_B>, with n=X-m, congruences ud|n and se|(X-n) where d,e<=D, no common prime of u,s may divide X because both short factors coprime X. If gcd(u,s)>1 there is no solution. In remaining case gcd(ud,se)=gcd(d,e)=g, congruence compatible iff g|X, with density g/(usde). We must keep gcd(d,e)|X, not impose (de,X)=1. Partial summation over n in J costs O(1) per u,s,d,e (weights bounded variation). Total lattice error O(X^(.499+.499+.0002+.0002))=O(X^.9984)=o(H_X). Restore coprime u,s in main only: error negligible since any shared p=u>=X^.18, harmonic sum over such pairs bounded by O(X^-.18 log^C X), and all divisor harmonic/log moments polylog. Apply prior exact double Euler identity:
 sum_{d,e<=D}mu(d)mu(e)gcd(d,e)/(de)*1_{gcd(d,e)|X} log(t/d)log(w/e)=S(X)+O_A(log^-A X).
For completeness local bivariate factor is 1-p^(-1-z)-p^(-1-w)+1_{p|X}p^(-1-z-w), divided by (1-p^(-1-z))(1-p^(-1-w)). Quotient coefficients supported on (0,0) and i,j>=1; latter (1_{p|X}/p-1/p²)p^(-(i+j-2)). Absolute fractional moments X^o(1); use two copies of ordinary harmonic Möbius logarithmic cancellation, as above. This gives same main as both mixed terms, not S². Hence
 V_core=C_core H_X+R_core+o(H_X),
 R_core=sum E_D(v)E_D(w) on true short factors u,s and uv+sw=X, both long integers v,w composite, central J,
 C_core=I_U(I_A+I_T),
 I_T=integral_.17^(.499/2) log((.499-a)(1-2a)/(.501 a))/[a(1-a)] da.
In T, a,b exponents satisfy a>=.17, a<=b, a+b<=.499; c exponent=1-a-b. Integrate b from a to .499-a, giving the stated kernel. Distinctness loss at equality lower-dimensional, harmless. Same explicit E_D on both sides, no sign conclusion. Counts are positive integers before replacing by surrogates. Complement B_bal has
 V_bal=C_bal H_X+R_bal+o(H_X), C_bal=I_U(I_3-I_T),
 R_bal=sum_{m,u:u|(X-m)} B(m) E_D((X-m)/u).
This branch keeps all three prime factors of m genuine, long v composite on residual support. No need for the previous .555 medium. Every selected tuple assigned once. Both residuals fixed X. It is not claimed either residual has required sign.

## 6. Actual directed numerical certificate and revised gate
Executed container Python Fraction code (4096 cells for each of I3,I_T; 24 terms for positive atanh log, geometric upper remainder; round outwards at 1e14):
```python
from fractions import Fraction as F
Q=10**14; n=4096
def logs(x):
 assert x>=1
 r=(x-1)/(x+1);p=r;s=F(0)
 for j in range(24):s+=2*p/(2*j+1);p*=r*r
 return s,s+2*p/(49*(1-r*r))
def fl(x):return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
def integral(lo,hi,kind):
 step=(hi-lo)/n;L=U=0
 for i in range(n):
  a=lo+i*step;b=a+step
  fun=lambda t:(1-2*t)/t if kind==0 else (F('.499')-t)*(1-2*t)/(t*F('.501'))
  L+=fl(step*logs(fun(b))[0]/(b*(1-b))); U+=ce(step*logs(fun(a))[1]/(a*(1-a)))
 return F(L,Q),F(U,Q)
U=logs(F('.499')*F('.82')/(F('.501')*F('.18')));A=logs(2*F('.499')/F('.501'));C=integral(F('.17'),F(1,3),0);T=integral(F('.17'),F('.499')/2,1)
for name,l,h in [('V4',U[0]*A[0],U[1]*A[1]),('V5',U[0]*C[0],U[1]*C[1]),('one_side',U[0]*(A[0]+C[0]),U[1]*(A[1]+C[1])),('core',U[0]*(A[0]+T[0]),U[1]*(A[1]+T[1])),('balanced',U[0]*(C[0]-T[1]),U[1]*(C[1]-T[0]))]:
 print(name,fl(l),ce(h),float(l),float(h))
assert U[0]*(A[0]+C[0])>F('2.026')
assert U[0]*(A[0]+T[0])>F('1.401')
```
The integrands decrease on these intervals: log arguments decrease, a(1-a) increases. Actual output integer endpoints in units 1e-14:
V4 104222999657013 104222999658396;
V5 98429133516718 98487108488204;
one_side 202652133173732 202710108146599;
core 140130264507223 140149734157735;
balanced 62502399017855 62579843637518.
So C_sel>=2.02652133173732, C_core>=1.40130264507223, C_bal>=.62502399017855. These are continuous major constants evaluated rigorously, not true lower counts. The selected family's expected coefficient retains ~99.44% of original 2.0382373, core ~68.76% of original. New sufficient fixed-target gate:
 R_core+R_bal >= -.097 H_X+o(H_X)
 implies V_X>=1.92952133173732 H_X+o(H_X), hence user's 1.929 criterion with strict reserve. Optional sufficient split R_core>=-.067 H_X and R_bal>=-.030 H_X (plus o(H_X)); arbitrary budget choice, not optimal or necessary. The residuals may be correlated and only joint lower needed. If user's bridge holds as stated, D_.5 positive. This does NOT certify bridge or prove either residual. Alternative direct one-side residual on all selected V has same exact main and same joint budget. Do not add old narrow-window gains.

## 7. Next actual analytic target and stop signal
Balanced triples have ab>X^.499; any choice of one prime as long variable leaves a product of the other two >=ab, so the above individual modulus CRT/BV method cannot use the shorter-product gate on all balanced configurations. More precisely, interior ab>=X^(.5+delta) for fixed delta>0 cannot meet classical half-level with any such choice. Not an impossibility for convolution methods, weighted sieve or different switching. Need exploit true balanced three-variable structure (e.g. replace two long variables by a structured bilinear coefficient while keeping its factorization, not by arbitrary rough numbers). In core residual, both long variables composite and signs of E not fixed, so one-sided small divisor support cannot ensure compensation. Focus on actual signed residual and the balanced rank-three structure; no more old local .555 parameter scans. No Lean, no edits to frozen sibling, no new unconditional positive lower for V_X. DESIGN_INCOMPLETE.
