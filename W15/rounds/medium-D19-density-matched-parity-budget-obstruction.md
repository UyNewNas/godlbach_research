# W15-D19 — density-matched parity model and hard stop for independent rank subtraction
2026-12-12. DESIGN_INCOMPLETE. Parent 581b1c2aa25938e8ccd94da54e730d37f99725ef (fetched D18); D17 fba2b295e9e167c5bf7b1071d0900e794f7d9c89. Read W15/STATUS.md; no shared edits. Original all sufficiently large even N=p+rq with p,q prime, r=1 or prime and r²<=q unchanged. Independent alpha=2/9 direct branch. This is a rigorous obstruction to a specified input-only lower-certificate architecture, not a counterexample to the actual Goldbach target or to stronger coupled arithmetic arguments. No new positivity, no Lean.

## 1. Density-matched parity models on actual integers
Take X=N=2^j tending to infinity (sufficient to bound any universal lower certificate), central I=[X/2,3X/4), L=X/4, P=number of primes in (X/4,X/2]~L/log X. H_N=C2 X/log²X since N has no odd prime factors. Write C2=prod_(p>2)(1-1/(p-1)^2). For odd n define
 w(n)=prod_(p|n)(p-1)/(p-2)=sum_(k|n) g(k),
 where g(k)=mu²(k) prod_(p|k) 1/(p-2) on odd k, zero on even k. On I set nonnegative weights
 a_±(n)=(2 C2 P/L) 1_(n odd) w(n)(1±lambda(n)),
 lambda(n)=(-1)^Omega(n).
The baseline without parity mask is a_0. All are weighted actual integers, NOT actual shifted primes. Classical Liouville sum arbitrary log savings follows from classical PNT zero-free region, e.g. Kevin Ford sieve notes https://ford126.web.illinois.edu/sieve2023.pdf ; sum over odd m also has arbitrary log saving since sum_even lambda(m)=-sum_(t<=x/2) lambda(t). Related framework Ford–Maynard https://arxiv.org/abs/2407.14368 and Matomaki–Zuniga-Alterman https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C (abstracts reviewed; no specific theorem imported). No PDF analyzed in this round. Model argument supplied independently.

## 2. Full weighted divisor remainder proof (not just local heuristics)
For odd squarefree d, the unmasked raw w sum over odd multiples of d in I is
 L/2 sum_(k odd) g(k)/lcm(d,k) + error.
Euler product main:
 sum_k g(k)/lcm(d,k) = (1/C2) prod_(p|d)1/(p-1).
Indeed outside d local factor 1+1/[p(p-2)]=(p-1)^2/[p(p-2)]; replacing local with p^-1(1+1/(p-2)) changes the ratio to 1/(p-1). For even d both counts and intended density zero. Hence normalized main exactly P prod_(p|d)1/(p-1). Need control total weighted error, including arbitrary fixed divisor powers, as in D17.
Truncate k<=X in actual count, floor error O(sum_(k<=X)g(k))=O(log^C X), by Euler product and Mertens. Infinite main tail bounded by Rankin: for any Y>=1, eps>0,
 sum_(k>Y) g(k)/lcm(d,k)
 <=Y^(-1/2)/d sum_k g(k) gcd(d,k)/sqrt(k)
 <<_eps Y^(-1/2) d^eps/d.
