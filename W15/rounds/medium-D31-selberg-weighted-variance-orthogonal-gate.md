# W15-D31 — Selberg-weighted calibrated variance and orthogonal projection
2026-12-12. DESIGN_INCOMPLETE. Parent D30 ec0473f92a695139d5735e0d254723ab05e681c7 fetched. Same exact rectangle X=N even, L=log X, u=34/125, R=X^u, M=X/R, r prime in [R,1.1R], J=[.55M,.60M], K(q)=sum_r 1_P(X-rq). Original target every sufficiently large even X=p+rq with r=1 or prime, p,q prime, r²<=q. Keep D30 S_X(q), f(q), mu(q)=S_X(q) f(q), Ccal_X. New conditional supplier at fixed relative precision, rather than D30 relative 1/log X. No proof of supplier, no Lean, no shared STATUS/sibling edits, no R09 or D24/D27 ledger credit.

## 1. Optimal nonnegative weight for the actual model second moment
Choose v=14/125=.112, Y=X^v, and real Selberg weights supported on squarefree d<=Y coprime X, lambda_1=1. Define W(q)=(sum_(d|q) lambda_d)^2>=0. Every prime q in J has W(q)=1 for large X. In the normalized local model measure S_X(q)^2, the divisor density for an odd prime ell∤X is
 g2(ell)=w_ell²/(ell-1+w_ell²), w_ell=(ell-1)/(ell-2).
Extend multiplicatively on squarefree d coprime X. Thus mean of 1_(d|q) S_X(q)^2 is Ccal_X g2(d), where Ccal_X is D30 exact second constant. Let
 h2(ell)=g2(ell)/(1-g2(ell))=w_ell²/(ell-1),
 G(Y)=sum_(d<=Y,(d,X)=1) mu_Mobius²(d) h2(d),
 G_d(t)=same sum with additional gcd(e,d)=1 and e<=t.
Classical Selberg quadratic minimizer is
 lambda_d=mu_Mobius(d) prod_(ell|d)(1-g2(ell))^-1 G_d(Y/d)/G(Y)
 on supported d, zero otherwise. It satisfies |lambda_d|<=1: G(Y) contains all distinct terms em, e|d, m<=Y/d, gcd(m,d)=1, giving lower bound G_d(Y/d) prod_(ell|d)(1+h2(ell)). Exact quadratic value sum_(d,e) lambda_d lambda_e g2(lcm(d,e))=1/G(Y) by standard Selberg square completion. Reference Ramaré, Restriction theory of the Selberg sieve (2006), and classical Selberg minimization; searched excerpts https://jtnb.centre-mersenne.org/article/JTNB_2006__18_1_147_0.pdf and https://www.math.tau.ac.il/~rudnick/courses/sieves2015/SelbergSieve_first_application.pdf ; no PDF opened/analyzed. For a direct derivation, write g2(lcm(d,e))=g2(d)g2(e)/g2(gcd(d,e)), expand 1/g2(gcd)=sum_(j|gcd) 1/h2(j); with z_j=sum_(j|d) lambda_d g2(d), quadratic form=sum_j z_j²/h2(j) and constraint sum_j mu_Mobius(j) z_j=1. Equality in Cauchy gives z_j=mu_Mobius(j)h2(j)/G(Y), invert to obtain formula above. No nonnegativity assumption on lambda.
Write W(q)=sum_(l|q,l<=Y²) c_l, c_l=sum_(d,e:lcm(d,e)=l) lambda_d lambda_e, |c_l|<=3^omega(l) for squarefree l. BV level reserve u+2v=62/125=.496<.5. In particular this permits all l and polylog additional divisor factors, without requiring beyond-half input.

## 2. Uniform asymptotic of Selberg normalizer
Extend h2 by zero at ell|X, and let a(n)=mu_Mobius²(n)h2(n) for (n,X)=1. Write a(n)=sum_(d m=n) H(d)/m using Dirichlet convolution. Local H(ell)=h2(ell)-1/ell, H(ell²)=-h2(ell)/ell, H(ell^k)=0 for k>=3, including ell|X where h2=0. For ell∤X (odd) H(ell),H(ell²)=O(ell^-2); ell|X H(ell)=-1/ell, H(ell²)=0.
Let A_X=sum H(d)=prod_ell (1-1/ell)(1+h2(ell)).
Uniformly even X, A_X >= c phi(X)/X >> (loglog X)^-C, since remaining local factors 1+O(ell^-2) positive. Also sum |H(d)| and sum |H(d)| log d << (loglog X)^C: split primes dividing X at L=log X, use Mertens below L and sum_(ell|X) log ell<=L above. In particular sum_(ell|X) log ell/ell=O(log L), and sum_(ell|X)1/ell=O(loglog L+1). For tail control sum |H(d)| d^(1/4)<=exp(O(L^(1/4)))=X^o(1), using convergent product away from X (H(ell²) ell^.5 summable) and sum_(ell|X)ell^(-3/4)<< L^.25 by splitting at L and bounding by all integers below L, and total log ell above L. Now
 G(Y)=sum_(d<=Y) H(d) sum_(m<=Y/d)1/m
 = A_X log Y + O((loglog X)^C + Y^(-1/4) X^o(1) log X)
 = (1+o(1)) A_X v L,
