# W15-D30 — fixed-N cofactor variance, calibrated mixed moment, and two-density arc audit
2026-12-12. DESIGN_INCOMPLETE. Parent D29 41167c401f6350ee36037b5b3a901696f95aa5e8 fetched. Keep original every sufficiently large even X=N=p+rq, p,q prime, r=1 or prime, r²<=q. Independent subregion of D21, not an additive gain in old R09 or D24/D27 ledgers. New precise sufficient one-sided second-moment gate with NO cofactor-primality condition in its unknown sum. Prove first/mixed/model moments using classical BV/PNT, not the off-diagonal supplier. No Lean, no shared STATUS or sibling edits, no final positivity. Secondary: extend the narrow-arc density calculation using Huxley; this does not control broad minor arcs.

## 1. Actual rectangular family
X even, L=log X, u=34/125=.272, R=X^u, M=X/R. P_R=primes r in [R,11R/10], J=[11M/20,3M/5] of length H=M/20. All products rq in [.55X,.66X], p=X-rq in [.34X,.45X]; actual r prime and q integer. For all sufficiently large X the r band lies in [X^.27,X^.275], and r²<=q holds throughout, q>r. Define K(q)=sum_(r in P_R) 1_P(X-rq), q integer in J. If q prime, each resulting representation counted once as a marked semiprime; q>r ensures unique smaller r. If gcd(q,X)>1, K(q)=0: a prime dividing gcd divides p, but is <=q<<p. This includes even q. If r|X the same argument with r shows its contribution zero. No condition q prime or rough in the variance sum.

## 2. Exact local density model and mean
Let C_X=C2 prod_(ell>2,ell|X)(ell-1)/(ell-2), C2=prod_(ell>2)(1-1/(ell-1)^2). Define S_X(q)=0 if gcd(q,X)>1, and otherwise 2 C_X prod_(ell|q)(ell-1)/(ell-2) (q odd). This is the singular series for the two forms t and X-qt in the t variable: at odd ell not dividing Xq two roots, at ell dividing exactly one of X or q one root, at ell dividing both no admissible residue; at 2 q odd gives factor 2. It is a deterministic reference model, not an asymptotic for K(q).
Define f(q)=int_R^(1.1R) dt/[log t log(X-tq)], mu(q)=S_X(q) f(q). On J f asymp R/L² uniformly, f smooth with |f'|<< R/(M L³). Thus f,f² have sup+total variation of their respective sizes. All log denominators positive uniformly.
Ordinary mean K: write p=X-rq and use ordinary prime BV for moduli r and endpoint intervals [X-r*.6M,X-r*.55M], exclude r|X. For arbitrary fixed A,
 sum_(q in J) K(q) = int_J f(q) dq + O_A(X L^-A).
Indeed main for r is r/phi(r) int_J dq/log(X-rq), sum r primes via PNT partial summation uniformly q, r/(r-1)=1+O(1/R), and O(1) discarded prime factors r|X. Endpoint inclusivity changes O(R) counts. BV with larger log exponent controls weighted/unweighted endpoints. C_X<<L^C by Mertens, uniformly X.
For odd squarefree d coprime X put a(d)=prod_(ell|d)1/(ell-2), otherwise zero. Then S_X(q)=2 C_X 1_(q,X)=1 sum_(d|q) a(d). Uniform mean of S_X is 1: for q in any subinterval of J, counting multiples of d coprime X gives length * phi(X)/(X d)+O(tau(X)), and Euler identity
 2 C_X phi(X)/X prod_(ell>2,ell∤X)(1+1/[ell(ell-2)])=1.
For rigorous summation: sum_(d<=M) a(d)<<L^C, tail sum_(d>Y) a(d)/d<<Y^(-1/2) by convergent Euler product sum a(d)/sqrt(d); tau(X)=X^o(1). Thus mean S_X has power-small error on ambient length M. Partial summation gives sum mu=int_J f+O_A(X L^-A). This checks calibration of the mean independently.

