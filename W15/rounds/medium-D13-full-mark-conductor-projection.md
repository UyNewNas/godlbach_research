# W15 — D13 full-mark conductor projection and short-quotient switch audit
2026-12-12. DESIGN_INCOMPLETE. Continues e179f7d3e19c9a98d46bbe3eaf3d6d44951c83fc (fetched report). Preserve every sufficiently large even N=p+rq, r=1 or prime, r²<=q. No Lean, no sibling/shared STATUS edits. New unconditional cancellation of all incomplete-mark conductor pieces of the actual two-prime discrepancy; full-mark piece remains open. No new positive arithmetic credit.

## 1. Short quotient switch: geometry
Write X=N, q=rs l1 l2 l3, B0=u+v, R=.519-B0, t1 in [a0,a1], t2 in [a1,a2], t3 in [a2,b], a0=1/4.54,a1=1/3.53,a2=1/2.9,b=1/2.2. Root u in [.1736,.1737], v in [(.519-u)/3.2,(.519-u)/2]. k=B0+R(t1+t2+t3). Work on central radial strip so exponent of n=(X-ab)/q is 1-k+O_eta(1/log X).
For k>.52, n is short (exponent below .48, up to constants), but n times any two marked primes has exponent at least that for the two smallest new primes, since all new exponents below the old v,u. This exponent is 1-k+R(t1+t2)=1-.519+R(1-t3)>=.575172727272727. Even n times the smaller old mark has exponent >=1-kmax+vmin=.569277799282016. Both exceed .5205, the optimistic limiting direct-prime medium level for nu in [.4795,.480], and the former exceeds the classical half level. These are restrictions on retaining the marks IN THE SWITCHED MODULUS, not on all possible ways of retaining them as weights. Merely treating n as the modulus and dropping the label conditions on q=(X-ab)/n does not estimate the same family. No actual new switched distribution theorem obtained.

## 2. Actual two-prime discrepancy and exact conductor split
Fix rectangular source prime intervals I_a subset [A,2A], I_b subset [B,2B], A~X^nu, B~X^(1-nu), nu in [.4795,.480], A B~X. Let q range over actual five DISTINCT labelled primes with D13 exponents (finite exponent boxes may be used), gcd(q,X)=1; e.g. weights depending on labels and boxes allowed. Let d<=X^.007 be squarefree, (d,X)=1. All primes of q are >=X^.0380286..., so gcd(q,d)=1 for large X and M=qd squarefree. Both source primes exceed all modulus prime factors. For coefficients lambda(q,d) bounded by tau(d)^K (or sum over bounded label weights, at most 5! representations), define
 Delta_M=sum_(a,b primes in intervals) [1_(ab=X mod M)-1/phi(M)].
Define A(chi)=sum_a chi(a), B(chi)=sum_b chi(b).
Character orthogonality and the exact conductor decomposition give
 Delta_M=1/phi(M) sum_(f|M,f>1) sum_(chi mod f primitive) bar chi(X) A(chi)B(chi).
No induced-character correction: all source primes are coprime to M, so primitive and induced values coincide. No assumption on X beyond primitive modulus; the estimates are uniform moving residue because absolute values remove chi(X). This discrepancy is for actual two-prime source and divisibility of X-ab, not the two-dimensional bn sieve from parent. Application to rough quotient needs a further actual upper sieve or exact roughness provider.

## 3. Every conductor missing a marked prime is below .492
If q does not divide f, then some marked prime omitted, so
 f<=qd/min(marked primes).
The exponent of q after deleting the smallest possible mark is B0+R(t2+t3)<=max_vertices [B0+R(a2+b)]=772557/1595000=.4843617554858934.
Hence f<=X^(.4913617554858934+o(1))<X^.492, including d<=X^.007. The five-label ordering matters: the smallest new mark is l1; old marks exceed all new ones (R b<=v and v<u on root). This holds uniformly on entire D13, including the high modulus endpoint k=.5386284507. No need to approximate sparsity of the q family.

## 4. Unconditional proper-mark conductor cancellation
The following bound uses only classical primitive multiplicative large sieve and Siegel-Walfisz, not sibling current-medium. Sum absolute contributions of all f with q not dividing f over q,d and over primitive chi. For each M the total absolute coefficient is <=tau(M)^C for some fixed C: q label multiplicity <=5!, choice q|M at most tau(M), and d=M/q. For fixed f, summing over M=f h with M polynomially bounded gives
 sum_M tau(M)^C/phi(M) <= tau(f)^C/phi(f) * sum_(h<=X^C0) tau(h)^C/phi(h) << tau(f)^C log^C1 X/phi(f),
using phi(fh)>=phi(f)phi(h). Drop the other original restrictions only in this absolute bound. It suffices to prove
 sum_(1<f<=X^.492) tau(f)^C E_f <<_L X/log^L X,
 E_f=1/phi(f) sum_(chi mod f primitive)|A(chi) B(chi)|.
