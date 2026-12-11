# W15 — parity-seed gap, endpoint repair, and affine-Chowla bridge
Date 2026-12-12. Parent STATUS 7f4b7418130868205d2316625e68925724c7dca2. DESIGN_INCOMPLETE. Locked target: every sufficiently large even N=p+rq, p,q prime, r=1 or prime, r^2<=q. This report adds an independently checkable analytic threshold from a recent unrefereed preprint, audits a prior endpoint issue, and specifies a new same-source W1/W2 + two-point-dispersion target. It does not prove the Goldbach target.

## 1. External candidate: both Liouville signs on a prime/semiprime source
Read Wren Aquila, “Both Liouville signs at a fixed even total with a prime or semiprime summand”, dated 2026-11-27, https://hexagonmath.org/pdf/2611.01153v1 . This is an independent preprint, not independently peer-reviewed/validated here. Its Theorem 1 states that for a prescribed even N, a source m which is prime or a product of two distinct primes >X^(2/13), and an arbitrary nonnegative divisibility-decreasing weight F of the small smooth part n_z of n=N-m, either sign of lambda(n/n_z) occurs with at least 1/4 of the weighted population. More generally, for a selected factor-shape set E, its signed lower coefficient is
  Delta(u,E)=b(E)-U(u)+(1/2)e^(-gamma)u f(u/2),
where U(u)=u*Buchstab(u), b(E) is the prime stratum plus the semiprime shape integral, and f is the standard lower linear-sieve function. The preprint explicitly says one-point progression data plus unsigned shape capacities cannot force the sign on the prime-only population; the missing input is dependence on the actual N-m. This is a useful stop signal for W15, not an accepted supplier.
Relevant proof interfaces in the preprint: (i) distribution of lambda in progressions below X^(1/2-eps) with divisor-power weights; (ii) a small-part local law and Harris inequality; (iii) a lower linear sieve on the remaining medium primes; (iv) shape counting by fixing all but the largest source prime. Every one of these needs independent review before use in W15.

## 2. Exact W15 shape comparison and a certified 0.015868 gap
Take source shape E_u consisting of all source primes and semiprimes whose two prime exponents exceed 1/u. For 3<=u<=13/2 this contains every W15 bad semiprime source with smaller factor >X^(1/3). Its mass is
  b(E_u)=1+log(u-1).
At u=13/2, beta=2/13, so b(E)=1+log(11/2). The bad balanced semiprime shape a in (X^(1/3),sqrt X) has mass
  b_bad= integral_(1/3)^(1/2) dx/[x(1-x)] = log 2.
For u=13/2, f(u/2)=2e^gamma*log(u/2-1)/(u/2), so
  Delta=1+log(11/2)-U(13/2)+2log(9/4).
A directed integer recurrence certifies U(13/2). Let M=8192, Q=10^12, j*=13M/2. Put A_j=B_j=Q for M<=j<=2M. For 2M<=j<j*, define
  A_(j+1)=A_j+floor(A_(j-M)/(j+1-M)),
  B_(j+1)=B_j+ceil(B_(j+1-M)/(j-M)).
Because U(u)=1+integral_2^u U(t-1)/(t-1)dt and U is increasing, the left-endpoint/largest-denominator recurrence gives A_j/Q<=U(j/M), while the right-endpoint/smallest-denominator recurrence gives U(j/M)<=B_j/Q. Exact integer run:
  A_(j*)=3649332292133,
  B_(j*)=3649640761354.
Thus 3.649332292133<=U(13/2)<=3.649640761354.
For log q use the exact atanh series with v=(q-1)/(q+1):
  log q = 2 sum_(k>=0) v^(2k+1)/(2k+1),
and bound the tail after K=64 by 2v^(129)/(129(1-v^2)). This gives the rational roundings
  log(11/2)<1.704749, log(9/4)<0.810931, log 2>0.693147.
Consequently
  Delta < 1+1.704749-3.649332292133+2*0.810931
        =0.677278707867,
  log 2-Delta >0.015868292133 >0.0158.
