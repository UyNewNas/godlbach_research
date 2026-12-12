# W15 — nonabelian amplification, primitive Fourier projection and sparse block elimination
2026-12-12. DESIGN_INCOMPLETE. Continues 89abffff9905494639eceb9401818c782156de6f (fetched W15/rounds/medium-full-mark-dual-large-sieve-power-exceptions.md), and f67d23a5ab6e1ac911bda481cbff36cde0885c33. Target unchanged: every sufficiently large even X=N=p+rq with p,q prime, r=1 or prime, r^2<=q. No Lean, no edits to sibling or shared STATUS, no new arithmetic lower positivity credit. New pointwise cancellation of sparse pairs of Fourier blocks of the actual full-mark conductor. The dense cross-block sum is still open.

## 1. Published input, actual theorem audit
Read Pascadi, Non-abelian amplification and bilinear forms with Kloosterman sums, https://arxiv.org/pdf/2511.08445, page 3 (zero-based PDF page 2 screenshot inspected), Theorem 1.2 and Example 1.3; published GAFA 2026 https://link.springer.com/article/10.1007/s00039-026-00746-0. For squarefree modulus g and any D1|g, specialize d=D1,d'=1,e=g/D1,f_in_theorem=D1. For intervals I,J of length <=g^(1/2+o(1)), arbitrary complex sequences x_h,y_k and unit a mod g, the theorem bounds the bilinear sum over (h,k,g)=1 of x_h y_k S(a h,k;g) by
 ||x||_2 ||y||_2 g^(1+o(1)) min(D1,g/D1)^(-1/6).
Here S(h,k;g)=sum_(x mod g unit) e_g(hx+k inv(x)); no normalized Kloosterman sum. Intervals can be translated, not required to start at 1. This bound holds uniformly in the unit a; it is not a fixed-residue theorem. We do not invoke it on original prime intervals of length X^.48 or X^.52, nor directly on full Fourier intervals of length g.

## 2. Exact full-conductor additive kernel
Fix actual source prime intervals I_a,I_b in [A,2A],[B,2B], A~X^nu,B~X^(1-nu), nu in [.4795,.480]. q=rs l1 l2 l3 distinct labelled primes in D13, d squarefree <=X^.007, (qd,N)=1. f=q e with e|d squarefree, gcd(q,e)=1. For this round restrict e<=X^.004 (d itself may still reach X^.007). All source primes are units modulo f. Define K_f(a,b)=prod_(p|f)(1_(ab=N mod p)-1/(p-1)) on units and zero otherwise. Exactly P_f(N)=sum_a,b K_f(a,b)=1/phi(f) sum_(chi mod f primitive) A(chi)B(chi)bar chi(N). If f is even the primitive sum and K_f are zero because K_2=0. Periodize actual prime indicators modulo f, let alpha_hat(h)=f^-1 sum_a e_f(-ha), beta_hat(k) likewise. By finite inversion P_f=sum_(h,k mod f) alpha_hat(h)beta_hat(k) T_f(h,k), where T_f=sum_(x,y mod f units) K_f(x,y)e_f(hx+ky).
IMPORTANT exact projection: if p|f divides h or k, T_f=0. Indeed for each unit y (or x) the local sum of K_p over the other variable is zero, hence its Fourier transform with that local frequency zero vanishes. CRT factors T_f, so only (hk,f)=1 contributes; this is stronger than merely treating nonprimitive frequencies as an error. At unit h,k, local transform is S(c_p h,c_p N k;p)-1/(p-1), where c_p=inv(f/p) mod p, since each nonzero unit exponential sum at p equals -1. Expand over g|f:
 T_f(h,k)=sum_(g|f) (-1)^omega(f/g)/phi(f/g) * S(c_g h,c_g N k;g),
 c_g=inv(f/g) mod g, S(...;1)=1.
CRT for Kloosterman gives the product over p|g exactly, including c_g. Change variable in S to rewrite as S(c_g^2 N h,k;g), unit coefficient; therefore Theorem 1.2 applies to h,k in their original interval blocks without stretching their supports. All identities exact, no independent phase model.

