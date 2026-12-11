# W15 — signed-prefix null trades and actual high-rank extraction cost
Date 2026-12-12. Parent STATUS commit a9b8af478daca9640abc1bd5f5c76066771b83cb. DESIGN_INCOMPLETE. Locked target every sufficiently large even N=p+rq with p,q prime, r=1 or prime, r²<=q. Two separate results: exact signed-prefix nonidentifiability for abstract profiles (partial, not full elimination) and actual unconditional high-rank upper bounds for prime complements at a large fixed rough cutoff. No new global positive bound and no change to the original bad-semiprime R08/R09 gate.

## 1. Odd-sector exact signed-prefix trade at total mark exponent <=2/5
Use the prior natural unnormalized measure mu_delta on sorted factor lists with sum=1 and exponents>=delta. Rank k has labelled simplex density 1/(k! prod u_i), pushed forward by sorting. Rank1 mass1. Take delta<=1e-4. A prefix observable T_f sums a symmetric function f over j distinct coordinates with total <=2/5. Include j=0 (total mass). Signed observable multiplies T_f by (-1)^rank. All signed tests in this report are ABSTRACT model tests, not new arithmetic supplies.
Choose u_1,...,u_6 independently uniform in [1/7-h,1/7+h], h=1/700, u_7=1-sum_(i<=6)u_i. Then all seven coordinates in [47/350,53/350]. Every pair sum <2/5, every triple sum >2/5, and each u_i<1/5. Write E for this probability law before sorting. Let P denote (1), C_7 the sorted seven-profile. For each unordered pair {i,j}, define C_ij=(u_i,u_j,1-u_i-u_j) sorted; last coordinate >2/5. For every i define C_i=(u_i,v,1-u_i-v) with v uniform in (2/5,81/200), independently; both other coordinates >2/5. These are odd rank three. Define signed measure
  K_odd=E[delta_C7 - sum_(i<j) delta_Cij + 5 sum_i delta_Ci -15 delta_P].
On j>=3 tests every term zero, because C7 triple sum>2/5, and other profiles have at most two visible factors. Each pair mark appears once in C7 and once in sum Cij, cancels. Each singleton appears 1-6+5=0 times. Total mass 1-21+35-15=0. All profiles are odd, so all signed tests cancel too. Thus this is an exact null direction even if ALL signed and unsigned low-prefix moments are known.

Set c=1/8000 and nu_odd=mu_delta+(c/15)K_odd. Prime mass drops by c. This is genuinely a nonnegative absolutely continuous model, not a signed formal vector: for any two distinct labelled u_i,u_j the joint density <=350², including pairs with u7 (condition on one of first six and convolve remaining uniforms). Sorting gives density <=2*350². Total negative pair3 density <=(21 c/15)*2*350²=343/8. Natural sorted rank3 density 1/(u v (1-u-v))>=1/(53/350)^2; ratio <=.98315<1. Removing c from rank1 mass1 is safe. Positive rank7 relative density <=(c/15)*7!*350^6/7^7=93750000, by AM-GM on product exponents and coordinate permutation invariance of simplex measure. Added rank3 singleton density relative to natural <=(35 c/15)*350*200/27<.757 by AM-GM. Distinct supports, so bounded density. This proves partial prime reduction preserving every signed and unsigned prefix moment, not removal of all primes and not impossibility of a positive lower bound.

## 2. Even-sector exact signed-prefix trade
Independently choose u_1,...,u_5 uniform on [1/6-h,1/6+h], h=1/600; u_6=1-sum_(i<=5)u_i. All coordinates in [19/120,7/40]. Pair sums <2/5, triple sums in (2/5,3/5). Let C6 sorted six-profile; for each triple S define C4(S)=(u_i:i in S, 1-sum_(i in S)u_i), fourth coordinate >2/5. Let G_i=(u_i,1-u_i), a legal semiprime, and B_bad a natural normalized bad pair with smaller exponent in (2/5,1/2) (mass log(3/2)>1/3, no visible marks).
Define
 K_even=E[-delta_C6 +(1/4)sum_(|S|=3)delta_C4(S) -(3/2)sum_i delta_Gi +5 Law(B_bad)].
