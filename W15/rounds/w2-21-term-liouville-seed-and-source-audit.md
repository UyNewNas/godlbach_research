# W15 — corrected prime-complement indexing, 21-term W2 seed, and profile-LP forcing route
Date 2026-12-12. Parent STATUS e09867dbca9f6fa92a61e88457babe19edd5ed8b. DESIGN_INCOMPLETE. Locked target: every sufficiently large even N has N=p+rq with p,q prime, r=1 or prime, r²<=q. No unconditional proof claimed.

## 1. New prime-complement paper: exact reach and limitations
Read Wren Aquila, “Möbius and Liouville on prime complements in arithmetic progressions”, 2026-12-10, https://hexagonmath.org/pdf/2612.00985v1, Theorem A/B, §§2,9.
- Theorem A controls signed sums of f(N-p) log p, f=mu,lambda, over p prime with k|N-p and an optional reduced small class, uniformly in the endpoint y. For any subset of squarefree k<=N^theta coprime to N, it gives error NL^-c sum epsilon_k/phi([k,q_k])+NL^-A. This is the correct marked-source geometry for W15: p is prime source, n=N-p is target complement, and the marked prefix B divides n.
- Input I is conditional on QRH(7/8) and H2', where H2' explicitly asks that the determinant/operator arguments in Lü–Wang–Wu 2610.20242v1, §§4.2–4.7 and Appendix A.2–A.4, are correct as written. Input II additionally requires Guo v2's affine determinant argument. Even if QRH(7/8) is supplied by the adopted GRH result, H2'/affine proof validation remains. This is an unrefereed preprint, not an accepted unconditional supplier.
- Corollary 1 gives odd/even Omega parity 1/2+O(log^-c) only among squarefree complements with P^-(N-p)>exp((log N)^t); it does not isolate Omega=1 or the W15 target Omega=2 shape. Do not treat parity balance as prime/semiprime extraction.
- Theorem B(i),(ii) explicitly construct unconditional prime-free rows of cap two with ordinary divisor data and negligible signed scalar, while their centred absolute errors remain large on polynomial dyads. Thus ordinary one-point divisor data plus a small Liouville scalar cannot force prime complements.
- Theorem B(iii) offers a more stringent conditional forcing gate: under fixed-floor Hypothesis 1 and cap-four profile Hypothesis 2, a prime row with sufficiently small centered Möbius statistic B_N(a) forces positive Goldbach mass. The paper gives threshold 0.000585062 and says uniform o(SN/log²N) centered errors on dyads through N^(1/2-1/1000) imply B_N=o(1). This is a strong-prime route, not yet a W15 semiprime-target proof.

## 2. Critical notation correction to prior W1 report
The prior report liouville-w1-buchstab-certified-gain.md mixed source and complement indices: it defined A_±(m) using lambda(N-m), but then marked B|m. The correct source is a prime p and complement n=N-p. The corrected nonnegative weights are
  A_±(p)=1_{P^-(N-p)>w} (1±lambda(N-p))/2,
and every marked prefix must satisfy B|N-p, with quotient (N-p)/B. If logarithmic prime weight is used, include log p. The prior formula B|m is not the required marked family, and the 0.0081 number must be treated as a formal integral coefficient only, NOT as a validated W15 arithmetic gain until the corrected source/marking identity and all progression estimates are redone. This correction prevents an invalid transfer.

## 3. Exact universal 21-term W2 inequality
For the corrected source family, set n=N-p and for squarefree d define
  Q_d(y;n)=1_{d|n}1_{P^-(n/d)>=y}.
At a marked prefix B|n, let R=Q/B and Phi_s be the nonnegative marked average sifted at R^(1/s). Put
  a0=1/s0, a_i=1/phi_i, b=1/s.
For a squarefree R^a0-rough quotient let A,B',C,D count prime factors in bands [a0,a1),[a1,a2),[a2,a3),[a3,b). (B' is a count, not marked prefix B.)
The 21-term pointwise inequality is
  5 Phi_s <= Gamma_1-Gamma_2-Gamma_3-Gamma_4 + sum_(i=5)^21 Gamma_i.
First terms:
  Gamma_1=4 Phi_s0+Phi_phi1;
  Gamma_2,Gamma_3,Gamma_4 are singleton counts over [a0,b),[a0,a2),[a0,a3).
