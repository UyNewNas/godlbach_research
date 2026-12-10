# R203.1 Spectrum — exact major-arc exclusion for pair frequencies and the row-aggregation obstruction
Parent R202.1 correction commit 25c00d076440b6697d82dbeddaa3edacec28dfb5. NOT_PROVED.
Preserve R32/R41/R42/R55–202 canonical source, actual prime rows p~H=X^(13/20), 1<=r<=p-1, p prime, nu_H(p)<<1/H, t=N/X, reduced centers, original nonzero determinant, signs, smooth weights, masks, ell4 consumer and SOURCE/Q/P4 split.

## 1. New exact lemma: pair-sum denominators cannot be too small on an actual row
Let alpha=j/a and beta=j'/a' be two retained reduced centers in the compact core of the same actual row theta=r/p:
|alpha-theta|<=X^(-7/8), |beta-theta|<=X^(-7/8).
Let xi=alpha+beta, interpreted modulo 1, and let s be the reduced denominator of xi. Choose the real lift xi_tilde in (0,2) that is within 2X^(-7/8) of 2r/p. Then xi_tilde/2=w/q in lowest terms, with 1<=w<=q-1 and q<=2s. (The endpoint lifts 0 and 2 cannot occur because 1<=r<=p-1 and p~X^(13/20) is farther than X^(-7/8) from an integer.)
We have
|r/p-w/q|<=X^(-7/8),
so
|q r-w p|<=q p X^(-7/8)<=2s p X^(-7/8).
For any fixed epsilon>0, if s<=X^(9/40-epsilon), then p~X^(13/20) makes the right side O(X^(-epsilon))<1 for sufficiently large X. The left side is an integer, hence q r=w p. But p>q and p is prime, so p divides r, contradicting 1<=r<=p-1. Therefore
s > X^(9/40-epsilon)
for every fixed epsilon>0 and all sufficiently large X, uniformly on the actual retained rows.

This is a genuine major-arc exclusion for the pair-frequency alpha+beta, not merely for a single center. It uses the actual prime denominator p and the original row range r=1,...,p-1. It does not use a probabilistic distribution of r/p.

## 2. Why this does not yet improve the global fourth-norm bound
For one fixed row, Farey spacing also gives at most
R_row <= 1+2 a_max^2 X^(-7/8)=O(X^(19/40))
centers in the compact core, and at most R_row^2 pair sums. But the coefficients b_alpha(t) in the inherited fourth-norm consumer are formed after summing over all actual rows (p,r). The union of row-local center sets can occupy the full rational family. Replacing the global Q^4 pair-frequency factor by X R_row^2 would therefore be invalid unless the row index is retained and cross-row Gram terms are bounded. A simple abstract obstruction is a family of disjoint row supports: each row has R centers, but U rows can have UR distinct centers and up to U^2R^2 pair sums. Row-local cardinality alone does not control the global union.

R123.1 already supplies a global denominator-sensitive pair multiplicity bound r_Q(xi)<<Q^(2+epsilon)/s and a two-energy fourth-norm consumer. The new lower bound s>X^(9/40-epsilon) removes the smallest pair-frequency denominators in the actual row, but it does not automatically replace the R123 global Q^4 term: its high-denominator bands remain, and the row index has already been aggregated in b_alpha(t). Do not claim an exponent improvement from this lemma alone.

## 3. Next cross-domain target and stop
The natural new object is a row-indexed, vector-valued additive large sieve: retain u=(p,r) until after forming the local pair-frequency operator, exploit the per-row support and the major-arc exclusion above, then prove a cross-row Gram bound that permits recombination into the original ell4 consumer. Any proposed bound must explicitly include the row weights nu_H(p)/(Xtp), the actual smooth coefficient derivatives, the nonzero determinant deletion and all cross-row terms.
STOP replacing global support by a per-row count, and STOP treating the major-arc exclusion as a complete fourth-norm saving. No original spectrum obligation is newly paid in R203. The existing R123/R147/R148 paid sectors remain only in their recorded scopes. Strong Goldbach NOT_PROVED.