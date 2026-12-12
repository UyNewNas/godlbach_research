# W15-D35 — exact fixed-centre gcd/determinant bridge; audit of balanced determinant transfer
2026-12-12. DESIGN_INCOMPLETE. Parent D34 1801ce378f43d142a73e21b0c42ed35669199ecf. Inherited D31-D34; same X=N even, u=34/125, R=X^u, M=X/R, prime marks r,s in [R,1.1R], q in J=[.55M,.60M], p1=X-rq, p2=X-sq, r!=s. W(q)=sum_{l|q}c_l is the D31 nonnegative Selberg square. Original target remains every sufficiently large even X=p+rq, r=1 or prime, p,q prime, r²<=q. No Lean, no shared STATUS/sibling edits, no R09 credit or final positivity. New exact reindexing and exponent/applicability audit; no Type-II estimate.

## 1. Exact fixed-centre pair reindexing
Since r,s are distinct primes, gcd(r,s)=1. For every original tuple,
 gcd(X-p1,X-p2)=gcd(rq,sq)=q,
and
 r p2 - s p1 = r(X-sq)-s(X-rq)=X(r-s).             (1)
Conversely, for any distinct primes r,s and integers p1,p2 with
 r p2-s p1=X(r-s), equation (1) is equivalent to
 r(X-p2)=s(X-p1).
Coprimality gives r|(X-p1), s|(X-p2), and the quotients agree:
 q=(X-p1)/r=(X-p2)/s. Moreover gcd(X-p1,X-p2)=q.
Thus (1), together with the original ranges p1,p2 in [0.34X,0.45X] and q in J, is an exact bijective fixed-centre parametrization; it is not merely a necessary determinant relation. In particular
 W(q)=sum_{l<=X^.224} c_l 1_{l|gcd(X-p1,X-p2)}
and l|q iff l r | X-p1 (equivalently l s | X-p2). This isolates the true two-point object:
 sum_{r!=s in P_R} sum_{p1,p2 prime} W(gcd(X-p1,X-p2))
 1_{(X-p1)/r=(X-p2)/s in J},
with the quotient primes r,s retained. The fixed centre X and determinant X(r-s) are exact.

This is the correct bridge to the adjacent complete-version architecture: a fixed-centre two-prime correlation with determinant X(r-s), separated into a nonbalanced supplier RT-II-U and a high-factor balanced supplier RT-II-H. The architecture is reusable, but the actual W15 weights, ranges and one-sided budget must be remapped; no sibling supplier is imported as proved.

## 2. Exact relation to D34 Vaughan variables
In the D34 Type-II component for p2, write
 p2=d m,  m=c x2,  c>V,  beta(m)=sum_{c|m,c>V} Lambda(c),
so p2=d c x2 and the coefficient on (d,c) is mu(d)Lambda(c); x2 is a free factor with coefficient 1. Apply a Vaughan/Heath-Brown decomposition also to Lambda(p1). Each resulting component has the form
 p1=A1 x1,   p2=A2 x2,
where x1,x2 are the free variables carrying smooth dyadic/log weights and A1,A2 carry the arithmetic convolution coefficients. Then (1) becomes the exact determinant equation
 x2 (r A2) - x1 (s A1) = X(r-s).                   (2)
Thus set m1=x2, n2=r A2, m2=x1, n1=s A1. This identifies the natural two smooth slots and two arbitrary arithmetic coefficient slots. It is an algebraic identity, not yet an application of a determinant theorem: the q-window and the l|q mask remain coupled to these variables.

The product scale is r p2,s p1 ~ X R = X^(1+u). If the four determinant variables are balanced, their common scale is
 Z0=(X R)^(1/2)=X^((1+u)/2)=X^(159/250)=X^.636.
The determinant satisfies |Delta|=X|r-s|<=1.1 X^(1+u)=O(Z0²). A balanced block would require
 x1,x2,rA2,sA1 ~ Z0,
