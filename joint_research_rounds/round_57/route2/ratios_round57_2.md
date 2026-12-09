# 57.2 Ratios：真实粗糙参考权的统一加性 Fourier 小量及固定中心接入失败

日期 2026-12-09。基线 52b39faef349738e2900859425b54f26f11f9ae0。原固定每个充分大偶数 N；Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史 X、原 ABS 与 signed fiber energy 不变。R37.3–37.5 冻结。NEW_PAID_ABS=0, NOT_PROVED。

## 1. 从原 R54 卷积到统一频率
原 L=log N,w=log L,t=16w,delta=t/L,v=4log t,y=exp(v/delta),u=t/v,ell=log u。W(b)=mu²(b)f_delta(b)1_{P^-(b)>y,(b,N)=1}, g(b)=mu(b)W(b)=mu*h，h>=0 如 R54；h(q^j)=1 if q<=y or q|N else q^-delta。继承 R54 (54.2.3) sum h(d)d^(-1+zeta)<=L^(1+o(1)), zeta=log u/log y,u log u=(4+o(1))w。对任何实 θ，N^(.8)<=x<=2N，
\[
 \sum_{b<=x}g(b)e(\theta b)=\sum_{d<=x}h(d)\sum_{k<=x/d}\mu(k)e(\theta dk).
\]
Davenport's classical unconditional uniform additive bound for mu (see Schinzel Hypothesis on average and rational points, DOI 10.1007/s00222-022-01153-6, Thm 3.1; public theorem text checked) gives arbitrary fixed log saving uniformly in θ d on d<=x^.9, because x/d>=N^.08. Bound contribution O(x L^-4+o(1)) with exponent 5 and R54 Euler cap. For d>x^.9 use abs inner<=x/d and inherited Rankin cost <=x L^(-47/25+o(1)). Thus uniformly
\[
 \boxed{\sup_{\theta\in\mathbb R}|\sum_{b<=x} g(b)e(\theta b)|\ll x L^{-9/5}.}
\tag{57.2.1}
\]
The original dyadic I=[x,2x) difference, endpoints within domain R54, obeys same bound. This is a genuine all-frequency reference estimate, but still unreflected; no new signed-energy or ABS payment. It does not replace actual prime correlation. No new error rate assigned to original TV.

## 2. Actual original extracted reflection weight: Fourier admission
Use R53–56 original A_x,Z_x,t_x=f_delta(A_x)/(ell Z_x), L_x(b)=sum_r H_{x,r}(b), H includes true N-A_xrb prime, all original selectors w,kappa,chi and legitimate support. To avoid collision of variable x denoting history vs interval scale, write I=[B,2B), B>=N^.8, endpoint<=2N. Set H(b)=L_x(b) on I with W(b)>0 and zero elsewhere; exactly preserves gH and WH. On support W(b)>0, b rough squarefree coprime N and each factor q>y, q^-delta<=y^-delta=t^-4; number of factors<=log(2N)/log y=O(u). Hence W(b)>=1-O(u t^-4)=1-o(1), uniformly. Therefore sum H <=(1+o(1))sum WH. All actual H retained, no selector dropped from signed sum.

Use discrete Fourier transform on cyclic group of integer size M_I=ceil(2B)+1, extend g_I=g 1_I and H by zero. This avoids aliasing. Exact Parseval gives
\[
 \sum_b g_I(b)H(b)=M_I^{-1}\sum_{j=0}^{M_I-1}\widehat g_I(j)\overline{\widehat H(j)}.
\]
By (57.2.1), sup |hat g_I|<< B L^-9/5, and nonnegative H gives |hat H|<=sum H. Consequently any set of at most K<=L^(3/2) Fourier modes, chosen arbitrarily including dependence on history and I, contributes in absolute value <= C K L^-9/5 sum WH << L^-3/10 sum WH. Sum over I and multiply original t_x. On typical A_x<=N^.05 (actual b ranges in R54), the removed contribution averaged under pi is O(L^-3/10 E R/ell)=o(1); atypical omission controlled by R29 UI and R54 actual rare-history bound. If selecting modes symmetrically j↔-j, contribution real; for auxiliary bounded signed energy use real residual clipped to [-1,1], continuity R28–29 as before. This is a legal finite-mode auxiliary removal for original signed representation, not evidence that actual L_x is concentrated in these modes. It overlaps R54/56 zero mode and small-modulus centering. Not counted as new original ABS obligation or core payment.

The residual exact sum is over all other modes. Direct Fourier absolute bound for entire H gives
\[
 |\sum g_I H|\ll B L^{-9/5}(\sum H^2)^{1/2}
\]
by Parseval and Cauchy on Fourier L1 divided by M_I. The factor B is not canceled by normalization automatically; compared with sum H, even dense constant-size H gives bound of relative order sqrt(B)L^-9/5, so cannot deduce smallness from this estimate alone. The bound is a limitation of the method, not a lower bound for actual correlation. Replacing H by unweighted prime progression or dropping selectors in signed sum is not legal. The actual two reflected primes in R55–56 far centered covariance remain, and the all-frequency reference result says nothing about their matching centered main term. No claim of uniform pointwise prime reflection parity.

## 3. Literature and stop
Read Lichtman–Teravainen, Averages of the Mobius Function on Shifted Primes, QJM 73 (2022), https://academic.oup.com/qjmath/article/73/2/729/6446139, accessible Lemma 2.1 and Thm 6.2 excerpt. The actual Fourier consumer averages shifts; no transfer to fixed moving N or original selectors. The arXiv:2611.28392 binary Chowla preprint was already addressed R52, not treated as new input. No new original ABS, T4^sep/V^- or full signed-energy payment. Preserve R42–56 stop/restart; do not repeat reference Fourier, centering or mode-count cutoffs. Only actual fixed-N weighted arithmetic supplier for original ABS/deficit/correlation or signed energy reopens core. No independent review, Lean or peer review. Finite check.js verifies a generic finite Fourier projection bound with surrogate weights, not real prime correlations.