All profiles have even rank. All j>=3 tests zero. Pair count -1+4/4=0, singleton count -1+10/4-3/2=0, total -1+20/4-9+5=0. Thus both signed and unsigned moments unchanged. Set epsilon=10^-12, add epsilon K_even to nu_odd. Removed rank6 density relative to natural <=epsilon*6!*300^5/6^6=3/80; removed legal rank2 density <=9 epsilon*300<4, whereas natural rank2 density 1/(u(1-u))>=4. Added rank4 relative density <=5 epsilon*3!*300^3/4^4<.000004 (all distinct visible triples; marginal density <=300^3 including dependent u6). Added bad-pair density <15 epsilon. Nonnegative and bounded final measure. Legal semiprime mass drops by 9 epsilon. All signed/unsigned low-prefix moments, including parity and total, exactly preserved. Odd and even supports do not intersect. This is a rigorous nonidentifiability result, much weaker than full target deletion; the prior unsigned-only zero-target model is not automatically extendable to signed moments. No LP infeasibility conclusion for positivity under all signed data.

## 3. Real unconditional high-rank cost via largest-prime switching
Separate from the small-delta model. Let X=N even, I=[cX,(1-c)X], fixed c in (0,1/2). Let C_k(h) count actual primes p in I for which n=X-p has Omega(n)=k and P^-(n)>=X^h, h fixed positive, k fixed>=2 with kh<1. H_X=S(X)X/(2log²X), usual binary singular series. Squareful rough n count <=O(X^(1-h)) by sum p^-2 for p>=X^h, negligible. Sort distinct factors q_1<...<q_k, fix A=q_1...q_(k-1), largest prime q=q_k, Y=X/A. Allowed q in [cY,(1-c)Y] and q>q_(k-1). Since q>= (cX)^(1/k), Y polynomial in X, log Y >=(1/k+o(1))log X. If gcd(A,X)>1, a prime dividing it must equal p, impossible since that factor <=X^(1-(k-1)h)<<cX. For gcd(A,X)=1, sieve prime q for X-Aq prime using cutoff Y^.2 and level Y^.49. Primes dividing AX are omitted from dimension-one density (if l|A, residue X-Aq nonzero; if l|X but not A, q central cannot equal l<=Y^.49). Otherwise primitive AP q=X A^-1 mod d and g(l)=1/(l-1). BV uniform over residue and endpoints, linear upper F(2.45)=2exp(gamma)/2.45. Mertens V(Y^.2)~exp(-gamma)S(AX)/(.2 logY), uniform since AX<=X² and Y polynomial, S(AX)/S(X)=1+o(1) by fixed number of extra prime factors >=X^h. Upper per tuple <=(4.1+o(1))S(X)Y/log²Y, since 2/.49<4.1; BV remainder O_B(Y/log^B Y), summed using sum Y=O_h,k(X) by reciprocal prime sums. This is an actual standard upper sieve, not an assumed joint PNT.
Let g_k(h)=natural rank-k mass. Writing u_i=log_X q_i, v=1-sum_(i<k)u_i, allowed q implies v>=max u_i (since q<=Y), v>=1/k. Mertens on ordered exponent region gives
 C_k(h)/H_X <= 8.2 int_ordered du_1...du_(k-1)/(u_1...u_(k-1) v²)+o(1)
 <= 8.2 k g_k(h)+o(1).
Here sorted simplex density is 1/prod u_i, equivalently symmetric labelled density divided by k!. Trivial rigorous volume bound:
 g_k(h) <= (1-kh)^(k-1)/[k! (k-1)! h^k].
No double counting of ordered factors. Endpoints null; fixed h, fixed k, exact central interval. The uniform count includes rank k only; cannot transfer to previous bad-semiprime source m=ab or arbitrary signed selectors without checking source.