## 3. One pair of square-root-length Fourier blocks
Partition representatives h,k in [0,f-1] into intervals of length <=floor(sqrt(f)), zero out nonunit frequencies. For any pair I,J define x_I=||alpha_hat 1_I 1_units||_2, y_J analogously. For a term g|f containing all q, choose D1=r l3|g. Set j=log_X(r l3), l=log_X(q/(r l3)). Then min(D1,g/D1)>=X^(min(j,l)+o(1)). Split I,J into intervals length <=sqrt(g); by Cauchy the product of the sums of subblock norms is <=O(1+sqrt(f/g)) x_I y_J. Apply Pascadi to each subblock. After coefficient 1/phi(f/g), the bound is
 <<_eps X^eps f (g/f)^(3/2) X^(-min(j,l)/6) x_I y_J
 <= X^eps f X^(-min(j,l)/6) x_I y_J.
If g misses a marked prime, let m0=min(marked prime exponent)=R*t1, R=.519-u-v. Then g/f<=X^(-m0+o(1)). Weil on unit frequencies gives |S|<=tau(g)sqrt(g). Cauchy for coefficient L1 on the block gives product <=O(sqrt(f)) x_I y_J. The omitted coefficient yields the bound
 << X^eps f (g/f)^(3/2) x_I y_J <= X^eps f X^(-3m0/2) x_I y_J.
All terms g|f absorbed in X^eps. Thus block contribution bounded by X^eps f (X^(-min(j,l)/6)+X^(-3m0/2)) x_I y_J. We do not use global proper-conductor cancellation to justify this additive sub-block estimate; omitted local Fourier terms are bounded independently as above.

Parseval with periodization: ||alpha_hat||²<= (1+O(A/f)) A/f, ||beta_hat||²<= (1+O(B/f))B/f. A<f by strict exponent margin since k_min=.482995...>nu_max=.480. B may exceed f, so retain sqrt(1+B/f); dropping it would be invalid for lower D13 moduli. Put k=log_X q, delta=log_X e, Fexp=k+delta. Relative to X/f, the block bound using full norms has power-saving margins
 M1=1/2-Fexp+min(j,l)/6 - max(0,.5205-Fexp)/2,
 M2=1/2-Fexp+3R*t1/2 - max(0,.5205-Fexp)/2.
Both apply to every primitive frequency block pair uniformly in fixed N; no averaging over N.

## 4. Exact D13 margin checks
Root u in [.1736,.1737], v in [(.519-u)/3.2,(.519-u)/2], R=.519-u-v. Normalized new exponents t1 in [a0,a1], t2 in [a1,a2], t3 in [a2,b], a0=1/4.54,a1=1/3.53,a2=1/2.9,b=1/2.2. k=u+v+R(t1+t2+t3), j=u+R*t3, l=k-j. Old v>=R*b, u>=v, so smallest mark is l1. Each margin is concave in (u,v) on root polygon with t fixed, concave in each t individually with root fixed, and concave in delta; hence the minimum is achieved at product vertices (iterate endpoint minimization). Use the worst B exponent .5205. Actual executed Fraction checks, 64 product vertices:
 for delta in [0,.004], M1_min=698797/3275840000=.0002133184160398554,
 M2_min=44392879/1448260000=.03065256169472332.
 For delta<=.003, M1_min=.0012133184160398555. For delta=.007, same conservative formula M1_min=-.0027866815839601446; cannot cover that depth with this chosen divisor and estimate. Even ideal balanced divisor yields M1<=1/2-(11/12)Fexp on high dyads, so no positive saving from this formula using full Fourier norm at Fexp>=6/11; actual maximal k+.007=.54562845071798>6/11. This is a limitation of this sufficient bound, not a necessary obstruction to all use of Pascadi or to stronger frequency energy bounds.
