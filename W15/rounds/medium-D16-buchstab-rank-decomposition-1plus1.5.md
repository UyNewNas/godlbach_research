# W15-D16 — exact rank decomposition at z=N^(2/9), Buchstab budget and feedback seed
2026-12-12. DESIGN_INCOMPLETE. Continues W15.004 (Library file turn66file0, especially D10–D15) and the W15-D08 direct Chen-weight route (turn66file1). Target unchanged: for every sufficiently large even N, find N=p+rq with p,q prime, r=1 or prime and r²<=q. No Lean, no shared STATUS or sibling edits, no positive theorem credit.

## 1. Independent external benchmark: do not extrapolate the 1+1.745928 preprint
The 2026-12-03 preprint arXiv:2612.04863 reports a weighted Chen lower bound with L=5.20025515, K=6.78273257, J=0.473563690 and the bound L-KJ-K log(1/b). In its own normalization, at b=1/2 this expression is
 L-KJ-K log 2 = -2.7132326715199953.
Equivalently, if KJ is held fixed, the bad-semiprime coefficient would need to be <(L-KJ)/log 2=2.8683652500201897. This is only a calibration of that preprint's global product upper bound, not a theorem about our W15 weights. It rules out the naive plan “reuse the same global K and replace b=.745928 by .5”; it does not rule out rank-specific or signed estimates.

## 2. Exact W15-D15 pointwise identity, independently re-audited
Take z=N^(2/9), n=N-p with N/4<p<=N/2, so N/2<=n<3N/4. Restrict first to squarefree z-rough n. Define
 M(n)=#{ell|n prime : n^(1/3)<ell<=sqrt(n)},
 Q(n)=#{a<b primes : ab|n, a,b<=n^(1/3), ab<=sqrt(n)}.
Then
 G(n)=1-M(n)-Q(n)+binom(M(n),2)+2*1_(omega(n)=4)
is exactly the indicator that n is prime or n=rq with r<=sqrt(q).

Proof by rank:
- Five prime factors are impossible: 5*(2/9)>1, hence omega(n)<=4.
- If omega=2, write n=rq with r<=q. Then M=1 exactly when r>n^(1/3), equivalently r^2>q; Q=0. Thus G=1 exactly for r²<=q.
- If omega=3, M is 0,1,2. If M=0, one factor is >sqrt(n) and the other two have product <sqrt(n), so Q=1. If M=1, Q=0. If M=2, Q=0 and binom(M,2)=1. In every case G=0.
- If omega=4, all four factors are <=n^(1/3); the three complementary pairings have exactly one product below sqrt(n), so Q=3, M=0 and G=1-3+2=0.
- If omega=1, M=Q=0 and G=1.
The strict squarefree condition excludes equality cases where a complementary product equals sqrt(n). Square factors and non-rough remainders remain separate error/edge obligations, not silently included in this identity.

This refines W15-D08's W*=1-M-Q and the W15.004 corrections: T2=binom(M,2)=1_(M=2), and P4=1_(omega=4). It also gives the disjoint invalid-rank identity
 1-G(n)=1_(omega=2 and r²>q)+1_(omega=3)+1_(omega=4).
Thus the aggregate correction problem can be organized as three disjoint arithmetic families, rather than separately bounding overlapping M and Q counts. This is exact combinatorics, not a distribution estimate.

## 3. Geometric/Buchstab diagnostic for the alpha=2/9 branch (heuristic only)
Let t_i=log(p_i)/log N. For n≈N, the exponent simplex has sum t_i=1.
- Bad rank two: smaller factor exponent t lies in (1/3,1/2), with measure integral ∫dt/[t(1-t)]=log 2.
- Rank three: t_i>=2/9 and sum 1. The ordered simplex integral is
 I3=∫dt1dt2/[t1*t2*(1-t1-t2)]=1.6287977321793534;
 divide by 3! for unordered prime factors.
- Rank four: t_i>=2/9 and sum 1. The ordered simplex integral is
 I4=∫dt1dt2dt3/[t1*t2*t3*(1-t1-t2-t3)]=0.059369446990916806;
 divide by 4!.
For p in [N/4,N/2], the y=n/N window has length 1/4; the usual two-linear-form local factor 2 gives a combined factor 1/2 in H_N units. Ignoring the exact local singular-series variation, the geometric diagnostic is therefore
 B2 ≈ (1/2)log2 = 0.34657359028,
 R3 ≈ (1/2)I3/6 = 0.13573314435,
 R4 ≈ (1/2)I4/24 = 0.00123686348,
 total invalid ≈ 0.48354359811.
These are heuristic geometric coefficients, not rigorous upper bounds.