so A1,A2 ~ X^((1-u)/2)=X^(91/250)=X^.364.
This is feasible for some dyadic Vaughan factor configurations (e.g. d,c exponents summing .364), but not automatic for every term; all other boxes belong to the unbalanced region.

## 3. What the current determinant theorem supplies — and what it does not
Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917 (25 Nov 2026), Theorem 5.3 gives, for a FIXED nonzero Delta, two smooth m-weights at a common scale Z and arbitrary coefficient sequences alpha_n,beta_n supported n~Z, an explicit gcd main term plus error
 ||alpha||_2 ||beta||_2 Z^(o(1))
 min{ Z^(19/20), Z^(11/12)+Z^(7/8)|Delta|^(1/32)+|Delta|^(1/2)}.
This is a genuine determinant-equation theorem; the proof fixes n1,n2, extracts gcd d|Delta, applies Poisson in one smooth variable, and controls nonzero frequencies by Kloosterman-fraction estimates. See Theorem 5.3 and its proof in arXiv:2611.34917, pp.48–50.
If Z=Z0, |Delta|<=O(Z0²), and divisor-bounded alpha,beta have norms product <=Z0^(1+o(1)), the fixed-Delta error is at most
 Z0^(39/20+o(1))=X^(6201/5000+o(1))=X^(1.2402+o(1)).
The D31 target scale is A0=X^(1+u)/L^5 times singular factors =X^1.272/L^5 times subpower factors. Hence a single fixed-Delta balanced block has a potential power saving X^.0318, before dyadic/log factors and the main term. This is a useful local supplier candidate.

But this is NOT yet an estimate for W15:
(a) Delta=X(r-s) varies with the two prime marks. Summing the fixed-Delta error trivially over h=r-s, |h|<=O(R), costs X^u and gives exponent 1.5122, exceeding the target exponent 1.272 by .2402. Theorem 5.3 cannot simply be applied once per pair (r,s).
(b) Pascadi's trilinear Theorem 1.2 averages a numerator parameter only in its stated range A<=Z^(1/14). If the completed numerator slot is h=r-s, its full range is X^.272=Z0^(.4277), much longer than Z0^(1/14)=X^.04543. A new large-numerator/structured-average estimate or a different dispersion grouping is required. This comparison is a stop signal for the direct trilinear import, not a no-go theorem for all spectral methods.
(c) The explicit gcd main term in Theorem 5.3 must itself be bounded with the actual mu/Lambda/prime coefficient sequences. It cannot be discarded as an error.
(d) The condition l|q is l r | X-p1 (equivalently l s | X-p2). It is an arithmetic progression mask coupling a smooth p-slot to the opposite prime-mark coefficient. It is not a smooth separable weight f(m1/Z0)g(m2/Z0). It must be preserved by a valid congruence completion, additive-character decomposition with all frequencies charged, or a theorem explicitly allowing such masks.
(e) The q interval gives (X-p1)/(r M) in [.55,.60], another mark-dependent smooth window. This can plausibly be tensor-expanded into separated smooth factors with controlled coefficient cost, but the l-divisibility mask cannot be replaced by a smooth approximation.

## 4. Exact one-sided budget and the two required suppliers
Assume the inherited D34 identity
 D_W=A0+B_ad+O_A(XR L^-A)
only as a parent design statement; D35 has not independently re-proved D34. Split B_ad by a smooth dyadic partition of the free-factor/coefficient-factor boxes:
 B_ad=B_U(eta)+B_H(eta),
where H is the balanced chamber
 X^(.636-eta)<=x_i,r_i A_i<=X^(.636+eta), i=1,2,
and U is its complement. Keep all original Selberg signs c_l and all Vaughan coefficients. No absolute-value deletion of the overlap or endpoint boxes.

A sufficient allocation, with a strict reserve, is:
 RT-II-U:  B_U(eta) <= A0/14 + o(A0),
 RT-II-H:  B_H(eta) <= A0/14 + o(A0).
