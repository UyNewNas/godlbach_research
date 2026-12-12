# W15 — reverse signed BV, global prefix proxies and a paid near-half tail
2026-12-13. Parent STATUS blob 3e0a2a070f42e702e77680c53415f8ab39e20932, commit 878495fb3fd120e9aa2586d934f192f241b3085e. DESIGN_INCOMPLETE. Preserve user's primary V_X four/five-prime criterion and every sufficiently large even X=p+rq, p,q prime, r=1 or prime, r^2<=q. Read current STATUS; inherit actual .495 signed-sieve alternative and asymmetric squarefree Type I removal. This round proves reverse signed BV from actual short coefficient SW, extends short-divisor proxy elimination to ALL Type II dyads, and pays a genuine signed bound for near-half B2. It does not prove the remaining signed residual, V_X lower, or original manuscript root/tail inputs. No Lean or sibling edits.

## 1. Setup
I=[X/4,3X/4], L=log X, H=S(X)|I|/L^2. B=bad squarefree semiprimes a<b<a^2 with a>=X^.17, union ordered distinct-prime triples a<b<c with a>=X^.17, products in I. U(n)=sum_{d|n}rho(d) actual .495 Rosser upper polynomial, nonnegative, |rho|<=1. T=floor(X^.001). alpha(Q)=mu(Q)U(Q), gamma(s)=mu^2(s) sum_{b|s,b>T}mu(b).
F_X(n)=1_(n in I) sum_{Qs=n,Q>X^.497,s>T,(Q,s)=1}alpha(Q)gamma(s), F^circ_X=F_X 1_(n,X)=1. Divisor-bounded (<=tau(n)^2 on actual coprime decompositions) and squarefree composite-supported. Original W_* H=sum_{n in I}mu(n)U(n)B(X-n)=sum F_X^circ(n)B(X-n)+o(H), by squarefree Type I cancellation and removing B values sharing X (prime divisor >=X^.17, power-small weighted mass). Previous sufficient gate S_clean>=(-.12-o(1))H, conditional on original root lower/tail upper, gives .00557705 H margin. None of that is newly claimed as actual positivity.

## 2. Reverse signed BV at every fixed inner half-level
Lemma: for every fixed eps>0,A>0 and fixed integer k>=0,
 sum_{q<=X^(1/2-eps)} tau(q)^k max_{(r,q)=1,J subset I} |sum_{n in J,n=r mod q}F_X^circ(n)| <<_{A,eps,k} X L^-A.
J is an arbitrary subinterval; bound is on signed sum, INCLUDING principal part, not only discrepancy. Proof with full details of tail and endpoints follows.

Set delta=min(eps/4,.00025), C0=X^delta. Expand (Q,s)=1 by sum_{c|Q,c|s}mu(c), since original mu(Q),mu^2(s) support squarefree Q,s. For reduced r mod q, any discarded c>C0 must be coprime q, and c^2|n. The absolute expanded weight per n is bounded by a fixed divisor power, hence by X^eta for arbitrary fixed eta. For each q, even with the max over r and J, sum over c>C0 up to sqrt X of X/(qc^2)+1 bounds positions, using CRT. Thus tail summed over all q is
 << X^eta (X/C0 log X + X^(1-eps)).
Additional fixed divisor-power weights on q may be absorbed by reducing eta, retaining a power saving. DO NOT multiply only the total unweighted squareful mass by the number of moduli; that would fail.

For c<=C0, squarefree c, write Q=cv,s=cw and n=c^2vw. After gcd inversion the two coefficients are exactly
 alpha_c(v)=mu(v)U(cv)1_(v,cX)=1,
 gamma_c(w)=mu^2(w)1_(w,cX)=1 sum_{b|cw,b>T}mu(b).
Terms with (c,X)>1 vanish by the n coprime restriction; with (c,q)>1 no reduced AP. Retain fixed independent cuts cv>X^.497, cw>T. Split into dyads v~M,w~N, MN~Y=X/c^2, both fixed positive powers of X: M>>X^(.497-delta), N>>X^(.001-delta), Y^1/2>=X^(.5-delta). Coprime conditions v,w with cX absorbed individually. Norms ||alpha_c||_2<<tau(c) sqrt(M)L^C and ||gamma_c||_2<<tau(c) sqrt(N)L^C. All fixed endpoint cuts permitted.

Gamma_c absolute SW on every residue q0<=L^B and arbitrary auxiliary integer k0<=X^C: sum over any interval in its dyad, with (w,k0)=1, << tau(c) N L^-A. Indeed split b=b0 b1,b0|c,b1|w, w=b1 h and b1>T/b0>>X^(.001-delta). Squarefree support imposes gcd(b1,h c k0 X)=1. Reduce any congruence on w to a congruence on b1 after gcd division. Ordinary Mobius SW with auxiliary coprimality applies: for coprimality M0 use mu 1_(.,M0)=1=mu*h, h the indicator of M0-smooth integers; short h<=sqrt(length) uses SW, long h harmonic tail bounded by Rankin and prod_{p|M0}(1-p^(-7/8))^-1=X^o(1). Nonprimitive residue handled by stripping its gcd with logarithmic modulus, zero if gcd not squarefree, and adding stripped gcd to auxiliary coprimality. Sum over h via harmonic mean and b0|c. This is previous actual gamma lemma, with delta possibly smaller; no RH.

