# R202.2 Ratios — exact Ramaré prime-factor re-expansion and an independent parity obstruction
Parent R202.1 commit caf6fac2cb1ce46187a186489688e333b03bcf03. NOT_PROVED.
Keep fixed even N and every original R28–29/R36/R53–201 object, including Omega_N, omega_m, Z_N, A_c, B_c, A_c^kappa, D<=N^(2/3), J_c, rho_c, w, chi, eta, histories, ABS, V^-, T4^sep, D_pi(F), all stronger rates, and the actual R89/R124 labels C_i=A_i r_i q_i with original integer intervals I_i, core restrictions, squarefree and rough support, gcd conditions, true source prime p_i=N-C_i b, and f_delta(C_i b) weight. No selected mask is relaxed. L=log N, delta=t/L, y=exp(v/delta), T_N=delta N N/phi(N) as in the inherited reports.

## 1. A common prime set gives an exact Ramaré identity on the actual rough support
Let B_N be the largest b occurring in any of the original I_i, and let
P_N={r prime: y<r<=B_N}.
This is one common finite prime set for every label i. On the actual support b is squarefree, y-rough and b>1, so every prime factor of b belongs to P_N. Put kappa_N(n)=#{r in P_N:r|n}. Then kappa_N(b)=omega(b), and for each r|b we have r not dividing b/r and mu(b/r)=-mu(b). Consequently the exact pointwise identity is
mu(b) = - sum_{r in P_N, r|b} mu(b/r)/kappa_N(b).
Writing b=rm, r not dividing m, gives kappa_N(rm)=kappa_N(m)+1. This is a direct proof; it does not depend on the external AI-generated preprint or on a heuristic independence model.

Since gcd(C_i,b)=1 on the original support and f_delta is multiplicative, f_delta(C_i b)=f_delta(C_i)f_delta(b). Thus the exact original source sum can be rewritten as
S_i =
-f_delta(C_i) sum_{r in P_N, r prime} sum_{m>=1, r not|m}
  mu(m) f_delta(r) f_delta(m)/(kappa_N(m)+1)
  * 1_{M_i(rm)}
  * log(N-C_i r m) 1_{N-C_i r m prime}.
Here M_i(rm) is exactly the conjunction of the original interval I_i, central/core restrictions, squarefreeness, y-roughness, gcd(rm,C_iN r_i q_i)=1 and every other inherited support condition. No original mask is dropped. Prime powers are not added to the source: the final indicator is true primality, not an unrestricted Lambda weight.

This is an exact prime-factor averaging decomposition. It is analogous to the Ramaré identity
mu(n)=U_P(n)-sum_{r in P} mu_removed_P(r,n),
where U_P is the part with no selected prime factor. Here U_P vanishes on the actual y-rough support because P_N contains every prime factor of b; the square correction also vanishes because b is squarefree.

## 2. The transformed object is a genuine prime–Mobius–prime Type-II correlation
For each fixed m the two prime variables satisfy
r prime,  p=N-C_i m r prime.
After dyadically splitting r~R and m~B_i/R, the retained sum is a bilinear average of a prime variable r and a prime-complement linear form, with the signed coefficient
mu(m) f_delta(m)/(kappa_N(m)+1)
and the exact original weights. The denominator is not discarded; on the actual support it is kappa_N(m)+1. The balanced range R~sqrt(B_i) is a concrete Type-II target, while the extreme ranges are unbalanced Type-I candidates.

This does not yet yield a saving. For each fixed m, an upper-bound two-dimensional sieve can at best bound the positive number of r for which both r and N-C_i m r are prime. It does not give the signed cancellation in m, nor a lower bound for the prime-pair count. Applying Bombieri–Vinogradov to the source prime alone counts one progression but does not impose primality of r. Applying a sieve upper bound to both linear forms loses the Mobius sign and cannot prove the required signed consumer. The new exact decomposition therefore isolates the missing object rather than solving it:
sum_m mu(m) f_delta(m)/(kappa_N(m)+1)
  * sum_{r prime, N-C_i m r prime} original_weight(i,m,r).
