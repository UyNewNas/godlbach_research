# W15-D22 — marked-small-factor three-slot dispersion and same-level feedback carrier
2026-12-12. DESIGN_INCOMPLETE. Parent D21 c8d49436e6f4c1edbb86dc97a26505e2d15ce9b4. Read sibling sources:
- proof-library/source/generalized-one-step-double-sieve.tex
- proof-library/source/same-new-level-double-sieve-route.tex
- proof-library/source/second-seed-certified-finite-feedback.tex
- paper/release-20261106/en/argument.tex (same-Q Buchstab feedback and seed states).
External method audit: Ruiyi Zhang, “Shifted primes in arithmetic progressions to large moduli with linear sieve remainder weights”, DOI 10.5281/zenodo.23615525, especially abstract dispersion H1–H7 and Theorems 3.1–3.2 at https://rz.edu.pl/html/shifted-primes-linear-sieve-level-distribution/. This round proves an exponent-only H3 packing envelope and exact local-density correction; it does NOT yet verify the marked Iwaniec coefficient identity H1/H2 or source boundary/box hypotheses H6/H7. No Lean, no shared STATUS, no sibling edits, no final positivity.

## 1. Parameter window where finite rank and positive linear sieve coexist
Set
nu0=249/448-1/10000=155597/280000, t0=417/5000=0.0834, t1=9/100=0.09, alpha=23/100=0.23, z=N^alpha, common total level Q=N^nu0.
Let r be a marked prime with N^t0<=r<=N^t1, p in [N/4,N/2], q=(N-p)/r and P^-(q)>z. Since
4 alpha=23/25=0.92 > 1-t0=4583/5000=0.9166,
q< N^(1-t0)<z^4. Hence Omega(q)<=3. Also r²<=q since 2t1=0.18<1-t1=0.91. This is a valid subregion of the original r²<=q target.
Residual sieve ratio
s(t)=(nu0-t)/alpha
satisfies exactly
130397/64400 <= s(t) <= 26449/12880,
i.e. 2.0247981... <= s <= 2.0534938... . Thus s>2 and the finite sibling seed domain 1<=s<=11/5 is respected. The Iwaniec lower-sieve condition z<=D_r^(1/2), D_r=N^(nu0-t), has strict exponent reserve nu0-t1-2alpha=1597/280000>0.
The two inequalities
alpha>(1-t)/4 and alpha<(nu0-t)/2
are simultaneously feasible exactly when t<2nu0-1=25/224-1/5000=0.111407... . The chosen [0.0834,0.09] lies strictly inside. The D21 high-mark branch t≈0.27 with alpha=2/9 instead has s=(nu0-0.27)/(2/9)<1.286<2, so cannot use a positive lower linear sieve there.

## 2. Exact local density when the sieve cutoff exceeds the marked prime
Here z=N^0.23 is larger than r=N^t. This violates the old sibling prefix interface's comparison-cutoff condition z<=smallest specified prime, so its prefix theorem cannot be copied verbatim. But it is not a local-density obstruction.
For actual p=N-rq prime with p in [N/4,N/2], r|N would force r|p, impossible for large p>r. Thus every contributing r is coprime to N. Also r cannot divide q: if r|q then r|p=N-rq, contradiction since r<p. Hence q is automatically coprime to r.
For a sieve prime ell not dividing 2Nr,
ell|q iff p≡N (mod r ell), and relative to the base progression p≡N (mod r) the density is
g_{N,r}(ell)=1/(ell-1).
At ell=r the density is exactly zero, not 1/(r-1). Therefore the local sieve product is
V_{N,r}(z)=prod_{ell<z, ell not |2Nr}(1-1/(ell-1))
=V_N(z)*(r-1)/(r-2)
=V_N(z)*(1+O(1/r)),
where V_N includes the r factor. Since r>=N^0.0834, this is a uniform power-small local correction. The correct treatment is to exclude the marked r from the sieve prime set, while retaining r as a factor of the full modulus rd. This justifies the local density; it does not prove the AP remainder estimate.

