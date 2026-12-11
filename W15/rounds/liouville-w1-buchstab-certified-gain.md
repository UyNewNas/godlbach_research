# W15 — first certified W1-to-Buchstab gain for the Liouville seed
Date 2026-12-12. Parent STATUS commit 85e01f5d7bfaad308abdae164846e1e20947b5bc. DESIGN_INCOMPLETE. Locked target every sufficiently large even N=p+rq, r=1 or prime, p,q prime, r²<=q. This is an alternative signed integer source, not the bad-semiprime Selberg replacement branch. Conditional on the analytic small-profile/marked-sieve interfaces below. No final W15 lower bound.

## 1. Same source and common total level
Reopened Aquila, https://hexagonmath.org/pdf/2611.01153v1 pp.1–4 and Appendix A, especially equations (1),(2),(3). Fix X=N even, central interval I=[cX,dX] with m,N-m comparable to X, Y=|I|, n=N-m. For w=X^delta choose F=1_{P^-(n)>w}; EF denotes its local unit-law expectation. Define A_±(m)=F*(1±lambda(n))/2, nonnegative. All feedback uses this same actual integer source, common physical level Q=X^theta, theta<.5, and residual Q/B after marking B. Define S_B(y)=sum_{m in I,B|m} A_±(m) 1_{P^-(m/B)>=X^y}; S=S_1. We choose every cutoff and mark exponent bounded away from zero before X grows; w much smaller than these. Discard collisions of primes above a fixed positive exponent at cost O(X^(1-h)) times fixed multiplicity, negligible in normalization M=(Y/log X)EF ~ const_delta S(N)X/log² X. No assumption of independence of real partner signs.
Analytic interfaces: Aquila eq.(3) uses Granville–Shao 2018 Theorem 1.1(b), https://doi.org/10.1017/fms.2018.9 (article https://discovery.ucl.ac.uk/id/eprint/1568745/ ; use article link if DOI metadata uncertain), to get weighted absolute BV for lambda in all residue classes below X^(.5-b), by reduced-to-nonreduced reduction and principal mean. Aquila eq.(1)/Lemma2 gives unsigned finite shape counts with F, including marked shape multiplicities, via ordinary prime BV on largest factor. For F=indicator no small factor, this needs only small-range upper/lower sieves, not arbitrary smooth atom conditioning. Retain small sieve reserve theta<.5 and choose delta sufficiently small for any fixed error tolerance, then take X large. For marked B with exponent beta and residual cutoff y>delta, signed lower and upper normalized coefficients per harmonic marked measure are A_-(s)/(theta-beta) and A_+(s)/(theta-beta), respectively, s=(theta-beta)/y, A_± standard normalized sf(s)/(2e^gamma) or sF(s)/(2e^gamma). This follows by the same progression argument: primes dividing B are above w, CRT separates the small sieve on n,m and medium sieve on m/B, modulus B times residual divisor times small-sieve factor stays below .5; multiplicities bounded by a fixed divisor power. All applications averaged over marked primes, not individual prime estimates. Full uniform analytic review remains pending; this report certifies the gain integral and provides exact arithmetic identities, not independent acceptance of Aquila's whole theorem.

## 2. Exact one-step upper action
For a squarefree residual integer k=m/p with p fixed as a mark (p itself need not be least), let j count its prime factors in [X^y,X^v), with v=log_X p and y<v. On k rough at y, the following pointwise inequality holds:
  1_rough(v) <= 1_rough(y) - (1/2) sum_{q in [X^y,X^v)} 1_{q|k}1_{P^-(k/q)>=X^y}
    + (1/2) sum_{X^y<=q1<q2<q3<X^v}1_{q1 q2 q3|k}1_{P^-(k/(q1 q2 q3))>=q2}.
Indeed for j>=2 the last count is j-2 (q1,q2 must be smallest two, q3 arbitrary among remaining); RHS=0, for j=1 RHS=1/2, for j=0 RHS=1. When k not rough at y all terms vanish. Squarefree collision errors paid separately. Multiply by A_± and sum, preserving nonnegativity. The positive triple cost may discard the sign and use unsigned marked shape density, since A_±<=F.
Let R=theta-v, s=R/v, s0=4, y=R/4, a=1/4, b=v/R. Work with theta/4<=v<=z=2/13; for theta sufficiently close to .5, s in (2,3]. Normalize t_i=log_X qi/R and alpha=(1-v)/R. The new upper defect per R-normalized marked main is
  D_theta(v)=1-A_+(4)+(1/2) int_a^b A_-(4(1-t))/(t(1-t)) dt
   -(1/2) int_{a<t1<t2<t3<b} omega((alpha-t1-t2-t3)/t2)/(t1*t2²*t3) dt1 dt2 dt3.
The cost follows from the literal unsigned shape integral with distinguished p,q1,q2,q3 and residual rough at q2; all labels and multiplicities retained, quotient has fixed positive exponent since total marks <=4z<1. Density from fixing largest prime and summing remaining primes, equivalently summing over bounded factor counts via Buchstab omega. No small determinant or prime-product beyond-half interface used.
Take max(0,D_theta(v)), i.e. choose ordinary upper or W1 action on disjoint v cells, never add both. All descendants keep physical level theta and marked residual budget.

## 3. Exact Buchstab lower return
S(z)=S(theta/4)-sum_{X^(theta/4)<=p<X^z} S_p(log_X p) exactly (least prime partition, even without squarefree). Lower parent coefficient at theta/4 is A_-(4)/theta=log3/theta. Ordinary upper child coefficient 1/(theta-v) because s<=3. Hence ordinary lower at z equals
  log3/theta - int_(theta/4)^z dv/[v(theta-v)]
  = log(theta/z-1)/theta.
