# W15-D34 — evaluate Vaughan Type I main and remove an adaptive signed Type II slice
2026-12-12. DESIGN_INCOMPLETE. Parent D33 5a5b86e9e131677e98575450082dd39a1c0a62cd fetched; D31-D32 inherited. Exact rectangle X=N even, L=log X, u=34/125, R=X^u, M=X/R, r,s distinct actual primes in [R,1.1R], (rs,X)=1, q integer in J=[.55M,.60M], p1=X-rq,p2=X-sq. Keep v=.112, Y=X^v, W(q)=sum_{l|q} c_l nonnegative D31 square, l<=X^.224 squarefree coprime X, |c_l|<=3^omega(l). f(q), S_X(q), mu_X(q)=S_X(q)f(q), A0 as D31. Goal every sufficiently large even X=p+rq with r=1 or prime, p,q prime, r²<=q unchanged. No Lean, no STATUS/sibling edits, no R09 credit or final positivity. New evaluation M_I=A0+arbitrary log saving, and removal of a large adaptive signed Type II slice. Not an estimate of remaining Type II.

## 1. Uniform excluded-prime Möbius lemma
Let Q be any even positive integer <=X^2 (also allow Q<=X^3, needed for extra p below). S(Q)=2 C2 prod_(p>2,p|Q)(p-1)/(p-2). Set H_Q(d)=mu(d)1_(d,Q)=1/phi(d). Exact Dirichlet convolution H_Q=(mu/id)*k_Q where k_Q multiplicative and for j>=1,
 k_Q(p^j)=p^-j if p|Q, and -p^-j/(p-1) otherwise.
This follows by dividing local polynomial 1-x/(p-1) (or 1 if excluded) by 1-x/p. In particular sum k_Q = S(Q) by absolutely convergent Euler product for each Q. Uniform Rankin estimate sum_d |k_Q(d)| d^(1/4)<=exp(O(L^.25))=X^o(1): for p∤Q local deviations O(p^-7/4) summable, for p|Q bound sum p^-3/4 by splitting at L, use all integers below L and sum_{p|Q} log p<=3L above. Also sum |k_Q| (1+log d)^j <<_j L^C: absolute product at exponent zero bounded by fixed log power via Mertens, truncate d<=X^10 and use Rankin on the tail with a weakened exponent for log weights. 
By classical PNT zero-free-region error for Mertens sum, partial summation and reciprocal zeta at 1,
 sum_{n<=t} mu(n)/n = O_A(log(2t)^-A),
 sum_{n<=t} mu(n) log n/n = -1+O_A(log(2t)^-A).
The constants 0,-1 follow respectively from 1/zeta(1+s) at s=0 and its derivative, with ordinary series convergence justified by same partial summation; no GRH. References classical PNT and reciprocal zeta, NIST DLMF https://dlmf.nist.gov/27.11 and https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-ZETA/NT-ZETA-12.html (HTML/search, no PDF analyzed).
For any fixed eps>0, X^eps<=U<=X, split convolution at d<=sqrt(U). On that part inner t=U/d>=sqrt(U), so arbitrary log savings absorb moments of k. Tail d>sqrt U bounded by U^-1/8 X^o(1) times L^C, also for logarithmic moment. Hence uniformly Q<=X^3 even,
 sum_{d<=U} H_Q(d)=O_(A,eps)(L^-A),
 sum_{d<=U} H_Q(d) log d=-S(Q)+O_(A,eps)(L^-A).
The log term log d in convolution of k with mu/id splits into log of both factors; the k-log term multiplies the vanishing Möbius mean, and the remaining term is -sum k. These are actual arithmetic sums, not assumed prime-randomness.

## 2. Uniform conditional Vaughan main
For (q,X)=1 put Q=Xq. In the D33 local measure conditioned on q (not actual pointwise distribution of p2), b|p2 has density 1_(b,Q)=1/phi(b), including all prime powers. This conditional density will be used ONLY within an evaluated Type I main (section3).
Set U,V with U>=X^.001, V=X^.001 and U<=X^.225. Let I_b(n) denote D33's Vaughan Type I coefficient:
 I_b(n)=mu(b)1_{b<=U}(1-log b/log n) -(1/log n)sum_{dc=b,d<=U,c<=V} mu(d)Lambda(c).
For n in [.34X,.45X], define
 I_model(n;Q,U,V)=sum_{b<=UV or b<=U,(b,Q)=1} I_b(n)/phi(b).
