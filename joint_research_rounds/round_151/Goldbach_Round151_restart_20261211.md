# Round 151 — p-centred projective dispersion and rough prime-complement transfer
Date: 2026-12-11  
Parent: R150, commit b8fb2e336a3e6849779495b14c680851a270869c  
Branch: research/round-151-20261211  
Status: **NOT_PROVED**. No change to the original target: every even integer \(N\geq4\) is a sum of two primes. No historical masks, weights, normalizations, or R37 stopping gates are changed.

## 0. Scope and authority

This round works on the two active residuals only:
- **.1 Spectrum:** the actual signed cross-prime row / high-tag Gram energy.
- **.2 Ratios:** the actual near-full-conductor prime–rough-Möbius contrast.

Routes .3 conductor, .4 P5/P7, and .5 quaternion remain frozen at their original R37 gates (recorded in §5). No new input was found that meets any of those gates.

The external RH/Dirichlet-GRH formalization already recorded in R146 remains an external project dependency. This round does not rerun or independently audit that external proof, and does not claim that the Goldbach project has proved RH/GRH. All inherited analytic caps remain inherited, not newly certified.

R150.1–.2 are read as the immediate baseline:
- \(T=X^{7/40}\), \(M=X^{1/2}\), \(B=X^{27/40}\), actual prime rows \(P\asymp H=X^{13/20}\), with the original unrenormalized row weights and masks.
- For an actual prime tag \(d=p\asymp T\), \(h=(d,a)=p\), and \(a\asymp Q=X^q\), R150 groups the union of reduced centres. Its absolute row envelope is
  \[
  X^\varepsilon\frac{X}{\sqrt{TMQ}}\left(1+\frac{Q^2}{X}\right).
  \]
  For \(q>1/2\), the exponent is \(3q/2-27/80\). The existing shared threshold \(q<67/120\) is recovered; no new signed saving was paid. Above it the needed aggregate signed saving is \(X^{3q/2-67/80+\eta}\).
- R150.2 is an exact aliasing calculation only on \(N=2^k\). With \(K_0=\exp(10(\log\log N)^2)\), \(d\) the largest power of two at most \(N/K_0\), and \(L=N/d\in[K_0,2K_0)\), the low-conductor projection is
  \[
  E_dF(a)=\frac1L\sum_{j=0}^{L-1}F(a+jd).
  \]
  Each original interval \(I_i\) has diameter \(<d\), so its actual column has at most one nonzero entry per fibre. This does not establish a general-even-\(N\) projection.

## 1. Route .1 — exact conditional-variance form of the spectral obstruction

### 1.1 Exact kernel identity

