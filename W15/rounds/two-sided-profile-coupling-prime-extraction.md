# W15 — bounded two-sided factor-profile coupling obstruction and prime-extraction gate
Date 2026-12-12. Parent STATUS commit d8fd398c1041dfe502cedaaa9d451ce2cf267547. DESIGN_INCOMPLETE. Locked target every sufficiently large even N=p+rq, p,q primes, r=1 or prime, r^2<=q. New exact continuum profile-model counterexample to an inference from one-sided shape/other-side parity data. NOT a counterexample on actual integers, not a theorem of nonexistence of a sieve proof, not an improvement of the original .30 tail or of the .0092 candidate.

## 1. Prime-extraction audit
Prior integer Liouville route has source m in central I, n=N-m, source rough cutoff zeta=2/13 and partner rough cutoff w=X^delta chosen sufficiently small for the fixed finite analytic tolerance. A negative Liouville sign on n does not imply n prime. A sufficient direct extraction cutoff is P^-(n)>X^(1/3+e), as then Omega(n)<=2 and negative sign implies prime. Ordinary dimension-one lower sieve for that partner cutoff needs level exponent >2(1/3+e), already beyond .5 before the m sieve. In a product of two ordinary lower-sieve brackets with m cutoff X^zeta, the two positive lower regimes would demand sum of support exponents >2(zeta+1/3)=38/39. These are limitations of that particular direct product-sieve approach, not necessary conditions for all possible switching or double sieve methods. Do not use the .00698 shape gap as a final prime-extraction budget.

## 2. Natural one-variable factor-profile measures
For fixed h in (0,1/2), define finite measure mu_h on unordered prime-exponent lists t=(t1,...,tk) with ti>=h and sum ti=1. Rank-one atom (1) has mass 1. On rank k>=2, use symmetric simplex measure dt1...dt_(k-1)/(k! prod ti), interpreted on ordered-coordinate space then pushed forward by sorting. This is the standard leading factor shape measure for squarefree h-rough integers in a fixed central interval, in units interval length/log X, by PNT fixing all but largest prime. Its rank masses g_k(h); g2=log((1-h)/h) and g3=int_(2h)^(1-h) log((s-h)/h) ds/s. Repeated primes cost O(X^(1-h+o(1))) and do not affect one-variable asymptotic. Total mu_h mass is (1/h)omega(1/h) (standard fixed-u Buchstab asymptotic). Parity sign of rank k is (-1)^k. For each h and sign s define probability mu_h^s by restricting to this sign and normalizing. Use h=zeta=2/13 for m, h=delta<=1/10000 for n. These are measures on abstract profiles, not any asserted two-variable arithmetic asymptotic.
Define P={rank one}; G={rank two, smaller exponent <=1/3}. G represents legal imbalanced semiprimes; actual log_X and log_n cutoffs differ o(1) centrally and the boundary has zero continuous shape mass. Actual W15 in either orientation on these rough profiles is (P x (P union G)) union ((P union G) x P).
Let a_-=mu_zeta^-(P), a_+=mu_zeta^+(G), b_-=mu_delta^-(P), b_+=mu_delta^+(G).

## 3. Directed bounds and explicit constants
At zeta=2/13:
g3(zeta) >= 820199333517/10^12 >9/11. Executed container Python Fraction, 1000 equal rational cells on [2zeta,1-zeta], lower integrand log((l-zeta)/zeta)/r, 24-term positive atanh log series, floor each contribution at 1e-12. Thus a_- <=1/(1+g3)<.55.
g2=log(11/2), G mass log(11/4), a_+<=log(11/4)/log(11/2)<.60 by exact atanh tail comparison. Extra even ranks only decrease a_+.
For partner delta<=10^-4, put L=log(1/delta)>9 (log10>9/4). Restrict rank three to two small distinct exponents [delta,.1] and remaining exponent >=.8. This contributes >=(1/2)log(.1/delta)^2, from integrating 1/(u v (1-u-v)) over two small slots with factorial 2!. Similarly rank four with three small exponents [delta,.1] and remaining >=.7 contributes >=(1/6)log(.1/delta)^3. Because log(.1/delta)>=3L/4,
b_- <=1/[1+(.75L)^2/2]<.05,
b_+ <=g2(delta)/g4(delta) <=6/[ (.75)^3 L^2 ]<.18.
All displayed constants certified by actual Fraction run (initial optional unnecessary check loglo(1000)>6 failed because 24 terms are inadequate at that argument; removed that check and used log10>9/4 instead, which suffices; successful run verified all needed inequalities). 
Reproducible:
from fractions import Fraction as F
z=F(2,13); h=(1-3*z)/1000; Q=10**12
def lo(q):
 r=(q-1)/(q+1); return 2*sum(r**(2*j+1)/F(2*j+1) for j in range(24))
