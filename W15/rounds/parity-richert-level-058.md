# W15 — parity-selected Richert weight at total level .58
Date 2026-12-12. Parent STATUS blob 626d49243db49c72dd3805e1602530c61467c9fa, parent status commit 101abef17d9edf606927e6466b51cdfc17ee3604. DESIGN_INCOMPLETE. Locked target every sufficiently large even X=N=p+rq, p,q primes, r=1 or prime, r²<=q. New alternative conditional extraction theorem using one linear penalty on the odd residual, not additive to previous .651 or R08/R09/.30 branches. No new signed distribution theorem or unconditional W15 positivity.

## 1. Real pointwise extraction
Set I=[.01X,.99X], a=.0001,b=.0002, h=.146,y=.433, theta=.58. Mark prime r with X^a<=r<=X^b, r|X-p, p prime central, k=(X-p)/r rough at X^h. Exclude r|X since then p=r impossible. Let e(n)=(1+lambda(n))/2, n=X-p; e(n)=1 iff Omega(k) odd. Set c=1/(3-1/y)=433/299. On squarefree k,
 W(k)=1-c sum_(ell|k, X^h<=ell<X^y) (1-log_X ell/y)
 <=1-c(Omega(k)-log_X k/y).
Indeed all factors are >=X^h, positive-part weights dominate linear weights and log_X k<=1. Thus W<=0 if Omega(k)>=3, W<=1 always, and e(n)W(k)<=1_(k prime) on this rough family. For prime k, r²<=k since h>2b. r is unique because all other factors >=X^h>b. Discard n having any repeated prime factor >=X^a: O(X^(1-a+o(1))) even after fixed mark multiplicities and sieve divisor weights, negligible relative to H_X. On central n the quotient is >1. Consequently the count G of legal marked representations satisfies
 G>=sum_(p,r) 1_(r|n) e(n) 1_(P^-(k)>=X^h) W(k)-o(H_X).
This is exact signed-selector plus Richert weighting, not a conjectural independence. No high-rank subtraction needed. For W on actual rough family sum number of factors bounded, and negative values safe. Standard Richert weights and switching background retrieved Matomaki–Zuniga-Alterman, Weighted sieves with switching, https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philological-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C and Almost primes in almost all very short intervals, https://doi.org/10.1112/jlms.12592 . These are technique references, NOT W15 signed distribution suppliers.

## 2. Same total Q lower/upper construction
Q=X^theta. For each r let rho_r^- be ordinary dimension-one Rosser lower weights at level Q/r, cutoff X^h, squarefree d coprime rX. For each r,ell with ell prime, X^h<=ell<X^y, ell coprime rX, use rho_(r,ell)^+ at level Q/(r ell), same cutoff, coprime r ell X. Since ell>=X^h, the ell-marked residual rough test agrees with unmarked after division for squarefree n. If ell|X there are no eligible central primes; all moduli primitive. Nonnegative e(n) allows using the lower bound for the positive term and upper bound for the negative Richert term. Pointwise small sieve tests omit r or ell when necessary; repeated n already negligible, and restoring them for AP sums costs o(H_X) because bounded divisor coefficients and fixed number of marks. One common physical Q, no reset.
M=Li(.99X)-Li(.01X), H_X=S(X)X/(2log²X). For any eligible q define A_q=# central prime p≡X mod q, L_q=sum of lambda(X-p) over those primes, Z_q=A_q-M/phi(q)+L_q.
Define exact combined remainder
 R_R=(1/2)sum_(r,d) rho_r^-(d) Z_(rd)
       -(c/2)sum_(r,ell,d) (1-log_X ell/y) rho_(r,ell)^+(d) Z_(r ell d).
Then the actual lower bound is
 G >= (M/2) [sum_r (1/phi(r)) sum_d rho_r^-(d)/phi(d)
 - c sum_(r,ell) (1-log_X ell/y)/phi(r ell) sum_d rho_(r,ell)^+(d)/phi(d)] + R_R - o(H_X).
This is a single real weighted discrepancy on the same marked source, including BOTH ordinary and signed components. Only one-sided lower needed. No signed BV assumption asserted.

