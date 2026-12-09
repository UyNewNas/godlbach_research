# R23 Ratios：小因子质量局部化与增长反射中心的 Kubilius 接口

日期：2026-12-08，Asia/Shanghai。承接冻结 R19–22。本文没有证明原有符号和趋零，也没有证明强哥德巴赫。新增两项可独立核查的推导：原正质量下的小因子乘积指数矩；一般 Kubilius 定理在增长反射中心上的定量接入。两项都保留了最后尚未控制的大因子符号相关。

## 1. 原量与符号

令 \(L=\log N,t=16\log L,\delta=t/L\)，N 为充分大偶数，\(1<D\le N^{2/3}\)。原权满足 \(0\le w_N\le1\)，支集位于 \(I_N=[8N/27,19N/27]\)。原选择权为
\[
\kappa_N(m)=\sum_{\substack{q\mid m,\ q\in\mathbb P\\1<m/q\le D}}
\frac{\log q}{\log m}\chi_N(N-m,m/q,q),\qquad 0\le\kappa_N(m)\le1
\]
（最后一个不等式在平方自由原源上使用）。全部原联合切口仍留在 \(\chi_N\) 内。

写 \(f_\delta(m)=\prod_{\ell\mid m}(1-\ell^{-\delta})\)，并沿用
\[
\mathfrak S(N)=2C_2\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2},
\qquad C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\]
R19 的原恒等式是
\[
\mathcal E_N=-\frac1{\delta N\mathfrak S(N)}
\sum_{\substack{p\in\mathbb P,\ m=N-p\\\mu^2(m)=1,\ (m,N)=1}}
w_N(p)\log p\,\kappa_N(m)\mu(m)f_\delta(m)
+O(\delta)+O\left(\frac{DL^2}{tN\mathfrak S(N)}\right). \tag{23.R1}
\]
本轮不给上述主和更名为已证明的小量。

## 2. 原正质量下的小因子乘积指数矩

在平方自由原源上定义测度
\[
\nu_N(\{m\})=\frac{w_N(N-m)\log(N-m) f_\delta(m)}{\delta N\mathfrak S(N)}
1_{\{N-m\in\mathbb P,\ \mu^2(m)=1,\ (m,N)=1\}}.
\]
这里故意不放 \(\kappa_N\)：这是用来支配原选择源的非负测度，并不重定义 (23.R1)。R21 已得 \(\nu_N(\mathbb N)\ll1\)。令
\[
A_y(m)=\prod_{\substack{\ell\le y\\\ell\mid m}}\ell,
\qquad 2\le y\le z=\lfloor N^{1/8}\rfloor.
\]

**命题 23.R1。** 常数独立于 N、y 及原权，且
\[
\boxed{\int A_y(m)^{1/\log y}\,d\nu_N(m)\ll1.} \tag{23.R2}
\]

**证明。** 直接使用 Henriot 正式勘误的 New Theorem 5，沿用 R21–22 已校准的两线性多项式 \(X,N-X\)、中央区间覆盖及固定函数类参数。对所有整数定义
\[
g_y(b)=f_\delta(b)1_{(b,N)=1}
\prod_{\substack{\ell\le y\\\ell\mid b}}\ell^{1/\log y},
\quad r_z(a)=1_{P^-(a)>z}.
\]
此扩张使用根基，而不使用 \(\ell^{\nu/\log y}\)。因此 \(g_y(\ell^\nu)\) 在 \(\nu\ge1\) 时恒定；每个素数的新增因子最多 e。函数类可以固定取 \(A=e\)，且 \(e^{\omega(b)}\le C_\epsilon b^\epsilon\) 的常数独立于 y、N。这避免了把一个随幂次增长的扭曲错误纳入统一函数类。