For each c, reduced AP n=r mod q corresponds to vw=r inv(c^2) mod q. Character orthogonality, induced primitive conductor f dividing q, q=fe. Because a character induced from psi modulo f has values psi(v)1_(v,e)=1, retain this inducing coprimality in both coefficients. Using phi(fe)>=phi(f)phi(e), triangle inequality reduces nonprincipal contribution to sum over e of 1/phi(e) times primitive-character products with f<=Qmax/e, Qmax=X^(.5-eps). For small f<=L^B, fix v, use gamma_c SW with auxiliary e and sum over residues (cost f), while the product endpoint merely restricts w to an interval. This also handles principal f=1 for every e=q. Sum |alpha_c(v)| and 1/phi(e) with log losses; choose SW precision arbitrarily large. Principal terms are thus small even though alpha_c need not have SW.

For large f~R>L^B apply primitive multiplicative large sieve separately to the two coefficients and Cauchy, with factor 1/R from 1/phi(f) vs f/phi(f). A rectangular block, after absorbing log powers, contributes at most
 tau(c)^2 sqrt(MN)/R * sqrt((M+R^2)(N+R^2))
 <= tau(c)^2 MN [1/R+1/sqrt(M)+1/sqrt(N)+R/sqrt(MN)].
Reference actually retrieved this round: Liu–Park–Song 2017, Lemma 3.1 and Thm 3.2, https://link.springer.com/article/10.1007/s40993-017-0089-3 ; the underlying Bombieri–Friedlander–Iwaniec large-sieve argument. This proof checks the needed hypotheses directly rather than invoking a theorem on arbitrary coefficients.

Max product endpoint J is legitimate: for large f separate 1_(vw<=z) with truncated Perron at half-integer floor(z)+1/2, real part 1/L, height X^4. On actual dyads vw~Y, z in product range, distance of log((floor(z)+1/2)/(vw)) from zero >>1/X. Standard truncated Perron error O(X^-3) per term; summing coefficient masses and moduli is negligible. Outside product range use whole rectangle or zero. Integral absolute envelope 1/|1/L+it| has O(L) norm up to height X^4; multiplying coefficients by v^-it,w^-it preserves L2 norms. Take absolute integral BEFORE maximum endpoint, since endpoint-dependent factor has uniformly bounded modulus. This handles all large-conductor endpoints without applying SW to high twists. Small conductors and principal were treated directly with interval SW, not Perron twists. Difference of two prefixes gives arbitrary J. All independent interval cuts and coprimality remain.

