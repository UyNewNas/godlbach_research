# R202.1 Spectrum — localized determinant fibers and the actual cross-denominator remainder
Parent R201 audit commit bd1fa4fa9e6630ba6db53789d3de0e1134fb0728. NOT_PROVED.
Preserve the exact R32/R41/R42/R55–201 lambda_i, T=X^(7/40), M=X^(1/2), K=X^(13/40), B=X^(27/40), H=X^(13/20), true prime row p~H, nu_H(p)<<1/H, t=N/X, original counting ell4, actual nonzero determinant, signs, weights, masks, SOURCE and Q/P4 separation. No new projection contraction or change of the arithmetic target.

## 1. Exact primitive-fiber geometry, proved algebraically
Take reduced centers j/a and j'/a' in the same retained core, with a,a'<=B, and let g=gcd(a,a'), a=gA, a'=gA', gcd(A,A')=1. Put Delta=ja'-j'a and d=Delta/g. The Diophantine equation is jA'-j'A=d. Choose j0 in [0,A) solving j0 A' = d mod A and set j0'=(j0 A'-d)/A. Every solution is
j=j0+A t, j'=j0'+A't.
The first canonical range 0<=j<gA gives t in [0,g-1]. Write j0'=qA'+r0 with 0<=r0<A'. The second canonical range gives t in [-q,g-1-q]. Hence the exact canonical fiber is
[0,g-1] intersect [-q,g-1-q],
with cardinality g-|q| when |q|<=g, and zero otherwise. Also
q=floor(j0/A-d/(AA')).
If both fractions satisfy the retained compact core |X(theta-j/a)|, |X(theta-j'/a')|<=X^(1/8), then
|j/a-j'/a'|<=2X^(-7/8),
|d|/(AA')=g|j/a-j'/a'|<=2B X^(-7/8)<=2X^(-1/5).
For sufficiently large X this is <1, so q is one of -1,0,1. Thus the canonical fiber is a full residue period t mod g, or that period with one endpoint omitted. This is an exact statement about the retained compact core; Schwartz tails remain separately paid by the inherited tail estimate.

## 2. The decisive obstruction: the actual weight sees at most one point of that period
Along the fiber,
alpha(t)=j/a=j0/(gA)+t/g.
The retained core has alpha-width at most 2X^(-7/8), so its t-width is at most
2gX^(-7/8)<=2X^(-1/5)<1.
Therefore the actual localized coefficient has at most one integer t in its core. The complete-period Fourier orthogonality from R200 applies to the unweighted full residue period, not to this one-point localized sample. The one omitted endpoint in the canonical range is not the main issue; localization is. Any Fourier completion must pay its full completion/variation norm, and no such payment is currently available. STOP using complete-period periodicity as a signed saving for the actual localized coefficient.

The core also gives the short determinant range
|Delta|=aa'|alpha-alpha'|<=2B^2 X^(-7/8)<=2X^(19/40).
For fixed a,a',Delta the numerator equation is one-dimensional and the core contains at most one t. This rewrites the actual cross-denominator remainder as a short-determinant incidence sum over 0<|Delta|<=2X^(19/40), with the original multiplicative coefficients and smooth row weights. It does not by itself bound that signed sum. Distinct reduced fractions with denominators <=B are separated by at least B^(-2). Hence any interval of width 2X^(-7/8) contains at most 1+2B^2 X^(-7/8)=O(X^(19/40)) retained centers. Thus the volume-scale count is a deterministic upper bound for this reduced-fraction set, not merely a heuristic; no lower bound or equidistribution is asserted.

## 3. Why a generic large-sieve substitution is not yet enough
Distinct reduced fractions with denominators <=B are separated by at least B^(-2)=X^(-27/20). The ordinary Farey large sieve therefore has a spacing cost of order X+B^2, with B^2=X^(27/20) dominating X. It controls an unweighted quadratic sampling operator, not the present signed bilinear coefficient matrix with the original smooth localization and multiplicative weights. Inserting this generic bound without first matching its coefficient norms and the required fourth-norm consumer does not prove the cross-denominator saving.
A possible cross-domain formulation is a weighted incidence/operator problem: vertices are the actual reduced fractions in the core; an edge is the determinant condition above; the edge weight is the product of the two original arithmetic coefficients and the row localizer. A useful theorem must bound this signed weighted adjacency operator, not just its unweighted degree or the number of edges. No suitable incidence or spectral theorem has been mapped to these exact weights.

## 4. Exact next target and stop signal
The next admissible .1 task is to derive a bound for the actual short-determinant sum, with all original coefficients, endpoint weights, t-derivatives and nonzero-determinant mask retained, strong enough to feed the original ell4 consumer. It must explicitly pay any Fourier completion or operator-norm loss. Do not reopen the complete-period identity, unweighted determinant counting, or generic large sieve as substitutes for that estimate.
No original .1 obligation is newly paid in R202. The R148/R147 paid sectors remain only in their recorded scopes. The full true-prime near-M coprime source and the full original norm remain open. Strong Goldbach NOT_PROVED.