对 \(\ell\nmid N\)，勘误后的局部和因子是
\[
1+\frac{r_z(\ell)+(1-\ell^{-\delta})L_\ell}{\ell},
\quad L_\ell=\begin{cases}\ell^{1/\log y},&\ell\le y,\\1,&\ell>y.\end{cases}
\]
相对于 R21 的未倾斜局部因子，其比值不超过
\(\exp((L_\ell-1)/\ell)\)。由凸性，在 \(0\le v\le1\) 上 \(e^v-1\le(e-1)v\)，故
\[
\sum_{\ell\le y}\frac{\ell^{1/\log y}-1}{\ell}
\le\frac{e-1}{\log y}\sum_{\ell\le y}\frac{\log\ell}{\ell}\ll1.
\]
当 \(\ell\mid N\) 时，原互素条件和勘误的跨坐标条件仍使所有非平凡局部元组消失，局部和因子仍为 1。其余筛因子、\(N/\varphi(N)\) 代价和 \(\prod_{\ell\le z}(1-\ell^{-1-\delta})\ll\delta\) 与 R21 相同。因此新和最多增加一个绝对常数。恢复 \(\log p\le L\)，并用 \((N/\varphi(N))/\mathfrak S(N)\le C_2^{-1}\)，得到 (23.R2)。证毕。

由 Markov 不等式，写 \(u=L/\log y\)，对任意 \(\eta>0\) 有
\[
\boxed{\nu_N\{A_y>N^\eta\}\ll e^{-\eta u}.} \tag{23.R3}
\]
这控制的是原反射素数源的小因子乘积，不是参照独立模型中的概率，也不是 R22 固定 \(s^{\Omega(m)}\) 矩的重复表述。

## 3. 将核局部化到短小因子部分

取
\[
u=\frac{t}{4\log t},\quad y=N^{1/u},\quad
\eta=\frac{2\log t}{u}=\frac{8(\log t)^2}{t}. \tag{23.R4}
\]
当 N 充分大时 \(u>8,y\le N^{1/8},\eta\to0\)。原平方自由 m 唯一写成 \(m=ab\)，其中 \(P^+(a)\le y<P^-(b)\)。此时 \(a=A_y(m)\)。由 \(\Omega(b)\le u\)，
\[
0\le1-f_\delta(b)\le\sum_{\ell\mid b}\ell^{-\delta}
\le u y^{-\delta}=u e^{-t/u}
=\frac1{4t^3\log t}=:\sigma_N. \tag{23.R5}
\]
所以 \(f_\delta(a)\le f_\delta(m)/(1-\sigma_N)\)。将 (23.R1) 中的 \(f_\delta(m)\) 换成 \(f_\delta(a)\)，归一化绝对误差为 \(O(\sigma_N)\)。再由 (23.R3) 删去 \(a>N^\eta\)，归一化绝对误差为 \(O(t^{-2})\)。得到
\[
\boxed{\begin{aligned}
\mathcal E_N={}&-\frac1{\delta N\mathfrak S(N)}
\sum_{\substack{p=N-ab\in\mathbb P,\ \mu^2(ab)=1,\ (ab,N)=1\\
P^+(a)\le y<P^-(b),\ a\le N^\eta}}
w_N(p)\log p\,\kappa_N(ab)\mu(a)\mu(b)f_\delta(a)\\
&+O(t^{-2})+O(\delta)+O\left(\frac{DL^2}{tN\mathfrak S(N)}\right).
\end{aligned}} \tag{23.R6}
\]
原 \(w_N,\kappa_N\)、中央支集、平方自由及互素条件全部保留。\(b\ge(8/27)N^{1-\eta}\) 是长粗糙变量；\(a\le N^{o(1)}\) 是短小因子变量。

**旧结论去重。** 原选择素数早已满足 \(q\ge m/D\ge(8/27)N^{1/3}\)。因此在本轮 y 下必有 \(q>y\) 且 \(q\mid b\)。这项事实已见 R20，不算本轮新成果；这里不存在需要估计的“选中小 q 尾项”。

## 4. 增长反射中心的定量 Kubilius 接口