Proof: Euler product over p not dividing d has convergent factors 1+1/[(p-2)sqrt(p)], and factors at p|d are 1+sqrt(p)/(p-2), product O_eps(d^eps). Thus the tail at Y=X contributes O(X^.5 d^eps/d). Summing d<=X^theta with tau(d)^K, fixed theta<1, gives O(X^theta log^C X+X^(.5+theta eps) log^C X), a fixed power saving if eps sufficiently small. This proof works uniformly for positive subintervals of [1,X], with absolute ambient-scale errors. Normalization 2 C2 P/L~2 C2/log X does not spoil savings.
For parity term, expand same convolution. For k<=X^delta, choose delta>0 with theta+delta<1, l=lcm(d,k)<=X^(theta+delta), and lambda(lm)=lambda(l)lambda(m) for odd m. Classical Liouville bound on scaled interval gives
 |sum_(m odd, lm in I) lambda(m)| <<_A (X/l) log^(-A) X,
 since endpoints polynomially large; for subinterval use endpoint summation (including shorter endpoints by trivial bound). Sum k<=X^delta with g(k), using sum g(k)/l<=log^C X/d. For k>X^delta, count trivially <= X/l since n positive <=X, and apply Rankin bound above, giving O(X^(1-delta/2) d^eps/d). Sum weighted d, choose theta eps<delta/4 and arbitrary A. Thus for either parity model and every fixed theta<1, K,L0>0,
 sum_(d<=X^theta,squarefree) tau(d)^K |sum_(d|n) a_±(n)-P gamma(d)| <<_(theta,K,L0) X/log^L0 X,
 gamma(d)=prod_(p|d)1/(p-1) for odd d, gamma(d)=0 for even d.
Same conclusion for a0. This includes all D17 ordinary fixed-mark/child queries whose total divisor is <=D, not just individual prime marginals. The model weights are not 0/1 indicators but nonnegative, and indeed bounded by 1 for large X: w(n)<<loglog X uniformly by usual prime-factor product bound, so a_±<<loglog X/log X. This latter fact not necessary.

## 3. All positive switched upper constraints used by D17 are respected
For any fixed positive exponent floor c and actual nonnegative labelled prime-product/rough-quotient multiplicity rho(n) supported on P^-(n)>=X^c, have w(n)=1+O_c(X^-c), since Omega(n)<=1/c. On such support a_±(n)<=(4+o(1)) C2/log X. Hence
 sum_n a_±(n) rho(n) <= (4+o(1)) C2/log X sum_n rho(n).
This is strictly below D17 classical switched cap (8+o(1)) C2/log X * unsifted product mass. It applies to any fixed finite collection of W1/W2 positive switched queries on this polynomially rough actual integer support, including fixed prefix/label geometry and all bounded nonnegative weights. Squareful rough n mass is o(H_N): count O(X^(1-c)), weights bounded on rough support. Thus pointwise inequalities, divisor data, and these switched upper constraints alone cannot distinguish these models from a permitted abstract source. This is NOT a model satisfying all arithmetic facts about the original prime indicator; in particular no actual prime support or coupled Type II theorem is claimed. D18's reverse-source analysis is used only through its separately computed numerical cap, not claimed to hold as an entire synthetic coupled system. Scope of obstruction is an independent lower proof for rough mass based on D17 inputs and the separate subtraction of fixed numerical rank costs. It does not apply if a new argument correlates the lower and upper estimates or exploits extra actual prime information.

## 4. Sharp elementary ceiling on rough lower certificates within this model class
Take alpha=2/9. In a_+ model the odd Omega ranks 1 and 3 vanish identically; rough squarefree n has Omega<=4, hence ranks 2 and 4 alone survive. Their weighted densities are (4+o(1))C2/log X. Using PNT on true integer prime-product factors as in D17, unordered rank-two unsifted count is (L/log X) log((1-alpha)/alpha)=(L/log X) log(7/2), with equality boundary negligible. Rank-four count is (L/log X) I4/24, I4<=1/16 as proved in D17. Thus
 limsup A_rough(a_+)/H_N = log(7/2)+I4/24 <= log(7/2)+1/384 < 1.255368.