## 3. Evaluate model second moment to arbitrary log accuracy
Define c(d)=mu_Mobius²(d) prod_(ell|d) [(ell-1)^2/(ell-2)^2-1] on odd d coprime X, zero otherwise. (mu_Mobius distinguishes Mobius from the reference mu(q).) Then S_X(q)^2=(2 C_X)^2 1_(q,X)=1 sum_(d|q)c(d).
Here c(ell)=2/(ell-2)+1/(ell-2)^2=O(1/ell). As for a, sum_(d<=M)c(d)<<L^C, tail sum_(d>Y)c(d)/d<<Y^-1/2. Uniform interval evaluation and partial summation against f² therefore give for every fixed A
 sum_(q in J) mu(q)^2 = Ccal_X int_J f(q)^2 dq + O_A(R² M L^-A),
 Ccal_X=(2 C_X)^2 phi(X)/X prod_(ell>2,ell∤X)(1+c(ell)/ell).
Use exact local identity for w=(ell-1)/(ell-2):
 [1+(w²-1)/ell]/[1+(w-1)/ell]=1+1/[(ell-1)(ell-2)].
Combining with the mean Euler identity gives
 Ccal_X = 2 C_X prod_(ell>2,ell∤X)(1+1/[(ell-1)(ell-2)]).
The product is bounded above/below by absolute positive constants, so Ccal_X asymp C_X, not universally a fixed constant. Uniform errors remain arbitrary log savings.

## 4. Evaluate actual-model mixed moment to the SAME accuracy
Because K=0 when gcd(q,X)>1, expand S in divisor sum:
 sum mu K =2 C_X sum_d a(d) sum_(r in P_R) sum_(q in J,d|q) f(q) 1_P(X-rq).
Exclude r|X. Truncate d at L^D0 (D0 fixed and arbitrarily large after A). Tail with actual prime indicators replaced by 1 is bounded by
 << C_X (R/L²) * #P_R * [ M L^(-D0/2) + L^C ],
using count of q multiples <=H/d+1, and the convergent tail estimate. This is O_A(R² M L^-A) for D0 sufficiently large. All small d coprime r since r polynomial-size; (d,X)=1 by definition; p=X mod rd exact. Apply classical BV at rd<=X^.273 eventually. The maximal AP error weighted by f((X-p)/r) costs sup+TV << R/L²; each rd has at most one r in the mark band (otherwise product too large relative to r L^D0), and a(d)<<L^C; hence total error O_A(R² M L^-A) using larger BV log exponent. For endpoints possibly not integral choose the prime AP interval inclusivity consistently; O(R L^C) boundary counts times f negligible.
Main after substitution p=X-rq is
 2 C_X sum_(d<=L^D0) a(d)/phi(d) int_J f(q) sum_(r in P_R,r∤X) [r/(r-1)] /log(X-rq) dq.
By classical PNT with arbitrary log saving and partial summation over r (q in compact radial range), the inner sum is f(q)+O_A(R L^-A), uniformly q. r/(r-1)-1 and at most O(1) r|X cost power-small. Extend d sum to infinity with tail <<Y^-1/2 since a(ell)/phi(ell)=O(ell^-2) and Euler product with sqrt(d) converges. Thus
 sum mu K = Ccal_X int_J f(q)^2 dq + O_A(R² M L^-A).
This matches the model second moment EXACTLY at main-term level, with arbitrary log savings; not just an O(1/log X) relative approximation. No unknown correlation imported.

## 5. Reduce entire variance to an unsigned off-diagonal second moment
Let V_X=sum_(q integer in J)(K(q)-mu(q))². Expand K²:
 sum K² = sum K + D_X,
 D_X=sum_(r,s in P_R,r!=s) sum_(q integer in J) 1_P(X-rq)1_P(X-sq).
Ordered r,s, no half factor. The diagonal sum K<=#P_R*(H+1)=O(X), which is o(R² M/L^A) for any fixed A because R polynomial. Therefore
 V_X = D_X - Ccal_X int_J f(q)^2 dq + O_A(R² M L^-A).
All terms in D_X have actual r,s primes and p1,p2 prime, but q is an unrestricted INTEGER. No Liouville weight or prime condition on q in the unknown term. This is the new sufficient supplier:
 D_X <= Ccal_X int_J f² + (1/2000) R² M/L^5
 for EVERY sufficiently large even X.
It yields V_X<=.001 R² M/L^5 eventually with reserve. This one-sided second moment is genuinely unproved. It is a four-prime, two-bilinear-equation correlation; cannot obtain it from ordinary BV of p separately or from a sieve upper bound with fixed constant >1. Relative precision is of order 1/(C_X L) since model second moment asymp C_X R² M/L^4. An ordinary relative o(1) asymptotic without quantitative rate is insufficient. A one-sided inequality is enough; no matching lower for D_X is required. Diagonal deleted only once.

