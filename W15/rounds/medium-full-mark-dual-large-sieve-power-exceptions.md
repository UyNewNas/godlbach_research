# W15 — full-mark conductor dual large sieve and power-size exceptional set
2026-12-12. DESIGN_INCOMPLETE. Continues f67d23a5ab6e1ac911bda481cbff36cde0885c33, fetched W15/rounds/medium-D13-full-mark-conductor-projection.md. Original target every sufficiently large even N=p+rq, r=1 or prime, r²<=q unchanged. No Lean, no shared STATUS or sibling edits. This round proves a new mean-square/power-size exceptional-set estimate for the actual frozen two-prime D13 conductor discrepancy, NOT a uniform fixed-N result or a W2 cost supplier.

## 1. Frozen actual prime-product source and weights
Freeze scale X and prime intervals I_a subset [A,2A], I_b subset [B,2B], A~X^nu, B~X^(1-nu), nu in [.4795,.480], AB~X. Let N vary among integers in [X,2X]. The five actual distinct marked primes q=rs l1 l2 l3 and squarefree d<=X^.007 satisfy the D13 exponent boxes at X, with coefficients lambda(q,d) fixed independently of N, |lambda|<=tau(d)^K (allow fixed labelled multiplicity <=5!). All modulus prime factors smaller than either source prime; gcd(q,d)=1. Let M=qd. Define
 Delta_M(N)=sum_(a,b primes) [1_(ab=N mod M)-1_(gcd(N,M)=1)/phi(M)].
If gcd(N,M)>1 the congruence and main both vanish, so this is the correct extension to all N. Otherwise ordinary character orthogonality is exact. No frozen singular series substituted. Original result applies to the frozen coefficients, not arbitrary coefficients adapted to N. Positive central radial source cut may be imposed by product interval; section 5 treats maximal high-conductor component for varying source endpoints.

Let c_m=count_(a,b)1_(ab=m). Since source intervals have disjoint exponent ranges, unique factorization gives c_m in {0,1}, m<<X, sum |c_m|²<<X (also <<X/log²X by PNT, unnecessary). Define C(chi)=sum c_m chi(m)=A(chi)B(chi). This is the exact actual prime product, not arbitrary synthetic marginals.

## 2. Separate the coprimality filter without freezing N
Previous proper-mark cancellation gives arbitrary log saving for f<=X^.499 (and all q not dividing f). Use the earlier weighted primitive multiplicative large sieve + SW for rectangular prime sources, uniform N. Remaining full conductor f=q e, e|d, f>X^.499. Put h=d/e, hence M=f h with gcd(f,h)=1, h<=X^.007. For fixed h and f define coefficient
 w_(h,f)= sum_(q e=f, d=e h, admissible tuples) lambda(q,d)/phi(fh),
 zero for unsupported choices. This absorbs auxiliary d exactly, retains all five labels. It is independent of N. Number of possible q|f and label choices at most 5! tau(f); hence |w_(h,f)|<<_eps X^eps/(hf), using reciprocal totient bounds. Full conductor contribution exactly
 V(N)=sum_(h<=X^.007) 1_(h,N)=1 sum_(X^.499<f<=X^.5457) w_(h,f) sum_(chi mod f primitive) C(chi) bar chi(N).
The primitive char vanishes when gcd(N,f)>1, so the outside indicator restores exactly gcd(N,M)=1. Bound f<=X^.5457 uses kmax=.5386284507 plus .007, strict endpoint reserve absorbs constants. All fixed factorization decisions stay in w. Do not replace 1_(h,N)=1 with 1 or assume d coprime to all N. For mean-square estimation this indicator is only a contraction, after forming the f sum for each h.

## 3. Gauss transform and two consecutive large sieves
Dyad f~F within (.499,.5457) exponents. For primitive chi mod f, identity bar chi(N)=tau(chi)^-1 sum_(j mod f)^* chi(j)e(jN/f), |tau(chi)|²=f, valid including nonunit N. Thus for each h
 V_(h,F)(N)=sum_(f~F)sum_(j mod f)^* b_(h,f,j)e(jN/f)
where b=w_(h,f) sum_chi C(chi)chi(j)/tau(chi).
Orthogonality on the unit group gives EXACT norm identity
 sum_(j mod f)^* |b_(h,f,j)|²
 = |w_(h,f)|² phi(f)/f sum_(chi mod f primitive)|C(chi)|².
Hence sum_(f,j)|b|² <<_eps X^eps/(h²F²) sum_(f~F) f/phi(f) sum_chi^* |C(chi)|².
Primitive multiplicative large sieve on the product sequence c_m yields
 sum_(f~F) f/phi(f) sum_chi^* |C(chi)|² << (X+F²) sum_m |c_m|² << X(X+F²).
All j/f distinct reduced fractions with spacing >=1/(4F²). Additive large sieve (dual form) over integer N in any interval of length at most 2X therefore gives
 sum_N |V_(h,F)(N)|² <<_eps X^eps X(X+F²)^2/(h²F²).