uniformly X. For harmonic remainder O(d/Y) use (d/Y)^.25, and extend truncated sums using Rankin and log d tail (can weaken exponent to .125 for the log tail). Exact identity
 A_X=phi(X)/X prod_(ell>2,ell∤X)(1+(w_ell²-1)/ell),
 so Ccal_X/A_X=(2C_X)^2. Hence optimal weighted model norm main is
 A0=(Ccal_X/G(Y)) int_J f(t)^2 dt
 =(1+o(1)) (2C_X)^2/(v L) int_J f².
The o(1) is only needed for final ratio, not for calibrating the two moments.

## 3. Weighted moment calibration with arbitrary fixed log accuracy
For every A>0, prove
 sum_q W(q) mu(q)^2=A0+O_A(R² M L^-A),
 sum_q W(q) mu(q)K(q)=A0+O_A(R² M L^-A).
For first use D30 divisor expansion S²=(2C_X)^2 1_(q,X)=1 sum_(b|q) c(b), c(ell)=w_ell²-1=O(1/ell), and W coefficients c_l (different notation). Count lcm(l,b) multiples coprime X on any subinterval J: main length*phi(X)/(X lcm(l,b)), error O(tau(X)). With l<=Y², b<=M times constant (larger b cannot divide q), total absolute weighted error <=Y² X^o(1) since sum_{b<=M} c(b)<<L^C and sum_{l<=Y²}3^omega(l)<<Y² L^C. Since 2v=.224<1-u=.728, error after smooth f² weighting power-small. Extend main b to infinity with power saving by the following useful tail bound, also used below:
 sum_(l<=Y²) 3^omega(l) sum_(b>Z0) a0(b)/lcm(l,b) << L^C Z0^-1/2
 for a0 squarefree multiplicative with a0(ell)=O(1/ell), nonnegative. To see, use 1/lcm=gcd(l,b)/(lb) and gcd(l,b)<=sum_(j|l,j|b) j; harmonic l sum restricted j|l <=3^omega(j) L^C/j. Hence inner l contribution after gcd factor <=L^C prod_(p|b)(1+3) and sum_b a0(b)4^omega(b)/b with Rankin exponent .5 converges. This bound also holds with 1/phi(lcm) in place of 1/lcm at cost of a fixed log power for finite l,b, or directly use 1/phi(n)<=tau(n)/n and the same argument with larger fixed divisor powers. This latter version valid also for infinite b without log-size restriction. Main local factors then exactly give Ccal_X g2(l), sum c_l g2(l)=1/G(Y). Partial summation against smooth f² as D30.

For mixed moment expand S=2C_X 1_(q,X)=1 sum_(b|q) a(b), a(ell)=1/(ell-2) on ell∤X, odd squarefree. Since K(q)=0 for noncoprime q, omit coprimality indicator. Truncate b at Z0=L^D0. To bound actual tail with W>=0 and |W|<=tau(q)^2, let T(q)=sum_(b|q,b>Z0) a(b). Its L1 norm over J << M Z0^-1/2+L^C, sup T(q)<<L^C (Euler product/Mertens), hence L2 norm squared <<L^C (M Z0^-1/2+L^C). By Cauchy and sum_{q<=M}tau(q)^4<<M L^C, sum_q W T(q)<<M L^C Z0^-1/4+M^(.5)L^C. Multiply by K<=O(R), f<<R/L² and C_X<=L^C. Choose D0 large after A to absorb all logs. All r prime in mark range, exclude r|X, l<=Y², b<=Z0, so (r,l b)=1 eventually. Modulus r*lcm(l,b)<=X^.496 L^D0<X^.498. Apply maximal classical prime BV weighted by fixed divisor powers (|c_l|<=3^omega(l), decompositions per modulus <=tau(m)^C, a(b)<=L^C); weighted BV follows from ordinary BV with bigger log exponent, Cauchy, and trivial E(m)<<X/m times log powers plus standard divisor harmonic moment estimates. For each r,l,b the progression p=X mod r*lcm(l,b) is exact, and interval endpoints and smooth f((X-p)/r) have sup+TV<<R/L². Thus total BV error O_A(R² M L^-A). Main after substitution as D30 is
 2 C_X int_J f(q) sum_(r in P_R,r∤X) [r/(r-1)] /log(X-rq) dq
 * sum_l c_l sum_(b<=Z0) a(b)/phi(lcm(l,b)).
