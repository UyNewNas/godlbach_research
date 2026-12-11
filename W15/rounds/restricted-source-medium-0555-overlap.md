# W15 — actual coefficient realization for a restricted .555 two-mark overlap branch
2026-12-12. Parent STATUS blob f144f5fb2d1332b9aff66bfe7aec0f4bb0ca1d96. DESIGN_INCOMPLETE. Target unchanged: every sufficiently large even N=p+rq, p,q prime, r=1 or prime, r²<=q. R09 remains open. New conditional local gain, with an explicit three-factor realization, not an independent proof of the sibling medium estimate.

## 1. Source restriction, pointwise count, and density
Let X=N, eta in (0,1/4) fixed; take source ab and reflected m=X-ab in [eta X,(1-eta)X], a,b prime, with exponent nu=log_X a in [167/500,111/250]=[.334,.444]. Then a<b<a² for large X (strict exponents) and source representation unique. Source mass (1-2eta) X/log X times I, I=int_.334^.444 dnu/[nu(1-nu)]. Fix Theta=.499, t=Theta/3, beta=.1, U=.2; new mark r exponent u∈(t,U), old mark ell exponent v∈[beta,t). A counts actual (ab,r) with r|m and P^-(m)>=X^beta. O counts same pairs with one extra old mark ell|m, multiplicity retained. A-O <= number of marked pairs with no old mark, by 1-K<=1_(K=0). Those m have P^-(m)>=X^t, are composite since m>=eta X>r, and have at most 6 distinct r marks (7t>1). Therefore actual high composite count restricted to source band >=(A-O)/6. Do not count this on top of another high-region lower unless disjoint. No triple-mark estimate used.

Use ordinary .499 source distribution for A (classical two-prime BV proof in previous report, exact coprime main), and enhanced physical .555=111/200 only for O. This is not resetting a W1/W2 state: A and O are separate inequalities on distinct marked counts. Exact local density for any sieve modulus built here is 1/phi(q) for (q,X)=1, since every prime of q has exponent <=.2+o(1), below both source primes. Nonprimitive modulus cannot divide m. Use linear f(s)=2e^gamma log(s-1)/s for A, F(s)=2e^gamma/s for O since residual .555-u-v has s in (1,3). Common density normalization 4(1-2eta) I H_X, H_X=S(X)X/(2 log²X), same historical normalization and full central interval factor. Thus A>=4(1-2eta) I H_X A0-o(H_X), O<=4(1-2eta) I H_X O0+o(H_X) CONDITIONAL on enhanced coefficient supplier, where
 A0=int_t^U log((Theta-u)/beta-1)/(u(Theta-u)) du,
 O0=int_t^U int_beta^t du dv/[uv(.555-u-v)].
The .555 upper estimate alone is not enough to prove R09.

## 2. Explicit realization of enhanced upper coefficient
Actually fetched sibling frozen argument.tex blob 90234d94460f1d7d59982635d7bf54c9b19250da and coefficient-appendix.tex blob 10f3e2efb2074a9b97148a5151956e1d450be13f. Use Proposition current-medium as a conditional analytic input (proof not independently accepted). Direct medium slot is alpha_a=1_prime(a) on an individual interval, not a Heath-Brown expansion of a prime. It is one-bounded, rough at x^(1/(loglog x)^3), satisfies auxiliary SW by ordinary SW, deleting primes dividing auxiliary k (<=omega(k), principal change same bound); for large q trivial progression count and phi bound suffice. Beta_b=1_prime(b) on its interval. Local complete x~X, residue X, endpoints absorbed by fixed power margins. Prime-source boundary approximation by polylog narrow rectangles and divisor-moment error as previous classical BV argument; could instead use smooth product trim. No arithmetic filter on ab.

Construct a legitimate upper sieve rather than assuming arbitrary .555 coefficients factor. Split sieving primes into small p<X^delta and rough X^delta<=p<X^beta, excluding primes dividing X and the two marks. Let e=1/100000, delta>0 sufficiently small relative to e and requested density tolerance. Use a nonnegative upper fundamental-lemma polynomial on small primes with support <=X^e and one-bounded Rosser coefficients; density V_small times 1+arbitrarily small fixed error by choosing delta first. On rough primes use ordinary upper Rosser weights at residual level X^(.555-u-v); density <=V_rough F(s)+o(V_rough) by the standard linear sieve (dimension-one local axiom uniform; deleting small primes only reduces inverse-density products). Product of two pointwise nonnegative upper sieve polynomials upper-bounds the full rough indicator. This is a modified two-stage upper construction, not an assertion that the original single unsplit coefficient equals this product. Choose density tolerance arbitrarily small before X->infty; use diagonal of fixed-parameter bounds or strict margin, do not assert o(1) for arbitrary fixed delta. Small part contributes an auxiliary support reserve only, not a larger physical density level.