## 3. Explicit ordinary density evaluation
u=log_X r, t=log_X ell. Parent residual parameter (theta-u)/h lies in (2,4); all children (theta-u-t)/h lie in (1,3). Thus normalized linear sieve f(s)=2 exp(gamma)log(s-1)/s for 2<=s<=4, F(s)=2 exp(gamma)/s for 1<=s<=3. Uniform local product V_X(X^h)~exp(-gamma) S(X)/(h log X); deleting r,ell (which are polynomial large) changes by 1+o(1). Sieve dimension uniformly bounded by full Euler product; standard linear sieve weights density endpoints, no claim of actual distribution at theta=.58. Harmonic prime sums yield
 G/H_X >=1.96 int_a^b du/u [ log((theta-u)/h-1)/(theta-u)
 - c int_h^y (1-t/y)/(t(theta-u-t)) dt ] + R_R/H_X-o(1).
Density remainders uniform since s ranges stay fixed positive distances from boundaries; bounded harmonic masses. All signed mass nominally half ordinary AP main plus L_q/2 exact error, not an assumed half parity main.

Set D=theta-b. Lower parent bound A=log(D/h-1)/(theta-a). Upper penalty bound
 B=c[log(y/h)/D+(1/D-1/y)log((D-h)/(D-y))].
This follows by increasing denominator sensitivity in u and partial fractions; coefficient of second log is NEGATIVE since y<D, so use lower logarithm there to obtain upper bound. All domains positive with D-y>h and (theta-a-h)/h<3. At theta=.58, h=.146,y=.433, a=.0001,b=.0002, actual rational checks below.

## 4. Executed exact certificate
Container Python Fraction with 32-term atanh log lower/upper, geometric positive tail. Output c=433/299; parent s range 3.9712328767..3.9719178082; child min 1.00547945205. A lower=1.8778702822632136, B upper=1.7978067436273963, difference=.08006353863581726, margin using 1.96*(2/3) times difference=.10461635715080123. Exact assertions:
from fractions import Fraction as F
T,h,y,a,b=map(F,['.58','.146','.433','.0001','.0002'])
D=T-b
c=1/(3-1/y)
def logs(q):
 r=(q-1)/(q+1); v=r; s=F(0)
 for j in range(32):s+=2*v/(2*j+1);v*=r*r
 return s,s+2*v/(65*(1-r*r))
A=logs((T-b)/h-1)[0]/(T-a)
B=c*(logs(y/h)[1]/D+(1/D-1/y)*logs((D-h)/(D-y))[0])
assert 2<(T-b)/h and (T-a)/h<4
assert T-b-y>h and (T-a-h)/h<3
assert y>F(1,3) and y<D and h>2*b
assert A-B>F(8,100)
assert (A-B)*F(196,100)*F(2,3)>F(1,10)
Since log(b/a)=log2>2/3, G>= (.10-o(1))H_X+R_R. Therefore R_R>=(-.09-o(1))H_X suffices for G>= (.01-o(1))H_X>0. Compared to .651 gate, lower total level and larger safe nominal margin; remainder is DIFFERENT, not necessarily easier, because new negative marked upper family also needs signed control. No claim of optimality. Exploratory numerical scans (not proofs) prompted .58 choice; only exact final parameter certificate used.

## 5. What classical distribution does and does not resolve
The part of the ORDINARY discrepancy with q<=X^.49 is o(H_X) by ordinary BV plus bounded multiplicities: r is prime in small mark band; ell prime in larger band, d arbitrary squarefree, number of decompositions <=tau(q)^2, and weights bounded. Use Cauchy-Schwarz weighted BV with trivial progression error <=O(X tau(q)/q) and Euler-product divisor moments to preserve arbitrary log savings. Signed L_q part is not supplied even below .49 by ordinary BV. Above .49 the ordinary discrepancy also remains unknown for the actual moving residue X. Maynard's large-moduli II triply factorable .6, Lichtman's 66/107, and Maynard III uniform residues are relevant references retrieved https://arxiv.org/abs/2006.07088, https://arxiv.org/abs/2309.08522, https://arxiv.org/abs/2006.08250 ; none automatically supplies this exact signed moving-residue marked lower/upper coefficient combination. In particular an exponent comparison alone proves no admissibility. No latest sibling proof audit this round. The original bad-source R08/R09 and .30 branch remain separate. Next attack R_R, first factor actual signed Rosser/marked upper weights and exploit the combined one-sided residual, or use switched lower/upper bounds rather than absolute BV at all q. No Lean verification or final unconditional W15 proof. DESIGN_INCOMPLETE.