The next real target is a signed estimate for this expression on the balanced dyadic blocks, with the original C_i, interval, roughness and masks retained. STOP if a proposed continuation only estimates the unsigned prime-pair mass.

A public independent research repository, TamakoHe/GoldbachResearch, reports a formalized Ramaré decomposition with one common prime set, a pointwise square-correction bound, and a global Type-II error decomposition. Its README explicitly says that the retained prime correlation T is not bounded and unrestricted Goldbach remains unproved. We inspected the exact algebraic source modules and README but did not build that repository or import its compilation records. It is a method lead, not an accepted proof input: https://github.com/TamakoHe/GoldbachResearch (see RamareMoebius.lean, WeightedRamare.lean, TypeIIRamare.lean, TypeIIRamareSequence.lean and TypeIIRamareError.lean).

## 3. Independently proved parity barrier: divisor data alone do not force primes
This is an elementary, unconditional obstruction and does not rely on the unchecked 10 December preprint. Let lambda(n)=(-1)^Omega(n), and define a_n=1+lambda(n). Then 0<=a_n<=2 and a_p=0 for every prime p. Thus a is a nonnegative cap-two prime-free row.

For every d and every interval I,
sum_{n in I, d|n}(a_n-1)
 = sum_{m in I/d} lambda(dm)
 = lambda(d) sum_{m in I/d} lambda(m),
because lambda is completely multiplicative. The classical zero-free-region form of the prime number theorem gives
L_lambda(x):=sum_{n<=x}lambda(n) << x exp(-c sqrt(log x)).
One can obtain this from the corresponding Mobius bound and lambda=mu*1_square: split the square variable at x^(1/4); the short square range inherits the zero-free exponential saving and the long square range is O(x^(3/4)). Hence, uniformly for d<=N^theta with fixed theta<1,
max_{I subset [1,N]} |sum_{n in I,d|n}(a_n-1)|
 <= 2 max_{x<=N/d}|L_lambda(x)|
 <<_theta (N/d) exp(-c_theta sqrt(log N)).
After summing with any fixed divisor weight tau(d)^A, the standard harmonic divisor-moment bound gives
sum_{d<=N^theta} tau(d)^A max_I |sum_{n in I,d|n}(a_n-1)|
 << N (log N)^{O_A(1)} exp(-c_theta sqrt(log N))
 = O_{A,B,theta}(N (log N)^(-B))
for every fixed B>0.
So even very accurate interval-max divisor statistics at every fixed polynomial level N^theta can be shared by a prime-free nonnegative row. This proves that local divisor moments, residue means and finite-level parity data alone cannot force prime support. It does NOT say the actual prime row has this artificial distribution, and it does not refute a theorem using a genuinely stronger prime-correlated hypothesis.

The standard PNT zero-free estimate and the Liouville convolution are described in the analytic-number-theory sources: https://openmaths.org/courses/NT-ZETA/NT-ZETA-12.html and https://kskedlaya.org/ant/chapter-8.html. The classical parity phenomenon is also discussed in Friedlander–Iwaniec, Exceptional zeros, sieve parity, Goldbach, https://msp.org/ent/2022/1-1/ent-v1-n1-p02-p.pdf.

## 4. External preprint quarantine and original gate
The 10 December Hexagon preprint on Mobius/Liouville prime complements is explicitly labelled “Primarily AI-generated text” and “none ... checked and understood by any human”. Its Theorems A/B and its proposed o(S(N)N/log^2 N) forcing scale are quarantined. They are not used in the derivation above and are not admitted as lemmas or as a replacement for the original ABS/V^-/T4^sep gates.
R37.2 remains open: the original signed T4 upper, ABS and source obligations are unchanged. The Ramaré transform pays no original signed energy or selected-consumer obligation by itself. Strong Goldbach NOT_PROVED.