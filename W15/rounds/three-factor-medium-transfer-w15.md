# W15 — three-factor medium-convolution transfer on the full bad-semiprime source
Date 2026-12-12 (China time). Parent STATUS b148bd8d143dc1713a1b0297e14d7a4c1ae05ac5. DESIGN_INCOMPLETE. Locked target every sufficiently large even N=p+rq, r=1 or prime, p,q prime, r²<=q. This is a new distribution-interface design for the original bad-semiprime source, separate from the adaptive-Selberg replacement tail. It does not improve any R07/R08/R09/R12 number yet.

## 1. Cross-check of the complete 1+1.75 design
Read the connected sibling repository UyNewNas/chen-imbalanced-semiprimes, release paper/release-20261106/en/argument.tex, analytic-appendix.tex, sieve-appendix.tex, and coefficient-appendix.tex.
- argument.tex, Proposition current-medium: a restricted medium convolution with theta=7/32 and three separate one-bounded modulus coefficients gamma1,gamma2,gamma3. It is uniform for a moving residue c0 x<=|a|<=x^(1+kappa), not merely fixed small residues. Its conditions are
  (i) Q1 < U x^-sigma,
  (ii) U² Q2 Q3² < x^(1-8sigma),
  (iii) |a|^(7/32) U Q1 Q2^5 Q3² < x^(2-15sigma),
  (iv) U^(23/16) Q1 Q2^(73/16) Q3^(39/16) < x^(2-15sigma).
  alpha is one-bounded on [U,2U], rough beyond x^(1/(loglog x)^3), with uniform auxiliary-coprimality SW; beta is divisor-bounded on [V,2V]; x=UV; each gamma_i is separately one-bounded on qi~Qi and coprime to residue. The conclusion is a signed sum of discrepancies O_A(x/log^A x).
- argument.tex lower section and sieve-appendix.tex give the user's W1/W2 architecture: one common total Q, residual Q/B for every child, actual parent/child marked families, Buchstab transitions, and same-source defect feedback. Exact displayed two-step operator includes 1/5[4H(s0)+H(phi1)+sum_D1 int h(rho)/(u(1-u)) + sum_D2 int H(rho)/(uv(1-u-v))]. The 200-cell/430-generation recurrence and constants belong to the complete version's own coefficient policy and MUST NOT be imported unchanged.
- coefficient-appendix.tex constructs three separate modulus factors on whole atom boxes, retaining full-square and selected-complement square conditions. This is the necessary bridge from a sieve coefficient to gamma1 gamma2 gamma3; a pointwise divisor packing alone is not enough.
This round imports the theorem's interface and design pattern, not its numerical seed or its unreviewed proof as an external established theorem.

## 2. Exact W15 source and mapping
Let X=N even. Bad semiprime source is the actual prime pair (a,b) with a<b<a², ab in a fixed central interval [eta X,(1-eta)X], and m=N-ab. Write nu=log_X a; then nu lies in [1/3+epsilon,1/2-epsilon] after trimming endpoints, while b has exponent 1-nu+O(1/log X). The sieve coefficient is on m, so d|m is exactly
ab ≡ N (mod d).
Thus this is a prime-product convolution source alpha_a beta_b with moving residue N, not the earlier alternative sum where d|b and the modulus becomes ad. Keep these two formulations separate.
On a dyadic exponent box, take U=X^nu and V=X^(1-nu), alpha=1_prime on [U,2U], beta=1_prime on [V,2V], with a smooth complete-product cut. Then x=UV~X, |N|~x (some c0=c0(eta)>0), alpha is one-bounded and automatically x^(1/(loglog x)^3)-rough, beta is divisor-bounded and SW. Product cut and interval endpoints are handled by the complete-product partition/partial summation used in the sibling prime-products appendix. The actual modulus coefficient is factored into q1 q2 q3 on a whole box; q1,q2,q3 carry separate one-bounded gamma_i. The three-factor coefficient realization and its selected-complement square tests remain explicit proof obligations for W15.

## 3. New exact exponent allocation: total level 1/2+epsilon/4
Fix 0<epsilon<1/100, trim nu in [1/3+epsilon,1/2-epsilon], and set
delta=epsilon/4, sigma=epsilon/1000, kappa=0,
q1(nu)=5nu/4-1/8,
q2(nu)=5/8-5nu/4+delta-sigma,
q3(nu)=sigma,
Qi=X^qi.
Then q1+q2+q3=1/2+delta. All qi are positive. The four medium-convolution inequalities hold uniformly with strict power margins:
1. nu-sigma-q1=(1/2-nu)/4-sigma >=249epsilon/1000.
2. 1-8sigma-(2nu+q2+2q3)=3(1/2-nu)/4-delta-9sigma >=491epsilon/1000.
3. 2-15sigma-[7/32+nu+q1+5q2+2q3]
   = -39/32+4nu-5delta-12sigma
   >=11/96+(1369/500)epsilon.
