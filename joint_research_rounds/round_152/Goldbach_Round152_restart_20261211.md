# Round 152 — exact carry quotient, symplectic Fourier kernel, and the one-prime rough stratum
Date: 2026-12-11  
Parent: R151, commit 87656cdbbecce5392bf71b590c31d496812dacc3  
Branch: research/round-152-20261211  
Status: **NOT_PROVED**. Original target remains every even \(N\ge4\). No masks, weights, normalizations, or frozen R37 restart gates are changed.

## 0. Scope

R152 follows the exact theorem contracts of R151:
- .1: derive the actual arithmetic object behind the p-centred projective variance, and correct the fixed-parameter Kloosterman-fraction scale test;
- .2: isolate and pay the one-prime rough-complement stratum of the R150 high-conductor contrast, then state the remaining multi-prime theorem;
- .3–.5: preserve the original frozen R37 gates.

No full signed cross-prime estimate, no full rough prime-complement estimate, and no Goldbach proof is claimed.

## 1. Route .1 — the exact carry quotient and its Fourier kernel

### 1.1 Unique residue and carry quotient

Keep the actual R144/R150 variables:
\[
a=pc,\quad (p,c)=1,\quad
\Delta=P'b-Pb',\quad
P\asymp X^{13/20},\quad b,b'\ll R_0,
\]
where \(c\asymp X^{q-7/40}\), \(R_0\ll X^{q-7/20+\zeta}\), and \(0<\zeta<7/40\) is the inherited Schwartz-tail parameter.

