# 103.2 Ratios — exact Type-II cancellation on the nontrivial small-prime-part region

Date 2026-12-10. Parent fc34d8b1e478a3ea71c332ad571aade19484182d. NOT_PROVED. 40% research emphasis, not measured compute. Preserve fixed sufficiently large even N and original R28–29/R36/R53–102 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta,histories,ABS,V^-,T4^sep,D_pi(F)=o(lambda_N), stronger rates. Work only on the actual unselected R100 transferred C=Arq<=N^9/20 label family, multiplicity <=2; original T_N=delta N(N/phi(N)), delta=16 log log N/log N. Inherit R100 sieve transfer and R101 Vaughan Type-I payments in their recorded scopes. Original interval, (b,N)=1, f_delta(C), mu(b), F^+(b) retained. Do not average N or assume any additional selector regularity.

## 1. Exact regrouping before any large-gcd deletion

R101 uses U=V=floor(N^1/10), beta(k)=sum_(l|k,l>U) Lambda(l). Define the actual complete reflected coefficient
    A_U(P)=sum_(d k=P,d>U,k>U) mu(d) beta(k).
Because beta(k)=0 for k<=U, the latter cutoff can be dropped without changing the value. R101 yields the equality of absolute fiber sums up to o(T_N):
    sum_C |S_C|
      = sum_C | f_delta(C) sum_(b in actual interval,(b,N)=1)
                     mu(b) F^+(b) A_U(N-Cb) | + o(T_N).        (103.3)
Perform the following exact cancellation on the COMPLETE coefficient, before using R102's large-gcd deletion. A prior termwise deletion could break exact factorization identities, even though its total absolute error was paid.

For P=N-Cb~N let
    P_s=prod_(p<=U) p^v_p(P), P_l=P/P_s,
the full small-prime-power part and the complementary rough part; do NOT replace P_s by its radical or only count distinct small primes.

Claim: if 1<P_s<=U then A_U(P)=0 exactly. Every divisor d=d_s d_l of P with d_s|P_s,d_l|P_l satisfies d>U iff d_l>1, since d_s<=U and every prime of P_l exceeds U. Every prime power dividing k=P/d with base <=U belongs to P_s/d_s, hence is <=U and gives no contribution to beta(k). Thus beta(k)=log(P_l/d_l) by the exact von Mangoldt divisor sum, independently of d_s. Multiplicativity of mu on coprime factors gives
    A_U(P) = [sum_(d_s|P_s) mu(d_s)] *
                  sum_(d_l|P_l,d_l>1) mu(d_l) log(P_l/d_l) =0.
This includes P_l=1 (when the sum is empty), though that cannot occur for central P with P_s<=U. No prime probability model, asymptotic theorem, or sign cancellation between C labels used. The cancellation is in the true reflected divisor coefficient at each P, so all original b and C weights survive untouched. It is a new exact deletion of a genuine Type-II region, not a new Type-I cutoff or a claim that the deleted region had a specified positive mass.

## 2. Rough reflected region and its paid squareful error

If P_s=1, beta(P/d)=log(P/d) for all divisors (including 1 with log 1=0) and d>U iff d>1. Therefore
    A_U(P)=Lambda(P)-log P.
In particular it is zero when P is prime, and -log P for a composite squarefree P. The rough but non-squarefree P have a square divisor p² with p>U. Their number in the central range is O(N/U) by summing N/m² for integers m>U. For fixed P, C labels are divisors of N-P with multiplicity at most 2, |F^+(b)|<=tau(b) and |A_U(P)|<=tau(P) log P. Thus their total absolute cost in (103.3) is O_eps(N^(9/10+eps))=o(T_N) for sufficiently small eps. This is a P-level deletion; not inferred from an already truncated d,k coefficient. Consequently the P_s=1 surviving contribution is exactly from rough squarefree composites P with 2<=omega(P)<=9: since each prime factor is >floor(N^.1), it is >N^.1, and P<N.

Write
    R_C = -f_delta(C) sum_(b actual,(b,N)=1)
            mu(b) F^+(b) log(N-Cb) 1_(P rough squarefree composite),
    L_C = f_delta(C) sum_(b actual,(b,N)=1,P_s>U)
            mu(b) F^+(b) A_U(P).
Then
    sum_C |S_C| = sum_C |R_C+L_C| + o(T_N).            (103.4)
No claim that R_C or L_C separately must be small; cancellation across these two parts within a C fiber is permitted and could be essential. R_C is an actual fixed-N almost-prime correlation, not a model parity count; the transferred F^+ is still present and not replaced by the original rough indicator on composites. The large small-prime-power part P_s>U is genuinely open. The small-part factorization of this section does not imply an upper bound on its density or cancellation. Original selected ABS,V^-,T4^sep,signed energy remain open.

## 3. Arithmetic move graph obstruction with the true fixed-N congruence

As a check of the graph expansion direction from R102, consider a proposed local move changing a prime factor of n: n=p m -> n'=q m, while keeping d unchanged and updating k to maintain A n+dk=N, A=Ce. Actual gcd(d,A m)=1 follows from gcd(A n,N)=1 and the original equation. The difference forces d|(p-q). For distinct p,q with |p-q|<d this is impossible. Similarly if k is unchanged and d updated then k|(p-q). For an exchange of factors n=p m,d=q d0 -> n'=q m,d'=p d0 with k free to update, reduction modulo d0 forces d0|(p-q), since gcd(A m,d0)=1. When d0>|p-q| no such move exists. These exact conditions show why a naive small-prime refresh on one factor or an exchange keeping a large complementary core fixed cannot generate a universal mixing graph for the actual determinant family. This is a limited obstruction, not proof that all arithmetic move graphs fail or that the actual signed sum is nonzero. Any further graph technique must change multiple complementary factors jointly or introduce a paid averaging operation preserving fixed N.

Actual web search: Lichtman's Improved bounds for the binary Chowla conjecture https://arxiv.org/abs/2611.28392 (abstract describes graph expansion and determinant methods); fixed affine-form correlation research https://mathcommunity.github.io/oai-math-revised/papers/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/ (summary); A twisted additive divisor problem https://www.sciencedirect.com/science/article/pii/S0022314X24001586 (abstract concerns twisted divisor functions, not our Mobius and Vaughan weights). No verified transfer to (103.4), no new external theorem admitted, no PDF analyzed. This round pays an exact arithmetic sector and a small absolute error but does not obtain cancellation on either of the remaining correlated sectors. STOP optimizing small/large-prime-part thresholds or naive local prime exchanges. Next target the actual rough almost-prime correlation and the large small-prime-part residual jointly, or return to the full direct signed Type-II family (101.3) if that is more efficient; maintain original fixed selectors and targets. NEW_EXACT_NONTRIVIAL_SMALL_PRIME_PART_TYPE_II_CANCELLATION=1; NEW_ROUGH_SQUAREFUL_ERROR_PAID=1; NEW_ACTUAL_SMALL_PRIME_MOVE_OBSTRUCTION=1; NEW_TYPE_II_FULL_SIGNED_CANCELLATION=0; NEW_FULL_ACTUAL_PARITY_CLOSED=0; NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0. Strong Goldbach NOT_PROVED.
