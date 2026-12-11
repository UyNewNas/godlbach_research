# W15 — unconditional high-mark switching for the .58 parity-Richert gate
Date 2026-12-12. Parent STATUS blob 1894c5922e04670f023a6214e4311552d81bb8f6. DESIGN_INCOMPLETE. Locked target every sufficiently large even X=N=p+rq, p,q primes, r=1 or prime, r²<=q. This round removes an entire high-mark negative family from the conditional signed-distribution obligation by an actual classical switching bound, keeping positive nominal margin. It does not supply the remaining discrepancy.

## 1. Locked source and pointwise inequality
Use the previous parity-richert-level-058.md parameters a=.0001,b=.0002,h=.146,y=.433,theta=.58,c=y/(3y-1)=433/299. Central prime p in [.01X,.99X], n=X-p=rk, marked prime r exponent u in [a,b], k rough at X^h. Even selector e(n)=(1+lambda(n))/2, so k has odd Omega. The actual pointwise Richert inequality e(n) W(k)<=1_(k prime) holds on squarefree rough k, W=1-c sum_{ell|k,h<=log_X ell<y}(1-log_X ell/y). Repeated factors in this family negligible by O(X^(1-a+o(1))) even with fixed divisor weights. Legal prime k yields r²<=k. Keep the same physical Q=X^.58 and the same marked family; no new parameters except splitting the negative sum at z=.4 or z=.405. Denote H_X=S(X)X/(2log²X).

## 2. Actual unconditional high-mark cost
Let P_hi be the nonnegative actual sum of c(1-t/y)e(n) over the original (p,r) family and each ell|k of exponent t in [z,y). On squarefree n, k is odd rank at most 5 (7h>1). Rank1 cannot contribute: its prime exponent =1-u+O(1/log X)>y. Thus only ranks3,5 contribute, with the marked ell and respectively 2 or 4 remaining primes of exponent>=h. Keep multiplicities: if two distinct high marks occur, both are counted. No replacing signed selector by half-density. Fix r and all but the largest prime factor q of k, set A equal to product of fixed factors, Y=X/A. Since q is largest and at least as large as the high mark, Y polynomial in X; q in [.01Y,.99Y]. For (A,X)=1, sieve prime q for X-Aq prime by ordinary BV at level Y^.49 and cutoff Y^.2. If (A,X)>1 no central p possible, since p would equal a fixed factor of exponent bounded away from 1. Local density g_AX(l)=1/(l-1) unless l|AX (omit those primes, and the prime q itself exceeds sieve moduli); singular factor S(AX)=(1+o(1))S(X) uniformly since each extra factor>=X^a. As in prior high-rank report, upper per tuple <=(4.1+o(1)) S(X)Y/log²Y by F(2.45)=2e^gamma/2.45 and PNT/BV, summed remainders by sum Y=O(X) over fixed exponent domains. This is an actual upper bound, not an independent joint PNT.

To pass to shape integrals, partition into finitely many exponent cells with fixed mesh, use Mertens reciprocal-prime sums on fixed factors, and let mesh go to zero after X->infty. The largest prime q exponent is 1-u-sum of the fixed residual exponents+O(1/log X); its mark weight if selected is bounded above on the cell (boundary surfaces null). Each ordering of the exponents has unique largest; change coordinates to distinguished mark t and the remaining unordered factor list, using Jacobian one, and divide by factorial of number of remaining factors when using labelled coordinates. The resulting integrand is 8.2/[prod all residual exponents * max residual exponent] times du/u, with mark weight c(1-t/y). This treats ell largest and ell not largest together without double counting other than the intended mark multiplicity. Upper bound max residual exponent>=t. Put R=1-u-t. Rank3 remaining pair integral is exactly
  (1/2) int_h^(R-h) dx/[x(R-x)] = log((R-h)/h)/R.
Rank5 remaining four labelled coordinates have simplex volume (R-4h)_+^3/6; divided by 4! and using each exponent>=h gives (R-4h)_+^3/(144 h^4). Consequently
 P_hi/H_X <= 8.2 c int_a^b du/u int_z^y (1-t/y)/t *
 [ log((R-h)/h)/(t R) + (R-4h)_+^3/(144 h^4 t) ] dt +o(1).
Uniform upper for u in [a,b] obtained cellwise as below. In particular the rank5 contribution is very small, but retained. No signed distribution or level >.5 is used for this negative family.

## 3. Reduced weighted discrepancy
Use same lower Rosser family rho_r^- at Q/r and upper rho_(r,ell)^+ at Q/(r ell), cutoff X^h, ONLY for low penalty h<=t<z. Define Z_q=A_q-M/phi(q)+L_q as previous report, A_q actual prime count in residue X, L_q signed lambda(X-p) count, M=Li(.99X)-Li(.01X). Define reduced R_z=1/2 sum_(r,d)rho_r^- Z_rd - c/2 sum_(r,ell,d,h<=t<z)(1-t/y)rho_(r,ell)^+ Z_r ell d. Every high-mark Z_q removed, including ordinary and signed contributions, by paying actual P_hi. This is not simply dropping a negative term. Pointwise extraction and nonnegative e(n) give
 G/H_X >= 1.96 int_a^b du/u [ log((theta-u)/h-1)/(theta-u)
 - c int_h^z (1-t/y)/(t(theta-u-t)) dt ] - P_hi/H_X + R_z/H_X-o(1).