First term equals S(Q)/log n+O_A(L^-A) by section1. For second term, c=p^j (Lambda(c)=log p), p not dividing Q; exact identity
 sum_{d<=U,(d,Q)=1} mu(d)/phi(d p^j)
 = [sum_{d<=U} H_{Qp}(d) - (1/p)sum_{e<=U/p} H_{Qp}(e)]/phi(p^j).
Proof split p|d or p∤d, write d=p e in first and use mu(p e)=-mu(e) for e coprime p. For p<=sqrt U apply uniform section1 to both sums, Qp<=X^3; for p>sqrt U use first sum cancellation and trivial second sum absolute <=L^C (since sum_{n<=X} mu²(n)/phi(n)<<L^C), with 1/p<=U^-1/2. Summing log p/phi(p^j) over p^j<=V costs at most L^C by harmonic divisor estimate. Thus second term O_A(L^-A). Conclusion:
 I_model(n;Q,U,V)=S(Q)/log n+O_A(L^-A)
 uniformly q, n, U in stated ranges. For gcd(q,X)=1, S(Q)=S_X(q) exactly. This calculation does NOT give pointwise approximation of true primes by I.

## 3. Justify conditional model inside actual averaged Type I main
Allow U=U_l to vary arbitrarily with l in above range, with l U_l V <= X^.226. Retain signs c_l. Generalized D33 CRT/BV applies to every b in I_b supported <=U_l V: r l b <=1.1 X^.498, b,l<R, and gcd(b,X l(r-s))=1 is exactly unit-residue requirement. Thus the sum of Type I pieces on actual p1 prime equals M_I(adaptive) plus O_A(R² M L^-A), where M_I is explicit formal main as D33 with U_l. Divisor-bounded coefficient and multiplicity estimates hold uniformly for l-dependent truncations; weights I_b(n)=A_b+B_b/log n with |A_b|+|B_b|<<tau(b)^C L^C and smooth weights. For each l,b the formal main is
 c_l sum_{r!=s,(rs,X)=1,(b,r-s)=1} [r/phi(r l b)] integral_J I_b(X-st)/log(X-rt) dt
 when gcd(b,Xl)=1, zero otherwise.
Average (b,r-s)=1 by t0|rad(b), t0|r-s, mu(t0), as D33 section1. For t0 polylog, SW in both mark slots with smooth weights (separable at fixed q), subtract diagonal; exclude O(1) marks dividing X; all errors arbitrary log savings after summing l,b,t0 with harmonic divisor weights. For t0 large, bound number distinct integer pairs O(R²/t0+R), sum_{l,b:t0|b} absolute weights/phi(l b) << L^C tau(t0)^C/t0, so tail O_A(R² M L^-A) by Rankin. Replacing r/(r-1) by 1 costs power saving. After PNT in r slot, this gives formal main
 sum_{l,b,(b,Xl)=1} c_l /[phi(l)phi(b)] prod_{p|b}(1-1/(p-1))
 * integral_J f(t) sum_{s prime in band,s∤X} I_b(X-st) dt
 + O_A(R² M L^-A).
Here I_b depends on l via U_l. Can restore diagonal only in this averaged main at negligible cost, not in actual counts. Same proof works for b nonsquarefree since rad(b) selector and full phi(b). Important: this has not averaged an unknown two-prime correlation.

We now convert this expression to a discrete actual-q model sum. For l,b coprime X and each other, the mean of 1_{l|q,(b,q)=1} S_X(q) on any interval inside J equals
 [1/phi(l)] prod_{p|b}(1-1/(p-1))
 times interval length, up to error O(X^o(1)+M^.5 X^o(1)/l).
