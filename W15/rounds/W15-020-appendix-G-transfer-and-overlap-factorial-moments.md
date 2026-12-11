# W15.020 — transfer audit: Appendix-G feedback on the R09 semiprime-source family and the repeated-mark obstruction
Date: 2026-12-12. Branch W15. Parent STATUS blob 6f...? (latest fetched before this round). DESIGN_INCOMPLETE. No final pointwise theorem claimed.

## 1. Return to the original R09 target
Do not make the frozen Richert mean-square estimate the sole route. Retain it as an averaged diagnostic only. The active direct target is
C_bad(N;y)=sum_{n in B_2(N)} 1_{P^-(N-n)>=N^y} 1_{N-n composite},
where B_2 consists of source semiprimes n=ab in [N/2,3N/4] with a<b<a². The current R09 budget is:
- natural model 6.3972 H_N;
- required lower bound 5.86 H_N;
- existing low-factor lower 2.241106 H_N;
- high-factor natural-model contribution 3.293155 H_N;
- remaining gap 0.325739 H_N.
The high part is not yet an unconditional lower bound. No model value is credited as proof.

## 2. Exact source-family representation
Write the source as a positive two-slot prime-box family
Psi_N(n)=sum_{a,b prime; ab=n; N/2<=ab<=3N/4; a<b<a²} 1.
Dyadically partition u=log_N a in [1/3,1/2]; then log_N b=1-u+O(1/log N), so both source slots have fixed positive lower exponent >=1/3. The source-product density on the interval is governed by dmu_2=du/[u(1-u)], with total exponent integral int_(1/3)^(1/2)du/[u(1-u)]=log 2. The reflected variable is m=N-ab.
A required transfer supplier is a uniform product-in-progressions estimate for this exact nonnegative two-prime source family, with the *same exact coprime main term* and the full finite lower/upper/marked coefficient families:
sum_(q<=N^theta) rho_N(q){sum_(a,b)Psi_N(ab)1_(ab=N mod q) - 1_(q,N)=1/phi(q) sum_(a,b)Psi_N(ab)} = O_A(N/log^A N).
First prove it for theta<1/2 by the below-half convolution mechanism of the full version's Appendix D.2; then audit whether Appendix C's factorization branch and Appendix D.3 extend the same source family to theta=nu=249/448=0.55580357. The two source variables are long (>=N^(1/3)), so a balanced factorization of q is geometrically plausible, but no extension above 1/2 is claimed until all factorization and selected-complement square tests are checked.

## 3. Exact W1/W2 transfer gates from the full version
The full version's Appendix G.3 is not a generic slogan. For every positive marked family sigma(B), keep:
- one common total level Q=N^lambda;
- L=lambda-log_N B bounded below by a fixed positive constant;
- alpha=(1-log_N B)/L >=2;
- fixed positive lower exponents for all marked primes;
- every full and selected-complement square test;
- the same prime ceiling/factorization branch and the exact coprime supplier.
The classical branch has complete modulus below N^(1/2-epsilon); the enhanced branch additionally needs the physical cutoff N^(L/S)<N^chi. W1/W2 cannot be transferred by changing Q, deleting a square test, or replacing the positive family with a signed weight.
For a two-mark parent B=r ell with u=log_N r in (t,.20), v=log_N ell in [beta,t), beta=.1, t=Theta/3, Theta=.499, use Q=N^Theta. Then L=Theta-u-v and alpha=(1-u-v)/L>2 throughout the compact interior. Order the smaller mark ell first and r second. The full square tests reduce to 2v<Theta and v+2u<Theta. This is a nonempty, substantial positive marked-family region (all inequalities strict away from boundaries). The source is Psi_N(ab), not a single prime; the Appendix-D two-slot supplier is therefore mandatory.
The existing W2 seed is an upper defect Phi_S<=1-J with J=0.02327..., not an automatic lower bound for the repeated-mark count. The W2 two-step action also requires s<phi_3<phi_2<phi_1<s0<=5 and the exact D5-D8 pair gates. It is only usable after the above family and square tests are verified. The current seed is certified only through S=11/5; it does not directly solve the R09 y=.1,z=.1663 difference, whose natural sieve arguments at Q=N^.499 are s_y=4.99 and s_z=3.00. In particular, do not claim that the 2.327% seed defect alone closes the 0.325739 H_N gap.