## 6. Explicit sufficient positivity from variance; no assumption on distribution of prime q among exceptional q
Let Q_J=primes q in J with q∤X. PNT gives Bq=|Q_J| >= .045 M/[(1-u)L] for large X, excluding O(1) primes dividing X. Since C2>=1/2 (product over all integers n>=3 of 1-1/(n-1)^2 is 1/2, and odd prime subset removes factors <1), S_X(q)>=1 on Q_J. Also f(q)>= .09 R/(u L²) uniformly, by length .1R and log t=uL+O(1), log(X-tq)<=L. Let m0=.09 R/(u L²). Then
 Bq m0² >= (91125/13465088) R² M/L^5 > .00676 R² M/L^5.
If T=sum_(q in Q_J) K(q), Cauchy gives
 T >= Bq m0 - sqrt(Bq V_X).
The sufficient V<=.001 R² M/L^5 is strictly smaller than Bq m0²/4, hence T>=Bq m0/2 >= (2025/198016) X/L³ > .01 X/L³.
Thus the displayed off-diagonal supplier alone proves original existence for every sufficiently large even N, with explicit lower count .01 N/log³N. It does NOT by itself deliver D24/D27's fixed multiple of H_N; this branch retains only one dyadic-sized r interval rather than the full exponent band. Original user target is existence, unchanged. If full H_N lower desired, repeat uniformly over disjoint r intervals in the original band and sum only after obtaining uniform estimates (not proved here). No inference from almost-all-N data. No representation counted twice since q>r and q prime.
Research significance: unlike directly imposing q prime in a reflected-prime Type II estimate, the missing theorem averages over all integer q; its true obstruction is the mixed correlation of p1=X-rq and p2=X-sq for distinct real prime marks r,s. In particular the prime q condition occurs ONLY in final Cauchy projection and classical PNT. This is a sufficient stronger variance criterion, not an equivalence to Goldbach and not proof that it is easier. Next investigate divisor switching on p1-p2=(s-r)q, spectral dispersion for the shared quotient, and upper-bound sieve with cancellation of the calibrated model, not unrelated lower-only seeds.

## 7. Secondary literature audit: narrow-arc density gate can cross 2/5
Huxley, An Imperfect Hybrid Zero-Density Theorem (1976), original journal abstract https://academic.oup.com/jlms/article-abstract/s2-13.1.53/828057 gives Z(sigma,Q,T)<<_eps (QT)^[40(1-sigma)/9+eps]. This is useful for small height T. The eps power cannot be used alone near sigma=1-loglog/log. Combine with D29 Montgomery log-power bound 2(1-sigma)/sigma for sigma>=.9. Choose D=X^.44,Q=X^.441,T=X^.001. For sigma in [.5,.9], Huxley with eps=.001 gives
 2 sigma+(40/9)(.442)(1-sigma)+.001*.442 <= 2-14011/4500000.
For sigma>=.9, D29 log-power density coefficient in X-exponent <=(20/9)(.883)=883/450<2, giving arbitrary log saving after near-one cutoff. Bad count remains polylog by the latter estimate. Thus the D29 common spectral envelope and smoothing proof has a split-density replacement at D=.44. All D28 transfer numerical gates still hold: D²<X, D<X^(4/9), disjoint narrow arcs. This is a local extension conditional only on correctness of earlier D28–D29 derivations and classical density inputs, not independent verification of those derivations. No new full minor estimate. Whole union of narrow arcs with d<=D,k<=L^K has measure O(X^(2*.44-1)L^(B+2K))=O(X^(-.12)L^C), not a claim that its contribution is negligible by measure alone. Hence stop spending rounds on marginal endpoint increases; use new variance supplier or genuine broad-arc correlations. Literature source was HTML abstract; no PDF analysis. No GRH used.

## 8. Actual checks and status
Ran container Python Fraction twice: exact lower no-representation variance threshold 91125/13465088=.006767501259553595, quarter .0016918753148883988, final representation coefficient 2025/198016=.010226446347769877. Ten exact local Euler-factor ratio checks p=3,...,31, all passed. Density margins Huxley 442/225, Montgomery 883/450, middle reserve 14011/4500000; D<4/9. No actual prime correlation experiment, no Lean. Archive only. DESIGN_INCOMPLETE.