Since \(P>c\) and \(P\) is prime, \((P,c)=1\). Thus
\[
c\mid\Delta
\quad\Longleftrightarrow\quad
b'\equiv P'b\bar P\pmod c.
\tag{1.1}
\]
Moreover
\[
R_0/c\ll X^{-7/40+\zeta}=o(1).
\]
Consequently, for fixed \(P,P',b,c\), the original \(b'\)-interval contains at most one integer in this residue class. Let \(r_c(P,P',b)\) be its least nonnegative representative. If it lies in the actual \(b'\)-interval, then it is the only possible \(b'\), and
\[
k=\frac{P'b-P r_c(P,P',b)}{c}\in\mathbb Z.
\tag{1.2}
\]
Since \(p\nmid c\),
\[
pc\mid\Delta\quad\Longleftrightarrow\quad p\mid k.
\]
Therefore the exact local kernel becomes
\[
\boxed{
K_{p,c}
=\mathbf1_{c\mid\Delta}
\left(\mathbf1_{p\mid k}-\frac1{p-1}\right).
}
\tag{1.3}
\]

This gives a more concrete arithmetic formulation of S151-PCL:

> Among the actual supported pairs \((P,b)\) in one projective class modulo \(c\), the carry quotient \(k=(P'b-Pb')/c\) must be sufficiently equidistributed modulo the tag prime \(p\), with the original signed weights.

The remaining issue is not the existence of a residue \(b'\); it is the distribution of the carry \(k\) over the actual prime/Möbius graph.

### 1.2 Exact additive Fourier expansion

For every integer \(k\), define
\[
F_p(k)=\mathbf1_{p\mid k}-\frac1{p-1}.
\]
A direct finite Fourier calculation gives
\[
\boxed{
F_p(k)
=-\frac1{p(p-1)}
+\frac1p\sum_{r=1}^{p-1}e(rk/p).
}
\tag{1.4}
\]
Indeed, the right side is \(1-1/(p-1)\) at \(k=0\pmod p\), and \(-1/(p-1)\) otherwise.

Combining (1.4) with the exact identity \(K_{p,c}=\mathbf1_{c\mid\Delta}F_p(\Delta/c)\) yields
\[
K_{p,c}
=-\frac1{p(p-1)}\mathbf1_{c\mid\Delta}
+\frac1p\mathbf1_{c\mid\Delta}
\sum_{r=1}^{p-1}e\!\left(\frac{r\Delta}{pc}\right).
\tag{1.5}
\]
Expanding \(\mathbf1_{c\mid\Delta}\) by additive characters gives the equivalent exact formula
\[
\boxed{
K_{p,c}(z,z')
=\frac1{pc}\left[
\sum_{\substack{h\bmod pc\\p\nmid h}}
e\!\left(\frac{h\det(z,z')}{pc}\right)
-\frac1{p-1}
\sum_{\substack{h\bmod pc\\p\mid h}}
e\!\left(\frac{h\det(z,z')}{pc}\right)
\right].
}
\tag{1.6}
\]
Thus the centred Gram kernel is a weighted **finite symplectic Fourier kernel**: its phase is the alternating bilinear form
\[
\det(z,z')=P'b-Pb'.
\]
The p-centering is exactly the split between frequencies divisible by \(p\) and frequencies not divisible by \(p\).

This is an exact identity, but it does not by itself give cancellation. On the full ambient plane the symplectic Fourier matrix has operator norm of the natural Fourier-transform size; the needed estimate is a restricted/operator estimate on the actual sparse prime–rough-Möbius support. A generic full-space Fourier norm bound gives no saving over the already paid diagonal energy.

### 1.3 Correcting the R151 fixed-parameter Kloosterman test

The exact c-residue in (1.1) can be written
\[
r_c(P,P',b)\equiv P'b\bar P\pmod c.
\]
For a smooth interval envelope, a formal discrete Fourier expansion of the residue evaluation produces phases of the form
\[
e\!\left(\frac{h\,P'b\,\bar P}{c}\right).
\tag{1.7}
\]
The coefficient \(P'b\) is fixed if \(P',b\) are fixed, but its size is
\[
P'b\asymp H R_0\asymp X^{q+3/10+\zeta}.
\]
The direct fixed-\(\vartheta\) application of Pascadi Theorem 3.10 therefore has first bracket term
\[
\frac{|P'b|\,A}{M N}
\asymp X^{0+o(1)}
\]
when \(M\asymp H\), \(N\asymp c\), and \(A\asymp c/R_0\). It gives no power saving from that term.

Reducing \(P'b\) modulo \(c\) makes the coefficient bounded by \(c\), but then the coefficient depends on the level \(c\). Theorem 3.10 has a fixed integer \(\vartheta\), so it does not directly permit this level-dependent replacement.

There is a second obstruction: the \(b'\)-weight contains the actual rough Möbius coefficient \(\mu(b')\). The Fourier transform of a smooth interval alone is concentrated at frequencies \(h\ll c/R_0\), but the transform of the actual sequence
\[
\mu(b')\mathbf1_{P^-(b')>y}\mathbf1_{b'\in I'}
\]
has no such concentration established here. A low-frequency truncation cannot be asserted before a genuine Type I/II decomposition or a proved exponential-sum estimate for that sequence.

Accordingly, the R151 numerical interval \(67/120<q<71/120\) is **withdrawn as a candidate paid interval**. It depended on a fixed-\(\vartheta\) scale assignment that the exact reduction does not justify. No spectral range beyond R150's \(q<67/120\) is paid.

### 1.4 Better external lead: level-dependent phase large sieve

Pascadi, arXiv:2611.34917, Theorem 4.1, proves an exceptional-spectrum large sieve in which the phase parameter \(t\pmod q\) is allowed to depend on the level \(q\), subject to an explicit arithmetic multiplicity condition \(W\). This is structurally closer to (1.7), where
\[
t_c\equiv P'b\pmod c
\]
varies with \(c\).

Potential route:
1. perform the exact Kuznetsov/dispersion transformation of the symplectic kernel (1.6);
2. identify the resulting level-dependent phase \(t_c\);
3. prove the precise \(W\)-condition from Theorem 4.1 for the actual \(t_c\), including all original prime and Möbius weights;
4. control the regular spectrum and the remaining diagonal terms without assuming an unproved automorphic-GRH input.

No such mapping has been established. Theorem 4.1 is a candidate tool, not an admitted estimate for the Goldbach source.

**Spectral stop signal:** the next useful result is a level-dependent phase estimate for (1.7), or a direct restricted symplectic-Fourier operator bound for (1.6). Do not return to absolute occupancy tuning or reuse the invalid fixed-\(\vartheta\) range.

## 2. Route .2 — one-prime rough-complement stratum is negligible

### 2.1 Isolate the \(\Omega(b)=1\) component

For the R150.2 common source
\[
H_0(b)=\mu(b)\mathbf1_{P^-(b)>y}\mathbf1_{(b,N)=1},
\]
the subfamily \(\Omega(b)=1\) consists exactly of primes \(b>y\), and \(\mu(b)=-1\). Consider its contribution to the exact high-conductor contrast (2.1), including both the unshifted prime function and the fibre average.

For \(N=2^k\), \(d\mid N\), \(L=N/d\), and each fixed shift \(j\in[0,L)\), the prime representative in
\[
P_w(C_i b+jd)
\]
is, on at most two subintervals of \(I_i\), an affine linear form
\[
P_{i,j}(b)=h_{i,j}\pm C_i b
\]
of size \(\asymp N\). This follows because \(C_i b+jd\) traverses an interval of length \(O(N)\), so reduction modulo \(N\) introduces at most one wrap. The two forms to sieve are \(b\) and \(P_{i,j}(b)\).

The pair is either inadmissible, in which case it contributes no large prime pairs, or its singular series is bounded by
\[
\mathfrak S_{i,j}
\ll
\frac{N}{\varphi(N)}
\frac{C_i}{\varphi(C_i)}
\frac{g_{i,j}}{\varphi(g_{i,j})},
\tag{2.1}
\]
where \(g_{i,j}\) is the part of the affine shift not already supported on \(NC_i\). For \(N=2^k\), \(d=2^s\), and \(j\) in a complete fibre range, the extra factor is bounded on average:
\[
\frac1L\sum_{j=0}^{L-1}\frac{g_{i,j}}{\varphi(g_{i,j})}\ll1.
\tag{2.2}
\]
Indeed the shift is \(d(mL-j)\) for one of the two wrap segments, \(d/\varphi(d)=2\), and the mean of \(n/\varphi(n)\) over an interval of consecutive integers is bounded.

A standard two-dimensional Selberg upper-bound sieve on an interval of length \(O(N/C_i)\), with \(\log b\asymp\log N\), therefore gives
\[
\#\{b\in I_i:b,\ P_{i,j}(b)\text{ both prime}\}
\ll
\frac{N/C_i}{(\log N)^2}\mathfrak S_{i,j}.
\]
Multiplying by the prime logarithm and averaging over \(j\), then summing the original \(C_i\)-weights, yields
\[
\begin{aligned}
\mathcal H_N^{(\Omega(b)=1)}
&\ll
\frac{N}{\log N}\frac{N}{\varphi(N)}
\sum_i\frac{f_\delta(C_i)}{\varphi(C_i)}\\
&\ll
\frac{N}{\log N}\frac{N}{\varphi(N)}v(1+\ell).
\end{aligned}
\tag{2.3}
\]
Since
\[
T_N=\delta N\frac{N}{\varphi(N)},\qquad
\delta=\frac{t}{\log N},\qquad v=4\log t,\qquad \ell=\log(t/v),
\]
the ratio is
\[
\frac{\mathcal H_N^{(\Omega(b)=1)}}{T_N}
\ll \frac{v(1+\ell)}{t}\longrightarrow0.
\tag{2.4}
\]

Thus the one-prime \(b\) stratum of the exact R150.2 contrast is negligible on the dyadic subsequence. This uses an absolute upper-bound sieve, not cancellation in \(\mu\). It is a genuine partial payment for the unselected source, but it does not control \(\Omega(b)\ge2\).

### 2.2 Remaining multi-prime rough source

The remaining source is
\[
H_{\ge2}(b)=
\mu(b)\mathbf1_{P^-(b)>y}\mathbf1_{\Omega(b)\ge2}
\mathbf1_{(b,N)=1}.
\]
A trivial upper-bound sieve for the support alone gives a scale proportional to \(1/\log y\), but after summing the actual label weights it loses a factor \(1+\ell\) relative to \(T_N\). The signs \((-1)^{\Omega(b)}\) must be used.

The exact remaining theorem is therefore the rough prime-complement estimate (2.2) of R151 with the additional restriction \(\Omega(b)\ge2\). It must provide cancellation among the multi-prime rough factors, uniformly over the original intervals and all dual label signs. The one-prime calculation does not prove this.

A workable decomposition must preserve the Möbius sign while splitting the rough factors:
- use Buchstab/Heath-Brown factorization into dyadic prime-factor blocks;
- isolate unbalanced blocks, where one factor is short and the other long;
- apply a moving-centre prime-complement dispersion estimate to the balanced blocks;
- keep the exact label-dependent interval and the \(1/\log y\) rough-density factor.

No estimate for this multi-prime source is established in R152.

### 2.3 General-even-\(N\) limitation remains

The alias projection still only exists in the R150 form for \(N=2^k\). The prime-b sieve payment above is also recorded only on that subsequence, where the shifts \(jd\) and wrap segments have the stated structure. A separate general-even-\(N\) high-pass construction remains mandatory.

**Ratios stop signal:** the \(\Omega(b)=1\) stratum is now paid at \(o(T_N)\) for \(N=2^k\). Stop revisiting it. The unresolved work is the \(\Omega(b)\ge2\) rough Möbius–prime correlation and the general-even-\(N\) projector.

## 3. Route .3 — conductor: frozen

R37.3 remains FROZEN_NO_ADMITTED_RESTART. The exact restart gate remains:
\[
E_F\le x^{2-\Gamma-2\omega-\eta},
\]
or an actual strict \(o(x)\) consumer with every original cost, mask, common multiplier, and recombination preserved. No new paid original obligation.

## 4. Route .4 — P5/P7: frozen

R37.4 remains FROZEN_NO_ADMITTED_RESTART. Restart only on the actual weighted return lower bound, the original source lower bound plus singleton upper bound with all losses, or a valid fixed-\(N\) prime supply with all original masks. No new paid original obligation.

## 5. Route .5 — quaternion / actual prime graph: frozen

R37.5 remains FROZEN_NO_ADMITTED_RESTART. Restart only on a direct quantitative lower bound for original actual prime-edge mass, or the original sufficient core plus paid true-degree and common-neighbour estimates. No new paid original obligation.

## 6. Round result and R153 entry

New results:
1. Exact unique-residue/carry-quotient formulation of the R144 p-centred kernel.
2. Exact finite additive Fourier expansion (1.6) as a weighted symplectic Fourier kernel.
3. Correction: the fixed-\(\vartheta\) Pascadi Theorem 3.10 scale assignment from R151 is not justified; the exact phase is level-dependent and the rough Möbius coefficient prevents an automatic low-frequency truncation.
4. A more closely matched research lead is Pascadi Theorem 4.1, the level-dependent phase large sieve, with its arithmetic \(W\)-condition still to be verified.
5. The \(\Omega(b)=1\) rough-complement stratum in the exact R150.2 contrast is \(o(T_N)\) on \(N=2^k\), by a two-linear-form upper-bound sieve and the inherited R120 weight sum.
6. The multi-prime rough source \(\Omega(b)\ge2\) remains open.

No new full signed analytic estimate, no Lean theorem, and no full Goldbach proof are claimed. The only new partial payment is the one-prime \(b\) stratum just stated. Strong Goldbach remains **NOT_PROVED**.

**R153 should focus narrowly on:**
- matching the level-dependent phase \(t_c=P'b\bmod c\) to Pascadi Theorem 4.1, including its \(W\)-condition, or proving a direct symplectic-Fourier restricted norm estimate;
- proving the rough prime-complement estimate for \(\Omega(b)\ge2\);
- constructing a general-even-\(N\) replacement for the dyadic alias projector.

All five original arithmetic targets and R37 restart conditions remain unchanged.
