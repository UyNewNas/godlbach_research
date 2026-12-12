# W15-D28 — conductor-weighted CRT projection for general rough denominators
2026-12-12. DESIGN_INCOMPLETE. Parent D27 50c7da1a007cd68e2e82d5cadeb910868a04cffd fetched. Keep exact D21/D23/D24/D27 source: X=N even, L=log X, H_X=C_X X/L², selected prime s in [X^.27,X^.275], n=sq in [X/2,3X/4), P^-(q)>=X^(2/9), g(n)=a2(n)-a1(n), actual marked multiplicities. Also valid separately for g=a1 or a2. P(theta)=sum_p w(p/X)e(p theta), w as D23. Goal all sufficiently large even X=p+rq with r=1 or prime, p,q prime and r²<=q unchanged. New local analytic derivation, subject to independent review, using only classical density and large sieves. No Lean, no shared STATUS/sibling edits, no R09 credit, no full minor bound.

## 1. Family and main conclusion
Fix 0<eps<2/9 and B,K>0. Put D=X^(9/25), z=X^(2/9). Let d range over ALL integers 1<d<=D with P^-(d)>=X^eps, not just prime powers or squarefree integers; k<=L^K, gcd(d,k)=1 for large X. Use full reduced rational arcs denominator dk, |beta|<=L^B/X. They are outside D23 major arcs, mutually disjoint, and (d,k) unique because k consists of only polylog-size primes. Write xi=v/k+beta, v unit mod k, and CRT u/d+xi (u unit mod d). The total integral of P G e(-X theta) over this family is
 E_rough(X)+O_(A,eps,B,K)(X L^-A) for every fixed A,
where E_rough is exactly the remaining primitive bad inverse-pair term on d|X described in section 5. No assumption that E_rough is small. This extends and replaces D27's prime-power family, not an additive saving. Denominators containing medium/small prime factors not captured by k<=L^K and d rough, all d>D, and broader arcs remain open.

## 2. Gauss conductor weight and energy
At fixed k,v,beta, expand P and G^unit_d (G restricted to gcd(n,d)=1) on unit residues using all characters mod d. A_chi and B_chi are their conjugate-character sums with the twist e(n xi). Exact reduced numerator kernel:
 K_d = phi(d)^-2 sum_(chi,psi) A_chi B_psi tau_d(chi) tau_d(psi) H_d(X,overline{chi psi}),
 H_d(X,eta)=sum_(u mod d)^* eta(u)e(-Xu/d).
As D27, the additive CRT formula gives this exactly. For a character induced by primitive chi* of conductor f|d, h=d/f, the classical identity tau_d(chi)=mu(h) chi*(h) tau_f(chi*) implies vanishing unless h squarefree and gcd(f,h)=1, and otherwise |tau_d(chi)|²=f. Include f=1 (principal), tau_1=1. Thus additive energy identity
 sum_u^* |P_chi-subspace(u/d+xi)|² = phi(d)^-1 sum_(chi in subspace) |A_chi|² |tau_d(chi)|²,
and same for G^unit_d. For live characters f/phi(d)<<_eps 1/h since d has at most (9/25)/eps distinct prime factors, all >=X^eps. Induced lift of each primitive character is unique per d. The sum over h<=D/f of 1/h is O(L).
Gauss formula external confirmation: search excerpts J. Ha, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/399D01BACEF178F1752950A25033382A/S0008414X00055504a.pdf and https://www.utupub.fi/bitstream/handle/10024/188714/s00208-023-02700-z.pdf?isAllowed=y&sequence=1 (Lemma 4.6). No PDF opened/analyzed. Formula also follows by CRT on prime powers: full local primitive tau norm sqrt(p^a), local principal tau=-1 for a=1, zero for a>=2, other imprimitive local tau zero.

## 3. Transfer good energy to imprimitive lifts, including exact coprimality
Use D26–D27 classical Montgomery density bounds, now over ALL primitive f<=D with polynomial-size prime factors. Verified both classical estimates on HTML https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12996 (displayed bounds in section 3); max coefficient min(3/(2-sigma),2/sigma)<=5/2 for sigma in [1/2,1]. Q=X^.361,T=X^.005, eta=C0 loglog X/log X. Bad primitive (f,chi*) if f>1 and some lift with any omega mod k<=L^K has a zero Re>=1-eta, |Im|<=T. Lift conductor retains f and all its polynomial-size prime factors, remaining conductor divides k. Thus witness identifies f and chi* uniquely, so total number bad <=L^C. f=1 treated separately, not a good nonprincipal character. Exact density margin 2-(5/2)(2*.361+.005)=73/400.
D27 good energy proof extends to these primitive f: smooth explicit formula and density at length X for P; for G use exact selected s prime and cofactor weight |b(q)|<=1, box freezing, then uniform good-character cancellation at S>=X^.27 and generic multiplicative LS at long length M>=c X^.725, since 2*.36=.72<.725. Boundary boxes and frozen phase errors have generic LS cost X² times arbitrary log savings. Uniform in fixed k,v,beta, choose C0 after all precision log exponents, so
 sum_good |A_f|²+sum_good |B_f|²<<_J X² L^-J