Substituting W1 improved child uppers increases it by
  G_theta=int_(theta/4)^z max(0,D_theta(v)) dv/[v(theta-v)].
This is W1 child-lower-to-upper, then exact Buchstab child-upper-to-parent-lower (W2 direction, NOT the full sibling 21-term W2 operator). All same source, same Q, same small-profile normalization. At theta->.5 from below, ordinary coefficient ->2log(9/4); G_theta->G_.5 by continuity on compact domains and positive-part continuity. Use limiting computation only; choose physical theta<.5 sufficiently close and small reserve to keep a safe increment .0081 after all tolerances. Does not use distribution at exactly .5 with fixed power cutoff.

## 4. Executed directed certificate for this single action
At theta=.5, v in [1/8,2/13], b=v/(.5-v), alpha=(1-v)/(.5-v), a=1/4. Then A_+(4)-1=int_1^2 log x/(x+1) dx; A_-(4(1-t))=log(3-4t) for a<=t<=b. The singleton integrand decreases on [.25,.5]. Triple omega argument >=2 (certified even on each outer interval; worst lower 2.4994584). For omega>=2 use omega<=.568 and omega>=.5, from explicit formulas and delay recursion (Aquila section 2). Exact unweighted triple integral equals
  I0(b)=int_a^b log(t/a)log(b/t)/t² dt = [L-2+(L+2)a/b]/a, L=log(b/a).
This follows by changing variable t=a exp(u) and integrating u(L-u)exp(-u). I0 is increasing. Thus sandwich cost between .25 I0 and .284 I0.
Executed /tmp/w15_w1_cert.py (Python Fraction): use 18-term log series with tail 2r^37/(37(1-r²)), r=(q-1)/(q+1). Bound Aplus increment by 1000 equal cells [1,2], upper numerator right, denominator left, reverse for lower. Floor/ceil each at scale 1e12. Upper Aplus increment .147392861328. For singleton precompute right and left sums on 1/10000 grid from .25 to .5, floor/ceil at 1e12, round b down for lower or up for upper. Outer 500 equal cells [1/8,2/13], use singleton lower at v_left, triple upper at v_right, Aplus upper, positive part, denominator v_right(.5-v_right) for lower; reverse for upper. Log tail bound as above, I0 increasing. All cell sums directed to 1e-12. Actual output:
  lower positive cells 349
  G_.5 lower = 8198876500/10^12 = .0081988765
  G_.5 upper = 9292216745/10^12 = .009292216745.
Float exploration of fixed s0=4 gave .00842166215, not proof. Other s0 values scanned numerically only. Thus even this single W1 action with exact cost cannot close the previous shape deficit; no claim about optimum over more actions.
Reproducible certificate core (Python):
  from fractions import Fraction as F
  Q=10**12
  def lb(q):
      r=(q-1)/(q+1); t=r; s=F(0)
      for i in range(18): s+=2*t/(2*i+1); t*=r*r
      return s,s+2*t/(37*(1-r*r))
  def fl(x): return x.numerator*Q//x.denominator
  def ce(x): return -fl(-x)
  D=F(sum(ce(lb(1+F(j+1,1000))[1]/(2+F(j,1000))/1000) for j in range(1000)),Q)
  S=[0]*5001
  for j in range(2501,5001):
      t=F(j,10000); S[j]=S[j-1]+fl(lb(3-4*t)[0]/(2*t*(1-t)*10000))
  C=0
  for j in range(500):
      v=F(1,8)+(F(2,13)-F(1,8))*j/500
      w=F(1,8)+(F(2,13)-F(1,8))*(j+1)/500
      b=v/(F(1,2)-v); B=w/(F(1,2)-w)
      assert ((1-v)/(F(1,2)-v)-3*B)/B>=2
      L=lb(4*B)[1]; cost=F(568,1000)*2*(L-2+(L+2)/(4*B))
      g=max(F(0),F(S[int(b*10000)],Q)-D-cost)
      C+=fl((w-v)*g/(w*(F(1,2)-w)))
  assert C==8198876500
Upper uses reverse endpoints, .5 lower omega, Aplus lower, singleton left sum, round b up; see method above.

## 5. Budget, independent recheck, and prior derivative correction
Executed independent Buchstab integer recurrence (M=8192, Q=1e12): U(6.5) in [3.649332292133,3.649640761354]. Rational log brackets as above give old shape deficit log2-Delta in [0.015870942461196...,0.016179539709063...], conservatively [.01587,.01618]. New limiting fixed-action certificate leaves a positive deficit at least .01587-.009292216745>.00657 and at most .01618-.0081988765<.007982 before partner odd-composite and finite tolerance costs. With physically safe .0081 gain, additional .00808 suffices to cover only shape deficit using .01618 upper; choose strict margin. The shape crossing would still not imply partner prime: n rough only at very small w, odd composite n remain, and cutoff rho=19/96 from different branch cannot be inserted into this small-profile theorem. Do not claim Omega limited to 3,5 at w. Also repair previous claimed derivative beyond u=8: explicit log f formula ceases at u=8, but normalized linear-sieve DDE gives derivative of 2 A_-(u/2) = A_+(u/2-1)/(u/2-1); F nonincreasing, hence <=4/9 for u>=6.5. U'(u)=omega(u-1)>=.5, so frozen-shape Delta decreases for all u>=6.5. Prior maximum conclusion retained via corrected argument.
Next: derive full 21-term W2 positive switching action on this signed integer source and exploit actual unsigned shape costs, or use sign complement coupling with its exact unsigned total. Need further certified gain and a separate partner prime-extraction argument; no Lean/independent analytic review, no proof of W15. DESIGN_INCOMPLETE.
