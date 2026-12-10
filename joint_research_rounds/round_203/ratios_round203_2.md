# R203.2 Ratios — balanced Ramaré blocks expose a modulus barrier above 2/3
Parent R203.1 commit 9830bf12aef7c8bbf02380c9bd1e6185877643a2. NOT_PROVED.
Keep the exact R89/R124 actual labels C_i=A_i r_i q_i, q_i>=alpha N^(1/3), C_i<=N^(9/20), original b intervals I_i, y-rough squarefree support, gcd conditions, f_delta(C_i b), true prime p_i=N-C_i b, all weights and selected masks. Preserve fixed even N and the original ABS/V^-/T4^sep gates.

## 1. Balanced block parameters from the exact Ramaré identity
R202.2 proved on the actual support, with one common finite prime set P_N={r prime:y<r<=B_N},
mu(b)=-sum_{r|b} mu(b/r)/omega(b).
Writing b=rm, r not dividing m, and using multiplicativity of f_delta gives the exact source
S_i=-f_delta(C_i) sum_{r prime} sum_m
 mu(m) f_delta(r)f_delta(m)/(omega(m)+1)
 * 1_{M_i(rm)} log(N-C_i r m) 1_{N-C_i r m prime}.
Every original interval, core, squarefree, roughness, unit and prime mask remains in M_i.

On the original central support b~N/C_i. Write gamma_i=log C_i/log N. The exact label range gives
1/3+o(1)<=gamma_i<=9/20,
and hence
11/20+o(1)<=log b/log N<=2/3.
On a balanced dyadic Ramaré block r~R, m~N/(C_i R), the balance point is R~m~sqrt(N/C_i). For fixed m the two prime forms in r are
L_1(r)=r,  L_2(r)=N-C_i m r.
The modulus coefficient in the complementary progression is C_i m, and at balance
C_i m~sqrt(C_i N)=N^((1+gamma_i)/2),
so its exponent lies between 2/3+o(1) and 29/40=0.725. This is a real feature of the original large q_i label; it is not the generic square-root modulus N^(1/2).

## 2. Known distribution levels do not cover this balanced block
The classical Bombieri–Vinogradov level 1/2, BFI level 4/7 for well-factorable weights, Maynard's 3/5 level for triply well-factorable weights, and Pascadi's 5/8 improvement for triply well-factorable weights all remain below the required balanced modulus exponent 2/3. Moreover, these are distribution estimates for suitably averaged moduli/weights; they are not automatically estimates for the present fixed C_i m modulus with the actual Mobius coefficient and the second prime condition. See the BFI/Maynard/Pascadi level summaries and Pascadi's own theorem discussion: https://doi.org/10.1007/s00039-026-00746-0 and https://borowiecki.dev/pdf/2611.34917 .

Pascadi's Theorem 5.2 on unbalanced convolutions is not a direct balanced-block input. If its two convolution lengths are both ~sqrt(x), its first modulus bound contains
(x^207/N^468)^(1/389) = x^((207-234)/389)=x^(-27/389)<1,
so it supplies no nontrivial Q range in the balanced case. In its unbalanced range it also requires a Siegel–Walfisz condition on one coefficient sequence. The current coefficient mu(m)/(omega(m)+1), with all inherited roughness and interval masks, has not been shown to satisfy that condition in the needed uniformity. Theorem 3.10/4.7 from the same paper was already checked in R202.3; its direct original-scale large-multiplier ratio is order one.

## 3. The prime-pair obstacle is stronger than a single AP distribution problem
For fixed m, counting p_i=N-C_i m r prime with r prime is a two-linear-form prime-pair problem in r. Counting p_i alone in the residue class p_i=N mod C_i m does not enforce primality of the quotient r=(N-p_i)/(C_i m). A two-dimensional upper-bound sieve can bound the unsigned pair mass, but it loses the Mobius sign mu(m) and does not produce the signed cancellation required by the original source. A lower-bound sieve is also blocked by parity unless an additional parity-breaking input is supplied.
The exact remaining object is therefore
sum_m mu(m) f_delta(m)/(omega(m)+1)
  * sum_{r prime, N-C_i m r prime} original_weight(i,m,r),
not an unweighted AP discrepancy. No theorem currently in the project controls this object at the required fixed-N strength.

## 4. Cross-domain next target and stop
A genuine restart would need one of:
- a dispersion/Type-II theorem for the exact Mobius-weighted two-prime linear forms, retaining C_i, roughness, original intervals and the 1/(omega(m)+1) factor;
- a proved factorization of the actual modulus/coefficients into well-factorable pieces, with the fixed q_i factor and every remainder paid, together with a separate treatment of the second prime condition;
- a different switching or bilinear transformation that lowers the balanced modulus exponent below an applicable distribution level without changing the original source.
The Ramaré transform is an exact new representation, not a proof of the missing correlation. STOP if the next step only counts p_i in progressions, applies an unsigned two-dimensional sieve, or assumes Mobius behaves randomly. No original Ratios signed-energy or selected-consumer obligation is newly paid. Strong Goldbach NOT_PROVED.