In the R144 actual high-tag Gram calculation, write the tagged denominator as \(a=pc\), with \(p\asymp T\), \((p,c)=1\), and let
\[
z=(P,b),\qquad z'=(P',b'),\qquad
\Delta=\det(z,z')=P'b-Pb'.
\]
The original centred local kernel is
\[
K_{p,c}(z,z')
=\mathbf1_{pc\mid\Delta}
-\frac1{p-1}\mathbf1_{c\mid\Delta}.
\]
Since \(p\) and \(c\) are coprime, this is exactly
\[
\boxed{
K_{p,c}(z,z')
=\mathbf1_{c\mid\Delta}
\left(\mathbf1_{p\mid\Delta}-\frac1{p-1}\right).
}
\tag{1.1}
\]
No approximation, averaging hypothesis, or independence assumption is used.

All actual supported coordinates are units modulo \(pc\), as in the inherited R144 row construction. Thus \(c\mid\Delta\) means that \(z,z'\) determine the same projective ratio \(P\bar b\pmod c\); \(p\mid\Delta\) means that their nonzero slopes \(P\bar b\pmod p\) coincide.

For fixed \(p,c\), let \(W(P,b)\) denote the exact inherited row coefficient, including all first-ray and second-ray factors, original hard endpoints, signs, and masks. For each \(u\in(\mathbb Z/c\mathbb Z)^\times\) and \(x\in\mathbb F_p^\times\), define
\[
A_u(x)=
\sum_{\substack{(P,b)\ {\rm in\ the\ actual\ support}\\
P\bar b\equiv u\pmod c\\
P\bar b\equiv x\pmod p}}
W(P,b).
\]
Then the full local Gram form is the exact conditional variance
\[
\boxed{
\mathcal V_{p,c}
=\sum_u\sum_{x\in\mathbb F_p^\times}
\left|A_u(x)-\frac1{p-1}\sum_y A_u(y)\right|^2.
}
\tag{1.2}
\]
Equivalently, finite-group Parseval gives
\[
\boxed{
\mathcal V_{p,c}
=\frac1{\varphi(c)(p-1)}
\sum_{\chi_c\bmod c}
\sum_{\substack{\chi_p\bmod p\\\chi_p\ne\chi_0}}
\left|
\sum_{P,b}W(P,b)\,
\chi_c(P\bar b)\chi_p(P\bar b)
\right|^2.
}
\tag{1.3}
\]
The same identities apply to the inherited \(t\)-derivative coefficients.

The R144 diagonal contribution \(E_{\rm diag}\) is already separately paid:
\[
Q_1^2E_{\rm diag}\ll X^{-1/8}L^{-A}.
\]
The off-diagonal term is \(\mathcal V_{p,c}-E_{\rm diag}\). Thus the actual missing input is not an unsigned divisor bound or a generic norm estimate: it is an upper bound on the conditional variance (1.2), for the exact signed prime-row/Möbius coefficients, uniformly in the original dyadic blocks, labels, and \(t\)-derivatives.

A sufficient inherited target remains
\[
\boxed{
\sup_t E_{\rm cross}(t)\le Q_1^{-2}X^{-d_0}
\quad\text{for some fixed }d_0>0,
}
\tag{1.4}
\]
with the original masks and normalization. This is sufficient for the R144 deterministic fourth-norm consumer; it is not yet proved.

### 1.2 Cross-field graft: projective class lattices and conditional line mixing

Equation (1.1) has a useful geometric interpretation:
- \(c\mid\det(z,z')\) places the two vectors in the same projective class modulo \(c\);
- the additional \(p\mid\det(z,z')\) asks for equality of their projective lines modulo \(p\);
- subtracting \(1/(p-1)\) removes the uniform mean on the nonzero-slope fibre.

For a primitive vector \(z_*\), the class
\[
\Lambda_C=\{z'\in\mathbb Z^2:c\mid\det(z_*,z')\}
\]
is a rank-two lattice. The R144 Gram problem is therefore a **conditional mixing problem for prime-weighted points in projective class lattices**, with an extra centred local-line test at \(p\).

A recent research lead is Wren Aquila, *Möbius and Liouville on prime complements in arithmetic progressions*, 10 Dec 2026, https://hexagonmath.org/2612.00985v1. Its §§2.2–2.3 construct projective class lattices, use complete Kloosterman-type root counts, line averages over \(\mathbb P^1(\mathbb F_p)\), a stored-line/Markov operator, and high trace moments. The root-counting section assumes two coordinate scales \(U_0,V_0>X^{1/6}\). In our R150 range,
\[
P\asymp X^{13/20},\qquad
b\asymp X^{q-7/20},\qquad q\ge67/120,
\]
so the smaller exponent is at least \(5/24>1/6\). This is a genuine scale match worth testing.

However, this is **not an admitted theorem for our kernel**:
1. Aquila's determinant and endpoint coefficients are different from the exact R144 coefficient \(W(P,b)\).
2. Its line averaging uses a multi-band memory construction; the transfer to our single \(p\)-centred variance has not been proved.
3. The paper's Theorem A assumes \(H^{2'}\), and its stronger affine version additionally assumes Guo's affine determinant argument. The paper itself labels its text primarily AI-generated; we have not independently audited its proof.
4. Its final signed-edge estimate is logarithmic, whereas R144's current deterministic fourth-norm consumer carries an \(X^\varepsilon\) loss. A direct operator-norm/trace-moment replacement of that consumer, or a power-saving variance estimate, is still needed.

**New exact theorem contract S151-PCL.** Prove, for the actual R150/R144 coefficients, a p-centred projective-class dispersion estimate which bounds the sum of (1.2), including the derivative form, by \(Q_1^{-2}X^{-d_0}\) (or proves a stronger direct operator estimate that closes the original fourth-norm consumer). The proof must preserve:
- true prime rows \(P,P'\asymp X^{13/20}\);
- the actual rough Möbius offsets \(b,b'\);
- the exact squarefree tag \(a=pc\), with \(p\asymp X^{7/40}\);
- the original nonzero-determinant condition, all row weights, hard endpoints, and both ray masks;
- the same-centre uniformity and the full \(t\)-derivative cost.

A geometric count of unweighted lattice points is insufficient; the prime/Möbius coefficients must be retained through the operator estimate.

### 1.3 Kloosterman-fraction scale test — promising but not yet a transfer

Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917, Theorem 3.10, proves for arbitrary coefficient sequences
\[
\begin{aligned}
&\sum_{\substack{m\sim M,\ n\sim N\\(m,n)=1}}
\sum_{a\sim A}\alpha_m\beta_n\nu_a
e\!\left(\vartheta a\frac{\bar m}{n}\right)\\
&\quad\ll (MN)^{o(1)}\|\alpha\|\|\beta\|\|\nu\|\sqrt{MNA}\\
&\qquad\times\left(
\frac{|\vartheta|A}{MN}
+\frac{(M+N)^{3/5}(N+A^2)^{3/5}}{M^{2/5}N^{9/10}A^{3/5}}
+\frac{N^{3/8}}{M^{1/2}A^{1/4}}
+\frac{N^{3/4}}{M}
\right)^{1/2}.
\end{aligned}
\]
A scale-compatible *candidate* after Poisson/reciprocity would be
\[
M=X^{13/20},\quad N=X^{q-7/40},\quad A=X^{7/40},
\quad |\vartheta|\ll X^{19/40}.
\]
Under this assignment, the four bracket exponents are
\[
\frac7{40}-q,\qquad
\frac{31}{400}-\frac{3q}{10},\qquad
\frac{3q}{8}-\frac{139}{320},\qquad
\frac{3q}{4}-\frac{25}{32}.
\]
The second term is the largest throughout \(67/120\le q\le27/40\). It would give an amplitude saving
\[
\sigma_{\rm KP}(q)=\frac{3q}{20}-\frac{31}{800}.
\]
The R150 row-envelope target requires
\[
\sigma_{\rm req}(q)=\frac{3q}{2}-\frac{67}{80}.
\]
These two exponents meet at
\[
q=\frac{71}{120}.
\]
Thus, **if** an exact reduction to this Kloosterman-fraction form exists with these lengths and coefficient norms, it could potentially pay the narrow additional interval
\[
67/120<q<71/120.
\]
It does not pay the upper interval \(71/120\le q\le27/40\).

This is only a scale diagnostic. No exact Poisson identity has yet established that the R144 conditional variance equals or is bounded by this trilinear form. In particular, the appearance and size of \(\vartheta\), the role of the p-tag, and the factorization of the graph-supported coefficients \(W(P,b)\) must be derived, not guessed. No paid region is recorded from this calculation.

**Spectral stop signal:** stop tuning the absolute union-centre occupancy estimate. The next useful result must be either S151-PCL or an exact Poisson/Kloosterman representation of (1.3), with all coefficient and range checks. R150's \(q<67/120\) payment remains the only paid range; no extension is claimed here.

## 2. Route .2 — exact high-conductor contrast and a rough prime-complement theorem

### 2.1 Preserve the R150 dyadic alias identity

For \(N=2^k\), keep
\[
K_0=\exp(10(\log\log N)^2),\quad
d=\text{largest power of two}\le N/K_0,\quad
L=N/d\in[K_0,2K_0).
\]
The low-conductor projector is the exact fibre average \(E_d\). For each original label \(i\), the interval \(I_i\) has diameter \(<d\), so the actual \(H_i\) has at most one nonzero value per fibre. R150 proves
\[
\|E_dH_i\|_2^2=L^{-1}\|H_i\|_2^2,\qquad
\|(I-E_d)H_i\|_2^2=(1-L^{-1})\|H_i\|_2^2.
\]
Thus the high projector retains nearly all individual column energy. This is a geometric identity, not a bound on the prime coupling.

With the common rough Möbius source
\[
H_0(b)=\mu(b)\mathbf1_{P^-(b)>y}\mathbf1_{(b,N)=1},
\]
the exact remaining coupling is, up to the inherited inner-product convention,
\[
\boxed{
\mathcal H_N=
\sup_{|z_i|\le1}
\left|
\sum_i z_i f_\delta(C_i)
\sum_{b\in I_i}H_0(b)
\left[
P_w(C_i b)-\frac1L\sum_{j=0}^{L-1}P_w(C_i b+jd)
\right]
\right|.
}
\tag{2.1}
\]
Here \(P_w\) is the actual reflected-prime function from R124/R148; the intervals, \(C_i\)-weights, and all unselected-source masks are unchanged. The dual signs \(z_i\) are necessary because the original target is an aggregate absolute bound, not just cancellation in the sum over labels.

The required input remains \(\mathcal H_N=o(T_N)\), where
\[
T_N=\delta N\frac{N}{\varphi(N)},\qquad
\delta=\frac{16\log\log N}{\log N}.
\]
The current aliasing identity only covers \(N=2^k\). It is not a proof for all even \(N\).

### 2.2 New external results: useful, but not the missing prime selector

The public Lean repository Goldbach-Proofs/binary-goldbach-chowla reports verified all-integer reflected correlations
\[
S_\mu(N)=\sum_{n<N}\mu(n)\mu(N-n)=o(N),
\qquad
S_\lambda(N)=\sum_{n<N}\lambda(n)\lambda(N-n)=o(N).
\]
Its README records quantitative \(O(N/\sqrt{\log N})\) bounds for the all-integer statements and \(O_\varepsilon(N/(\log N)^{1-\varepsilon})\) bounds for sufficiently large even targets. The proofs use its vendored Dirichlet-GRH formalization and the README records source builds and an axiom audit:
https://github.com/Goldbach-Proofs/binary-goldbach-chowla

This is a valuable unweighted parity input, but it does **not** estimate (2.1). The latter has:
- a true-prime selector \(P_w\), not \(\mu(N-n)\);
- a fixed progression \(P=N-C_i b\);
- a roughness cutoff \(P^-(b)>y\);
- a label-dependent interval \(I_i\);
- an absolute-value/dual-sign aggregation over \(i\).

The implication
\[
\sum_n\mu(n)\mu(N-n)=o(N)
\quad\Longrightarrow\quad
\sum_{b\in I_i}\mu(b)\Lambda(N-C_i b)=o(T_N)
\]
is not valid without a separate prime-selector and progression transfer theorem. The unweighted correlation may cancel between prime and composite complementary values. No such transfer has been proved here.

### 2.3 A closer lead: prime complements in arithmetic progressions

Aquila's 10 Dec 2026 preprint, *Möbius and Liouville on prime complements in arithmetic progressions*, https://hexagonmath.org/2612.00985v1, states Theorem A:
\[
\sum_{k\in\mathcal D}\max_{0\le y<N}
\left|
\sum_{\substack{p\le y\\k\mid N-p\\p\equiv a_k\pmod{q_k}}}
\mu(N-p)\log p
\right|
\ll
N(\log N)^{-c}
\sum_{k\in\mathcal D}\frac{\epsilon_k}{\varphi([k,q_k])}
+N(\log N)^{-A}.
\]
Its stated inputs are:
- (I) \(H^{2'}\) plus QRH(7/8), giving \(c<1/10\);
- (II) Guo's affine determinant argument plus \(H^{2'}\) and QRH(7/8), giving \(c<1/2\).

Taking \(q_k=1\), \(k=C_i\), and using differences of prefix endpoints matches the unroughened progression \(P=N-C_i b\). On \((b,C_i)=1\), squarefreeness gives
\[
\mu(N-P)=\mu(C_i b)=\mu(C_i)\mu(b).
\]
The R148 mask-removal error for the \(r_i,q_i\) factors remains \(O(NL^2/y)=o(T_N)\). The arbitrary-subset form also permits a layer-cake insertion of \(f_\delta(C_i)\), giving the unroughened comparison
\[
\ll N(\log N)^{-c}
\sum_i\frac{f_\delta(C_i)}{\varphi(C_i)}
+N(\log N)^{-A}
\ll N(\log N)^{-c}v(1+\ell)+N(\log N)^{-A},
\]
using the inherited R120 estimate.

This is not sufficient for (2.1): \(T_N\asymp \delta N\,N/\varphi(N)\), and the displayed bound misses the required scale by a positive power of \(\log N\) even before restoring the roughness cutoff. More importantly, Theorem A controls \(\mu(N-p)\) without the exact restriction \(P^-(b)>y\).

The source labels this preprint primarily AI-generated. We have not independently audited its 32-page proof. Its \(H^{2'}\) input is an explicit correctness assumption about the cited Lü–Wang–Wu arguments; the stronger affine version also invokes Guo v2. QRH(7/8) is covered by the already registered Dirichlet-GRH input, but \(H^{2'}\) and the affine transfer are not admitted here. Theorem A is therefore a research lead, not a proved project input.

### 2.4 Exact missing theorem: roughness-localized prime-complement progression estimate

The R148 source is not the unroughened \(\mu(N-p)\) sequence; it is the rough part \(H_0(b)\). A naive exact expansion
\[
\mathbf1_{P^-(b)>y}
=\sum_{\substack{d\mid b\\P^+(d)\le y}}\mu(d)
\]
followed by termwise use of Theorem A replaces \(C_i\) by \(C_i d\). Taking absolute values loses the signed sieve cancellation and incurs
\[
\sum_{d\mid\prod_{r\le y}r}\frac1{\varphi(d)}
\asymp \log y,
\]
which is too large. No cancellation across these \(d\)-terms is currently established.

A sufficient new input is the following **rough prime-complement theorem**, uniformly for the actual squarefree label family \(C_i\le N^{9/20}\), the original intervals \(I_i\), and all dual signs:
\[
\boxed{
\sup_{|z_i|\le1}
\left|
\sum_i z_i f_\delta(C_i)
\sum_{\substack{b\in I_i\\P^-(b)>y\\(b,N)=1}}
\mu(b)\Lambda(N-C_i b)
\right|
\ll
N(\log N)^{-c}\frac1{\log y}
\sum_i\frac{f_\delta(C_i)}{\varphi(C_i)}
+N(\log N)^{-A}
}
\tag{2.2}
\]
for some fixed \(c>0\) and every fixed \(A>0\), with all constants uniform in the fixed even target.

Why this is the right scale: R120 gives \(\sum_i f_\delta(C_i)/\varphi(C_i)\ll v(1+\ell)\), while \(\log y=v/\delta\). Hence the main term in (2.2) is
\[
N(\log N)^{-c}\delta(1+\ell),
\]
which is \(o(T_N)\), since \(N/\varphi(N)\ge1\) and \(\ell=O(\log\log\log N)\). This would pay the actual unselected rough source on the dyadic subsequence, after the already established transfers.

A possible proof design, not yet a proof:
1. Apply Buchstab/factor-list decomposition to the \(y\)-rough \(b\)-range. Since \(\log b/\log y\le u=L/\log y\), the number of prime factors is \(O(u)\), with \(u=t/v\); the resulting factor-list count is \(L^{o(1)}\).
2. Separate the one-prime \(b\) contribution and pay it by a direct upper-bound sieve/Brun–Titchmarsh estimate with the original \(C_i\)-weights.
3. On the remaining multi-factor pieces, use a signed Vaughan/Heath-Brown decomposition and a moving-centre affine determinant estimate. The decomposition must preserve the actual \(\mu(b)\) signs, the \(P^-(b)>y\) condition, and the label-dependent endpoints.
4. Prove a weighted version uniform over arbitrary subsets of the \(C_i\) and dual signs \(z_i\), with the explicit \(1/\log y\) density factor. A termwise absolute sum over the small-prime divisor expansion does not suffice.

### 2.5 General-even-\(N\) obstruction in the dyadic alias construction

The R150 projection uses a divisor \(d\mid N\) with \(N/d\asymp K_0\). Such a divisor exists for \(N=2^k\), but not for general even \(N\). For example, if \(N=2r\) with \(r\) an odd prime, the possible quotients \(N/d\) are \(1,2,r,2r\); for large \(r\), none lies in \([K_0,2K_0]\).

Thus even a proof of (2.2) on \(N=2^k\) would not close the all-even target through this aliasing argument alone. A general-N replacement is required: either a divisor-free high-pass kernel on \((\mathbb Z/N\mathbb Z)^\times\) with a comparable low-frequency bound, or a direct uniform estimate of the original high-conductor bilinear form without using a single divisor \(d\).

**Ratios stop signal:** do not infer prime-restricted cancellation from the unweighted Corradi–Kátai correlation, and do not treat the unroughened prime-complement theorem as a bound for \(H_0\). The next task is to prove (2.2) or an equivalent direct high-conductor estimate, and separately remove the \(N=2^k\) restriction.

## 3. Route .3 — conductor: frozen, exact restart gate retained

R37.3 remains FROZEN_NO_ADMITTED_RESTART. No new paid original obligation.

Original blocker: the four-distinct signed term, all original masks, common large multiplier, and recombination.

Restart only on either:
\[
E_F\le x^{\,2-\Gamma-2\omega-\eta},
\]
or a strict actual \(o(x)\) consumer with every original cost and mask included. Pascadi arXiv:2611.34917 remains a lead, not a matched theorem for the original common multiplier and masks.

## 4. Route .4 — P5/P7: frozen, exact restart gate retained

R37.4 remains FROZEN_NO_ADMITTED_RESTART. No new paid original obligation.

Restart only upon one of:
- an actual weighted return lower bound for the original marked six-prime source;
- the original source lower bound plus singleton upper bound, with all original losses;
- a valid new fixed-\(N\) prime supply with the complete original masks.

Unweighted supply, graph-only supply, or a different centre does not satisfy this gate.

## 5. Route .5 — quaternion / actual prime graph: frozen, exact restart gate retained

R37.5 remains FROZEN_NO_ADMITTED_RESTART. No new paid original obligation.

Restart only upon:
- a direct quantitative lower bound for the original actual prime-edge mass; or
- the original sufficient core together with paid true-degree and common-neighbour estimates.

Candidate graph spectra, transport identities, or generic Markov positivity do not pay actual prime-edge mass.

## 6. Round result and R152 entry

New results from this round:
1. Exact identity of the R144 centred kernel with a conditional projective-line variance, plus its exact multiplicative-character Parseval form.
2. A concrete projective-class-lattice/conditional-line-mixing theorem contract for the actual spectral source.
3. A quantitative Kloosterman-fraction scale test. It suggests a possible partial interval only if the exact Poisson reduction is established; no range is marked paid.
4. Identification of a rough prime-complement theorem (2.2) that would pay the R150.2 unselected rough source at the correct \(T_N\) scale.
5. A precise explanation why the all-integer Möbius/Liouville reflection theorem and the unroughened prime-complement estimate do not by themselves imply (2.1).
6. The general-even-\(N\) divisor obstruction for the R150 dyadic alias projection.

No new analytic estimate was proved, no prime computation was run, and no Lean theorem or formal certificate was produced. No new original obligation is marked paid. Strong Goldbach remains **NOT_PROVED**.

**R152 should focus narrowly on:**
- deriving the exact Poisson/reciprocity identity for (1.3), then verifying whether Pascadi Theorem 3.10 applies with the actual coefficient sequences and parameter ranges;
- deriving a weighted roughness-localized version of the prime-complement estimate (2.2), or proving an equivalent direct high-conductor estimate;
- keeping the general-even-\(N\) projector problem explicit.

All five original arithmetic targets and the R37 restart gates remain unchanged.