R/sqrt(MN)<=O(X^(-eps+delta)), 1/sqrt(M),1/sqrt(N) power-small. Choose B large, sum conductor dyads and e (harmonic reciprocal phi polylogs), then sum original dyads and c with sum tau(c)^2/c^2 finite. This gives unweighted arbitrary-log result. For fixed divisor-power weights tau(q)^k, Cauchy with the unweighted bound and trivial Shiu divisor-mean AP majorant max |sum F|<<X/q L^C, on reduced residues and q<=X^(.5-eps), yields weighted version, because sum tau(q)^(2k)/q polylog. The latter majorant follows |F|<=tau(n)^2 and standard Shiu multiplicative upper bound on I (reference https://arxiv.org/abs/2508.17217, for context). All error bounds fixed X, no center averaging. The special .499 version from the beginning of this turn is included. This is a local distribution theorem for the actual signed F, NOT pointwise cancellation of F*B.

## 3. All short-divisor models are annihilated
Corollary: for any fixed eps>0, C, and family of functions w_d(m) on I with sup norm+total variation <=tau(d)^C L^C (including X-dependent fixed coefficients and interval cuts), supported d<=X^(.5-eps),
 sum_{m in I} F_X^circ(X-m) sum_{d|m} w_d(m)=O_A(X L^-A).
Exact reordering: d|m iff n=X-m=r mod d, r=X. If (d,X)>1 no terms because (n,X)=1. Otherwise use reverse BV with bounded-variation partial summation. This eliminates polynomial-size divisor proxies on ALL actual dyads, not only N<=X^.16 and not only the one-point-mass model of prior round. This does not say B itself is represented by such a proxy or that the residual is small.

## 4. Short-prefix genuine-prime residual, plus balanced triple residual
Choose eps=.0001, Qmax exponent .4999, p0=.4997, D=floor(X^.0001). Let B_short consist of B2 with a<=X^p0 and B3 with ab<=X^p0. Distinguish prefix rank:
- u=a prime, long integer t in I/u with a<t<a^2;
- u=ab with true primes X^.17<=a<b, ab<=X^p0, long integer t in I/u with t>b.
Only true t prime contributes original B_short. Every actual tuple unique in its rank, each long t>>X^(1-p0)>D, and prefix product u coprime X on contributing terms. Define P_D(t)=sum_{d|t,d<=D}mu(d)log(t/d)/log t and E_D=1_prime-P_D. For t prime in this range E_D=0 exactly. Expand P_D. Modulus u d<=X^.4998 < X^.4999; grouping labels costs fixed divisor powers, and weight log(t/d)/log t and interval conditions have O(1) sup+variation (t=m/u). Corollary gives
 S_short := sum_m F_X^circ(X-m)B_short(m)
 = R_short + o(H),
 R_short=sum_{u,t in actual prefix/window domain} F_X^circ(X-u t) E_D(t).
All nonzero summands now have composite first integer X-ut (by support of F) and composite long t. No automatic sign and no estimated bound on R_short.

B_bal consists of actual triples a<b<c with ab>X^p0. For every smallest prime p=a<=X^(1/3), define A_p(k)=1_{p k in B_bal, P^-(pk)=p, gcd(pk,X)=1}. Thus A_p means k=b c with p<b<c and p b>X^p0, central pk. Let omega_p=p sum_k A_p(k)/|I|<=2 and P0=prod_{l<=loglog X} l, D0(k)=1_(k,P0)=1 / (phi(P0)/P0), i.e. normalized periodic density. Remove p dividing X; true B values sharing X were negligible. The model sum_{p|m}omega_p D0(m/p) is annihilated by the corollary on ALL dyads: expand D0 by divisors of P0, p d<=X^(1/3+o(1)), coefficients bounded by log powers, p coprime P0. Hence
 S_bal=R_bal+o(H),
 R_bal=sum_{p,k: pk in I} F_X^circ(X-pk)[A_p(k)-omega_p D0(k)].
This retains true two-prime centered coefficient at balanced p. No further Gram upper or two-true distribution inferred. Prior polynomial-mark Gram calibration on N<=.16 is no longer needed just to subtract this model in signed first moment. It remains valid as local Gram information, not a bound for R_bal.

## 5. Genuine paid bound for near-half B2 tail
Remaining B_tail are bad semiprimes a>X^p0, a<b<a^2, central. Cannot simply omit them from signed F sum or declare their fixed exponent mass o(H). Apply independent earlier squarefree Type I removal to this particular bottom sequence: its proof uses only weighted classical half-level BV with arbitrary precision and all prime factors >=X^.17. Those hold for B_tail by ordinary restricted two-prime convolution BV and the same interval/order/angular grid, with strict power margin. All principal arithmetic of I_sf is unchanged, with |B_tail| instead of |B|. Thus
 sum_m F_X^circ(X-m) B_tail(m)
 =sum_m mu(X-m)U(X-m)B_tail(m)+o(H)
 >=-sum_m U(X-m)B_tail(m)+o(H).
This lower bound uses U>=0, no assertion F itself has fixed sign. Ordinary linear upper sieve with .495 level, cutoff .18 and classical BV gives latter unsigned sum <= (2/.495)(I_tail+o(1))H where
 I_tail=int_p0^.5 da/[a(1-a)] = log((1-p0)/p0).
Use PNT and partial summation on the two actual prime factors, central mass |I|/L times I_tail; ordering imposes a<=sqrt m and a^2>b automatic in this range for large X; fixed-factor endpoints change exponents O(1/L). The correct coefficient in H normalization follows from same dimension-one density as preceding .495 report. All primes of sieve alphabet <X^.18, below both actual tail primes, local primitive mean exact; coprime X corrections power-small. 
Executed exact rational upper bound (24 atanh terms and geometric remainder): I_tail<=.0012000001440000312 (display rounded); fee <=.0048484854303031556 H < .0049 H. Strict assertion passed. This is a REAL local signed lower bound on the omitted tail, not its actual lower asymptotic or a negligible tail. Choosing smaller fixed epsilon and shorter positive D permits making fee arbitrarily small FIXED, but do not choose X-dependent exponent margins or assert o(H) without proof.

## 6. Revised gate and actual checks
Combining exact disjoint partition and paid tail:
 S_clean >= R_short+R_bal-.0049 H+o(H).
Sufficient joint bound R_short+R_bal>=(-.115-o(1))H implies S_clean>=(-.1199-o(1))H, which supplies previous -.12 criterion and its conditional .00557705H positivity. This is a new explicit residual target, not proved, not additive to other alternatives, and still conditional on user's original analytic root/tail inputs. Main V_X criterion not changed. We do not claim ordinary marginal BV proves either residual; rank3 balanced part remains true two-prime correlation, and short branch remains double-composite signed compensation.

Actually executed /mnt/data/w15/reverse_bv_checks.py. Output: half-level margin .000075, short factor margin .000975, tail density and fee as above, total loss budget .1199, 640 exact reduced AP square-CRT checks, 440 exact signed divisor-model rearrangements with interval-dependent weights. All assertions passed. Tests establish finite algebra and budget only; no claim of numerical validation of asymptotic BV or signed residual. No Lean or sibling edits. Next attack R_short and R_bal in joint direction, particularly balanced true two-prime centered coefficient, not another repeat of marginal Fourier or local-density centering. DESIGN_INCOMPLETE.