Then B_ad<=A0/7+o(A0), hence D_W< (8/7)A0+o(A0)<(7/6)A0, which is the D31 variance gate. These are new, exact W15-specific interfaces:
- RT-II-U is the nonbalanced fixed-centre real two-prime correlation with the actual quotient-prime roles and l|q divisor mask.
- RT-II-H is the high-factor balanced determinant correlation (2), with its explicit gcd main term, q-window, l|q congruences and signed coefficients all retained.
Neither is proved. A supplier for the unweighted determinant equation alone does not satisfy either interface.

## 5. Cross-field / literature audit and quick rejections
1. Pascadi's determinant theorem is the most direct analytic bridge for the balanced box, but it is fixed-Delta and has two smooth slots. The W15 varying numerator and l|q mask are precisely the missing hypotheses; do not claim a direct application.
2. Pascadi's 2026 non-Abelian amplification for bilinear Kloosterman sums gives power savings for length about sqrt(c) and suitably composite moduli, but only after an exact Kloosterman kernel, modulus factorization and coefficient norm match are established. It is a post-completion tool, not a substitute for deriving the kernel.
3. Drappeau's dispersion/Kloosterman-sum work obtains power-saving errors for specific quintilinear Kloosterman sums with congruence conditions on smooth variables. It suggests the right completion/Poisson/spectral chain, but does not itself supply this coupled fixed-centre sum.
4. Hughes, *Two-point Chowla and multiplicative functions at shifted primes* (arXiv:2612.15815, 9 Dec 2026), proves cancellation for fixed affine forms with multiplicative weights and a prime-versus-presieved comparison. Here r,s vary with X, and the needed weight is the coupled prime/quotient-prime selector, not an arbitrary fixed multiplicative f. Moreover the paper gives a worst-case lower obstruction of order x loglog x/log x for uniform prime-to-presieved replacement against arbitrary multiplicative f. Therefore do not replace the actual prime slots by a Cramer/sieved model without a separately proved structured-weight error.
5. The prior W15.004 local-divisor identifiability model also warns that matching low-order divisor marginals alone cannot distinguish the required admissible quotient-prime mass; the present determinant equation must retain actual prime slots.

## 6. Exact stop conditions / next experiment
Do not pursue:
- summing fixed-Delta Theorem 5.3 over h trivially;
- treating the q-window as independent of r;
- dropping l|q or replacing it by a smooth density;
- estimating the gcd main term by zero;
- using a theorem whose two smooth variables are actually carrying prime/divisor coefficients.

Next useful experiment: derive the full two-copy completion for the balanced box while retaining h=r-s and the l r|X-p1 mask. Track every resulting frequency, modulus and coefficient norm. The desired output is either (i) an exact Kloosterman-fraction / determinant form matching a published trilinear theorem with all ranges, or (ii) a quantitative mismatch showing which additional large-numerator or mask-uniform estimate RT-II-H requires. In parallel, derive a nonbalanced one-sided supplier for RT-II-U. Until both are supplied, B_ad remains OPEN and global status is DESIGN_INCOMPLETE.

## 7. Actual checks
Python exact arithmetic verified:
- u=34/125, Z0 exponent=159/250, Delta exponent=159/125=2 log_X Z0;
- fixed-Delta determinant error exponent 6201/5000=1.2402 under the divisor-bound norm hypothesis;
- target exponent 159/125=1.272; local saving=159/5000=.0318;
- trivial summation over h raises exponent to 7561/5000=1.5122;
- trilinear numerator threshold exponent Z0/14=159/3500=.045428..., below h exponent .272 by 793/3500=.226571... .
Finite exhaustive checks over small coprime prime marks verified 6,874 forward determinant/gcd identities and 6,874 converse identities. These checks validate algebra only, not asymptotic estimates.
No Lean, no prime-correlation numerical experiment, no final positivity. DESIGN_INCOMPLETE.