## 4. W15-OVERLAP: factorial-moment formulation
For the local repeated-mark test, Theta=.499, beta=.1, t=Theta/3=.166333..., u in (t,.20), v in [beta,t). Previous certified analytic-design diagnostics are:
L_beta(u)=integral_(beta)^t dv/[u v(Theta-u-v)],
U_beta,t(u)=integral_(beta)^t dv/[u v(Theta-u-v)] with the relevant interval conventions from W15.019; on the target interval the integrated first-moment/overlap gap is -0.062615 (normalization 4 I_bad H_N), with U1=0.511294. Thus the simple repeated-mark upper exceeds the new one-mark lower by 12.25% of U1.
For old-mark multiplicity K, Bonferroni gives union upper S1-S2+S3..., where S2 is the positive family with a new r and two distinct old marks ell1>ell2. A sufficient local improvement is a *lower* bound for S2 of at least 0.062615 in the same normalization, together with an upper bound for S3 (and higher terms if retained). This is the exact next local obligation; merely estimating S2 from above does not help.
A diagnostic integration of the reciprocal-exponent kernel over the fully nested-square-admissible three-mark subregion
t<u<.20, beta<v2<v1<t,
2u<Theta, u+2v1<Theta, u+v1+2v2<Theta
gave 0.008821 versus U1=0.511294 (about 1.73%). This is NOT a theorem or a bound for S2; it says the naive fully square-admissible subregion is too small to meet the 12.25% target by itself. A successful route must use a larger conditional dispersion region, additional selected-complement states, or a different inclusion-exclusion identity. The obstruction is now explicit: the three-mark source family needs a five-slot correlation (two source primes a,b plus r,ell1,ell2), while the current full-square factorization only certifies a small portion.

## 5. External supplier audit (new 2026-12-11 preprint)
A newly found preprint, *Chen's theorem with a prime below N^0.915*, supplies:
- a signed prime-side distribution statement at level N^0.513 for its specified marked family;
- switched product-side estimates for specified triple boxes at levels about 0.423337–0.456199 and quartet boxes at 0.414860.
This is a useful methodological supplier: signed dispersion, factorization into two modulus groups, and product-side switching. It is NOT a direct theorem for W15.020: its stated marked interval and its selected triple/quartet boxes differ, and it does not state the required fixed-N lower bound for the five-slot family Psi_N(ab) with three reflected marks. Do not silently identify its product-side upper-sieve estimate with the needed lower overlap estimate. Audit its factorization proof for the two-prime source family and for the exact five-slot progression before importing any lemma. Treat it as a preprint, not peer-reviewed input.

## 6. Precise next proof tasks and stop conditions
A. Prove the two-slot source distribution for Psi_N(ab) with the exact local factor C_N and the same coprime mean, first for theta<1/2, then test theta=.499 and the full-version nu=.5558 factorization branch. Stop if a square/selected-complement test fails; do not call the family admissible.
B. Prove a lower estimate for S2 on a region large enough to contribute >=0.062615 (in the W15.019 normalization), using the W2 pair feedback only on admitted positive families. Also bound S3/higher factorial terms with explicit signs.
C. If W2 cannot cover enough, seek a conditional Type II/dispersion estimate for the five-slot source family, not a generic BV statement. The total modulus target is initially N^.499; any .513 extension must include a full factorization certificate and exact coprime main term.
D. Keep the R09 high-factor 3.293155 H_N as MODEL ONLY until an unconditional supplier is proved. Final gate remains C_bad>=5.86 H_N.
E. Keep the frozen mean-square result as almost-all support only; it cannot eliminate exceptional even N.

## 7. Restart state
- Active line: R09 real composite mass + W15-OVERLAP factorial moments.
- Full-version transfer: Appendix G.3 W1/W2 and Appendix D.2/D.3; all support/square/prime-ceiling conditions mandatory.
- New external candidate: 2026-12-11 Chen preprint's .513 prime-side and .423-.456/.41486 product-side estimates; use only after proof-level audit.
- No new positivity credit, no uniform fixed-N theorem, no Lean verification. DESIGN_INCOMPLETE.