def hi(q):
 r=(q-1)/(q+1); return lo(q)+2*r**49/(49*(1-r*r))
S=0
for i in range(1000):
 a=2*z+i*h; b=a+h; t=h*lo((a-z)/z)/b
 S+=t.numerator*Q//t.denominator
assert S==820199333517 and 1/(1+F(S,Q))<F(55,100)
assert hi(F(11,4))<F(3,5)*lo(F(11,2))
assert lo(F(10))>F(9,4)
assert F(6)/(F(3,4)**3*81)<F(18,100)
assert 1/(1+F(1,2)*(F(3,4)*9)**2)<F(1,20)

## 4. Exact rank-one coupling in each sign block
General lemma: on product of probability spaces with events A,B of probabilities a,b in (0,1), there exists a coupling with same full marginals, zero mass on A x B, iff a+b<=1. Necessity union bound. Sufficiency explicit density
D(x,y)=1-[(1_A(x)-a)(1_B(y)-b)]/[(1-a)(1-b)].
Four values on (A,B),(A,B^c),(A^c,B),(A^c,B^c) are 0, 1/(1-b),1/(1-a),(1-a-b)/[(1-a)(1-b)]. Nonnegative, bounded by max(1/(1-a),1/(1-b)), and integrating over either variable gives 1 exactly. Equivalently mass table (0,a,b,1-a-b). This preserves ALL tests of either marginal, not only a finite list. For a or b=0 use product coupling, trivial.
Apply separately:
--: A=P on m, B=P on n; a+b<.60;
-+: A=P on m, B=G on n; a+b<.73;
+-: A=G on m, B=P on n; a+b<.65;
++: product coupling, no possible W15 target.
In every block density <=5/2 since a<=.60,b<=.18. Take block masses pi_st equal the product of the natural parity probabilities from mu_zeta,mu_delta. Then the full joint probability measure has precisely natural complete profile marginals; independent parity signs (with natural, not necessarily exactly half probabilities); and for every integrable test f of either complete profile, its joint distribution with the other side's sign is exactly as under the independent profile model. Yet ALL W15 target pairs in either orientation have mass zero. It is possible also to set all pi_st=1/4 for exact sign balance, preserving within-sign profile marginals and their independence from the other sign, but that version changes the unconditional profile sign proportions from their natural values. Do not claim both properties simultaneously unless natural parity proportions are exactly half.
This is a low-rank bounded perturbation in each of three sign blocks. It shows that even perfect one-sided factor-profile marginals PLUS cross parity information is insufficient at the small partner cutoff. It does NOT realize a bounded arithmetic weight on m,N-m; does not preserve simultaneous divisibility marks on both sides; does not imply every version of W1/W2 fails; and is not an actual W15 counterexample. It also does not establish optimality of any current numerical sieve.

## 5. Sharp additional information and restart
For the actual finite arithmetic population with both rough cutoffs and a fixed sign block, let a,b be the actual conditional masses of the events above, and c their joint mass. Exact Frechet bounds max(0,a+b-1)<=c<=min(a,b); lower is sharp for unrestricted couplings. The construction proves no marginal-only certificate can beat this bound. On the actual population one needs a genuine mixed-shape estimate, e.g. lower bound on the centered binary covariance C=c-ab > -ab (for at least one nonempty block with a,b>0), or a lower on a+b exceeding 1, or other joint inequalities giving positive c. This equality is a diagnostic, not an independently solved estimate. Mixed divisor tests on both m,n, or prime-complement shape-sensitive dispersion may rule out the model; mere Liouville signs and more one-sided H/h recurrences cannot by themselves. Future design: quantify which specific simultaneous prefix moments exclude this bounded rank-one perturbation; avoid treating .00698 as remaining entire W15 proof. For comparison Terry Tao's general parity obstruction https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/comment-page-1/ was actually read this round; our obstruction is more limited and shape-specific, not the general sieve parity impossibility theorem. Classical Buchstab fixed-u reference Fan and Pomerance/rough-number literature, Fan JNT 260 (2024) 120–150 https://www.sciencedirect.com/science/article/pii/S0022314X24000349 ; abstract and search excerpts used, no PDF full audit. No external unverified preprint imported. No sibling latest review or Lean verification this round. Original bad-semiprime R08/R09 and conditional supplier statuses unchanged. DESIGN_INCOMPLETE.