The Buchstab function satisfies omega(4.5)=0.5614895520346612, so the corresponding total rough-candidate diagnostic is
 (1/2)*(4.5)*omega(4.5)=1.26335149208.
The implied good mass is about 0.77980789397. Again, this is a heuristic consistency check only; local singular series and uniform shifted-prime distribution must be proved before using these numbers.

The elementary linear-sieve lower coefficient in W15-D15 is
 L(2/9)=2 log(1/(2*(2/9))-1)=2 log(5/4)=0.44628710263.
It falls short of the heuristic invalid mass by only 0.03725649548. This is the useful quantitative seed target: a same-level Buchstab/W1/W2 lower improvement of more than 0.0373 H_N, together with rank-specific upper bounds close enough to the geometric diagnostics, would leave room for a positive final constant. Do not claim this target has been achieved.

A finite exact diagnostic independently checked the D15 identity for every squarefree z-rough n<200000: no counterexample; 17,984 rank-one, 19,548 rank-two, 2,882 rank-three and 2 rank-four examples were checked. This validates the pointwise case split only.

## 4. Same-total-level W1/W2 feedback: correct child scaling, no transplant of old arrays
Let the parent total distribution level be Q=N^Theta with Theta=1/2-epsilon. If a fixed marked product B|n has exponent b=log_N B, then after writing n=B m the residual modulus level is Q/B=N^(Theta-b). This is the physical child level; do not reset it to N^(1/2), and do not import the old H248/430 arrays or their seed values.

For a fixed boundary gap delta>0, restrict b<=1/2-delta and choose epsilon<delta. Then Theta-b>=delta-epsilon>0. A child roughness cutoff z_B=N^eta_B with eta_B=(Theta-b)/s0 (e.g. s0=3) has child linear-sieve parameter s0, while all residual prime factors in [z_B,z) are Buchstab children. For a singleton middle mark b=u in (1/3,1/2-delta), and for a pair mark b=u+v<=1/2-delta, this gives a positive child level uniformly away from the boundary. First prove the fixed-delta result; only then pay the O(delta H_N) boundary shell and send delta down.

The reusable Appendix-G feedback ingredients are:
- W1's exact pointwise count identity 2-k+(k-2)_+ >= 2*1_(k=0), with its singleton-child lower feedback.
- W2's 21-term pointwise identity targeting 5*1_(A=B=C=D=0), with pair-child feedback.
The old 1106 audit confirms the algebra, but its finite numerical propagation was for a different marked family. Rebuild the D15 state bands, parent/child ownership, residual cutoff and every child integral for this exact N-p family. The required direction is child lower improvement -> parent upper improvement for the invalid families, and child upper improvement -> parent lower improvement for the rough base; keep the signs separate.

## 5. What the local divisor countermodel rules out
W15-D12's factor-exchange construction gives two real integer multisets with identical aggregate divisor counts for every h<=N^theta (theta<2/3) but different 1+1.5-valid mass. This does not contradict BV/EH, Type II or any theorem using the actual shifted-prime sequence; it only rules out recovering the target from arbitrary linear divisor statistics alone. Therefore W15-D17 must preserve joint factor incidence (the actual prime factors and their products), not just improve marginal divisor-count precision.

## 6. Exact next proof gates
Keep alpha=2/9 and alpha=.17 as independent branches; do not mix their constants.
For alpha=2/9, the next sufficient route is:
1. Establish a same-Q W1/W2/Buchstab lower bound for the rough candidate mass exceeding 0.4836 H_N plus a strict reserve.
2. Prove uniform rank-specific upper bounds for the actual shifted-prime families B2, R3, R4, including the exact local singular factors and the fixed central p interval; the heuristic values in §3 are not substitutes.
3. Pay square-factor, non-rough, endpoints and boundary-shell errors, then derive D_{1/2}(N)>=c H_N with c>0.
4. If the LP/state optimizer cannot certify these bounds, return the dual obstruction and the exact missing joint distribution estimate; do not weaken b=1/2.

The previous W15 additive determinant annulus may be investigated as a supplier for one of these joint estimates, but its high-D13 e=1 bound is not yet the rank-two/three/four shifted-prime theorem above. No implication from that partial spectral work to D_{1/2} positivity is claimed.

## 7. State
D10–D15 pointwise structure: proved in the saved design.
D16 exact rank decomposition and numerical geometric diagnostic: proved/checked as stated.
W1/W2 transfer to this new family: design only.
Rank-specific analytic upper bounds and improved rough lower: OPEN.
Lean: not run. GitHub status: no shared STATUS changed.
Global state: DESIGN_INCOMPLETE.