Direct numerical value is Delta≈0.6771220052. The theorem's quarter bound is consistent: 0.25*(1+log(11/2))≈0.67619, just below the sharper coefficient.
Interpretation: even if the preprint's signed lower lemma is accepted, the one-cutoff signed seed does not yet exceed the entire W15 bad-semiprime source capacity. It misses by at least 0.015868 in the common (Y/log X)*E[F] normalization, before removing partner Omega=3,5 contributions. Therefore this preprint alone cannot force a good source semiprime with prime partner.

## 3. The cutoff u=13/2 is optimal in this one-cutoff shape family
For 3<=u<=4 the lower-sieve term is zero and
  Delta(u)=1+log(u-1)-U(u);
its derivative is -log(u-2)/(u-1)<=0. For 4<=u<=13/2,
  Delta'(u)=1/(u-1)+2/(u-2)-omega(u-1).
The elementary bound omega(s)<=0.5653 for s>=3 (also proved numerically-rationally in the cited preprint) and the endpoint lower bound
  1/(u-1)+2/(u-2)>=2/11+4/9=62/99
give Delta'(u)>=60353/990000>0.06096. For u>=13/2 the source set is frozen at beta=2/13, so
  Delta'(u)=2/(u-2)-omega(u-1).
The elementary induction omega(s)>=1/2 for all s>=1 and 2/(u-2)<=4/9 imply Delta'(u)<=-1/18. Hence u=13/2 is the global maximizer among all one-cutoff choices whose source shape still contains the W15 bad semiprimes. Moving the cutoff alone cannot close the 0.0158 gap.
The preprint's selected-smaller-factor corollary at u=11/2 has a different threshold .96893; the W15 bad smaller-factor band has harmonic mass log2≈.69315, so that selected-set route also does not apply directly.

## 4. Port the user's W1/W2 feedback as a Bellman/LP certificate
The correct next object is not another separable weight w(u). The W15 positive-kernel-obstruction.md already proves that the inherited one-/two-mark separable certificate is maximized by its threshold weight; more scanning of that family cannot improve the seed. The preprint's signed lower lemma supplies a base state indexed by the same source E, the small profile n_z, and one fixed total sieve level Q. Now define a finite state
  S=(source-shape box, marked prefix B, residual Q/B, prime ceiling, sieve parameter, sign orientation).
For every state retain the same real source family and same Q; a child uses Q/B and preserves all ancestor decisions. W1 and W2 are actions, not independent new source families:
- W1: one marked prime; child lower defect improves the parent upper estimate, and the positive switched family is charged once.
- W2: two-level/paired mark; child upper defect improves the parent lower estimate, with the same total Q and disjoint Buchstab domains.
Build lower/upper value arrays H_j,h_j on rational closed cells. The Bellman update is the maximum of the inherited parent bound and every admissible W1/W2 child action, with the full switched positive cost subtracted exactly once. A finite LP can encode these inequalities; a dual feasible vector is the certificate that no child mass is double-counted. Use interval arithmetic for every kernel integral and knot-crossing cell. This is an optimal-control/verification transfer: primal policy = finite marked-prefix strategy; dual multipliers = a proof certificate. The sibling's 200-cell/430-generation recurrence is a template only; its seed and constants cannot be copied into W15.
Quantitative first gate: W1/W2 must add more than 0.0158683 in the same (Y/log X)*E[F] normalization merely to exceed the bad-source shape mass. A complete proof needs additional reserve for partner odd composites (at the final rough cutoff these are the Omega=3,5 corrections) and endpoint errors. So the true required gain is strictly larger. Previous W15 Delta3 rational gain 0.00118245448273 is in a different normalization and does not discharge this target; previous Delta2/Delta3 floating scan is not a certificate. Recompute all rewards in the same small-profile normalization before comparing.
The exact source-to-child arithmetic identity must be fixed before LP construction; do not replace it by independent local densities.