No assumption of cancellation in individual primitive character sums or sign of the final correlation. Multiplicative then additive large sieve are applied to different variables and actual coefficient norms; no independent random model. Standard large sieve methods, see e.g. Maynard arXiv:2006.06572, 2006.08250 and Lichtman arXiv:2309.08522 for related distribution context; not importing their beyond-half results.
At F=X^k, exponent is 1+2 max(1,2k)-2k. Maximum over [.499,.5457] is 2.0914 at .5457, versus 2.002 at .499 and 2 at .5. Sum dyads via Minkowski, then h with outside coprimality indicator (norm contraction) via Minkowski and sum 1/h<<log X. Absorb all logs in selectable epsilon. Therefore
 sum_(X<=N<=2X) |V(N)|² <<_eps X^(2.0914+eps).
In particular for fixed L and threshold X/log^L X,
 # {N in [X,2X] : |V(N)|>X/log^L X} <<_(eps,L) X^(.0914+eps) log^(2L) X.
Same for even N by restriction. Absorb logs with exponent reserve and use earlier uniform low conductor error to conclude for fixed rectangular source and frozen coefficients: for any fixed L, eps>0, all but O_(eps,L)(X^(.0914+eps)) even N have total marked discrepancy O(X/log^L X). Constants can depend on fixed source/mark family and L. E.g. eps=.0086 gives O(X^.1) exceptions. Does not prove no exceptions; cannot infer a fixed-N theorem, nor W2 rough quotient upper at adequate depth. This is stronger than a log-density exceptional bound on this particular frozen discrepancy, not a claim of a new Goldbach almost-all theorem.

## 4. Optional short-window version
Additive LS over any interval length H<=X gives
 sum_(N in J_H) |V_(h,F)(N)|² <<_eps X^eps X(H+F²)(X+F²)/(h²F²).
Since H can be shorter but F² dominates on high dyads, absolute exception upper stays O(X^.0914+eps) uniformly in window location (for the same frozen source). If H>>X^.0914+2eps then almost every integer in that window obeys desired frozen discrepancy, but not each one. No transfer by shifting the target: ab and N-ab are actual constraints and primality is not translation invariant.

## 5. Maximal version for source interval and radial product cuts (high core only)
Fix base rectangular source, permit a,b subintervals and product m in arbitrary interval J_m subset [1,CX], even chosen after N. Use standard binary dyadic intervals of integer coordinate ranges for a,b,m, padded to powers of two. Every interval is disjoint union of O(log X) dyadic blocks. For a box Q=J_a x J_b x J_m define c_m^Q by actual source restriction; still <=1. Every actual pair (a,b) occurs in O(log³ X) such boxes across all scales, hence sum_Q sum_m |c_m^Q|²<< X log³ X. The preceding mean-square proof works for EACH c^Q with RHS X replaced in the final norm factor by sum |c_m^Q|²; no SW needed in high-conductor proof. Specifically dyadic and h Minkowski gives
 sum_N |V_Q(N)|² <<_eps X^(1.0914+eps) sum_m |c_m^Q|².
This is uniform over all such boxes and their possibly short lengths, using ambient X support. Any subinterval query decomposes into O(log³ X) disjoint boxes; Cauchy gives pointwise sup_query |V_query(N)|² << log³ X sum_Q |V_Q(N)|². Sum N, then Q, absorb logs:
 sum_N sup_(I'_a,I'_b,J_m) |V_query(N)|² <<_eps X^(2.0914+eps).
Thus the same power-size exceptional set applies to arbitrary source interval endpoints and central radial product cuts [eta N,(1-eta)N] for the HIGH CONDUCTOR component, with frozen mark coefficients. No assertion that low-conductor SW proof applies to arbitrary c_m^Q without extra work; the uniform low part proved earlier is for rectangles, or needs separate boundary gluing for curved product regions. No maximality over all N-dependent mark weights. A fixed finite collection of mark coefficient families can be union-bounded; arbitrary varying W2 geometrical cutoffs still need their own justification.

## 6. Executed check and limitations
Executed container Python Fraction:
 exp=lambda k: 1+2*max(F(1),2*k)-2*k
 exp(.499)=2.002; exp(.5)=2; exp(.5457)=2.0914; exact endpoint max 10457/5000. Verified 30 floating-point finite Gauss/Fourier norm diagnostics for prime f=3,5,7,11,13,17, using actual nonprincipal character tables; normalized Fourier coefficients had norm² phi(f)/f * sum |c_chi|² and zero constant mode. These are diagnostics only; proof is exact orthogonality and standard Gauss identity. No numerical tests of asymptotic prime correlations. 
New research gate: prove exclusion of remaining exceptional N by signed full-mark dispersion or a valid fixed-N regularization that preserves actual prime support and all marks. This power exception theorem alone cannot do it; the old fixed-N target remains. In addition, auxiliary depth .007 still quantitatively insufficient for W2 switched budget. No new unconditional positive lower bound, R09=5.86 and prior ordinary joint 2.7868 conditional unchanged. DESIGN_INCOMPLETE.
