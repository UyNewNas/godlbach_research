# Round 236 — migrated recovery diagnostics (R2, NOT_PROVED)

Parent e300447365c1474c34b4b703ccfe64ac593461ab. Historical numbering resumes from verified R233 (ba2bbbf8feab6c78ddeda441a7750739e5cb3990); mapping R0 -> R234, R1 -> R235, R2 -> R236. The local recovery branch and its old labels remain as provenance only. These are recovery reports previously developed without full original arithmetic inputs, not a replacement of the real R233 continuation. Original fixed-even-N strong Goldbach target and R37 stop/restart gates unchanged, as specified in R223 and R233. .1 actual SOURCE/Q/P4 and dense signed correlations, .2 original physical/selected ABS, V^-, T4^sep and complementary high projection remain open. .3 conductor restart only admitted E_F<=x^(2-Gamma-2omega-eta) or strict actual o(x) consumer with all costs, four-distinct signed term and joint masks retained. .4 N=cax+dbz with six actual prime roles: actual weighted return lower bound or source lower plus singleton upper with all original losses, or valid fixed-N prime supply with full masks. .5 dk+epq=N: quantitative actual prime-edge lower bound or original sufficient core plus paid true degree and common-neighbor estimates. .3-.5 FROZEN_NO_ADMITTED_RESTART. These archived abstract diagnostics do not replace those gates. No new paid original arithmetic sector. No claim of novelty against intervening R1-R233.



External pointers preserved from source; no fresh literature proof or original asymptotic claim is certified by this migration. No new finite tests executed in migration.

## Imported diagnostic route1-spectral-conditional-projection.md
Source: https://github.com/UyNewNas/strong-goldbach-lean/blob/research/recovery-audit-20261211/research/recovery-20261211/R2/route1-spectral-conditional-projection.md

# R236.1 — reflection-stable projection and optimal marginal obstruction
Parent ledger commit 2503e2efe0538aaded02fc1785a19f6cc8eb3214. Local diagnostic, not a replacement of historical source or gates.
Let X be a finite set with reflection r, e.g. n -> N-n, and partition X into cells C such that r permutes cells. Q is orthogonal projection onto functions constant on each cell; R is reflection. Q commutes with R, so for g=Qf and e=f-g,
<f,Rf>=<g,Rg>+<e,Re>, with no mixed terms. Thus <g,Rg> > ||e||² is sufficient. For f=1_S, ||e||²=sum_C m_C rho_C(1-rho_C), and <g,Rg>=sum_C m_C rho_C rho_{rC}, with m_C=|C|, rho_C=|S intersect C|/m_C.
Better cellwise: for each paired distinct cells C,rC, the joint count in C is >=max(0,s_C+s_{rC}-m_C), by inclusion-exclusion, and this integer lower bound is attainable by choosing subsets within a pair independently with minimum intersection under reflection. For self-reflected cells with an involution, the bound is valid but sharpness can require fixed-point/pair constraints; not claimed here. Consequently even exact modular density and variance data cannot force positivity in distinct cells when s_C+s_{rC}<=m_C for every paired cell. For self-reflected fixed-point-free cells with s_C<=m_C/2, choose at most one vertex per reflection pair to attain zero. For cells containing fixed points, treat separately.
For real f and an arbitrary actual-source Q with QR=RQ, exact cross-term elimination improves the generic error bound but does not supply <e,Re>. Need actual source and a nontrivial one-sided bound on that quadratic residual, not separate modular density data.
Literature pointer (abstract, not used as theorem): Conditional Approaches to the Binary Goldbach Conjecture, https://hexagonmath.org/2611.00803v1. This is explicitly conditional. Do not infer a uniform directional bound.
STOP: partition-only marginal argument with zero sharp lower bound; RESTART: verified actual SOURCE and genuinely joint residual estimate at each N. Historical conditions unchanged. NEW_PAID_ABS=0; NOT_PROVED.


---

