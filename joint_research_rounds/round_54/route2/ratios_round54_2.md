# 54.2 Ratios：粗糙余因子加权 Möbius 均值与原提取式的合法中心化

日期 2026-12-09。基线 aab8cd47ad02ce02ec2fe3d21c36ee125ced6bca。固定每个充分大偶数 N，严格保留原 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史 X、原 ABS 及 signed fiber energy。其它三线冻结。NEW_PAID_ABS=0, NOT_PROVED。新增的是原 R53 提取式的参考均值项支付，不宣称中心化相关小量或新 B 下界。

## 1. 真实原参数与未反射的辅助参考均值

令 L=log N,w=log L,t=16w,delta=t/L,v=4log t,y=exp(v/delta),u=L/log y=t/v,ell=log u。保持 f_delta(b)=prod_{q|b}(1-q^-delta)。定义参考函数
\[
 g(b)=\mu(b)f_\delta(b)1_{P^-(b)>y,(b,N)=1},
\quad W(b)=\mu^2(b)f_\delta(b)1_{P^-(b)>y,(b,N)=1}.
\]
P^-(1)=infty。g=mu(b)W(b)。这不是原反射素数分布；只用于 R53 的准确中心化参考测度。对所有实数 x∈[N^(4/5),2N]，证明
\[
\boxed{|\sum_{b\le x}g(b)|\ll x L^{-9/5}.}\tag{54.2.1}
\]
对 dyadic interval I=[x,2x) in that range (endpoints ≤ 2N)，有 reference weight sum W(b)>>x/L（只取区间内素数，PNT、f_delta(q)=1-o(1)，且 q>N^(4/5) 不能有超过常数枚整除 N）。从 (54.2.1) 的两个前缀差，边界单项至多1，得
\[
\boxed{|\bar\mu_I|=\left|\frac{\sum_{b\in I} W(b)\mu(b)}{\sum_{b\in I} W(b)}\right|\ll L^{-4/5}.}\tag{54.2.2}
\]
不需要假设真实反射素数上的奇偶平衡。

## 2. 精确非负卷积与随参数的 Rankin 尾

g=mu*h，h=g*1 multiplicative。对 prime q,j>=1，
\[
 h(q^j)=\begin{cases}1,&q\le y\text{ or }q|N,\\ q^{-\delta},&q>y,\ q\nmid N.\end{cases}
\]
h(1)=1, h>=0。由每个 Euler factor (1-(1-q^-delta)z)/(1-z)（合法粗素数），以及禁素数 1/(1-z) 得恒等式；不能把 h(q^j) 错写成 q^(-j delta)。

设 zeta=log u/log y。充分大 N 有 0<zeta<1/4, delta-zeta>0, (delta-zeta)log y=v-log u→infty，并且 u=o(w), u log u=(4+o(1))w。证明
\[
 \log\sum_{d\ge1}h(d)d^{-1+\zeta}\le w+o(w).\tag{54.2.3}
\]
小素数 q<=y 的 log Euler 因子 sum q^-1+zeta+O(1)，二次项因 zeta<1/4 一致有界。经典 prime Mertens sum_{q<=y}1/q=log log y+O(1)<=w+O(1)。差值由 Chebyshev partial summation：
\[
\sum_{q<=y}(q^\zeta-1)/q
=\int_0^\zeta\sum_{q<=y}(\log q)q^{s-1}\,ds
\ll\int_0^\zeta [1+(y^s-1)/s]\,ds
\ll 1+e^{\zeta\log y}=O(1+u)=o(w).
\]
在 s=0 按连续延拓，bound follows from Chebyshev theta(t)<<t and integration by parts; boundary y^s absorbed using s<=1/4. 对 q>y,q|N，数目<=L/log y=u，log factor sum <<u y^-1+zeta=o(1)。其余 q>y 的 log Euler factor <=C q^-1-delta+zeta，Chebyshev partial summation gives sum << integral_y^infty t^-1-(delta-zeta)/log t dt plus initial bound of same order << exp(-(v-log u))/(v-log u)=o(1). This also proves convergence for each N. Thus (54.2.3), in particular sum h(d)/d≤L^(1+o(1)). All estimates uniform in N, no GRH.

Using frozen classical Mertens |M(z)|<<z exp(-c sqrt(log z)) and g=mu*h, split d<=x^(9/10) and d>x^(9/10). Short part ≤x exp(-c sqrt(log x/10)) L^(1+o(1)); long part by |M(x/d)|≤x/d and Rankin:
\[
 x\sum_{d>x^{9/10}}h(d)/d
 \le x\exp[-(9/10)\zeta\log x+w+o(w)].
\]
For x>=N^(4/5), zeta log x>= (4/5)u log u, so exponent <=(1-(9/10)(4/5)4+o(1))w=(-47/25+o(1))w=-1.88w+o(w). Uniform bound x L^-9/5 follows. This proves actual unreflected tilted rough sign mean; the choice .9/.8 leaves strict asymptotic margin. No independence of actual arithmetic source, no new external deep theorem. Literature search found arXiv:2611.41891 on unweighted sifted Mobius sums involving omega(n) (abstract only; not used). This proof uses only classical Mertens, PNT, prime Mertens/Chebyshev.