At rho=19/96, k=5: exact Fraction g5 bound 1/74282970; actual C5(rho)/H_X <=41/74282970+o(1)<0.0000006+o(1). At h=6/25=.24, k=4: exact Fraction g4 bound 25/186624; C4(h)/H_X <=205/46656+o(1)<.0044+o(1). These constants are new restricted absolute upper bounds. They are not credits in R08/R09 or in the small-w Liouville shape budget.

## 4. Direct high-cutoff signed extraction gate with paid rank4 error
At h=6/25=.24 and J=[h,33/100], set T_J(n)=# distinct prime factors with exponent in J. On actual rough prime complements define
 U_J=sum_{p prime in I}1_rough T_J(X-p), 
 L_J=sum_{p prime in I}1_rough lambda(X-p) T_J(X-p).
Even sign weighted count E_J=(U_J+L_J)/2. Since 5h>1, even Omega only 2 or4. For rank2 any counted mark is the smaller factor (upper exponent .33<.5), other exponent>=.67+o(1); since 3*.33<1, this is legal r²<=q centrally for all sufficiently large X. Each such semiprime counted exactly once. For rank4 every factor exponent in [h,1-3h]=[.24,.28], so T_J=4 on squarefree rank4. Discard repeated factors at o(H_X). Thus exact extraction relation
 G_J=E_J-4 C4(h)+o(H_X),
where G_J is actual target representation count for this marked semiprime band. Prior unconditional C4 bound yields G_J>= E_J-(205/11664+o(1))H_X. Sufficient new direct gate E_J >=(.018+o(1))H_X, equivalently U_J+L_J >=(.036+o(1))H_X, gives G_J>= (.018-205/11664-o(1))H_X>0 for every large even N. This is a direct W15 sufficient gate, not just shape parity. The naive independent-profile reference contribution from rank2 at c=.01 equals 2(1-2c)log(209/134) H_X >.70 H_X (log ratio>=75/209, product>=147/209), but NOT an established arithmetic main term. Current ordinary BV cannot supply E_J lower at this high rough cutoff; mark exponent +2h exceeds .5. Low-delta signed moments cannot be substituted for high-cutoff signed marks. A new genuine signed or switched lower estimate is needed. Do not interpret gate as already solved, or as less difficult than all alternative R08 inputs.

## 5. Actual rational verification and literature
Executed container Python Fraction verified all geometric inequalities, negative density ratio .98315, odd positive rank7 density 93750000, even negative density 3/80, and rank constants. Code:
from fractions import Fraction as F
from math import factorial
h=F(1,700);lo=F(1,7)-6*h;hi=F(1,7)+6*h;c=F(1,8000)
assert 3*lo>F(2,5) and 2*hi<F(2,5) and hi<F(1,5)
assert F(21,15)*c*2*(1/(2*h))**2*hi**2<1
assert c/15*factorial(7)*350**6/F(7)**7==93750000
h=F(1,600);lo=F(1,6)-5*h;hi=F(1,6)+5*h;eps=F(1,10**12)
assert 3*lo>F(2,5) and 3*hi<F(3,5) and 2*hi<F(2,5)
assert eps*factorial(6)*300**5/F(6)**6==F(3,80)
assert 9*eps*300<4
def C(h,k):return F(82,10)*k*(1-k*h)**(k-1)/(factorial(k)*factorial(k-1)*h**k)
assert C(F(19,96),5)==F(41,74282970)<F(6,10**7)
assert C(F(6,25),4)==F(205,46656)<F(44,10000)
assert 4*C(F(6,25),4)<F(18,1000)
Retrieved Tao general parity obstruction (2014) and sieve theory notes (2015): https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ and https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ . These explain general sieve obstructions, not the specific signed trades or new constants. Standard published linear sieve/BV used for section3. No new external conjectural theorem. No latest sibling audit this round. Next concentrate on actual high-cutoff signed or switched lower gate in section4, or original R08 arithmetic bound. Do not pursue mere identifiability circuits as if they improved positivity. No Lean verification. DESIGN_INCOMPLETE.