In each rough monomial the first slots are u,v (decreasing, v>=beta, all further slots <=beta). Initial full squares 2u<=.4<.555 and u+2v<=.2+2t<.555. For rough Rosser upper nonzero coefficients, odd residual slots satisfy prefix plus 3 times current exponent <= residual level; this implies full squares for odd and next even slot (decreasing). Hence all full squares at physical .555. Choose largest mark u as group 2 selected slot. Since it is first, every selected-complement square for the remaining slots is the full square. This is unlike the prior route that merely checked initial marks. The number of rough slots is bounded by .555/delta, fixed.

To form exact separate groups, work on whole exponent-label atoms of multiplicative mesh 1+log^-B X (polylog many for fixed delta/rank), split at source/mark walls and retain full squares at endpoint cover theta_c=.555+2e. On cells wholly within coefficient support, Rosser sign is constant, and the group choice is fixed before inspecting discrepancies. Boundary cells at nontrivial affine walls may be removed at o(H_X): for fixed other labels, the varied polynomially large prime lies in an interval of relative width O(log^-B X), reciprocal integer sum O(log^-B X+X^-delta). Multiply remaining harmonic sums (polylogs, small-prime support included) and use actual unique-source bound N/q+1, and main N/phi(q); total +1 cost <=X^(.555+3e+o(1)). Choose B larger than all fixed divisor orders. Marks have disjoint labels except boundary, repeated rough primes created by tensor convolution have total actual+principal cost O(X^(1-delta+o(1))+X^(.555+3e+o(1))) since q has square prime >=X^delta; alternatively use same-label factorial normalization in sibling. Source-box boundaries can be removed by divisor-moment estimate before medium call. These are oriented absolute error bounds, not an assertion of exact equality on partial atom boxes. The small polynomial is uniquely attached to group 3 (disjoint prime alphabets), preserving one-boundedness. Fixed rank normalized group convolutions by identical-label factorials as in sibling, scalar ratios bounded; polylog atoms absorbed by arbitrary log-saving medium estimate. This supplies an explicit conditional coefficient realization without using sibling prime-product global theorem as a black box.

## 3. Greedy allocation with quantitative power margins
For the source exponent nu and marked exponent u use A=nu-e, C=theta_c-A-u. Work with endpoint exponents on each atom; fixed mesh and dyadic enlargement are absorbed in e and strict margins. If C>=0 place u in group 2, pack remaining slots into groups 1 and 3 with capacities A,C. For each slot w, product of remaining multiplicative capacities >=X^(2w) by selected-complement full square; hence at least one fits. If C<0, use no reserved group2, instead pack ALL rough slots into capacities A,theta_c-A for groups1,2 (group3 rough unit), using ordinary full squares. Same argument, both capacities positive. Append small part of exponent <=e to group3. Let exponents of actual group endpoints be b1,b2,b3. In C>=0 case b1<=A,b2=u,b3<=C+e. In C<0 case b1<=A,b2<=theta_c-A,b3<=e. Therefore b1<=nu-e, and with v_spec=7/32,
 2nu+b2+2b3 <= max(2theta-t+8e, nu+theta+5e)
 v_spec+nu+b1+5b2+2b3 <= v_spec+2theta+3U+7e
 (1+2v_spec)nu+b1+(5-2v_spec)b2+(2+2v_spec)b3 <= (2+2v_spec)theta+(3-4v_spec)U+(7+8v_spec)e
where theta=.555. For C<0, use nu>theta_c-u+e in last two expressions; they satisfy same upper bounds. For C>=0 first expression 2theta_c-u+4e; for C<0 nu+theta_c+3e. Choose sigma=1e-7. All satisfy strict medium gates b1<nu-sigma, first <=1-8sigma, others <2-15sigma, even after fixed-endpoint rescaling x~X for sufficiently large X. Thus the actual modified rough upper coefficient family satisfies explicit factorization geometry on WHOLE admitted boxes in this source band. This is a conditional derivation of the .555 two-mark upper assuming precisely Proposition current-medium, not verification of its analytic proof.