Any universal lower coefficient for the actual rough source derived only from the model-compatible input class must not exceed this ceiling. This does NOT establish an upper bound for the genuine shifted-prime rough count. It bounds what that particular input class can certify uniformly, even with arbitrarily many finite feedback steps. Not a general parity obstruction to 1+1.5: the even model retains genuine imbalanced rank-two integers. Its target-positive mass is log(7/4), obtained by integrating alpha<=t<=1/3; hence the model actually allows positive target mass and cannot disprove a coupled lower argument.
D18 current bad2 numerical upper is U2=2 log2-10^-14. The ceiling is lower than U2 by >.1309 H_N. Even if R3 and R4 costs were set to zero, independent subtraction with this U2 cannot prove positivity using only the above lower inputs. No statement that actual B2 is at least U2; U2 is a certificate upper cost, not true mass. The D17 gain .00309 is not lost; it remains a valid local improvement, but iterating lower seeds alone with fixed upper costs cannot finish this branch.

## 5. Quantify useful replacement supplier (necessary within this budget template)
Retain R3 upper formula U3=I3/3 from K3=8, and R4 bound U4=1/192. If new bad2 switched coefficient K2 replaces 8, its upper cost is K2 log2/4 (central interval). Necessary for this independent budget to have a chance even at the model ceiling:
 K2 < 4 (log(7/2)+1/384-I3/3-1/192)/log2.
I3=2 int_(a)^(1-2a) log((1-t-a)/a)/[t(1-t)] dt, a=2/9, by integrating the second exponent. Exact directed interval computation gives 1.6270696563639009<=I3<=1.6305261781238929 (display rounding). In particular RHS <4.085 (strict exact Fraction check <4.09, numerical rational display 4.08457118233). Therefore even improving switched K2 from 8 to sibling 6.7619 would not suffice IF all other upper costs are unchanged and lower uses only current inputs. This is necessary, not sufficient. Alternatively without improving K2, must abandon independent subtraction, introduce new genuine coupled input or alter cutoff/weight architecture while preserving arithmetic target. For current actually certified lower .44937, U3 alone (.54293 approx) is already too large; both R3 and base need improvement. No claim that K2<4.085 alone proves theorem.

## 6. Actual checks
Executed /tmp/w15_d19.py with Python Fraction and sympy on container. 1024 cells for I3; per cell numerator log decreasing, denominator t(1-t) bounded by endpoints and 1/4 if crossing t=.5. Atanh 32-term log lower and geometric tail upper, outward rounding 10^-15. Computed:
 I3 [1.6270696563639009,1.6305261781238929]
 model ceiling upper 1.2553671351620346
 bad cap minus model ceiling >.13092722595784534 (rounded display)
 allowed B2 <.707802249707401
 K2 threshold <4.084571182331679 (rounded display; safe <4.085).
 Exact assertions cap<1.255368, gap>.1309, Kcrit<4.09 passed. Formula reproducibility:
 a=F(2,9); h=(1-3*a)/1024; lo=hi=F(0)
 for i in range(1024):
   l=a+i*h; r=l+h
   dmin=min(l*(1-l),r*(1-r)); dmax=F(1,4) if l<=F(1,2)<=r else max(l*(1-l),r*(1-r))
   lo+=2*h*down(logbounds((1-r-a)/a)[0]/dmax)
   hi+=2*h*up(logbounds((1-l-a)/a)[1]/dmin)
 cap=logbounds(F(7,2))[1]+F(1,384)
 allowed=cap-lo/3-F(1,192)
 Kcrit=4*allowed/logbounds(F(2))[0]
 where logbounds(x) uses y=(x-1)/(x+1), sum 2*y^(2j+1)/(2j+1) for j=0..31, upper adds 2*y^65/(65*(1-y²)), outward down/up to denominator 10^15. Also checked 1514 exact finite local density and divisor expansion identities (all odd m<3000 and seven primes 3..19). Tests validate arithmetic, not asymptotic prime correlations.
Restart: prioritize same-mask signed joint inequality or materially stronger switched upper supplier, not more lower-only W1/W2 polishing. Retain original R09 line independently; previous D13 annulus and conditional certificates unchanged. No shared STATUS edit, no Lean, DESIGN_INCOMPLETE.