## Imported diagnostic route2-ratios-moment-dual.md
Source: https://github.com/UyNewNas/strong-goldbach-lean/blob/research/recovery-audit-20261211/research/recovery-20261211/R2/route2-ratios-moment-dual.md

# R236.2 — eliminate signed mixed moment via optimal moment LP
For nonnegative masses w_j (j=Omega(n)>=1), let A=sum w_j, M=sum j*w_j, L=sum (-1)^j*w_j. Odd mass O=(A-L)/2, even E=(A+L)/2; P=w_1. Since even j>=2 and odd composite j>=3, M>=P+3(O-P)+2E=3O+2E-2P. Hence
P>=max(0,(5A-L-2M)/4).
Equivalently pointwise 1_{j=1} >= (5-(-1)^j-2j)/4, equality at j=1,2,3. No factor cap, no signed mixed moment T. Optimal given A,M,L in the unrestricted nonnegative mass model: if  O+2E<=M<=3O+2E, take w1=(3O+2E-M)/2,w2=E,w3=O-w1. If M>=3O+2E, take w1=0 and distribute O among odd j>=3 and E among even j>=2 by interpolation to achieve M, provided A>0. For finite cap the latter construction requires feasible M and cap admitting the needed j; for cap 4, w3=O and interpolate w2,w4 for M up to 3O+4E. A=0 implies all zero. Thus no improvement using only these three unrestricted moments. The difference between the R235 four-factor exact bound and this linear bound before max is w4 for cap <=4 (and for unrestricted j the gap is sum_{even j>=4} (j-2)/2*w_j); this follows by subtracting the two pointwise minorants.
For the actual n=N-p with w>=0, M=sum_{ell prime,k>=1,ell^k<=N} sum_{p:ell^k|(N-p)} w_N(p). For rough n, ell>=z. This is an exact finite divisor expansion, not an estimate; the modulus may be as large as N. L still requires fixed-center signed prime correlation. A rigorous sufficient condition with separate bounds is 5 A_lower-L_upper-2 M_upper>0. Preserve original denominator and Type II obligations. Need a real upper bound for M and L with same support and positive margin.
Literature: Friedlander–Iwaniec, Asymptotic sieve for primes, https://arxiv.org/abs/math/9811186 ; Using a parity-sensitive sieve to count prime values of a polynomial, https://pmc.ncbi.nlm.nih.gov/articles/PMC19742/ . Their additional bilinear hypotheses are not established here; only abstracts/search results consulted for first and article summary for second.
STOP: treating an ordinary divisor estimate as parity correlation or using uniform estimates beyond proven level. RESTART: actual weight fixed-center estimates for A,M,L satisfying strict margin, and original obligations. NEW_PAID_ABS=0; NOT_PROVED.


---

## Imported diagnostic route3-conductor-residue-energy.md
Source: https://github.com/UyNewNas/strong-goldbach-lean/blob/research/recovery-audit-20261211/research/recovery-20261211/R2/route3-conductor-residue-energy.md

# R236.3 — CRT residue-energy bound
Frozen historical integer off-diagonal goal and restart condition retained. Local estimate only.
Fix an integer interval of H consecutive integers, H>=0. For modulus l>=1, write H=ql+r, 0<=r<l. The CRT-centered count E_l(c)=count(n in interval, n=c mod l)-H/l equals 1_{c in tail}-r/l for a cyclic set of r residues. Thus sum_c E_l(c)=0 and sum_c |E_l(c)|²=r(1-r/l). Let B_l(c) be the signed coefficients grouped by compatible CRT residue (as in R234). With mean bar B_l=(sum B_l)/l,
|sum_c B_l(c) E_l(c)| <= sqrt(r(1-r/l)) * (sum_c |B_l(c)-bar B_l|²)^(1/2).
This is exact orthogonality followed by Cauchy–Schwarz; constant coefficients cancel exactly for full residue arrays. Include zero B for missing classes. Summing this over l gives a valid fixed-interval bound for the original residual if its CRT weights have been identified. The norm estimate is sharp for B proportional to E, so arbitrary B cannot imply an off-diagonal power saving. Also min this bound with the R234 triangle bound per l.
Need original signed CRT coefficients, centered energy, modulus ranges, and comparison with original expense/negative base; not restored. STOP: no demonstrated residue-energy saving or summation over l loses it. RESTART: original integer off-diagonal power saving with all main terms retained. FROZEN_NO_ADMITTED_RESTART; NEW_PAID_ABS=0; NOT_PROVED.