## 4. Directed exact numerical certificate (executed)
Python Fraction with 256 outer and inner cells; 24-term positive atanh log with exact geometric remainder. The lower A kernel decreases (numerator decreases, denominator increases). O upper on each cell uses denominator u_lo v_lo(theta-u_hi-v_hi)>0. Round each contribution outward at 1e12. Results A0>=.448431990100, O0<=.391566857831, gap>=.056865132269>.0568, I>=.465204945745331..., 4I gap/6>=.017635960514667...>.0176. First run deliberately tighter gap>.057 assertion failed; corrected to certified .0568, rerun all assertions passed. No numerical proof based on floating output. Exact program:
```python
from fractions import Fraction as F
T=F(499,1000); t=T/3; b=F(1,10); U=F(1,5); L=F(111,200); lo=F(167,500); hi=F(111,250); n=256; Q=10**12
def logs(x):
 assert x>=1
 r=(x-1)/(x+1); p=r;s=F(0)
 for j in range(24):s+=2*p/(2*j+1);p*=r*r
 return s,s+2*p/(49*(1-r*r))
def fl(x):return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
wu=(U-t)/n;wv=(t-b)/n
A=0;O=0
for i in range(n):
 ul=t+i*wu;ur=ul+wu
 A+=fl(wu*logs((T-ur)/b-1)[0]/(ur*(T-ur)))
 for j in range(n):
  vl=b+j*wv;vr=vl+wv
  O+=ce(wu*wv/(ul*vl*(L-ur-vr)))
I=logs(hi*(1-lo)/(lo*(1-hi)))[0]
gap=F(A-O,Q);inc=F(4,6)*I*gap
assert (A,O,fl(inc))==(448431990100,391566857831,17635960514)
assert gap>F('.0568') and I>F('.465') and inc>F('.0176')
e=F(1,100000); sig=F(1,10000000);v=F(7,32)
assert L+hi+5*e<1-8*sig
assert 2*L-t+8*e<1-8*sig
assert 2*L+3*U+v+7*e<2-15*sig
assert (2+2*v)*L+(3-4*v)*U+(7+8*v)*e<2-15*sig
assert e>sig and U+2*t<L and 2*U<L
```
Conditional count C_high on this source band >=.0176(1-2eta) H_X-o(H_X), with strict reserve for fixed small-prime tolerance. Not additive to previous .53/.54 gains (same configurations), no global positivity credit.

## 5. Audit Maynard direct two-factor route
Actually inspected PDF page 9 (zero-index8), Maynard arXiv:2006.08250v1, Proposition 5.3, https://arxiv.org/pdf/2006.08250. Uniform residue condition allows a fixed N. For product modulus exponent theta=1/2+delta_M, group1 exponent b1, source exponent nu<=1/2, necessary strict inequalities from Q1^7 Q2^12 < x^(4-10epsilon), x^(2delta_M+epsilon)Q1 < source length:
 b1>(12theta-4)/5+2epsilon = .4+2.4delta_M+2epsilon,
 b1<nu-2delta_M-epsilon<=.5-2delta_M-epsilon.
Hence delta_M<1/44 (ignore positive margins), theta<23/44=.522727... . This is a necessary restriction for direct Prop5.3 application with shorter prime a as SW sequence, not for every Maynard theorem or source reorganization. At theta=.525 or .555 it is impossible for this direct application. Prior .52428 critical overlap threshold is numerical; rigorous .522727 overlap still negative can be certified separately if needed. Do not claim this proves impossibility of all classical dispersion. Prop5.2 has different constraints and not audited for all reshaped source families. Maynard II's .6 for primes and specially factorable weights is not an automatic result for current two-prime source. Thus no unconditional enhanced analytic supplier here.

## 6. Restart
The remaining explicit obligation is the actual sibling current-medium moving-residue spectral proof (or a replacement covering these precise group ranges); factorization geometry and modified coefficient support of restricted upper branch now have a constructive conditional realization. No new unconditional R09 lower and no Lean. Can audit the medium proof one sublemma at a time; if fails, preserve this geometry as exact specification for an independent supplier. Alternative Richert pointwise residual remains open. DESIGN_INCOMPLETE.