Use PNT partial summation for r uniformly q, replace sum_r by f(q) with arbitrary log savings. Absolute multiplier bounded by L^C by tail bound with Z0=1 plus b=1. Extend b sum to infinity with arbitrary log saving by same tail bound for 1/phi(lcm). For ell|l the local ratio relative to l=1 is
 (1+a(ell))/(ell-1+a(ell)) = w_ell²/(ell-1+w_ell²)=g2(ell)
 by w_ell(ell-2)=ell-1. For ell∤l, ordinary factor 1+a(ell)/(ell-1) as D30. Thus exactly SAME Ccal_X g2(l) main and optimal quadratic norm. No unproved second-moment distribution used here. Note signs of c_l are retained; cannot use a sieve upper bound to evaluate the mixed moment. R² M=XR; all errors above arbitrary log savings relative to this full scale, hence o(A0) and o(B0) below uniformly.

## 4. New weighted non-diagonal supplier
Define V_W=sum_q W(q)(K(q)-mu(q))² and D_W=sum_(r!=s primes in P_R) sum_(q in J) W(q) 1_P(X-rq)1_P(X-sq), ordered pairs. Exact diagonal <=R sum_q tau(q)^2 <<X L^C, power-small relative to R² M L^-A. Therefore V_W=D_W-A0+O_A(R² M L^-A). Also <K-mu,mu>_W=O_A(R² M L^-A) by mixed calibration. In contrast to D30, unknown D_W contains only explicit divisor-square weight W and integer q, no cofactor-prime test, and the necessary precision can be FIXED relative to A0. This is not a proof of D_W bound.

## 5. Orthogonal projection strengthens the positivity threshold
Q_J=primes q in J with q∤X, W(q)=1. Let mu_P=mu 1_(q in Q_J), B0=sum_(q in Q_J) mu(q)^2. Since q polynomial-size prime, w_q=1+O(1/M); uniformly f(q)~.1R/(u L²), smooth PNT on q gives
 B0=(1+o(1))(2C_X)^2/((1-u)L) int_J f².
Thus rho=B0/A0 -> v/(1-u)=2/13. Orthogonality improves naive Cauchy: in weighted inner product < , >_W, use actual norm A=||mu||_W²=A0+o(A0) and actual rho0=B0/A, so ||mu_P-rho0 mu||²_W=B0(1-rho0). The calibrated mixed moment implies
 <K,mu_P>_W >= B0 - sqrt(V_W B0(1-rho0)) - o(B0).
Consequently if V_W<=delta A0+o(A0), positivity holds whenever delta<rho/(1-rho)=2/11. This threshold is exact for the two specified norm/mean constraints alone: in the abstract Hilbert space choose K=mu/(1-rho0) off the prime subset and zero on it, giving <K,mu>=A and V_W=A*rho0/(1-rho0). This is a NONNEGATIVE REAL model, not integer counts or actual prime distribution, and not a counterexample to stronger inputs. It explains why the orthogonal projection improves the direct threshold rho=2/13.
Adopt safe NEW sufficient supplier
 D_W <= (7/6) A0
 uniformly every sufficiently large even X.
Then V_W<=A0/6+o(A0), squared relative loss in the projection is <=(1/6)(1/rho-1)+o(1)=11/12+o(1). Since sqrt(11/12)<24/25, eventual <K,mu_P> >= (0.04+small reserve) B0. On Q_J max mu/min mu->1, so T=sum_{q in Q_J} K(q)>=.04 sum_{q in Q_J} mu(q) eventually. D30 PNT and C2>=1/2 give sum mu>=.045*.09/(u(1-u)) X/L³, whence T>=.0008 X/L³>0. All actual target constraints retained. This is a strict fixed-relative 16.67% excess criterion; original D30 required relative O(1/(C_X L)) excess. Not logical equivalence or proof that weighted D_W supplier easier in every respect; new divisor weights add complexity.

## 6. Stop and next action
A standard upper-bound sieve for two prime forms does not automatically deliver a factor 7/6 over their calibrated joint density; e.g. familiar twin-prime upper-sieve constants are much larger (see Bombieri–Davenport discussion in https://msp.org/ant/2025/19-1/ant-v19-n1-p.pdf search excerpt, not opened; do not transfer twin-prime constants numerically to D_W). Need genuine joint cancellation, possibly use exact p1-p2=(s-r)q divisor switching with the now-explicit c_l on q, or optimize a joint mixed-moment upper from actual four-prime geometry. No proof of such a supplier; no direct classical sieve estimate asserted. The user target existence remains unchanged, while conditional lower scale X/L³ as D30. Do not add to older ledgers or claim global progress from density-only optimization.

## 7. Actual execution
Ran container /tmp/w15_d31.py (Fraction, SymPy). 20 exact local identities (ten odd primes), 30 exact finite Selberg quadratic minimizer checks (N=2,6,30,42,210,2310, Y=5,10,20,35,50), 203 checks of |lambda_d|<=1, exact assertions u+2v=62/125, rho=2/13, threshold=2/11, projected loss²=11/12<(24/25)^2, lower constant .0008181157078215902>.0008. All passed. No asymptotic prime data experiment, no Lean, no final positivity. DESIGN_INCOMPLETE.