for primitive sums A_f,B_f, B_f restricted only to gcd(n,f)=1 by chi*(n)=0. Generic all primitive energies <<X² including f=1 (trivial extra term).
For prime P all p>X/4>D, hence A_chi=A_f for every lift. For G^unit_d, B_chi may differ from B_f by removing gcd(n,h)>1. This is NOT ignored. Inclusion-exclusion gives
 B_chi-B_f=sum_(a|h,a>1) mu(a) conjugate chi*(a) sum_m g(am)e(am xi) conjugate chi*(m).
All a coprime f and a>=X^eps, number divisors of h O_eps(1). Squaring, using bounded multiplicity g, then summing lifts with weight 1/h, get
 sum_(f,chi*,h) (1/h)|B_chi-B_f|²
 <<_eps L sum_(a>=X^eps,a<=D) (1/a) sum_(f<=D/a,chi* primitive) |sum_m g(am)e(am xi) conjugate chi*(m)|²
 <<_eps L sum_a (1/a)(X/a+(D/a)²)(X/a)
 <<_eps X² L X^(-2eps).
Here the large sieve length is O(X/a), coefficients fixed independent of f,h, and f=1 included by trivial estimate; D²<X. Consequently weighted good additive energies for P and G^unit_d over all d and u are <<X² L^-J, and all live energies <<X² L^C. Cauchy on actual additive numerator sums deletes all pairs with at least one good primitive conductor, with error <<_A X L^-A after beta integration and k,v summation. This handles arbitrary imprimitive lift multiplicities; no independent estimate for each large d is claimed.

## 4. Treat bad/principal pairs by CRT, not by global reflection norm
For each fixed pair of inducing characters of conductors f,g, each bad or principal (f=1), let l=lcm(f,g), d=l h0. Nonzero Gauss factors force h0 squarefree and coprime l; at every shared prime power of exponent>=2 both inducing local characters must be full conductor. CRT factors the kernel coefficient tau(chi)tau(psi)H_d/phi(d)^2 into local factors in modulus p^a, up to phases and unit twists that preserve magnitudes. Local cases:
- both principal: only a=1 possible, factor |c_p(X)|/(p-1)^2 = 1/(p-1)^2 for p∤X and 1/(p-1) for p|X;
- exactly one principal: only a=1; factor <=p/(p-1)^2 if p∤X and zero if p|X;
- both primitive: factor <=4 always, and <=4/sqrt(p) when p^a∤X by D27 valuation formula (also valid at a=1). When p^a|X it vanishes unless the product character is principal.
There are O_eps(1) local factors. Extra h0 primes have both principal, with absolute weight product of w_p=1/(p-1)^2 or 1/(p-1) according as p∤X or p|X. Sum_p>=X^eps w_p<<_eps X^-eps (X has O_eps(1) such prime divisors). Thus sum_(h0>1) product w_p <<_eps X^-eps, sum_(h0>=1) <=O(1). With trivial |A|,|B|<<X (even for G^unit_d), this removes all h0>1 across all bad/principal pairs, since there are only polylog many. For h0=1, if f!=g, a local mixed principal factor gives X^-eps saving. If f=g=d>1 but d∤X, at least one local primitive factor gives X^-eps/2 saving. f=g=1,d=1 excluded. All these terms negligible after integration, uniformly X. Only f=g=d|X, both primitive bad, inverse-pair product principal survives.
Note this argument does not require bad characters to be real, unique, or individually small.

## 5. Exact residual
For d|X, H_d(X,eta)=phi(d) 1_(eta principal). For primitive inverse pair tau_d(chi)tau_d(bar chi)=chi(-1)d. Therefore remaining
 E_rough(X)=sum_(1<d<=D,d|X,P^-(d)>=X^eps) sum_(k<=L^K) sum_(v mod k)^* int_(|beta|<=L^B/X)
 e(-X xi) d/phi(d) sum_(chi primitive mod d, chi and bar chi bad) chi(-1) A_chi B_bar_chi d beta.