## 3. New source-independent dispersion carrier
The relevant external abstract engine is not the special Theorem 1.2 application with sieve exponent u<=1/500. That application has a different cutoff regime and cannot be imported at alpha=0.23.
The potentially reusable input is the source-independent Theorem 3.2 in the cited Zhang page. It assumes H1–H5: exact labelled modulus coefficient; three-slot convolution; geometric/spectral packing; moving frequency a=N; selected Type-II window. It yields a per-box error
X(log X)^(-A') + X^(1-c_sigma)(log X)^C
for support up to X^0.6. H6/H7 are separately needed for source-wide boundary and box-family aggregation. Importantly, Appendix A of that page states that Iwaniec's lower inequality permits 2<=z<=D^(1/2), while the special Theorem 1.2 application imposes u<=1/500 only for its own packing. Our D_r=N^(nu0-t), z=N^alpha satisfies the actual lower-sieve condition with the strict reserve above.
For each marked r, instantiate the complete Iwaniec remainder coefficient w_{D_r,z}^{±}(d) and form the full modulus m=r d. Formula (W) in Section 5.1 has a smooth-only term d<D_r^sigma and prime-tuple terms d p_1...p_k, with p_i in labelled intervals above Y=D_r^(sigma^2). The marked r is appended as one additional labelled tail prime, so the intended coefficient has the exact shape
C_{B,r}(m)=sum_{d,(p_j)} lambda_d K(p_j) 1_{m=r d prod_j p_j}.
The mark is automatically a tail prime because t>=t0 while log_N Y=(nu0-t)sigma^2 is tiny. The smooth divisor exponent is <sigma(nu0-t)<0.473sigma, well below the Q-slot capacity >=30sigma. The source is p in a fixed subinterval of [N/4,N/2], with moving frequency a=N and modulus m divisible by r. Every supported modulus must be coprime to 2N; r|N contributes no actual prime p and is excluded.
Thus H1 is structurally reduced to the exact formula (W), and H2 to a forced marked-tail partition: the mark r must be placed in the R slot, while d remains in the Q slot. The full three-slot identity with this forced label, all selector masks and repeated-prime cases is not yet proved. The old sibling prefix interface cannot certify it merely because the exponent allocation works.

## 4. Exact three-slot exponent packing for H3
Let sigma>0 be the fixed dispersion parameter and let T be the selected Type-II scale exponent, with
60 sigma <= T <= 1/3+14 sigma.
Use three slot exponents
S=13/100,
Q_slot=T-30 sigma,
R=nu0-S-Q_slot.
Then:
- Q_slot>=30 sigma>0 and Q_slot=T-30 sigma<T-29 sigma, so Q<T X^(-29 sigma).
- R=nu0-13/100-T+30 sigma. Its minimum is at T=1/3+14 sigma:
  R_min=77591/840000+16 sigma > 9/100.
  Hence the whole marked-prime interval t<=0.09 fits inside the R slot with exact exponent reserve 1991/840000.
- Q_slot+R+S=nu0=249/448-1/10000. The actual Iwaniec support is at most r D_r^(1+sigma+tau), whose exponent is nu0+(sigma+tau)(nu0-t); with sigma<=1e-10 and tau=sigma^9 this remains strictly below 249/448.

The four spectral packing inequalities (the notation is that of H3, with theta_sp=7/32 and A0=X^(1+sigma/20)) reduce to the following exact exponent margins.

(a) QRS<M_I X^(-89 sigma), with M_I exponent 1-T:
margin >= 149/1344 + 1/10000 - 103 sigma.

(b) T² R² S<X^(1-8 sigma):
left exponent is 2nu0-S+60 sigma; margin is
103/5600 + 1/5000 - 68 sigma.

(c) A0^(7/32) T Q R² S^5<X^(2-15 sigma):
left exponent is
7/32 + 2nu0 + 3S + (30+7/640)sigma;
constant margin is 783/2800 + 1/5000 and sigma coefficient on the right-minus-left margin is 28807/640.

(d) (TR/S)^(7/16) T Q R² S^5<X^(2-15 sigma):
left exponent is
(7/16)(nu0-2S+30 sigma)+2nu0+3S+30 sigma;
constant margin is 66121/179200 + 39/160000 and sigma coefficient on the right-minus-left margin is 465/8.

All four margins are strictly positive for every 0<sigma<=10^-10. The remaining H3 conditions also hold:
- N_I exponent T exceeds Q_slot by 30 sigma, hence N_I>=Q X^(sigma/3);
- M_I exponent 1-T>=2/3-14sigma>1/2;
- QRS=N^nu0 and nu0<2/3-103sigma.
This is an exact exponent-level H3 packing solution, not yet an exact labelled-atom packing proof. In particular, one must show that the actual Iwaniec/W1/W2 coefficient can be partitioned into these three slots with the marked r assigned to the R slot, including small-atom, repeated-factor and selector cases.

## 5. One-Buchstab entry bridge into the sibling stable W1/W2 states
A direct application of the sibling finite seed to the root is NOT allowed: its source-shape invariant is
\[
\mathfrak a_{\rm src}=\frac{1-t}{\nu_0-t}\ge2,
\]
whereas on this finite-rank/positive-sieve window it is strictly below 2. Exact endpoint values are
\[
\frac{256648}{132245}=1.9407009\ldots
\le \mathfrak a_{\rm src}(t)\le
\frac{254800}{130397}=1.9540327\ldots<2.
\]
The source-shape condition \mathfrak a_src>=2 is part of the sibling feedback proof; do not silently import its seed at the root.

There is, however, a possible one-child bridge. In the sibling notation a Buchstab child with relative prime exponent u changes
\[
\mathfrak a'_{\rm src}
=1+\frac{\mathfrak a_{\rm src}-1}{1-u}.
\]
The first child support begins at u0=1/s0=50/227, where s0=227/50 is the certified seed cutoff. Since the displayed alpha_src interval is increasing in t, exact rational arithmetic gives
\[
\mathfrak a'_{\rm src}\ge
1+\frac{256648/132245-1}{1-50/227}
=\frac{51646846}{23407365}
=2.2064357\ldots>2.
\]
Thus every child in the retained first-prime window enters the sibling's stable source-shape domain, even though the root does not. Its Buchstab argument v lies in [s-1,11/5], and s-1>1.0247, so the child also remains in the finite seed's argument interval [1,11/5].

The sibling proof's physical-cutoff calculation can then be reused at the child level: for v in [s-1,11/5], its new prime exponent is L/(v+1), while the seed comparison cutoff exponent is Lv/( (11/5)(v+1) ), which is no larger. Hence the child comparison cutoff is below the newly selected prime. This is the precise reason to attempt a one-child bridge rather than applying the seed directly to the small marked root.

The root still needs a new entry calculation. On the part where the relevant Buchstab argument lies in [1,2], use the exact identity omega(w)=1/w, not the sibling's omega(w)<=3/5 bound (which is only invoked for w>=2). Integrate this root entry kernel with the child seed contribution, preserve the same total Q=N^nu0, and certify that the resulting root defect remains positive. That mixed-kernel calculation has NOT yet been done. The sibling recurrence J -> 0.020249+0.13J and its numerical gains are not transplanted until this entry inequality and the marked coefficient carrier are proved.

The intended feedback remains the user's exact paired mechanism: same true marked family and same Q=N^nu0; a child lower bound reduces its parent upper, and a child upper raises its parent lower. No cross-level gain is added.

## 6. Exact remaining gates and stop signals
A. Complete H1 from formula (W): verify the added marked prime r preserves the exact coefficient bound, prime-tuple weights K, smooth-only term, distinctness masks and repeated-prime multiplicities for every r-box.
B. Prove the forced marked-tail H2 partition: split all labelled tail factors into three groups with |gamma_i|<=1; r must lie in the R slot, whose exponent capacity has exact reserve 1991/840000. The smooth divisor stays in Q with capacity >=30sigma. Prove small-atom and empty-slot cases, not just total exponent feasibility.
C. H4/H5: verify moving frequency a=N, (m,2N)=1, selected-window conditions, and the exact source interval [N/4,N/2] after dyadic smoothing.
D. H6/H7: bound endpoint, squareful, r|N, q=1, box-family and logarithmic-freezing errors after summing the r-labels and all W1/W2 states.
E. Prove the one-child entry inequality: integrate the root Buchstab kernel on [1,2] using omega(w)=1/w, attach only child states with source shape >=2, and obtain a strictly positive root defect at the same Q. Do not import the sibling seed at the root.
F. Only after A–E, apply the source-independent dispersion theorem to obtain the actual signed AP discrepancy at level Q. Then re-run the same-Q Buchstab feedback and its finite rational certificate.
If A or B fails, do not claim the abstract dispersion theorem applies. If the only available estimate is the special small-u Theorem 1.2, do not use it at alpha=0.23. The BFI/Fiorilli fixed-residue theorem is not a substitute for uniform moving N with this coefficient family.

## 7. Reproducible exact arithmetic
The packing identities above reduce to Fraction calculations:
```python
from fractions import Fraction as F
nu=F(249,448)-F(1,10000); S=F(13,100); t1=F(9,100); theta=F(7,32)
rmin=nu-S-F(1,3)
assert rmin-t1 == F(1991,840000)
assert F(2,3)-nu == F(149,1344)+F(1,10000)
assert 1-2*nu+S == F(103,5600)+F(1,5000)
assert 2-theta-2*nu-3*S == F(783,2800)+F(1,5000)
assert 2-F(7,16)*(nu-2*S)-2*nu-3*S == F(66121,179200)+F(39,160000)
```
The inequalities are strict with sigma<=1e-10. No numerical prime data, analytic correlation estimate, Lean proof, or final positivity has been added. DESIGN_INCOMPLETE.