## 3. Exact use in the original R53 extraction, no new target

Original P_N on m∈Omega_N with weight omega_m/Z_N. Original X records small factors <=y; A_x their product on history x. R28 frozen TV e_N=o(1) to Bernoulli Q with q_l≤C/l (l∤N, N even). Under Q, E log A_x ≤C sum_{l<=y} log l/l=O(log y)=o(L); Markov gives Q(A_x>N^(1/20))=o(1), and actual P_N by TV. No rate assigned to TV.

Let R(m)=# primes r|m,y<r<=N^(1/8), R29 (29.R8–11) gives Omega(B_y)/ell→1 in probability and uniform integrability of Omega(B_y)/ell via fixed s>1 exponential moments. At most 8 prime factors of m<=N exceed N^(1/8); hence E|R/ell-1|=o(1) and R/ell UI. For actual original U=w_N(N-m)kappa_N(m)mu(B_y(m)), |U|≤1, F=E[U|X], F_ext=E[(R/ell)U|X] has E_pi|F_ext-F|=o(1). All actual w,chi,kappa and truth of prime retained.

For typical history A_x<=N^(1/20), all actual m=A_x r b in R53 extraction have b>=alpha N/(A_x N^(1/8))>=alpha N^(33/40); b<=N. Thus each dyadic interval [2^j,2^(j+1)) intersecting actual b has lower endpoint >=N^(4/5) eventually, upper endpoint <=2N. Use all rough squarefree (b,N)=1 integers within I as reference; original additional r/b mutual coprimality, weights, original labels and reflected primality are in actual H_{x,r}(b), zero outside their actual support. Define L_x(b)=sum_{y<r<=N^(1/8),r prime} H_{x,r}(b)>=0, exactly as R53, so for Z_x>0
\[
 F_{\rm ext}(x)=-\frac{f_\delta(A_x)}{\ell Z_x}\sum_I\sum_{b\in I} W(b)\mu(b)L_x(b).
\]
The unnormalized positive extracted mass f_delta(A_x)/(ell Z_x) sum_b W(b)L_x(b)=E[(R/ell)w kappa|X=x]≤E[R/ell|X=x]. For each typical x and I, let bar L_{x,I}=sum W L_x/sum W. Then exact decomposition
\[
 \sum_{b\in I} W(b)\mu(b)L_x(b)
 =\sum_{b\in I} W(b)(\mu(b)-\bar\mu_I)(L_x(b)-\bar L_{x,I})
 +\bar\mu_I\sum_{b\in I}W(b)L_x(b).
\]
Define C(x) as negative f_delta(A_x)/(ell Z_x) times sum of the centered first terms on typical histories; C=0 on other histories (also when Z_x=0). This is an auxiliary real function, possibly unbounded. From (54.2.2) and positivity,
\[
 E_\pi|F_{\rm ext}-C|\ll L^{-4/5}E[R/\ell]
 +E[(R/\ell)1_{A_X>N^{1/20}}]=o(1).
\]
Last term follows UI plus actual rare event, not a guessed rate. Hence E_pi|F-C|=o(1). Clip C to [-1,1], call C_b. Since |F|<=1, E_pi|F-C_b|=o(1). R28 §2.1 bounded energy continuity plus R29 (29.R13) edge measure comparison, and TV for bounded L1 test, imply
\[
\boxed{\mathcal D_\pi(F)=\mathcal D_\pi(C_b)+o(\lambda_N).}\tag{54.2.4}
\]
This pays the reference mean in the ORIGINAL signed fiber energy representation. It is a more precise advance than R53 uncentered Cauchy, but no claim D_pi(C_b)=o(lambda) or ABS. Clipping is required; cannot apply bounded energy continuity to unbounded C directly. All earlier ABS goals unchanged and no new necessary conditions introduced.

## 4. Remaining true correlation and stopping

Cauchy on each I now gives sqrt(sum W |mu-bar_mu|²) sqrt(sum W |L_x-bar L|²), so the old positive mean square has been removed from this bound. The latter weighted variance is
sum_{r,s} [sum W H_r H_s - (sum W H_r)(sum W H_s)/sum W].
Both H factors contain actual N-A_x r b and N-A_x s b true primes and original arbitrary fixed w,kappa,chi, valid support. Need actual centered correlation in each original fiber or aggregate with correct original weighting and sufficient error; no such estimate obtained. Correct-order upper sieve or ordinary unweighted reference estimates cannot supply cancellation of these two quantities. Even a mean-square bound must be strong enough after original Z_x normalization and integration; no free conversion to ABS. Reference mean is not actual reflected parity mean. Do not claim new positive ABS payment or global proof. Preserve R42–53 stop/restart; stop repeating this mean payment and uncentered Cauchy. Actual centered arithmetic correlation, true B coverage, V^-/T4^sep, ABS or signed energy smallness are the original restart signals. Finite check.js tests exact rational surrogate Euler convolution and weighted centering; actual asymptotic proof uses classical inputs above, not numerical tests. No Lean, independent review, peer review. NOT_PROVED.
