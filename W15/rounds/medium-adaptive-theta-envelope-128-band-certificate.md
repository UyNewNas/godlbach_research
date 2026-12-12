# W15 — adaptive theta envelope, 128-band certificate, and Appendix-G compatibility
2026-12-12. DESIGN_INCOMPLETE. Continues report 13bf4e946864031ec635f0c920790a00320178bd. Frozen source: UyNewNas/chen-imbalanced-semiprimes master, argument.tex blob 90234d94460f1d7d59982635d7bf54c9b19250da; analytic-appendix.tex blob 7cf3bbb16cd8924565eb439e474e0674f04631da; coefficient-appendix.tex blob 10f3e2efb2074a9b97148a5151956e1d450be13f. No shared STATUS or sibling manuscript changes. Original target unchanged. All local gain remains CONDITIONAL on the restricted medium convolution and exact density calibration.

## 1. Re-audit of the actual medium proposition
Read master argument.tex lines 1–73 and coefficient-appendix.tex lines 1–317. The actual proposition requires:
Q1 < U x^-sigma;
U² Q2 Q3² < x^(1-8sigma);
|a|^vartheta U Q1 Q2^5 Q3² < x^(2-15sigma);
U^(1+2vartheta) Q1 Q2^(5-2vartheta) Q3^(2+2vartheta) < x^(2-15sigma),
with vartheta=7/32. It requires alpha one-bounded, rough at z=x^(1/(loglog x)^3), auxiliary-coprimality SW for every k,q, beta divisor-bounded, and three independent one-bounded modulus coefficients. It is a local complete-product estimate x=UV, not a residual-product estimate.
The application has alpha=1_P on an individual interval [U,2U] and beta=1_P on [V,2V]. Alpha is z-rough for all large x because U>=x^c with c>0. Its auxiliary SW is direct: for q<=log^B x, ordinary Siegel-Walfisz for primes in an interval gives the AP term; the difference between the total prime count and the coprime-to-kq sum deletes at most omega(kq) primes, and omega(k)<=tau(k). For q>log^B x, use pi(I;q,b)<=U/q+1, pi(I)<=U/log U, and phi(q)>>sqrt(q), so the discrepancy is O(U/log^(B/2)x+1); choose B>2A+2. Thus C0=1 suffices, uniformly in arbitrary k,q. This is not the Mobius rough-SW argument needed for other sibling applications; the present source is simpler.
The exact tensor identity in coefficient-appendix groups slot convolutions by factorial multiplicities and makes each gamma_i one-bounded. A fixed source exponent band and fixed mark atom define a causal finite policy; group decisions depend only on exponent endpoints, not the arithmetic tuple or discrepancy sign.

## 2. Derive the optimal admissible level envelope
Let beta=1/10, t=Theta/3=499/3000, U_m=1/5, e=1/100000, sigma=1/10000000, vartheta=7/32. For source exponent nu=log_X a, use group capacities A=nu-e and C=theta_c-A-u, theta_c=theta+2e. If C>=0, selected mark u is group 2, other rough slots pack into A,C; if C<0, all rough slots pack into A,theta_c-A and group 3 is only the small-prime attachment. The exact algebra yields:
(1) b1<=nu-e;
(2) 2nu+b2+2b3 <= max(2theta-t+8e, nu+theta+5e);
(3) vartheta+nu+b1+5b2+2b3 <= vartheta+2theta+3U_m+7e;
(4) (1+2vartheta)nu+b1+(5-2vartheta)b2+(2+2vartheta)b3 <= (2+2vartheta)theta+(3-4vartheta)U_m+(7+8vartheta)e.
The binding caps are therefore
theta <= (1+t-8sigma-8e)/2,
theta <= 1-nu-5e-8sigma.
The third/fourth tests are nonbinding on the present region; the initial full-square conditions are 2U_m=.4 and U_m+2t=.532666..., below the smallest theta used. To leave a finite-chart reserve delta_theta=1/100000, define
theta_cap=(1+t-8sigma-8e)/2-delta_theta
and for a source band [nu_j^-,nu_j^+],
theta_j=min(theta_cap,1-nu_j^+-5e-8sigma-delta_theta).
This is the near-maximal admissible piecewise-constant envelope. It is frozen before mark descendants are refined. It is more efficient than the previous three coarse bands; no level depends on a later arithmetic discrepancy.

## 3. Residual sieve cap and its exact range
For each mark cell u in [u_l,u_h], v in [v_l,v_h], choose
rho=min(theta_j-u_h-v_h,3/10).
The physical modulus level is at most u+v+rho<=theta_j, while s=rho/beta lies in (1,3]. Over the entire source/mark domain:
theta_min=0.5559392;
rho_min=theta_min-U_m-t=0.1896058666...;
s_min=1.8960586666..., s_max=3.
Thus the classical dimension-one linear sieve upper function is exactly F(s)=2e^gamma/s on the used range. The lower function used for A has s=(Theta-u)/beta in [2.99,3.326666...], inside f(s)=2e^gamma log(s-1)/s for 2<=s<=4. Reference checked: Matomaki–Zuniga-Alterman, “Weighted sieves with switching”, Lemma 2.5, https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philological-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C (also PDF result). No extrapolation of F beyond 3 is used. The small-prime alphabet remains separately attached with support X^e; its density error must be chosen inside the strict final margin, not silently set to zero.