Ford 的固定平移定理不能直接令其固定参数等于 \(-N\)。本轮改用 Gorodetsky 的一般序列定理（arXiv:2608.14190，Theorem 2.3、Lemma 5.1、Corollary 5.2），逐项核算增长中心。

令 \(P_N\) 均匀取自 \(I_N\) 中的素数，\(M_N=N-P_N\)。这一步定义一个用于分布比较的辅助随机变量，未替换 (23.R1) 的原权。对 \(\ell\le y\) 定义独立 \(G_{\ell,N}\)：若 \(\ell\mid N\)，则恒为 0；否则
\[
\Pr(G_{\ell,N}=0)=1-\frac1{\ell-1},\qquad
\Pr(G_{\ell,N}=k)=\ell^{-k}\quad(k\ge1). \tag{23.R7}
\]
由于 N 偶，非零局部模型只涉及奇素数。

**命题 23.R2。** 对 (23.R4) 的 y，任意固定 \(0<\alpha<1/2\) 和 A>0，有
\[
\boxed{d_{\rm TV}\big((\nu_\ell(M_N))_{\ell\le y},(G_{\ell,N})_{\ell\le y}\big)
\ll_{\alpha,A}\mathfrak S(N)u^{-\alpha u}+L^{-A}.} \tag{23.R8}
\]
这里的隐常数不依赖增长的 N；显式保留了 \(\mathfrak S(N)\)。此命题是对所引一般定理的推论，不声称发明了新的筛法基本引理。

### 4.1 一般定理的维数条件

取 \(\mathcal P=\{\ell\le y:\ell\nmid N\}\)，并令 \(g(d)=1/\varphi(d)\) 若 \(d\in\langle\mathcal P\rangle\)，否则为 0。对 \(g(d)\ne0\)，
\[
\frac{g(\ell d)}{g(d)}=
\begin{cases}1/\ell,&\ell\mid d,\\1/(\ell-1),&\ell\nmid d.\end{cases}
\]
因此一般定理 (2.3) 的乘积至多为所有奇素数的 \(\prod(1-1/(\ell-1))^{-1}\)。Mertens 乘积和收敛的 \(O(\ell^{-2})\) 修正给维数 \(\kappa=1\)、绝对 B。删去 N 的素因子只减小该乘积，参数没有随中心退化。

选固定 \(\alpha<\theta<1/2\)，定理中的参数记为 \(S_0=N^\theta,T_0=S_0/y\)，则 \(S_0/T_0=y\)、\(u_{T_0}=\theta u-1\)。

### 4.2 模型尾 D1 的 N 依赖

模型在 \(d\in\langle\mathcal P\rangle\) 的点质量为
\[
\frac1{\varphi(d)}\prod_{\ell\in\mathcal P}\left(1-\frac1{\ell-1}\right)
\prod_{\ell\mid d}\frac{(\ell-1)^2}{\ell(\ell-2)}.
\]
最后一个乘积一致有界，中间乘积 \(\ll\mathfrak S(N)/\log y\)。故 D1 可由 \(\mathfrak S(N)/\log y\) 乘以全 y-smooth 的两个 \(1/\varphi(d)\) 和支配。

对 \(h(d)=d/\varphi(d)\)，有
\(\sum_{\ell\le v}h(\ell)\log\ell/\ell=\log v+O(1)\)，且 \(h(\ell^k)\le2\)。其完整局部和满足
\[
\prod_{\ell\le y}\left(1+\sum_{k\ge1}\frac{h(\ell^k)}{\ell^k}\right)
=\prod_{\ell\le y}\left(1+\frac{\ell}{(\ell-1)^2}\right)\ll\log y,
\]
恰好支付 D1 前的 \(1/\log y\)。Lemma 5.1 与 Corollary 5.2 因而给
\[
D_1\ll\mathfrak S(N)u_{T_0}^{-u_{T_0}}
\exp\{O(u_{T_0}\log_3\max(u_{T_0},100))\}
\ll_\alpha\mathfrak S(N)u^{-\alpha u}.
\]
使用的区间满足 \(y\gg\log T_0\)。没有把固定平移推论中依赖 a 的常数说成绝对常数。

