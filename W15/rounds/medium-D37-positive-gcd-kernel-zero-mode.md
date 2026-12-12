# W15-D37 — positive-definite gcd kernel and cancellation of the long Type-II zero mode
2026-12-12. DESIGN_INCOMPLETE. Parent D36 cb90a09507f80f95907147004f52c38d5b15d57a. Same X=N even, L=log X, R=X^(34/125), M=X^(91/125), marks r,s prime in [R,1.1R], q in J=[.55M,.60M], p_r=X-rq, r!=s, W(q)=sum_{l|q}c_l original nonnegative D31 Selberg square, l<=X^.224, |c_l|<=3^omega(l). U_l=X^.225/l, V=X^.001, J_l(n)=1/log n sum_{a|n} alpha_l(a), alpha_l(a)=sum_{dc=a,d>U_l,c>V}mu(d)Lambda(c). Original goal unchanged. No Lean, no STATUS/sibling edits, no global positive credit. New result: exact positive-definite gcd kernel factorization and a uniform Möbius-tail estimate that kills the zero Poisson mode, conditional only on the already stated D36 smooth/separable setup and D34 prime-mark supplier. Nonzero long frequencies remain open.

## 1. Exact arithmetic kernel factorization (PSD / feature map)
For all positive integers a,b, with g=(a,b),
 K(a,b):=1/([a,b] phi(g))
 =1/(ab) sum_{h|g, mu^2(h)=1} 1/phi(h).              (1)
Proof prime by prime. If p divides neither a nor b, local factor 1. If p divides exactly one, with exponent m, both sides give p^-m. If p^i||a,p^j||b with i,j>=1, RHS local is p^(-i-j)(1+1/(p-1))=p^(-i-j+1)/(p-1), equal to 1/(p^max(i,j) phi(p^min(i,j))). Therefore (1) exactly.
Consequently, for any real sequence z_a and any real common weight w_a(q),
 sum_{a,b} z_a z_b w_a(q)w_b(q) K(a,b)
 =sum_{h squarefree} 1/phi(h) [sum_{h|a} z_a w_a(q)/a]^2 >=0. (2)
For complex weights use conjugation on the second copy. This is a Gram/feature-map decomposition of the gcd kernel; it is not an inequality obtained by taking absolute values. The exact kernel in D36 is K because q CRT contributes 1/[a,b] and the small-gcd prime-mark congruence r=s mod g contributes 1/phi(g).

## 2. Uniform excluded-prime Mertens interval lemma
For Q<=X^2 and X^eta<=y<=z<=X^C (fixed eta,C>0), define
 M_Q(y,z)=sum_{y<n<=z,(n,Q)=1} mu(n)/n.
Then for every A>0,
 M_Q(y,z) <<_{A,eta,C} (log X)^-A, uniformly in Q.
Proof: let g_Q(m)=1 if every prime divisor of m divides Q, else 0. Euler products give mu(n)1_(n,Q)=1 = (mu*g_Q)(n). Thus
 F_Q(x):=sum_{n<=x,(n,Q)=1}mu(n)/n
 =sum_{m<=x, P+(m)|Q} 1/m F(x/m), F(t)=sum_{k<=t}mu(k)/k.
For m<=sqrt x, PNT zero-free-region form gives F(x/m)<<_A(log x)^-A, and sum_{P+(m)|Q}1/m=prod_{p|Q}(1-1/p)^-1<<loglog(3Q). For m>sqrt x, bound by x^-1/4 prod_{p|Q}(1-p^-3/4)^-1=x^-1/4 X^o(1), uniformly Q<=X^2 (the product is X^o(1) since product of distinct primes dividing Q is <=Q). Hence F_Q(x)<<_A(log X)^-A; subtract endpoints for M_Q. This uses only classical PNT/Mertens estimates, no GRH.
Partial summation version: for a smooth w on [y,z] with ||w||_infty+TV(w)<=X^o(1)L^C, the weighted sum is O_A(X^o(1)L^{C-A}). The D36 dyadic smooth weights w(dc), after extracting the common prime-mark density, have this bounded-variation property uniformly in q and c.