## 4. 128 x 128 x 128 directed rational certificate
Keep the original lower A0 from the 256-cell u partition:
A0 >= 448431990100 / 10^12 = 0.448431990100.
Partition source nu in [0.334,0.444] into 128 equal half-open bands. In each band freeze theta_j above using its right endpoint. Partition u in [t,0.2] and v in [0.1,t] into 128 cells each. For each cell use the upper rectangle bound
O_cell <= du dv / (u_l v_l min(theta_j-u_h-v_h,0.3)).
For each source band use the lower exact-log enclosure
I_j >= log_24( nu_h(1-nu_l)/(nu_l(1-nu_h)) ),
where log_24 is the first 24 positive atanh terms for log x, x>=1. Round every O cell upward and every A/I contribution downward to 10^-12. All arithmetic is Fraction; no floating value is used in an inequality. There are 128^3=2,097,152 mark/source cells. Exact result:
sum_j (4/6) I_j (A0-O_j) >= 28657329463/10^12 = 0.028657329463.
Every band has A0-O_j>0.057552705642. All four medium gates were checked with the rational envelope; worst upper values:
g1=nu_h+theta_j+5e <=0.9999892 <1-8sigma=0.9999992;
g2=2theta_j-t+8e <=0.9999792 <0.9999992;
g3<=1.985052533333... <2-15sigma=1.9999985;
g4<=1.8464334 <1.9999985.
The smallest theta is 0.5559392; initial full-square max U_m+2t=0.532666..., leaving 0.0232725. Choose the final density-realization tolerance below the rational reserve 0.000057329463, so the safe statement is conditional coefficient gain >0.0286(1-2eta)H_X-o(H_X). This replaces the earlier 0.0272 certificate; it is NOT additive to .0176/.0272 or to any old high term.

Exact reproducibility script (all displayed comparisons use Fraction):
```python
from fractions import Fraction as F
T=F(499,1000); t=T/3; beta=F(1,10); U=F(1,5)
e=F(1,100000); sig=F(1,10000000); vart=F(7,32)
Q=10**12; Nnu=128; Nm=128
def loglo(x):
    assert x>=1
    r=(x-1)/(x+1); p=r; s=F(0)
    for j in range(24):
        s += 2*p/(2*j+1); p *= r*r
    return s
def fl(x): return x.numerator*Q//x.denominator
def ce(x): return -fl(-x)
du=(U-t)/Nm; dv=(t-beta)/Nm
A=sum(fl(du*loglo((T-(t+(i+1)*du))/beta-1)/
          ((t+(i+1)*du)*(T-(t+(i+1)*du)))) for i in range(Nm))
A=F(A,Q)
nu0=F('.334'); nu1=F('.444'); dnu=(nu1-nu0)/Nnu
theta_cap=(1-8*sig-8*e+t)/2-F(1,100000)
mark=[]
for j in range(Nm):
    ul=t+j*du; ur=ul+du
    for k in range(Nm):
        vl=beta+k*dv; vr=vl+dv
        mark.append((ul*vl,ur+vr))
total=F(0); min_gap=None
for i in range(Nnu):
    nl=nu0+i*dnu; nh=nl+dnu
    th=min(theta_cap,1-nh-5*e-8*sig-F(1,100000))
    assert nh+th+5*e < 1-8*sig
    assert 2*th-t+8*e < 1-8*sig
    assert vart+2*th+3*U+7*e < 2-15*sig
    assert (2+2*vart)*th+(3-4*vart)*U+(7+8*vart)*e < 2-15*sig
    O=F(0)
    for uv,uvhi in mark:
        rho=min(th-uvhi,F(3,10))
        assert rho>beta and rho<=3*beta
        O += ce(du*dv/(uv*rho))
    O=F(O,Q)
    I=loglo(nh*(1-nl)/(nl*(1-nh)))
    gap=A-O
    assert gap>F('.057')
    total += F(4,6)*I*gap
assert total>F('.02865')
print(A, total, fl(total))
```
The exact lower output is 28657329463/10^12. Floating conversions are diagnostics only.

## 5. Bandwise compatibility with Appendix-G W1/W2 feedback
The W1/W2 feedback rule needs a common total sieve layer Q for the parent and its Buchstab children, not necessarily one universal level across disjoint source sets. Freeze the source band j first and assign Q_j=X^theta_j. The source prime a and its exponent nu are unchanged by marking/refining divisors of m=X-ab. Every parent/child mark state in this band inherits the same Q_j; only its residual level Q_j/B changes as B grows. Hence the common-Q requirement is preserved within each band. Different bands are disjoint source sets, so linear summation of their W1/W2 inequalities is legitimate. This is only a compatibility lemma: it does NOT prove the required W1/W2 numerical overlap, common exact prime-product supplier, or all square/selected-complement transitions for a new feedback family. If a proposed transition changes the source prime a itself, it must be split at the band boundary and rechecked.

## 6. Remaining obstruction and restart
1. End-to-end verify the actual restricted-medium Proposition, especially the reciprocal spectral polynomial and the source application; the manuscript proof is not accepted merely because it is written in the frozen source.
2. Verify the density normalization and small-prime/endpoint error for all 128 source bands against the exact H_X singular factor.
3. Prove that this .0286 local source gain is disjoint from the high contribution already present in R09 before subtracting it from the .325739H gap. Until then it is not global positivity credit.
4. Continue Appendix-G selected-complement transitions using bandwise Q_j; prove the exact W1/W2 overlap lower/upper, not only common-Q compatibility.
5. The alternative frozen-Richert route still has only an almost-all mean-square bound; its fixed-N exceptional set is open.
No Lean compilation, no final theorem, no change to the original arithmetic target. DESIGN_INCOMPLETE.