### 4.3 分布误差 D2

令 \(r_d=\Pr(d\mid M_N)-1/\varphi(d)\)（\((d,N)=1\)）。Bombieri–Vinogradov 对剩余类取最大值，所以在 \(d\le N^\theta\) 上，任意 B>0 均有
\[
\sum_{d\le N^\theta,(d,N)=1}|r_d|\ll_B L^{-B}. \tag{23.R9}
\]
中央区间由两个端点相减；其素数个数 \(\Pi_N\asymp N/L\)。将 \(\operatorname{li}\) 归一化换成实际 \(\Pi_N\) 的总误差由素数定理和 \(\sum_{d\le N^\theta}1/\varphi(d)\ll L\) 支付，仍可取任意对数幂。N 在剩余类中的增长被 BV 的最大值覆盖。

Brun–Titchmarsh 给 \(|r_d|\ll_\theta1/\varphi(d)\)。由 \(\sum_{d\le N^\theta}4^{\omega(d)}/\varphi(d)\ll L^4\) 和 Cauchy–Schwarz，
\[
\sum |r_d|2^{\omega(d)}\ll L^2\left(\sum|r_d|\right)^{1/2}.
\]
一般定理 D2 中的另一乘积至多 \(C\log y\)。选择 (23.R9) 足够大的 B，即有 \(D_2\ll_A L^{-A}\)。\(\ell\mid N,\ell\le y\) 时，中央素数 \(P_N>y\)，因此 \(\ell\nmid M_N\)，这些坐标严格为 0。命题得证。

### 4.4 原归一化下确实够用的精度

取 \(\alpha=1/3\)。由 \(u=t/(4\log t)\)、\(t=16\log L\)，
\[
u^{-u/3}=L^{-4/3+o(1)},\qquad
\frac{u^{-u/3}}\delta=L^{-1/3+o(1)}/t=o(1).
\tag{23.R10}
\]
对第二类误差选择任意固定 A>1，由 \(\mathfrak S(N)\ge2C_2\) 有
\(L^{-A}/(\delta\mathfrak S(N))\ll L^{1-A}/t=o(1)\)。因而 (23.R8) 的两类误差除以原 \(\delta\mathfrak S(N)\) 均趋零。这个检查排除了“只得到不够强的定性 o(1)”的问题，但没有排除下一节的大因子相关问题。

## 5. 联合权保留在哪里，为什么仍未证明相消

对所有整数使用完整 y-smooth 部分 \(a_y(m)=\prod_{\ell\le y}\ell^{\nu_\ell(m)}\)，在原平方自由源上它等于第 2 节的 \(A_y(m)\)。令 \(b_y=m/a_y\)，并定义真实条件均值
\[
H_N(a)=\mathbb E\left[
\frac{\log P_N}{L}w_N(P_N)\kappa_N(M_N)\mu(b_y)
1_{\{\mu^2(b_y)=1,\ (M_N,N)=1\}}
\ \middle|\ a_y(M_N)=a\right]. \tag{23.R11}
\]
在不属于原源的点可把 \(\kappa_N\) 扩张为 0；零概率条件处取 \(H_N(a)=0\)。于是 \(|H_N(a)|\le1\)。令 \(A_N^*=\prod_{\ell\le y}\ell^{G_{\ell,N}}\)。TV 比较对任何有界函数都适用，故 (23.R6) 的主和可严格写成
\[
-\frac{\Pi_N L}{\delta N\mathfrak S(N)}
\sum_{a\le N^\eta}\mu(a)f_\delta(a)H_N(a)\Pr(A_N^*=a)+o(1). \tag{23.R12}
\]
这里 \(\mu(a)=0\) 自动去掉非平方自由的小因子部分，全部原权均留在 \(H_N\) 中。

