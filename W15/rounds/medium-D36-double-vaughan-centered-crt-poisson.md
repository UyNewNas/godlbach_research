# W15-D36 — double Vaughan centering and CRT–Poisson reduction retaining the Selberg masks
2026-12-12. DESIGN_INCOMPLETE. Parent D35 9e615ed9d0ba2bd1b1bcc0fc003ca6b71a403ae6 fetched. Uses D31–D34 calibrated model and Type I suppliers; not an independent full audit of them. Same X=N even, L=log X, R=X^(34/125), M=X^(91/125), real prime marks r,s in [R,1.1R] not dividing X, q in J=[.55M,.60M], p_r=X-rq. W(q)=sum_{l|q}c_l, nonnegative original D31 Selberg square, l<=X^.224 squarefree coprime X, |c_l|<=3^omega(l). Goal every sufficiently large even X=p+rq, r=1 or prime, p,q prime, r²<=q unchanged. No Lean, no STATUS/sibling modifications, no unconditional positivity. New analytic double-Type-I calibration, exact double signed Type-II gate and CRT–Poisson reduction with power-small gcd and frequency tails. 

## 1. Exact symmetric bilinear form
Restrict q coprime X, which loses no actual reflected-prime pair (otherwise a prime divisor of gcd(q,X) divides p_r and is smaller than p_r). Write P(n)=Lambda(n)/log n on central support, I_l(n) and J_l(n) for normalized Vaughan Type I and II at U_l=X^.225/l, V=X^.001, so P=I_l+J_l. Define
 C(F,G)=sum_l c_l sum_{q in J,l|q,(q,X)=1} sum_{r!=s in real marks} F_l(p_r) G_l(p_s).
The form is symmetric. When replacing true prime indicator by P, prime powers cost O(R X^(.5+o(1))) even when multiplied by any of I,J,P, because there are O(X^.5 log X) prime powers, each s|X-p_s has X^o(1) possibilities, q then determined, and all absolute divisor coefficients including sum_{l|q}|c_l| and I,J are X^o(1). Thus C(P,P)=D_W+O_A(R² M L^-A). By D34, C(P,I)=C(I,P)=A0+O_A(R² M L^-A). This remains valid after prime-power replacement. Need evaluate C(I,I) independently; it cannot be assumed from mixed moment.

## 2. Actual double Type I joint evaluation
Write I_l(n)=sum_{a|n,a<=U_l V} i_{l,a}(n) as in D34. The two coefficient functions i_{l,a}(X-rq), i_{l,b}(X-sq) are constants plus constants/log of their argument. Their sup+total variation in q (or in the respective mark at fixed q) is bounded by tau(a)^C L^C and tau(b)^C L^C respectively with fixed C. Support a,b<=X^.226/l<R; hence both marks are invertible mod a,b. With (q,X)=1 the divisibility conditions require (ab,Xl)=1. For fixed r,s distinct, a,b, l and g=gcd(a,b), the congruences are
 q=0 mod l, q=X inv(r) mod a, q=X inv(s) mod b.
They are compatible iff g|(r-s), since g is coprime Xrs. When compatible there is exactly one residue class modulo l*lcm(a,b). Count q coprime X by inclusion-exclusion (the modulus is coprime X), and partial summation with the smooth coefficient product. This yields main
 (phi(X)/X)/(l*lcm(a,b)) * int_J i_{l,a}(X-rt)i_{l,b}(X-st) dt
 and error X^o(1) per r,s,l,a,b. The sum of errors is
 << R² X^o(1) sum_{l<=X^.224} (X^.226/l)^2
 << R² X^(.452+o(1)) = O(X^(-.276+o(1)) R² M).
All signs retained. Unlike the mixed prime moment, this calculation needs no distribution of p_r or p_s: the free integer q is counted directly. It works at larger symmetric cutoffs too (e.g. fixed U=X^.249,V=X^.001, with .224+.25+.25=.724<.728), but their mixed prime moments are NOT supplied by D34, so do not substitute them into the final gate.

