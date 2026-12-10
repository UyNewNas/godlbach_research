# 134.1 Spectrum — conductor projection of actual rational-center amplitudes
Date 2026-12-10. Parent 815f4371112b17300e001ea4348b61d14d44f298. NOT_PROVED.
Preserve canonical actual lambda_i,T=X^7/40,M=X^1/2,K=X^13/40,B=X^27/40,H=X^13/20, original comparable windows, actual prime rows p_row~H, nu_H<<1/H unrenormalized, t=N/X, counting ell4, retained nonzero v and true nonzero determinant, signs, weights, SOURCE,Q/P4 separately and positivity/external inputs. R133.1 and R98.1 retrieved directly, R132.1 read in preceding round and inherited with all its stated limitations. Work ONLY in R132's actual linear sector (smaller-side d=p~T true prime, a squarefree, p|a), Q1<=Q2<<B, Q2>=c M, Q1Q2<=X T^.5 L^A0, fixed A0, L=log X. No extension of full single-ray range or whole original norm. New basis decomposition, not another geometric cutoff. Internal character conductor here is not route .3.

## 1. Exact amplitude expansion on the actual unit groups
R132 coefficient c_(p,j/a)(t) comes from actual signed first-ray dilation and original other ray/row sum with determinant mask intact. Its bound and first derivative are U<<_A Q2/(X Q1)L^-A for arbitrary A. There are O(1) actual labels p~T dividing a because a<<B. Combine actual labels c_a(j;t)=sum_p c_(p,j/a)(t), using zero if absent. This preserves full tagged linear source exactly and sup cap O(U). Inherit R98/R125/R131 analytic/source chain, not independently certified.
At each a in actual squarefree denominator band, expand c_a on (Z/aZ)^*:
 c_a(j;t)=sum_(chi mod a) b_a(chi;t) chi(j),
 b_a(chi;t)=1/phi(a) sum_(j mod a)^* c_a(j;t) conjugate(chi(j)).
Parseval gives sum_chi |b_a|²<=O(U²), pointwise in t. All actual row and prime masks are retained inside coefficients. For any F>=1 split by exact conductor f=cond(chi)<=F and >F; define Z_low and Z_high by summing their reconstructed coefficients times e(Nj/a). Exact linear identity Z=Z_low+Z_high. This is orthogonal projection on each finite unit group, NOT orthogonality in N counting norm. We do not assume projection preserves sup cap on the remaining high part or that old R133 pair cuts apply to changed coefficients. No new arbitrary sign assumption.

## 2. Complete Gauss-Ramanujan consumer
Since a squarefree, write a=f m with gcd(f,m)=1; chi induced from primitive psi mod f (f=1 allowed). CRT writes j by independent residues mod f,m. On units, chi(j)=psi(j_f), and additive factor splits with inverse multipliers m^-1 mod f and f^-1 mod m. Thus
 sum_(j mod a)^* chi(j)e(Nj/a)
 = G(psi,N inverse(m) mod f)*c_m(N inverse(f) mod m).
For f=1 use G=1. Primitive Gauss sum |G|<=sqrt(f), zero for gcd(N,f)>1 for f>1; Ramanujan sum |c_m(n)|<=gcd(m,n), e.g. by c_m(n)=mu(m/g)phi(m)/phi(m/g), g=gcd(m,n). Hence absolute value <=sqrt(f)gcd(m,N).
References for classical identities: NIST DLMF https://dlmf.nist.gov/27.10 and https://openmaths.org/courses/NT-DIRL/NT-DIRL-03.html ; only finite identities used, no analytic zero theorem.
For fixed a,f, at most phi(f)<=f induced primitive characters of exact conductor f, so by Parseval Cauchy
 sum_(cond chi=f) |b_a(chi;t)| <=sqrt(f) O(U).
Therefore pointwise in original N~X, t=N/X,
 |Z_low(N)| <=O(U) sum_(f<=min(F,2Q1)) f sum_(m<=2Q1/f) gcd(m,N)
 <=O(U Q1 F tau(N)).
Last inequality follows exactly from gcd(m,N)=sum_(d|m,d|N)phi(d) and
 sum_(m<=Y)gcd(m,N)<=Y sum_(d|N)phi(d)/d<=Y tau(N).
Dropping squarefree/coprime and actual denominator restrictions here increases a positive upper bound only. No need slow FTC or spacing in this pointwise consumer.
Standard tau(N)^4<=tau_16(N) follows primewise from (k+1)^4<=binom(k+15,15) (e.g. assign four divisors to 16 membership subsets along k labeled levels with nested prefixes, yielding injective map into weak compositions of k into 16 parts). Elementary divisor count sum_(n<=2X) tau_16(n)<<X(1+log X)^15 by successive harmonic sums. Hence
 ||Z_low||_4 <= O(U Q1 F X^1/4 L^(15/4))
 <<_A F Q2 X^(-3/4) L^-A
for arbitrary A. Thus F<=X^(3/4)/Q2 L^A1 (any fixed A1) pays this exact low-conductor amplitude component. This includes F=X^.075 L^A1 uniformly in Q2<<B; at fixed q2=.5,.55,.60,.65,.675 cutoff gamma=.25,.20,.15,.10,.075. Take F<=2Q1 or include all conductors if above. Log losses from dyadic summation absorbed if necessary. It follows | ||Z||_4-||Z_high||_4 |<=||Z_low||_4=o(1), but no upper bound on high norm established. In particular not legitimate to combine earlier R133 paid quadratic sectors of ORIGINAL coefficients with a new high projection as if they were disjoint cuts. The low projection might be small because its amplitudes vanish; no claim of positive fraction of original energy. Need new estimate for actual high conductor coefficients (or original high-s small-g cross terms) to close full norm.

## 3. Diagnostics and stop
Actual finite tests: 6750 Ramanujan divisor/absolute identities for a<=75,N<=90; 4020 CRT Gauss-Ramanujan squared magnitude identities for quadratic chars f=3,5,7,11, m<=20 coprime f,N<=60 (m may nonsquarefree, still CRT); 5000 divisor-incidence inequalities Y<=50,N<=100. All passed, trigonometric tests floating tolerance 1e-8 or 1e-7, not asymptotic or actual signal norm certification. Cross-domain move: change basis on observed finite coefficient arrays instead of assuming unrelated labels independent. STOP repeating geometric collision cuts or interpreting arbitrary projection as norm contraction. Continue actual high-conductor amplitude analysis, especially dependence on original prime-row congruence and second ray; preserve original R133 residual if returning to quadratic route. Inherited analytic/source chain not independently recertified, no Lean/peer review, no full proof or effective threshold. NEW_EXACT_LOW_CONDUCTOR_CENTER_PROJECTION_PAYMENT=1 (given inherited cap); NEW_FULL_LINEAR_SECTOR_PAYMENT=0; NEW_FULL_ORIGINAL_NORM_CLOSED=0. Strong Goldbach NOT_PROVED.
