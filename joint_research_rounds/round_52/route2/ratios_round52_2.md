# 52.2 Ratios：新二点 Chowla 行列式方法的原倾斜权与移动中心准入

日期 2026-12-09。基线 c7342041038892907e4d800d67eaee5e4f16b8a9。固定每个充分大偶数 N，严格保留原 Omega_N, omega_m, Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史、原 ABS 和 signed fiber energy。其它三线冻结。NOT_PROVED。

## 1. 新文献的实际尝试

本轮核读 Jared Duker Lichtman, Improved bounds for the binary Chowla conjecture, arXiv:2611.28392, https://arxiv.org/abs/2611.28392 （页面日期 2026-11-20，实际可读正文 Theorems 1.1/1.2、§2、§6 (6.1–6.16)、Proposition 7.1、Corollary 7.2、Proposition 7.3；html/v2 URL 访问失败，使用 abs 页面可读正文）。其预印本声称 sum_{n<=x} mu(n)mu(n+1)<<_eps x/log^(1-eps)x，以及 sum_{p<=x}mu(p+2)<<_eps pi(x)/log^(1/2-eps)x。本文未完整复核该稿或其全部依赖，不把预印本结论登记为本项目已证明供应。此工具的固定 prime intervals、Ramaré 提取、graph/determinant minor arcs 与本题真实奇偶障碍有关，因此尝试直接迁移；不是重复 R45 的普通渐近筛。

原 fixed N 反射素数 P=N-m, m∈Omega_N，原粗符号 mu(B_y(m))，完整历史 X=(1_{q|m})_{q<=y,q∤N}。原两条相邻纤维中 A_e 含真素数 N-r ell^e b、原 w,chi,kappa 和 mu(b)，见 R28 (28.R7–9)。即使授予上述两条定量结果，p+2 不是 N-p；固定移位的自然平均符号也不是原条件纤维差或原 B_c 恰二供应。尝试直接检验其内部 determinant 输入，而不是只比最终 theorem 的量词。

## 2. 原倾斜权与典型整数提取的实际不相容

该文 §2 的典型整数机制取固定 0<alpha<beta<1/2，在 exp((log x)^alpha) 至 exp((log x)^beta) 之间划分 prime intervals，从含至少3k个成功区间的整数提取 active primes。§6 又使用 z=exp((log x)^zeta), beta<zeta<1，且提取乘积 a,b~Y=x^o(1)，log Y<<_k(log x)^beta，Y=o(z)；被抽取的 prime intervals 位于 z 以下。

用原 R28 已付完整历史 TV e_N=dTV(pi_N,Q_N)=o(1) 直接检验该机制在真实原权上的覆盖。设 L=log N,t=16log L,delta=t/L,v=4log t,y=exp(v/delta)。x~N，对于任意固定 0<beta<1（特别该文 beta<1/2），z_beta=exp(L^beta) 满足 z_beta<y；因为 log y/L^beta=(v/t)L^(1-beta)→∞。原 Bernoulli 参数 q_l=a_l/(1+a_l), a_l=(l-1)/(l(l-2))(1-l^-delta) for l∤N。由于 N 偶，相关 l>=3，且 1-l^-delta<=delta log l，得
\[
Q_N\{\exists\,l\le z_\beta:l|m\}
\le\sum_{3\le l\le z_\beta,l\in\mathbb P,l\nmid N}q_l
\ll\delta\sum_{l\le z_\beta}\frac{\log l}{l}
\ll\delta L^\beta=16(\log L)L^{\beta-1}.
\]
最后是 Chebyshev 加分部求和。用冻结真实 TV（不是把实际 m 独立化），
\[
\boxed{P_N\{\exists\,l\le z_\beta:l|m\}
\ll \delta L^\beta+e_N=o(1).}\tag{52.2.1}
\]
该估计不能声称 e_N 有幂或对数速率。本次检验说明，若沿用原文低 prime intervals 提取 m 的因子，在原倾斜测度中连一个成功区间都只覆盖趋零质量，遑论原文3k个区间；不能照搬其未加权典型/例外整数质量结账。对真实 signed energy，R29 (29.R15–16) 已付的一般稀有事件消费者可处理这个 o(1) 事件，本文不把该已有消费者的实例算作新核心进展。对原 B_y，所有 l<=z_beta<y 均不在粗糙部分，提取这些 l 也不能直接翻转 mu(B_y)。若换用原粗素数区间 q>y，则提取乘积的 log 尺度和原文 (6.2) 不同，须重新证明其 determinant/prime-list minor arc 预算。未证明原该方法不能扩展，仅否定直接使用同一参数和同一典型集合。

## 3. 移动反射中心的 determinant 硬障碍

该文 (6.11–16) 在提取 (mn+1)/a=(rs+1)/b 后对 coprime a,b~Y 得 bmn-ars=a-b=O(Y)。其 cutoff psi1(t/Y) 等于1于实际 determinant，且 Y=o(z)，非零 determinant 无大于 z 的素因子；这是后续费用的实际输入。Cor 7.2 镜像 mn-1 仍是固定单位常数。

尝试将真实反射写为 N-mn（原 core/标签可放在 m,n，先暂免费忽略其它实际系数条件），抽取同余后得到精确等式
\[
\frac{N-mn}{a}=\frac{N-rs}{b}\in\mathbb N
\quad\Longleftrightarrow\quad bmn-ars=N(b-a),\qquad (a,b)=1,
\]
右侧的方向只在 a,b 互素且两分子为正时使用。若 a!=b，det 绝对值至少 N；而在原文 Y=N^o(1) 的提取尺度，N>>Y，psi1(t/Y) 的固定支撑不能覆盖任何这类实际非对角 determinant。其 O(Y) 小 determinant 结构并非换符号就保留。即使 N 是偶数，移位 N 的素因子也不能一律保证 <=z；不能免费沿用原大素因子排除。若用 t-N(b-a) 的平移核，minor arc 相位与 prime lists 的 a,b 耦合会改变，必须证明新的实际相消，未得到原定理的统一版本。这不是说所有 determinant 变换不可能，仅针对原 §6.11–16 的直接调用。

此外 Proposition 7.1 的 passive factor 要求在 active primes 上乘法插入不改变其值；原完整 X 若包含 active primes，则一般任意条件纤维选择器在插入时改变，原 w,chi 也未获这类不变性。不能由原文对另一坐标 smooth-part 权的统一性免费获得原真实选择器。即使保留全部这些困难的一个实际带符号估计，也还要证明它能付原 ABS 或原 signed energy；本文未取得这样的供应。

## 4. 停止

NEW_PAID_ABS=0，未取得 T4^sep<=4Z_N/3+o(Z_N) 或 V^- 的估计，也未取得原 signed energy 小量。保留 R42–51 原停止/重启，不新增替代必要门，不重复正矩或稀有层截断作为证明进度。停止直接移植该 fixed shift determinant/typical integer 方法。若获得适用于移动 N、原 tilted 粗尺度、原真实选择器的 determinant minor-arc 算术供应，并能实际支付原 ABS/deficit/correlation 或原 signed energy，则按原重启条件评估。有限 check.js 仅验证真实反射的 cofactor/determinant 恒等式及其固定小截点失败；(52.2.1) 是基于冻结 TV 的解析上界，未模拟原渐近权或声称完成原奇偶相消。没有 Lean、独立第二审查或同行评审。NOT_PROVED。