---

## Imported diagnostic route4-p5p7-joint-moments.md
Source: https://github.com/UyNewNas/strong-goldbach-lean/blob/research/recovery-audit-20261211/research/recovery-20261211/R2/route4-p5p7-joint-moments.md

# R236.4 — mixed factorial moments for a joint event
Frozen original P5/P7 long-rectangle joint prime supply and parity goal retained. Do not assert the actual rectangle has a factor-count interpretation without original map.
Take a finite nonnegative weighted joint population with factor counts j,k>=1. Write J=j-1, K=k-1 and H_d=sum w binom(J+K,d). Vandermonde gives H_d=sum_{a+b=d} sum w binom(J,a) binom(K,b). For odd D>=1, pointwise sum_{d=0}^D (-1)^d binom(J+K,d) <= 1_{J=K=0}; for J+K=0 equals 1, otherwise equals (-1)^D binom(J+K-1,D)<=0. Hence joint prime mass >= sum_{d=0}^D (-1)^d H_d; if bounded J+K<=D the sum is exact. The individual marginal factorial moments are insufficient because H_d includes true mixed moments. For d=2 specifically H2=E[binom(J,2)]+E[J K]+E[binom(K,2)] with weighted, unnormalized expectations. If lower bounds on even H_d and upper on odd H_d give a positive margin, the joint count is positive. No claim those are available.
STOP: estimating mixed H_d via independent marginals or multiplying possibly negative polynomial minorants. RESTART: verified original long-rectangle joint weights and quantitative parity/prime-pair supply with original margin. FROZEN_NO_ADMITTED_RESTART; NEW_PAID_ABS=0; NOT_PROVED.


---

## Imported diagnostic route5-quaternion-local-codegrees.md
Source: https://github.com/UyNewNas/strong-goldbach-lean/blob/research/recovery-audit-20261211/research/recovery-20261211/R2/route5-quaternion-local-codegrees.md

# R236.5 — localized codegree mixing
Frozen original actual quaternion graph P/S2 joint-count gate retained. Let B,u,v,x,y,alpha,beta,W be as in R234.5; x0=x-alpha*u, y0=y-beta*v. Then E(S,T)/W=alpha*beta+x0^T B y0. Cauchy–Schwarz on B^T x0 gives
E(S,T)/W >= alpha*beta-sqrt((x^T B B^T x-alpha^2)*beta*(1-beta)).
The other directional version replaces x^T B B^T x-alpha² by y^T B^T B y-beta² and beta*(1-beta) by alpha*(1-alpha); use min of both losses. These residual energies are nonnegative because B^T u=v. Moreover x^T BB^T x = (1/W) sum_{t:d_R(t)>0} (sum_{s in S} A_st)^2/d_R(t). Thus a localized codegree estimate can replace a global spectral gap. For 0<beta<1 the sufficient gate is x^T BB^T x-alpha² < alpha² beta/(1-beta). This is an identity and a sufficient inequality, not a count proof: localized energy may contain the same difficulty as the original joint estimate.
STOP: using an unrestricted Cayley graph gap or independent endpoint distributions rather than actual arithmetic edges. RESTART: actual graph, endpoint predicates, witness map and genuine local energy estimate with strict positive joint margin. FROZEN_NO_ADMITTED_RESTART; NEW_PAID_ABS=0; NOT_PROVED.


## Next entry
R237: return to R233 actual different-tag dense signed correlation / F4 and original product-coupled reflected correlation at R228 rate. The R236 abstract moment and codegree diagnostics may be used only with a verified transfer to these original consumers. No further auxiliary criterion alone counts as arithmetic progress.