## 3. Exact factorization of the Type-II one-point feature
For squarefree h coprime to Xl, put h_p=h/(h,p) when c=p^j. Since c is a prime power,
 h|dc iff h_p|d.
For each c=p^j>V with c<=X/U_l, write d=h_p v. Since mu(d)!=0 forces (v,h_p)=1, and d is coprime to Xl, we get
 sum_{U_l<d<=X/c, h|dc, (d,Xl)=1} mu(d)/d
 =mu(h_p)/h_p
  sum_{U_l/h_p<v<=X/(c h_p), (v,Xl h_p)=1} mu(v)/v.       (3)
All nonempty intervals have both endpoints >=U_l/h_p. Choose kappa_g=1/2000=.0005 and restrict h<=X^kappa_g. Since U_l>=X^.001, both endpoints >=X^.0005. The uniform lemma with Q=rad(X l h_p)<=X^1.225 therefore makes (3) O_A(L^-A/h_p).
Define the one-point feature
 T_{l,h}:=sum_{a<=.45X,h|a,(a,Xl)=1} alpha_l(a)/a.
Expanding c=p^j and applying (3),
 |T_{l,h}| <<_A L^-A sum_{p^j<=X/U_l} (log p)/(p^j h_p).
Split p∤h and p|h:
 sum_{p∤h,j} log p/(h p^j) << L/h;
 sum_{p|h,j} p log p/(h p^j)
 <=(1/h)sum_{p|h} p log p/(p-1)
 <<(log h)/h.
Hence uniformly squarefree h<=X^.0005, l<=X^.224,
 |T_{l,h}| <<_A L^(1-A)/h.                              (4)
The same estimate holds with the prescribed smooth dyadic weight w(a,q) inserted, multiplied by its BV norm X^o(1)L^C, by partial summation in v. This weighted extension is required for the balanced dyadic partition and must be used rather than silently deleting its smooth weights.

## 4. Zero-mode evaluation
In D36's exact CRT-Poisson formula, the j=0 term is independent of the CRT residue k0 and contributes 1/(l t [a,b]) times the q-integral. Sum t|X with mu(t)/t (the D36 large-t tail is power-small) to obtain phi(X)/X. For g=(a,b)<=X^.0005, split g<=L^D and g>L^D. For g<=L^D, Siegel–Walfisz in the two prime-mark slots gives the product of their smooth one-point prime densities divided by phi(g), with arbitrary log saving. For L^D<g<X^.0005, use the D36 absolute tail bound:
 O_A(R² M L^-A + R M L^C) = O_A(R² M L^-A)
after choosing D large; g>=X^.0005 is removed by the D36 large-gcd integer-pair bound, which remains power-saving at the smaller cutoff kappa_g=.0005.
The small-gcd main is therefore the quadratic form with kernel K(a,b). Apply (1)-(2), then (4) for every h|g:
 sum_{h<=L^D,squarefree} 1/phi(h)|T_{l,h}(q)|²
 <<_A L^(-2A+C) sum_{h>=1} 1/(h² phi(h))
 <<_A L^-A
for arbitrary A after increasing the Mertens saving. Sum over l using sum_{l<=X^.224}|c_l|/l << L^C (since |c_l|<=3^omega(l)). The two prime-mark densities and q integral contribute at most R²M times fixed log powers, absorbed by arbitrary A.
Thus, under the D36 exact smoothing/CRT setup and the inherited D34 prime-mark Siegel–Walfisz evaluation,
 Z_0 <<_A R² M L^-A = o(A0), for every A>0.                 (5)
This is the new zero-frequency result. It does NOT bound any j!=0 frequency. It also does not imply C(J,J) is small: the nonzero frequencies remain.

## 5. Why the positive-kernel identity is useful
The kernel is a Gram matrix of divisibility features h|a. This is analogous to covariance kernels / reproducing-kernel Hilbert spaces: each squarefree h is a feature coordinate, and the zero mode is a sum of feature energies. Vaughan's Möbius factor cancels each coordinate separately because the lower cutoff U_l/h remains a positive power of X. This avoids estimating the full signed double sum in a,b absolutely.
The strict choice kappa_g<min_l exponent(U_l)=.001 is essential. If h were allowed above U_l, the Mertens interval could start below 1 and the proof fails. Use .0005, not .001, for the common-gcd cutoff in this zero-mode argument. The D36 smoothing cutoff for t and q endpoints can remain .001; these are separate parameters.