For reproducibility:
```python
from fractions import Fraction as F
from itertools import product
th=F('.519')
a0,a1,a2,b=[1/F(x) for x in ['4.54','3.53','2.9','2.2']]
vs=[(u,v) for u in [F('.1736'),F('.1737')] for v in [(th-u)/F('3.2'),(th-u)/2]]
def margins(dmax):
 out=[]
 for (u,v),t1,t2,t3,delta in product(vs,[a0,a1],[a1,a2],[a2,b],[F(0),dmax]):
  R=th-u-v;k=u+v+R*(t1+t2+t3);j=u+R*t3;l=k-j;m=k+delta
  extra=max(F(0),F('.5205')-m)/2
  out.append((F(1,2)-m+min(j,l)/6-extra,F(1,2)-m+F(3,2)*R*t1-extra))
 return min(x[0] for x in out),min(x[1] for x in out)
assert margins(F('.004'))==(F(698797,3275840000),F(44392879,1448260000))
print(margins(F('.004')),margins(F('.003')))
```
Executed finite floating-point diagnostics: 1288 local prime unit-frequency transform cases p=3,5,7,11 and 5673 composite Fourier identities including nonunit vanishing for f=15,21,35, three primitive residues each. All passed within 1e-8. The proofs use exact finite orthogonality and CRT, not numerical approximation.

## 5. Sparse block graphs: extend to many frequency pairs with no matching loss
Let E be any set of block pairs, with bipartite incidence matrix G_E (entries 0 or 1). Choices may depend on f,N, as estimates pointwise and uniform. Sum block bound using nonnegative norm vectors x,y:
 sum_(I,J in E) x_I y_J = x^T G_E y <= ||G_E||_(2->2) ||alpha_hat||_2 ||beta_hat||_2.
Hence for each f=q e, e<=X^.004, the E-restricted primitive Fourier contribution is
 <<_eps (X/f) X^(-.000213318416+eps) ||G_E||_(2->2).
In particular for any matching of blocks, operator norm<=1. More generally max row degree D_L and max column degree D_R give ||G_E||<=sqrt(D_L D_R), by elementary Cauchy-Schwarz/Schur bound. Choose both degrees<=X^.0001 and total adjustable subpower loss sufficiently small, then the pointwise bound is O(X/f * X^(-.00005)) with room for endpoint constants. For e<=X^.003 one can instead use degrees<=X^.001 (same positive reserve). This is a genuine signed cancellation result for the restricted kernel, not a bound on positive actual sieve count. It does not require the arbitrary matching to be fixed independently of N.
Sum over actual q,d,e|d with e<=X^.004, original |lambda(q,d)|<=tau(d)^C and conductor prefactor phi(f)/phi(qd)=1/phi(d/e) (all primitive). The harmonic weight sum sum_q 1/q * sum_d tau(d)^C sum_(e|d)1/(e phi(d/e)) is polylogarithmic (q labelled fixed rank, reciprocal totient bound and divisor moments). Thus after shrinking exponent reserve the corresponding sparse-block part of the full signed discrepancy is O(X^(1-.00004)) uniformly N on fixed source/mark boxes. More explicitly the inverse totient bound <=log^C X/(d/e), so the d-sum <=sum_d tau(d)^(C+1)log^C X/d; not a power loss. No assumption that weight coefficients themselves factor across q primes. This works with e small even for original d<=X^.007. 
The entire block matrix has about sqrt(f) rows/columns and dense adjacency norm about sqrt(f), far beyond .0001. Partition into cyclic matchings (up to padding) gives about sqrt(f) separate matchings; absolute summation loses that factor. Thus the remaining task is cancellation across matchings / an actual spectral bound for the dense block matrix weighted by prime Fourier coefficients, not just more blockwise bounds. Need preserve signs and actual source. For f with e>.004 no guarantee even one matching from the displayed estimate. No fixed-N complete core bound or W2 roughness cost closure.

## 6. Restart
Attempt an actual bilinear estimate across block offsets (using explicit major/minor structure of prime Fourier coefficients, or complete modulus-factor dispersion) rather than treating different blocks as independent. The primitive kernel already eliminates all nonunit frequencies identically. Previous frozen exceptional set bound .0914+eps remains unchanged for full d<=.007; cannot subtract this exponent or interpret partial cancellation as eliminating those exceptions. R09 target 5.86; prior ordinary joint 2.7868 conditional. No new unconditional lower positivity, no Lean. DESIGN_INCOMPLETE.