In this expression B restricted only to gcd(n,d)=1 (primitive character automatically enforces it). Number of d dividing X is at most 2^floor(1/eps): the total number of prime factors of X >=X^eps with multiplicity <=1/eps, and product(a_i+1)<=2^sum a_i. No bound or favorable sign for this residual claimed. If no such bad primitive divisor conductor, this entire generalized arc family negligible. This condition cannot be imposed on arbitrary X.

## 6. Nonunit components on d: complete separate deletion
All n in g support have each prime factor >=z. Since D<z², each d contains AT MOST ONE prime r>=z, necessarily to exponent 1, d=r t with (r,t)=1, all t primes below z. Hence G=G^unit_d+F_r on those d, F_r(theta)=sum_(r|n)g(n)e(n theta). If no such r, G^unit_d=G. This is exact; no matching part counted twice. Work on CRT u_r/r+u_t/t+xi. F_r independent of u_r. Split P into components according to whether its character is principal on the r slot, and then good/bad primitive conductor for its nonprincipal-on-r part.
Principal-on-r projection equals -P(u_t/t+xi)/(r-1) (because p is unit mod r and averaging its additive phase on units yields -1/(r-1)). Summing u_r yields exact factor -c_r(X)/(r-1). For fixed r and xi, use additive large sieve on t<=D/r:
 sum_(t,u_t^*) |P(u_t/t+xi)|² << (X+(D/r)²) X <<X²,
 sum_(t,u_t^*) |F_r(u_t/t+xi)|² << (X/r+(D/r)²) X/r <<X²/r².
For the second estimate write n=r m and note u_t -> r u_t is a permutation of units; twist e(rm xi) fixed, coefficients |g(rm)| bounded. t=1 convention included. Hence total principal-on-r numerator contributions summed r are bounded by
 X² sum_(r>=z) |c_r(X)|/[r(r-1)] <<_eps X² X^(-2/9),
using sum r^-2 and at most O(1) primes r>=z dividing X.
For remaining P nonprincipal-on-r, all live f contain r. Good additive energy over all d,u <=X² L^-J by sections2–3. The F_r additive energy over same family is
 sum_r (r-1) sum_(t,u_t^*) |F_r(u_t/t+xi)|² << X² sum_r 1/r <<X² L.
Cauchy gives arbitrary log saving. For bad P part, only polylog many r can occur: each r>=z must divide the conductor of some bad primitive character, of which there are L^C and each contains O_eps(1) prime factors. On this restricted r family the F_r energy is <<X² z^-1 L^C, while P total energy <<X² L^C. Cauchy gives power saving X^(-1/9) before integration. Thus all nonunit components, including partially matching large prime factors of a composite d, have total O_A(X L^-A). This proof does not apply if d contains two or more primes >=z; the strict D<z² gate is essential. This replaces overlapping D25/D27 matching deletions within current family, not additional credit.

## 7. Remaining positive proof gates
D24 G=F2-F1 main <=-.00206 H_X and sufficient minor upper <=.00190 H_X unchanged. D27 independent F1 direct main >=.0119 H_X and sufficient minor lower >=-.0117 H_X unchanged. Each has its own E_rough from section5 with corresponding g. Full family deletion up to E_rough leaves nonresonant complement and exceptional divisor term. For signed G a sufficient estimate E_rough + remaining minor <=.00189 H_X gives eventual >=.00016 H_X with reserve. For direct F1 gate require corresponding lower estimate, not same inequality. No positivity credited. The new family does not address all denominators even below .36; mixed middle/small-factor denominator families, larger beta and d>.36 are still outside. Do not infer any full-N theorem from this local deletion. Need next attack on actual large-denominator/nonresonant correlations, and exceptional divisor profiles (possibly combined prime-pair and prime-semiprime routes). Classical density is not a GRH assumption. No claim of priority.

## 8. Actual finite checks
Executed /tmp/w15_d28.py in container (Python, NumPy, SymPy, Fraction). Enumerated characters of d=15,21,35,45,63,75,105,135,175,225 using local primitive roots and CRT. Verified 504 Gauss conductor magnitude/vanishing checks, 100 exact-identity numerical evaluations of the full CRT kernel vs direct additive numerator sum on signed test residue vectors, 181930 local kernel-bound checks for mismatched conductors and full primitive pairs at d not dividing X. Tolerances 1e-8 for norms and 1e-6 for full identity. Exact rational checks .725-.72=1/200, 2*(2/9)>.36, density margin 73/400. These are finite numerical checks not formal complex proofs or asymptotic prime distribution experiments. No Lean. DESIGN_INCOMPLETE.