Pair domains:
  D5={a0<u<v<a2}, split D5+ by v+2u<1 and D5- by v+2u>=1;
  D6=(a0,a1)x(a2,a3);
  D7={a0<u<v<a1};
  D8=(a0,a1)x(a1,a2).
For i=5,6 the pair quotient is rough at R^a0; for i=7,8 at q1.
The 13 higher-rank domains are:
  9 [a1,a3]^3_up; 10 [a1,a2]^2_up[a2,b]; 11 [a1,a2][a2,a3]^2_up;
  12 [a0,a1]^2_up[a3,b]; 13 [a0,a1][a1,a2][a2,b];
  14 [a0,a1][a2,b]^2_up; 15 [a1,a2][a2,a3][a3,b];
  16 [a2,a3]^4_up; 17 [a2,a3]^3_up[a3,b];
  18 [a2,a3]^2_up[a3,b]^2_up; 19 [a1,a2][a3,b]^3_up;
  20 [a2,a3][a3,b]^4_up; 21 [a3,b]^6_up.
For an r-prime domain, the quotient is rough at the next-to-last selected prime.
The count table makes the signed RHS nonnegative for every A,B',C,D>=0 and equals five only at A=B'=C=D=0. Its entries are:
  Gamma5=C(A+B',2), Gamma6=AC, Gamma7=(A-1)+, Gamma8=1_(A>=1)B';
  Gamma9=1_(A=0)(B'+C-2)+, Gamma10=1_(A=0,B'>=2)(C+D),
  Gamma11=1_(A=0,B'=1)(C-1)+, Gamma12=1_(A>=2)D,
  Gamma13=1_(A=1,B'>=1)(C+D), Gamma14=1_(A=1,B'=0)(C+D-1)+,
  Gamma15=1_(A=0,B'=1,C>=1)D, Gamma16=1_(A=B'=0)(C-3)+,
  Gamma17=1_(A=B'=0,C>=3)D, Gamma18=1_(A=B'=0,C=2)(D-1)+,
  Gamma19=1_(A=0,B'=1,C=0)(D-2)+, Gamma20=1_(A=B'=0,C=1)(D-3)+,
  Gamma21=1_(A=B'=C=0)(D-5)+.
This is a purely combinatorial identity, independent of Liouville distribution. Independent brute-force check of all 15^4 count tuples found no counterexample; the symbolic case formulas above are the actual proof.

## 4. W15 candidate two-step parameters and exact gates
Use the sibling parameter tuple as a candidate, not as a transplanted final numerical theorem:
  s=11/5, s0=227/50, phi1=353/100, phi2=29/10, phi3=61/25,
  K_seed=681/100, c_omega=70893/125000.
Then
  a0=50/227, a1=100/353, a2=10/29, a3=25/61, b=5/11.
Exact gate margins:
  1-a3-2a1=508/21533;
  1-3a1=53/353;
  1-a2-2a1=907/10237;
  (1-a2)/2-a0=1413/13166;
  1/3-(1-a2)/2=1/174;
  a2-1/3=1/87;
  1/2-a2=9/58;
  s0(1-b)-2=131/275;
  4-(s0-1)=23/50;
  s0(2-2a2)-2=2863/725.
All strict gates pass.

For this tuple the ordinary base functional is
  J2^0=1/5{5A_+(s)-4A_+(s0)-A_+(phi1)
       +B(b)+B(a2)+B(a3)-sum_(i=5)^8 U_i
       -(K_seed/4)sum_(i=9)^21 Mhat_i},
where
  B(c)=int_(a0)^c A_-(s0(1-u))/(u(1-u)) du,
  U5=int_D5+ du dv/[uv(1-u-v)]
      +(K_seed c_omega s0/4) int_D5- du dv/(uv),
  U_i=int_D_i du dv/[uv(1-u-v)] for i=6,7,8.
The explicit Mhat_i are the sibling's rough-product envelopes; c_omega is a rational upper bound for Buchstab omega on arguments >=2. Their exact formulas are recorded in the certificate script and match the sibling sieve-appendix formulas.
A directed rational enclosure gives:
  A_+(s0) <= 1.282171720986;
  A_+(phi1) <= 1.051609713143;
  B(b)+B(a2)+B(a3) >= 1.941755120951;
  sum U_i <= 0.527854653846;
  (K_seed/4)sum Mhat_i <= 0.136805643675.
Consequently
  J2^0 > 19359645268/10^12 = 0.019359645268.
Certificate: certificates/w2_base_certificate.py, commit 690c290a3d9f83520267f7da654e66009753713f. It uses 10-term atanh log enclosures with exact tails, monotone Darboux sums on 1000 cells, exact rational polygon clipping on a 1/1000 grid for all pair domains, and outward kernel bounds.

## 5. Full W2 defect feedback operator
With H,h the preceding-generation upper/lower defects, the two-step action adds
  P2[H,h]=1/5{4H(s0)+H(phi1)
     +sum_(c=b,a2,a3) int_(a0)^c h(s0(1-u))/(u(1-u)) du
     +sum_(i=5+,6,7,8) int_int_Di H(rho_i(u,v))/(uv(1-u-v)) du dv},
where rho_i=s0(1-u-v) for i=5+,6 and rho_i=(1-u-v)/u for i=7,8.
Thus the candidate state inequality is
  Phi_s <= [A_+(s)-J2^0-P2[H,h]+o(1)] Theta_Q.
D5- is never assigned ordinary pair feedback; its complete positive count is retained and paid once by the K c_omega upper. The total physical level Q is fixed, and children use Q/(Bq) or Q/(Bq1q2), retaining all ancestors and selected-square tests.
The positive operator masses are finite; use a rational closed-cell Bellman recurrence and a dual LP certificate to prevent double counting. The sibling's 200-cell/430-generation arrays and 106 transitions are templates only; W15 must regenerate tables from its own seed and verify every descendant's selected-complement square and physical ceiling.

## 6. Why the seed is not yet a W15 theorem
The numerical base above assumes K_seed=6.81 and the sibling's positive-product distribution supplier. That K is not available from ordinary BV alone: the high-rank switched terms need the moving-residue prime-product distribution and the three-factor coefficient realization. The sibling's current-medium theorem and coefficient appendix are the candidate provider; its proof and the W15 descendant coefficient families require independent audit. W15's earlier prefix-packing lemma was for a different source exponent range and does not automatically certify these W2 bands.
For signed terms, Aquila Theorem A is the matching source geometry but is conditional on H2'/QRH(7/8) or the stronger affine input. Its Corollary 1 only gives parity balance; it does not distinguish prime, unbalanced semiprime, balanced semiprime, or Omega>=3.
Thus J2^0>0 is a certified formal base functional conditional on the suppliers, not a global positive representation count. It must be propagated through H/h, integrated over marked parents, and paid for the partner odd-composite/endpoint costs.

## 7. A second route: target-shape profile LP
For a fixed 0<eta<1/6, the subfamily
  T_eta={(1)} union {(u,1-u): eta<=u<=2eta}
is a subset of the W15 target: if n=rq and log r/log n=u<=2eta<1/3, then r²<=q for large n.
Use the fixed-floor profile framework from Aquila Theorem B(iii): seek a symmetric piecewise-Lipschitz factor-list function F with -1<=F<=3-epsilon, F((1))=-1, F((u,1-u))=-1 on [eta,2eta], and R_0F(s)=0 for every prefix list s with total <=1/2+epsilon'. A feasible F would give a nonnegative cap-four model row vanishing on this target subfamily while matching ordinary divisor data; this would show that those data alone cannot force that band. If no feasible F exists, a dual LP certificate may yield a positive lower bound on the band. Discretize the factor-list simplices into rational polyhedral cells, truncate factor-list rank with an explicit tail bound, and certify both primal and dual with interval arithmetic. This is a finite-dimensional moment problem / optimal-transport duality route, not another sieve-parameter scan.
The full target also contains semiprimes with smaller exponent tending to zero; the fixed eta band is only a first forcing test, not a replacement for those scales. A multiscale eta decomposition is required for complete coverage.

## 8. Next tasks and status
1. Correct and rederive the W1 marked source with B|N-p; do not use the previous 0.0081 as an arithmetic gain until redone.
2. Port the full 21-term W2 action to A_±(p), using one common Q and the exact 0.019359645268 base certificate.
3. Independently audit the sibling current-medium / three-factor coefficient provider for every W2 child family; no K=6.81 claim until this is done.
4. Audit H2' in the Dec10 signed Liouville theorem; QRH(7/8) alone does not discharge H2'.
5. Build W15's own H/h rational Bellman arrays and dual no-double-counting certificate; then solve the target-shape profile LP for one fixed eta band.
No final positive count, no Lean validation, no proof of the 1+1.5 target. DESIGN_INCOMPLETE.