For overlap b,l, count zero. Proof expand S_X(q)=2C_X 1_(q,X)=1 sum_{a|q} a0(a), a0 squarefree multiplicative 1/(p-2) for odd p∤X. Retain only (a,b)=1. Count multiples of lcm(l,a) coprime Xb by inclusion-exclusion: error O(tau(Xb)) each. Sum a<=O(M) gives O(X^o(1)), including 2C_X. Extend a main to infinity with Rankin tail <=M^-1/2 l^-1 X^o(1): bound sum_a a0(a) gcd(l,a)/sqrt a <=l^o(1) by convergent Euler product away from l and product of 1+sqrt(p)/(p-2) on p|l. Local factor relative to mean S_X=1 is 1/(p-1) for p|l; for p|b it is (1-1/p)/(1+1/[p(p-2)])=(p-2)/(p-1). This checks exact conditional density on divisors, not just squarefree b.
Apply partial summation in q with f(q) sum_s I_b(X-sq), sup+TV<<R² tau(b)^C L^C. Divide by phi(b), sum |c_l|. The first interval-count error costs O(R² X^(.224+o(1))) using sum_l |c_l|<<X^.224 L^C and harmonic b sum; second error O(R² M^.5 X^o(1)) using harmonic l sum. Both are power-small versus R² M. Thus
 M_I(adaptive)=sum_{q integer in J} S_X(q) f(q) sum_{l|q} c_l
 * sum_{s prime in band,s∤X} I_model(X-sq;Xq,U_l,V) + O_A(R² M L^-A),
 interpreting terms with gcd(q,X)>1 as zero (do not need S(Xq) there). This is the claimed conditional-model realization. Substitution from section2 has total error O_A(R² M L^-A), since sum_q sum_{l|q}|c_l| << M L^C, S_X(q)<<L^C, and |f|<<R, #s<<R. Since leading I_model=S_X(q)/log(X-sq) independent of l, the remaining sum over l exactly reconstructs W(q) with all signs. PNT and partial summation in s, with O(1) excluded s|X, gives sum_s 1/log(X-sq)=f(q)+O_A(R L^-A), uniform q. Consequently
 M_I(adaptive) = sum_{q} W(q) mu_X(q)^2 + O_A(R² M L^-A) = A0+O_A(R² M L^-A)
 by D31 calibrated model norm. This proves D33's previously unknown Type I constant, including uniform original U=V=X^.001. Does not evaluate actual Type II.

## 4. Adaptive truncation and genuine signed slice deletion
For each l<=X^.224 select U_l=X^.225/l, V=X^.001, integer cutoffs by floor if needed. Then U_l>=X^.001 and r l U_l V <=1.1 X^.498. D33 Vaughan identity with these cutoffs on actual p2 is pointwise exact; dividing by log p2 and multiplying c_l 1_{l|q} retains signs. Prime-power correction as D33 bounded by R X^(.5+o(1)); if expanded use sum_{l|q}|c_l|<=tau(q)^C. Define beta(m)=sum_{c|m,c>V} Lambda(c). Since Type I main at both fixed and adaptive cutoffs equals A0+O_A(R² M L^-A), the difference of Type II sums satisfies
 sum_l c_l sum_{r!=s,(rs,X)=1} sum_{q in J,l|q}
 1_P(p1)/log p2 * sum_{dm=p2,X^.001<d<=X^.225/l,m>V} mu(d) beta(m)
 = O_A(R² M L^-A).
This is a genuine aggregate signed estimate; NOT an absolute estimate per dyadic box or per l. The adaptive slice may contain many large divisors for small l, up to X^.225 at l=1. If l maximal, no gain, so do not claim all d<=X^.225 are controlled. The signs of original Selberg coefficients and actual prime constraints are essential.
Remaining Type II is now B_ad with exactly d>X^.225/l and m>V, p2=dm. Each supported term satisfies l d>X^.225 and m<=.45X/(X^.225/l), i.e. m<=.45 l X^.775. This is a complementary constraint, not a bound on sum. Write exact switched equations s l k + d m=X, p1=X-r l k with k=q/l. Need a signed bilinear dispersion estimate preserving r,s marks and c_l; swapping m small does not make mu(d) a short divisor coefficient, so do not claim classical BV controls it. 
New sufficient gate B_ad<=A0/7 for every sufficiently large even X. Then D_W<= (8/7)A0+o(A0)<7A0/6, yielding D31 conditional D_(1/2)>=.0008 X/L³. No proof of gate; no global positive credit. This gate does not require o(A0), only one-sided control with explicit reserve. A0 scale R² M/L^5 times singular factors. Next investigate dispersion on ld>X^.225 (combined marked divisor length), or adaptive cutoff by other Selberg factors. Do not treat fixed Type I calculation as a solution to the parity-sensitive Type II correlation.

## 5. Actual checks
Ran /tmp/w15_d34.py in container with Python Fraction and SymPy. 3200 exact convolution identities for 8 Q values and n<=400; 756 exact prime-power Möbius identity checks for p^j, j=1,2,3 and six U; 48 exact local Euler identities; 225 rational exponent checks for l exponent .000 through .224. All passed. Analytic assertions need independent review; finite checks only verify identities and margins. No actual prime-correlation experiment, no Lean. Literature Vaughan identity https://encyclopediaofmath.org/wiki/Vaughan_identity and classical PNT sources above. DESIGN_INCOMPLETE.