4. 2-15sigma-[23nu/16+q1+73q2/16+39q3/16]
   = -93/128+193nu/64-73delta/16-103sigma/8
   >=107/384+(14897/8000)epsilon.
Also q2>=1499epsilon/1000, q3=epsilon/1000>0 and q1>=7/24. The estimates are linear in nu, so endpoint checks prove the uniform box inequalities; replace nu by rational box endpoints and shrink margins slightly when making a finite partition.
Executed Python Fraction verification for epsilon=1/100:
- At nu=1/3+epsilon: (q1,q2,q3)=(.3041666667,.1983233333,.00001); four margins (.0391566667,.11491,.1419633333,.2972670833).
- At nu=1/2-epsilon: (.4875,.01499,.00001); margins (.00249,.00491,.72863,.73955875).
All exact margins are positive; total modulus exponent is .5025 uniformly across the trimmed bad-source range.
Thus the sibling medium-convolution interface can, at its root, distribute the full bad-semiprime source with a signed three-factor modulus coefficient at level X^(1/2+epsilon/4), conditional only on the proposition's analytic proof and the actual gamma-factorization. This is a strict above-half level, not a claim of level .598 or .599.

## 4. Why this matters for W1/W2
Classical BV/ordinary convolution BV can control many positive coefficients, but W1/W2 transitions need signed, state-dependent coefficients. The sibling medium proposition is specifically signed in each of three independent modulus factors and uniform in the moving residue N~x. This is the correct kind of interface for applying the same Buchstab parent/child identities to the same bad-semiprime source at a common total Q.
Proposed W15 construction:
1. Fix one total Q=X^(1/2+delta) on a source exponent box.
2. Freeze a finite causal prefix policy for marked prime factors of m=N-ab. At each parent, retain Q and all ancestor decisions; a child with marked product B uses residual Q/B, not a reset level.
3. For each parent and child atom, factor its actual modulus coefficient as gamma1(q1)gamma2(q2)gamma3(q3) on whole boxes and verify the four inequalities above plus every full-square and selected-complement square condition.
4. Apply the signed medium discrepancy estimate to each admitted family; use ordinary below-half estimates only for the low-rank/endpoint pieces that fail the medium hypotheses.
5. Only then apply W1/W2: child lower defect improves parent upper; child upper defect improves parent lower. Keep the same source, same Q, same singular normalization, and disjoint Buchstab child domains. The sibling H/h recurrence is a template, not a ready-made W15 numerical certificate.
The new root allocation shows no exponent obstruction from nu in (1/3,1/2); it does NOT yet prove that every descendant coefficient has the required three-factor representation.

## 5. Quick排雷: independent Pascadi Kloosterman-fraction theorem
Also inspected Pascadi, arXiv:2611.34917 (2026-11-25), Theorem 5.2 / Corollary 1.4. It is a strong unbalanced-convolution result, but Theorem 5.2 requires residue |a|<=x/12; Corollary 1.4 is even more restrictive. W15's main congruence has residue N comparable to the complete product x, so this theorem cannot be directly substituted for the moving-residue medium proposition. It may become useful after a switch/dispersion step produces a genuinely smaller determinant residue, but no such transformation is established here. This is a useful stop signal against a superficial replace-BV-by-Pascadi claim.

## 6. What is and is not achieved
PROVED THIS ROUND: exact algebraic exponent allocation at root level; exact identification of the W15 source as prime-product congruence ab≡N mod d; source interval and residue ranges match the moving-residue medium interface.
NOT PROVED: the full W15 three-factor coefficient realization for every W1/W2 descendant; all selected-complement square tests; the finite W15 H/h recurrence; any improved numerical R09/R12 bound; final target.
Do not combine this root-level level gain with the separate adaptive-Selberg U_a(b) branch or its .30 budget. The formulations and main terms differ. No Lean validation or independent audit of the sibling medium-convolution proof was done. Overall DESIGN_INCOMPLETE.
Next target: build the finite W15 prefix/atom policy and mechanically verify every parent/child q1,q2,q3 factorization and square inequality at common Q. If a branch fails, isolate the low-rank piece rather than silently treating it as covered.