Average the condition g|r-s over actual prime marks:
 Let F_{l,a}(t)=sum_{r in real marks,r∤X} i_{l,a}(X-rt).
 For g<=L^D0, Siegel–Walfisz and partial summation in each mark gives the pair sum with r!=s as F_{l,a}(t)F_{l,b}(t)/phi(g) + O_A(R² tau(a)^C tau(b)^C L^-A), uniformly t, with a negligible diagonal cost O(R tau(a)^C tau(b)^C L^C).
 For g>L^D0, use the integer pair bound O(R²/g+R), and the absolute coefficient mass at a given g:
 sum_{l,a,b:gcd(a,b)=g} |c_l| tau(a)^C tau(b)^C L^C/[l*lcm(a,b)]
 << L^C' tau(g)^(2C)/g.
 This follows by a=g a',b=g b', coprime a',b', and harmonic divisor moment bounds; restrictions can be dropped in this upper estimate. Summing over g>L^D0 gives O(R² L^-A + R L^C') after choosing D0 sufficiently large, since sum_{g>Z}tau(g)^C/g²<<Z^-1/2 and harmonic sums have fixed log growth. The same bound controls the formal main tail with 1/phi(g), using 1/phi(g)<=tau(g)/g. Multiply by interval length M. Thus the exact averaged main for C(I,I) is
 sum_{l,a,b:(ab,Xl)=1} c_l (phi(X)/X)/(l*lcm(a,b)*phi(g)) * int_J F_{l,a}(t)F_{l,b}(t)dt
 + O_A(R² M L^-A).
No prime-pair asymptotic used.

## 3. Match the averaged main to the model pointwise in q, then sum
For coprime l,Xab, and (ab,X)=1, the density of q with l|q,(q,Xab)=1 is
 (phi(X)/X)/l * prod_{p|ab}(1-1/p).
The exact Euler identity (including overlapping prime powers) is
 prod_{p|ab}(1-1/p)/(phi(a)phi(b)) = 1/[lcm(a,b) phi(g)].
Proof at p: let i,j>=0, at least one positive; if both positive the left factor is (1-1/p)/(p^(i+j)(1-1/p)^2), matching the right; if only one positive the left is p^(-max(i,j)), also matching. **Correction for this last case:** right would be 1/phi(p^max) if g=1? Check: lcm is p^max (not phi(lcm)), phi(g)=1; hence right is p^-max, as stated. If (l,ab)>1 both actual and model counts vanish. Count q by inclusion-exclusion and partial summation against F_{l,a}F_{l,b}, with sup+TV<<R² tau(a)^C tau(b)^C L^C. Total interval-count error O(R² X^(.452+o(1))) (even without using the denominators). The preceding averaged main is consequently
 sum_l c_l sum_{q in J,l|q,(q,X)=1}
 [sum_{r in real marks} sum_{a<=U_l V,(a,Xq)=1} i_{l,a}(p_r)/phi(a)]²
 +O_A(R² M L^-A).
Use the D34 uniform conditional-model calculation (valid U_l>=X^.001, V=X^.001, Xq<=X²):
 sum_{a,(a,Xq)=1} i_{l,a}(p_r)/phi(a)=S_X(q)/log p_r+O_A(L^-A).
Then PNT partial summation for marks gives sum_r 1/log p_r=f(q)+O_A(R L^-A). Errors after summation are arbitrary log savings because sum_q sum_{l|q}|c_l|<<M L^C and S_X(q)<<L^C. The leading term independent of l reconstructs W(q) exactly. D31 weighted model norm gives
 C(I,I)=sum_q W(q) S_X(q)^2 f(q)^2+O_A(R² M L^-A)=A0+O_A(R² M L^-A).
This is a new unconditional analytic deduction relative to the already derived D31/D34 local-model and classical inputs. Does not use the unknown double-prime supplier.

## 4. New exact double signed Type II gate
By symmetry and P=I+J,
 C(J,J)=C(P,P)-2C(P,I)+C(I,I)=D_W-A0+O_A(R² M L^-A).
Hence sufficient:
 C(J,J)<=A0/7 uniformly every sufficiently large even X.
Then D_W<=8A0/7+o(A0)<7A0/6 and D31's conditional lower .0008 X/L³ follows. No direct reflected-prime indicator in C(J,J); both real prime marks r,s stay present. This is a change of analytic structure, not necessarily a strictly weaker gate than D34. Since J_l varies with l, C(J,J) is not visibly nonnegative termwise after summing signed c_l; never apply PSD/Cauchy to a signed l-measure. For the fixed original U=V=X^.001 the same calibration works and J independent l, so C(J,J)=sum_q W(q)(sum_r J(p_r))² minus negligible diagonal. Adaptive and fixed aggregate sums coincide up to arbitrary log savings through the two calibrated identities, but individual dyadic blocks need not.

## 5. Double divisor expansion, exact high gcd deletion
Expand beta(m) again:
 alpha_l(a)=sum_{dc=a,d>U_l,c>V} mu(d)Lambda(c), so J_l(n)=1/log n sum_{a|n}alpha_l(a).
This is exact because m=c x, free x>=1 and m>V automatic when c>V. alpha_l(a) divisor bounded times L; retain all signs. In C(J,J) introduce a|p_r,b|p_s. Because q coprime X, (ab,X)=1; (l,ab)=1, (r,a)=(s,b)=1 or else impossible. g=gcd(a,b) satisfies g|r-s, (g,Xrs)=1. No assumption that a,b are squarefree or coprime crosswise. For fixed g>1 count r,s integer pairs with r!=s, r=s mod g, O(R²/g+R), then q in one residue mod g, O(M/g+1). For fixed r,s,q,g, total absolute weight summed over l,a,b with this g is X^o(1) by the divisor bound. Thus all g>=X^kappa for any fixed kappa>0 cost
 X^o(1) sum_{X^kappa<=g<=O(R)} (R²/g+R)(M/g+1)
 << X^o(1)(R² M X^-kappa+RM log X+R² log X).
Power-small against R² M. This is an absolute estimate, unlike D34's aggregate signed slice removal. Large common gcd cannot be relied on to solve the main balanced chamber.

## 6. CRT-Poisson with the actual l mask
Choose kappa=.001 for concrete bookkeeping. Smooth the q interval using a C-infinity cutoff equal 1 except within O(M X^-kappa) of its endpoints, supported in the interval (or enlarged by that width). The discarded strip costs at most R² X^o(1)(M X^-kappa+1), by divisor bounds after expansion; no prime theorem needed. Smooth dyadic partitions in a,b and their complementary free factors x_i=p_i/a_i can be retained, as weights with derivatives O_j((X^kappa/M)^j X^o(1)) in q. Hard divisor cutoffs d>U_l,c>V remain in alpha_l, independent of q. Insert 1_(q,X)=1=sum_{t|X,t|q}mu(t) exactly; t>X^kappa terms cost R² X^o(1)(M X^-kappa+1) by trivial q counts and tau(X). For retained t, (l,t)=1 and q=l t k. Put A=lcm(a,b)=ab/g, alpha=X inv(r l t) mod a, beta=X inv(s l t) mod b. Compatibility exactly g|r-s. For compatible terms,
 k0=alpha+a * [((beta-alpha)/g) inv(a/g) mod (b/g)] mod A.
Interpret modulus 1 in the evident way. Thus k=k0 mod A. With Fourier transform hat F(xi)=int F(q)e(-q xi)dq and F the actual radial/log/free-slot smooth weight,
 sum_{k=k0 mod A} F(l t k)
 =1/(l t A) sum_{j in Z} e(j k0/A) hat F(j/(l t A)).
For g=1 the exact phase factors are
 e_a(j X inv(r l t b)) * e_b(j X inv(s l t a)).
This is not automatically the single reciprocal kernel of D35, nor a short numerator h=r-s: the frequency j, X, l,t, mark and opposite divisor all occur. All c_l, mu(t), alpha_l(a)alpha_l(b), mark prime indicators, and compatibility conditions remain outside this kernel. Zero mode j=0 is explicit but still carries two long signed coefficients, and is not proved small.

Repeated integration by parts gives |hat F(xi)|<<_B M X^o(1)(1+M|xi|/X^kappa)^-B. Truncate nonzero j at |j|<=X^(2kappa) l t A/M with total power-small error after all polynomially many parameters (choose B large). If the cutoff is below 1, all nonzero frequencies are negligible; the same bound follows from summing the decay directly. In particular for l ab<=M X^(-4kappa), t<=X^kappa, g>=1, the cutoff<=X^-kappa, so this entire short-product region needs only its zero-mode estimate. This is a genuine control of nonzero modes, not control of the full short-product contribution. In the D35 balanced scale a,b within exponents .364+-eta, the dual frequency cutoff is O(l X^(2eta+3kappa)/g). The l factor cannot be deleted; l up to X^.224 creates a long frequency family. No claim to control the remaining nonzero sum. This route derives exact phases instead of importing a fixed-Delta estimate on a mask-free equation.

## 7. Literature admission and next gate
Searched current literature: Bettin–Chandee, Trilinear forms with Kloosterman fractions (arXiv:1502.00769); Pascadi, Sums of Kloosterman fractions and applications (arXiv:2611.34917); Drappeau, Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method (doi:10.1112/plms.12022). Abstracts/search results only; no PDF opened or theorem range independently verified in D36. They motivate completion and dispersion but no application to the double inverse phase with actual marks and c_l is asserted. D35 fixed-determinant and sibling interfaces remain candidates, not proved suppliers.
Next: split the explicit zero mode by a,b,g and use the actual excluded-prime Möbius convolution to look for cancellation with the moving l cutoff; separately attack the nonzero dual sum, preferably without absolute summation over l or over marks. If a proposed spectral inequality loses the prime-mark support, the shared q, or c_l signs, do not admit it. Sufficient combined one-sided budget is C(J,J)<=A0/7; no new positive credit yet.

## 8. Actual finite execution and limitations
Container Python Fraction/SymPy checks: 192 exact local prime-power density identities (including common prime-power divisors), 1696 compatible/incompatible CRT checks with complete enumeration of residues for four X, four mark pairs, four l, a,b<=17; all passed. Exact exponent arithmetic: adaptive double-I error margin .276=69/250, larger symmetric .25 trial margin .004=1/250, mixed BV exponent .498. Finite checks verify identities and margins, not the analytic estimates. No numerical prime correlation test, no Lean, no independent whole parent audit. DESIGN_INCOMPLETE.