**关键未证输入**是
\[
\sum_{a\le N^\eta}\mu(a)f_\delta(a)H_N(a)\Pr(A_N^*=a)
=o(\delta\mathfrak S(N)). \tag{23.R13}
\]
独立模型只使其坐标 \(G_{\ell,N}\) 彼此独立，不使未知的真实条件均值 \(H_N(a)\) 与 \(\mu(a)\) 独立。仅凭 \(|H_N|\le1\) 取绝对值，仍回到原规模的正质量上界。不能把 \(H_N\) 擅自替换为常数、0 或一个外加独立随机符号。

**停止信号与重开条件。** 本轮已经通过“增长中心”和“TV 精度经原归一化”两道接口；停止的是从小因子模型自动推出全符号相消的推理。重开需要直接控制 (23.R13)，或证明可消费的原条件均值正交／相关上界。

## 6. 其他接入尝试及去重

1. **Ford 2025／作者 2026-01-19 修订稿。** 已读 Theorems 1–2、关键筛引理及证明部分。固定平移的量词不足以直接用于本源；其误差强度在本轮参数下足够。Gorodetsky 的一般定理补的是量词接口，未补大因子相关。
2. **移位素数的高阶 Titchmarsh 问题，arXiv:2611.12756。** Theorem 1.1 的移位 h 固定，且测试权是 \(\tau_k\)。未覆盖本轮随 N 增长的中心和 \(\kappa_N\mu\) 联合权；按陈述量词停止，未把整篇证明认证为原量供应者。
3. **Fractional moments of the sharp Möbius divisor sum on integers and reflected primes，2611.01098v1。** 必须区分：其声称的 Theorem 1 上界覆盖每个偶数 N；固定根基限制出现在其他较强结论，不能据此误读其所有上界。本轮仅做“即使授予所声称上界”的接口测试，不把该稿录为已验证输入。对 \(M_R(m)=\sum_{d\mid m,d\le R}\mu(d)\)，平方自由 m>1 上
   \[
   \mu(m)f_\delta(m)=-\delta m^{-\delta}\int_1^m M_R(m)R^{\delta-1}\,dR.
   \]
   若逐 R 取绝对值，其一阶矩的对数衰减指数约 0.086，远不足以自动给所需 \(o(\delta)\)；例如对应 Laplace 包络 \(\delta\int_0^\infty e^{-\delta v}(1+v)^{-\beta}dv\asymp\delta^\beta\)（0<β<1），除以 δ 反而增长。具体中央端点及对数修正不能被忽略；此计算只否决该直接绝对积分移植，不否决该论文或其他有符号积分方法。
4. **OpenAI 固定原稿去重。** 本轮核对官方仓库当前提交仍为 231fff3d84657fd4e36282e32c099d048bbe6b68，README、history、CONTENTS 已刷新。Family 011 的 Poisson–Dirichlet／prime predecessor 材料已在 R9 读过，当前没有新版本，因此不把重新发现同文认领为进展。

## 7. 一手来源与验证边界

- Henriot，正式勘误 New Theorem 5：https://doi.org/10.1017/S0305004114000280 ；全文：https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf
- Gorodetsky，A Kubilius model for sieve-theoretic sequences：https://arxiv.org/pdf/2608.14190 。已读一般定理的条件、证明中 D1/D2 分离、尾估计及推论证明，新增的增长中心推导列于本文第 4 节。没有使用 GRH 或 ABC。
- Ford，Poisson Approximation of Prime Divisors of Shifted Primes，作者修订稿：https://www.ford126.web.illinois.edu/wwwpapers/Kubiliusshift.pdf
- Hu–Lü–Wang–Wu：https://arxiv.org/pdf/2611.12756v1
- Fractional moments 稿（仅陈述接口压力测试）：https://hexagonmath.org/pdf/2611.01098v1
- OpenAI 原稿仓库固定提交：https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68

本稿中的证明是解析论证，有限样本不能验证逐中心渐近相消。所有新增比较均与原正质量或原有符号量分别列式，没有将其混为一谈。