## 6. Nonzero frequency exact reciprocity and current obstacle
For (a,b)=1, let C be any integer congruent to jX*(lt)^-1 modulo ab. Then the D36 nonzero phase has the exact reciprocity rewrite
 e_a(jX overline(r l t b)) e_b(jX overline(s l t a))
 = e_{ab}(C overline r) e_b(C(r-s) overline(r s a)).       (6)
Proof: use e_ab(C r^-1)=e_a(C r^-1 b^-1)e_b(C r^-1 a^-1), and s^-1-r^-1=(r-s)/(rs) mod b. Thus h=r-s appears as a numerator in a second Kloosterman-fraction phase. This is a useful algebraic bridge but does not by itself create cancellation: r,s are prime and h is their difference, so one must keep the joint prime-pair sequence; no arbitrary divisor-bounded replacement is justified. For g>1, factor the common small gcd and retain the local conductor; formula (6) is stated only for coprime core.
D36 short-product range l ab<=X^.724 still has negligible nonzero modes. The balanced chamber a,b~X^.364 has l ab>X^.724 and a long dual-frequency family; it remains open.

## 7. Recent literature cross-check / rejected direct transfer
Runbo Li, arXiv:2611.29075 (21 Nov 2026), proves bilinear-weight prime distribution to factored moduli up to x^(8/15-eps), under explicit size-region conditions, and gives a new near-square-root Type-II estimate. The theorem is for a fixed residue class and moduli factored as q1q2, with divisor-bounded weights and specific Siegel–Walfisz/roughness hypotheses. It does not directly estimate (6), whose residue phases vary with r,s and whose modulus a or b can be X^.364 while prime-mark length is only R=X^.272; the direct exponent cap R^(8/15)=X^.145 is far smaller. It may help a genuinely short-modulus subrange only after the fixed-residue and coefficient hypotheses are checked. Cite arXiv:2611.29075.
Drappeau's 2017 quintilinear Kloosterman bound allows congruence conditions on smooth variables and is relevant to the nonzero-frequency completion, but no theorem application is claimed until the exact modulus/sequence lengths and smooth-slot conditions are matched. Cite DOI 10.1112/plms.12022.
The next target is now exclusively the balanced long nonzero frequency sum (6), with actual prime-pair coefficient, Selberg signs and gcd local factors intact. Do not reopen the zero mode or claim the full Type-II gate.

## 8. Exact checks / limits
Python Fraction/SymPy verified (1) for all 40,000 pairs 1<=a,b<=200 and verified the expansion identity for T_{l,h} coefficient-by-coefficient for 36 tuples (X,U,V,h). These validate algebra only. The analytic Mertens lemma is proved from the classical PNT zero-free-region estimate; the weighted BV extension requires the stated uniform smooth-partition norms. No Lean, no actual prime-correlation numerical experiment, no proof of nonzero modes or final positivity. DESIGN_INCOMPLETE.


## 9. Audit correction: domain of reciprocity formula (6)
Formula (6) requires not only (a,b)=1 but also (rs,ab)=1. The original CRT only guarantees (r,a)=(s,b)=1. Cross-divisibility r|b or s|a is possible in C(J,J), because p_s or p_r is no longer required to be prime after Vaughan centering. These terms must be removed separately before applying (6).
If r|b then r|p_s=X-sq, hence q is in one residue class modulo r (since r!=s and r∤X). For each pair r,s there are O(M/R+1) q in J. The number of r,s pairs is O(R²), and all divisor/Vaughan/Selberg coefficient sums at fixed p_r,p_s are X^o(1). Thus the total cross-divisibility contribution is O((RM+R²)X^o(1))=o(R² M L^-A) for any fixed A after retaining the power saving; similarly s|a. Hence (6) is valid on the remaining coprime core.
For (a,b)>1, after the D36 tail g>L^D is removed, g is polylogarithmic. The shared prime-power conductor must be split locally before applying reciprocity to coprime quotient moduli. This finite-conductor completion is not yet written out; do not claim (6) for all small-gcd terms until that local phase calculation is supplied.