At f<=log^J X, all primitive characters with f>1 nonprincipal, classical prime Siegel-Walfisz at both endpoints gives |A(chi)|<<_L A/log^L X uniformly; multiplying trivial B and summing f gives arbitrary log saving by increasing SW exponent after choosing J.
For dyadic f~F, Cauchy and primitive large sieve yield
 sum E_f << sqrt(AB(A+F²)(B+F²))/F
 << X/F + sqrt(X A)+sqrt(X B)+F sqrt X
(up to fixed constants). For F>=X^.1, multiply by tau(f)^C<<X^eps; all four terms power-small, largest exponent <=.992, choose eps<.004. For log^J X<F<X^.1, unweighted sum over dyads has arbitrary log saving by choosing J. Restore weights by Cauchy across f:
 sum tau(f)^C E_f <= (sum E_f)^.5 (sum tau(f)^(2C) E_f)^.5.
For f<=X^.1, ordinary full character orthogonality and Cauchy give E_f<=sqrt(A(A/f+1)B(B/f+1))<<X/f. Thus second factor bounded using sum tau(f)^(2C)/f<<log^C2 X. This absorbs divisor weights at arbitrary log saving. All estimates valid for unweighted prime indicator intervals; not uniform for arbitrary bounded sequences lacking SW at small f. Power and log constants fixed before X. The omitted nonprimitive moduli may be set coefficient zero because divisibility of X-ab by prime dividing X is impossible when both source primes coprime to X; exclude a|X,b|X at negligible cost on source boxes if needed. For stated primitive q,d no need this extension.
Therefore the total incomplete-mark part is O_L(X/log^L X), uniform on every fixed source box. In fact same proof discards any full-mark conductor f<=X^.492, or up to X^(.5-eps0) for fixed eps0>0, with corresponding reserves. This is an absolute bound on individual character terms after summation, not a bound on the remaining full-mark contribution. Standard large sieve context: Maynard arXiv:2006.06572 and 2006.07088; Lichtman arXiv:2309.08522 provides special factorable prime-sequence estimates, not automatically the present signed prime convolution. No reliance on their beyond-half statements for this proof.

## 5. Exact remaining core and high-order centred kernel
Because gcd(q,d)=1 and both squarefree, every remaining conductor is f=q e with e|d; primitive characters of f uniquely factor as chi_q (primitive at EVERY marked prime of q) times chi_e (primitive mod e, principal trivial character when e=1). Define W(q,e)=sum_(d<=X^.007,e|d,(d,X)=1,squarefree) lambda(q,d)/phi(d). Any actual d-dependent support included as zero weights. Then full signed discrepancy
 sum_(q,d) lambda(q,d) Delta_(qd)
 = sum_(q,e) W(q,e)/phi(q) sum_(chi_q primitive,chi_e primitive) bar(chi_q chi_e)(X) A(chi_q chi_e)B(chi_q chi_e) + O_L(X/log^L X).
This compresses all auxiliary d into a single coefficient W; |W(q,e)|<<tau(e)^C log^C X/phi(e). If discarding full f<=X^.499 additionally, restrict q e>X^.499 (fixed .001 reserve). The same LS proof for this threshold works. At largest f exponent .5457, naive full-character LS bound costs X^1.0457 (before subpowers), so no log saving from that alone. Do not mistake the absence of incomplete-mark characters for cancellation of this sum.
Equivalently define K_p(a,b)=1_(ab=X mod p)-1/(p-1) for each marked p. The normalized primitive character sum at squarefree q is exactly product_(p|q) K_p(a,b), since each p prime and summing nonprincipal characters gives (p-1)1_congruence-1. The full-mark core is thus a genuine five-way centred correlation with an optional auxiliary e-kernel. This is a finite orthogonal/ANOVA-type projection: all lower marked subsets removed using actual arithmetic large sieve, not an assumption that high-order interactions are independent. The identity also follows by inclusion-exclusion on subsets of marked primes. Next attack this signed aggregate using structured modulus dispersion, exploiting the labelled q tensor and optional e. A new supplier sufficient for the displayed core to be O_L(X/log^L X) would give the desired two-prime marked AP distribution at auxiliary d<=X^.007 on D13, but this depth alone does NOT attain W2 upper budget (must still improve rough quotient cutoff/positive costs). No global R09 solution.

## 6. Executed exact checks
Python Fraction verified:
Rmin=.17265,Rmax=.2374625,kmax=.5386284507179838;
proper mark exponent 772557/1595000=.48436175548589344;
smallest mark lower 3453/90800=.03802863436123348;
proper conductor with auxiliary d <=.4913617554858934;
short quotient + two marks >=.5751727272727273;
short quotient + smaller old mark >=.5692777992820162.
Executed 9583 finite exact rational congruence cases for centred kernel expansion on three-prime sets (3,5,7),(3,5,11),(5,7,11),(3,7,13), N in 1..19 primitive, a in 1..39,b in 1..19 primitive. Compared product K_p against signed subset sum of congruence indicators divided by phi(complement); all passed. These checks validate algebra and endpoints only, not open full-mark analytic estimate.
R09=5.86, earlier 2.7868 conditional certificate unchanged. No new lower positivity, no Lean. DESIGN_INCOMPLETE.