## 5. Cross-domain candidate: Hughes two-point Chowla and a W15 Gram/dispersion theorem
Read Scott D. Hughes, “Two-point Chowla and multiplicative functions at shifted primes”, arXiv:2612.15815 (2026-12-09), https://arxiv.org/abs/2612.15815 . Its Theorems 1–2 prove log-saving cancellation for two nonproportional fixed affine forms, including two Liouville-type functions; its Theorem 3 compares prime sums against a small Cramer model for one fixed shift. The proof uses a determinant amplifier and tensor-product moment bounds. This is a strong technique candidate, but it is NOT directly applicable to W15: the theorem's implied constant depends on the fixed forms, whereas W15's coefficients grow with X; it sums over all n, not over prime b with a log weight; and Theorem 3 treats one fixed shift, not a product of two growing affine forms.
For W15, in a common prime box a,a'~X^nu and b~X^(1-nu), the two forms are
  L_a(b)=N-ab,   L_(a')(b)=N-a'b,
with determinant N(a'-a). The precise missing extension is a uniform, prime-weighted, averaged two-form dispersion estimate for
  sum_(a!=a', a,a' prime) sum_b Lambda(b) W(a,a',b)
       lambda(N-ab)lambda(N-a'b),
uniform in N and the dyadic boxes, with error o(P_A^2 B/log^2 X) in the natural log-weighted scale (or the sharper one-sided error demanded by the W15 Gram budget). The local singular factor mean already proved in linked-fibre-local-singular-mean.md gives the correct averaged local normalization 1+O_A(log^-A X), but it does not bound this global remainder. A coefficient-uniform version of Hughes's determinant amplifier, combined with Vaughan/Heath-Brown decomposition of Lambda(b), is a plausible cross-domain route. No such uniform prime-weighted theorem is currently supplied.
This is the genuinely nonseparable input that could evade the density-matched parity construction: it uses the shared prime b and the linked forms N-ab,N-a'b, not only separate AP marginals.

## 6. Audit correction to the preceding whole-box packing report
The previous report prefix-selected-whole-box-adaptive-parent.md stated the two-group capacity L-A>0 for all nu<=1/2 while fixing lambda=min(.55,1-nu-.001). This is false in the last strip nu>=.4995, where L-A=1-2nu-.001+5sigma can be nonpositive. Do not quote the untrimmed all-nu lemma.
Repair: for each fixed epsilon>0, restrict nu to [1/3+epsilon,1/2-epsilon], set lambda_epsilon=min(.55,1-nu-epsilon), sigma<<epsilon, L=lambda_epsilon+sigma and A=nu-4sigma. Then L-A>=epsilon+5sigma>0 in the sloping branch; in the flat branch it is larger. The omitted endpoint strips are handled by the ordinary fixed-a linear upper sieve with D=Y^.48 and z=X^rho; since (1-nu)*.48/rho>1 uniformly near nu=1/2, the total omitted source cost is O(epsilon H_N). The lower endpoint strip is likewise O(epsilon H_N). Take limsup N first, then epsilon down to zero. With theta_cov=L+2zeta and zeta<<sigma, the selected prefix B satisfies v0<=B<=u0 (u0>=.227 for theta_cov<=.551 and alpha0=1+o(1)); the C<1 branch re-partitions all slots into A,D/A exactly as in the sibling coefficient appendix, and the tensor identity is then applied to that whole-atom partition. The earlier 5.12 parent constant remains only a conditional limiting candidate after this repair and independent supplier audit; it is not a fixed-epsilon theorem.
This correction is recorded to prevent propagation of the endpoint gap.

## 7. Literature and restart decisions
- Matomaki–Zuniga-Alterman, “Weighted sieves with switching”, published 2025: demonstrates real gains from switching weights for prime/P3 problems, but does not itself overcome the P2 parity barrier. https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philological-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C
- Wren Aquila's 2026 preprint is a promising smooth-profile signed seed but is unreviewed and falls short of the W15 bad-source shape by a rigorously certified 0.0158683, before partner odd-composite costs.
- Hughes's 2026 two-point Chowla preprint offers the right kind of determinant-amplifier technique, but the required growing-coefficient, prime-weighted version is open.
Next round: (i) instantiate the W1/W2 Bellman state on the Wren seed with a single common Q and recompute the positive reward in the same EF normalization; (ii) in parallel, formulate the coefficient-uniform prime-weighted two-form dispersion lemma for N-ab,N-a'b and identify its exact Type I/II inputs; (iii) complete independent audit of the sibling moving-residue medium proposition and all selected-square branches. No final positive bound, no Lean validation, no proof of the target. DESIGN_INCOMPLETE.