Total level theta and parent/low-child support unchanged. Ordinary part of R_z at moduli<=X^.49=o(H_X) by weighted BV as previously. High-mark family now entirely unconditional, but signed low and parent components remain unknown even below .49; ordinary above .49 remains unknown. The new estimate does NOT reduce maximum modulus exponent or imply R_z is automatically smaller in value than old R_R.

## 4. Actual directed rational certificate
Let D=theta-b. A=log(D/h-1)/(theta-a) lower bounds parent density. Upper truncated penalty B_z=c[log(z/h)/D+(1/D-1/y)log((D-h)/(D-z))]. Second coefficient negative, use lower log for upper bound. Divide high tail into 1000 equal rational cells [l,r]. Set Rmin=1-b-r, Rmax=1-a-l. Bound high integrand by
 J3=log((Rmax-h)/h)/(l Rmin),
 J5=(Rmax-4h)_+^3/(144 h^4 l),
 multiplied by 8.2 c (1-l/y)/l*(r-l).
Round each contribution upward at 1e-12, use 32-term atanh logs and exact geometric tail. Let C3,C5 be summed bounds per log(b/a)=log2. Then safe margin >= (2/3)[1.96(A-B_z)-C3-C5], using log2>2/3 and positive bracket.
Executed container Python Fraction /tmp/w15_tail.py and /tmp/w15_tail400.py. For z=.4: A lower 1.8778702822632, B upper 1.7715143001052, C3 upper .166963292199, C5 upper .000001236093, final directed floor .027662131158. Thus G>= (.0276-o(1))H_X+R_.4, sufficient R_.4>=(-.025-o(1))H_X yields G>=.0026H_X-o. For z=.405: A same, B upper 1.7786601204560, C3 upper .118102730500, C5 upper .000000232012, final directed floor .050899303086. Thus G>= (.0508-o(1))H_X+R_.405, sufficient R_.405>=(-.05-o(1))H_X yields G>=.0008H_X-o. These are ALTERNATIVE reduced remainders and budgets; no double counting. For comparison prior full marked signed scheme safe nominal .10H_X with R_R>=-.09 H_X. We purchase the removal of the high-mark family at an explicit main-term cost, not a free gain.

Reproduce:
from fractions import Fraction as F
T,h,y,a,b=map(F,['.58','.146','.433','.0001','.0002'])
c=1/(3-1/y); D=T-b; Q=10**12
def logb(q):
 r=(q-1)/(q+1); v=r; s=F(0)
 for j in range(32):s+=2*v/(2*j+1);v*=r*r
 return s,s+2*v/(65*(1-r*r))
def ce(x):return -((-x.numerator*Q)//x.denominator)
def fl(x):return x.numerator*Q//x.denominator
A=logb(D/h-1)[0]/(T-a)
for z,expected in [(F('.4'),(166963292199,1236093,27662131158)),(F('.405'),(118102730500,232012,50899303086))]:
 B=c*(logb(z/h)[1]/D+(1/D-1/y)*logb((D-h)/(D-z))[0])
 C3=C5=0
 for i in range(1000):
  l=z+(y-z)*i/1000; r=z+(y-z)*(i+1)/1000
  Rmin=1-b-r;Rmax=1-a-l
  J3=logb((Rmax-h)/h)[1]/(l*Rmin)
  J5=max(F(0),Rmax-4*h)**3/(144*h**4*l)
  w=c*(1-l/y)/l*(r-l)*F(82,10)
  C3+=ce(w*J3);C5+=ce(w*J5)
 margin=F(196,100)*(A-B)-F(C3+C5,Q)
 assert (C3,C5,fl(margin*F(2,3)))==expected

## 5. Sibling and external supplier audit
Actually fetched sibling frozen argument.tex blob 90234d94460f1d7d59982635d7bf54c9b19250da, Proposition current-medium. It has product source alpha_n beta_m, moving residue comparable to complete product and separate signed MODULUS coefficients gamma_i. Its signs are not the shifted prime-complement function lambda(X-p). Its prime-product conclusion explicitly excludes additional arithmetic filters. Thus cannot identify it with the parent or remaining low marked R_z merely by coefficient factorization. Could be useful on a genuinely switched product family once all its input ranges and proof are independently verified; this round uses only classical BV. Web retrieved Maynard III arXiv:2006.08250, II arXiv:2006.07088, Lichtman arXiv:2309.08522 and Matomaki-Zuniga-Alterman Weighted sieves with switching (Cambridge 2025). Their published abstracts establish related distribution or switching techniques, not signed prime-complement estimates for our R_z. No new analytic supplier imported.

## 6. Next
Prioritize the parent signed term or common low-mark signed/ordinary error, rather than repeated cutoff scans. A useful next step is to seek a second exact switched family that attacks the parent itself, not only its negative children. The original bad-source R08/R09 and .30 replacement branch remain separate, no accepted supplier status changed. Actual unconditional high-mark bound and conditional positive margin, no final positive count, no Lean validation. DESIGN_INCOMPLETE.
