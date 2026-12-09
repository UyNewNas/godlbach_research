# R24 Ratios：真实正基测度、最小素因子尺度与适配辅助权

日期：2026-12-08，Asia/Shanghai。R23 及更早文件只读。

**结论边界。** 本轮没有证明强哥德巴赫，也没有证明原 Ratios 有符号和趋零。新增的是：（i）把 R23 的未加权 Kubilius 比较提升到原罕见正权的归一化分布；（ii）据此求出最小素因子的极限尺度；（iii）证明近期移位素数稿的现成辅助权不能在本原权中重构 1，并构造能够重构 1 的新尺度辅助权。最后的带符号双线性估计仍未供应。

## 1. 冻结对象与沿用输入

令 N 为充分大偶数，
\[
L=\log N,\quad t=16\log L,\quad\delta=t/L,\quad
u=t/(4\log t),\quad y=N^{1/u},\quad v=\delta\log y=4\log t.
\]
中央区间 \(I_N=[8N/27,19N/27]\)，长度系数 \(h=11/27\)。沿用
\[
\mathfrak S(N)=2C_2\prod_{\ell\mid N,\ell>2}\frac{\ell-1}{\ell-2},\qquad
f_\delta(m)=\prod_{\ell\mid m}(1-\ell^{-\delta}).
\]
原 \(0\le w_N\le1\)、\(0\le\kappa_N\le1\)、\(1<D\le N^{2/3}\) 及所有 \(\chi_N\) 切口保持 R23 §1 的定义。尤其
\[
\kappa_N(m)=\sum_{\substack{q\mid m,\ q\in\mathbb P\\1<m/q\le D}}
\frac{\log q}{\log m}\chi_N(N-m,m/q,q).
\]
原恒等式为
\[
\mathcal E_N=-\frac1{\delta N\mathfrak S(N)}
\sum_{\substack{p\in I_N\cap\mathbb P,\ m=N-p\\\mu^2(m)=1,\ (m,N)=1}}
\log p\,w_N(p)\kappa_N(m)\mu(m)f_\delta(m)
+O(\delta)+O\left(\frac{DL^2}{tN\mathfrak S(N)}\right).\tag{24.R1}
\]

R23 命题 23.R2 已从 Gorodetsky 的一般筛序列定理、BV 最大剩余类和 BT 推出：若 P 均匀取自 \(I_N\cap\mathbb P\)，\(M=N-P\)，则
\[
\tau_N:=d_{\rm TV}\big((\nu_\ell(M))_{\ell\le y},(G_{\ell,N})_{\ell\le y}\big)
\ll_{\alpha,A}\mathfrak S(N)u^{-\alpha u}+L^{-A},\quad0<\alpha<1/2.
\tag{24.R2}
\]
\(G_{\ell,N}\) 独立；\(\ell\mid N\) 时恒为0，否则
\[
\Pr(G=0)=\frac{\ell-2}{\ell-1},\qquad \Pr(G=k)=\ell^{-k}\quad(k\ge1).
\]
取 \(\alpha=1/3,A>1\) 后 \(\tau_N/(\delta\mathfrak S(N))=o(1)\)。本轮没有重新把这项沿用结果记作新定理。

## 2. 真实正基测度的完整归一化

定义不含原任意选择权的正基测度
\[
\nu_N^0(\{m\})=
\frac{\log(N-m)f_\delta(m)}{\delta N\mathfrak S(N)}
1_{\{N-m\in I_N\cap\mathbb P,\ \mu^2(m)=1,\ (m,N)=1\}}.
\tag{24.R3}
\]
原 \(w_N\kappa_N\) 仍在 (24.R1) 的被积函数中；这里未替换它们。令
\[
A_y(m)=\prod_{\ell\le y}\ell^{\nu_\ell(m)},\qquad B_y(m)=m/A_y(m).
\]

### 2.1 已知核的精确倾斜

对 \(\mathcal P_N=\{\ell\le y:\ell\in\mathbb P,\ell\nmid N\}\) 置
\[
c_{0,\ell}=\frac{\ell-2}{\ell-1},\quad
a_\ell=\frac{\ell-1}{\ell(\ell-2)}(1-\ell^{-\delta}),\quad
q_\ell=\frac{a_\ell}{1+a_\ell}.
\]
令 \(\mathbb Q_N\) 为独立 Bernoulli\((q_\ell)\) 产品律，\(A(X)=\prod\ell^{X_\ell}\)。完整局部模型的平方自由倾斜满足精确恒等式
\[
\sum_a\mu^2(a)f_\delta(a)F(a)\Pr(A_N^*=a)
=Z_N\,\mathbb E_{\mathbb Q_N}F(A),\quad
Z_N=\prod_{\ell\in\mathcal P_N}c_{0,\ell}(1+a_\ell).
\tag{24.R4}
\]
其中 \(A_N^*=\prod\ell^{G_{\ell,N}}\)。此 Euler 分解沿用 R9 的核代数；新的内容是下一节对实际反射素数测度的比较。

记
\[
I(s)=\int_0^s\frac{1-e^{-z}}z\,dz.
\]
由 \(\sum_{\ell\le z}\log\ell/\ell=\log z+O(1)\) 分部求和，且 \((1-e^{-\delta r})/r\) 单调下降，得到一致估计
\[
\sum_{\ell\le z}\frac{1-\ell^{-\delta}}\ell=I(\delta\log z)+O(\delta).
\]
加入 \((\ell-1)/(\ell-2)\) 的费用为 \(O(\delta)\)。删去 N 的素因子时，分为 \(\ell\le L\) 和 \(\ell>L\)：
\[
\sum_{\ell\mid N}\frac{\log\ell}{\ell}
\le\sum_{\ell\le L}\frac{\log\ell}{\ell}
+\frac1L\sum_{\ell\mid N}\log\ell\ll1+\log L.
\]
因此，对全部 \(3\le z\le y\)，
\[
\sum_{\ell\le z,\ell\nmid N}a_\ell=I(\delta\log z)+O(\delta(1+\log L)),
\qquad \sum_\ell a_\ell^2\ll\delta^2.\tag{24.R5}
\]
以上误差对增长中心 N 一致。又由 Mertens 乘积及
\(\sum_{\ell\mid N,\ell>y}1/\ell\le L/(y\log y)=o(1)\)，
\[
\prod_{\ell\in\mathcal P_N}c_{0,\ell}
=\frac{e^{-\gamma}\mathfrak S(N)}{\log y}(1+o(1)).
\]
由于 \(I(v)=\log v+\gamma+O(e^{-v}/v)\)，得
\[
\boxed{Z_N=\delta\mathfrak S(N)(1+o(1)).}\tag{24.R6}
\]

### 2.2 真正源上的总变差升级

**定理 24.R1。** 对任意随 N 变化的 \(|F_N|\le1\)，一致有
\[
\boxed{\int F_N(A_y(m))\,d\nu_N^0(m)
=\frac{11}{27}\mathbb E_{\mathbb Q_N}F_N(A)+o(1).}\tag{24.R7}
\]
特别地，\(\nu_N^0(\mathbb N)=11/27+o(1)\)；将 \(\nu_N^0\) 归一化后的 \(A_y\) 分布与 \(\mathbb Q_N\) 的总变差趋零。

**证明。** 写 \(\Pi_N=|I_N\cap\mathbb P|\)。首先把 (24.R2) 应用于有界测试
\(\mu^2(A)f_\delta(A)F_N(A)\)，再用 (24.R4)，费用至多
\(2\Pi_NL\tau_N/(\delta N\mathfrak S(N))=o(1)\)。得到未加粗糙部分限制的加权模型。

对 \(m\le N\)，所有 \(B_y\) 的素因子大于 y，且 \(\omega(B_y)\le u\)。所以
\[
0\le1-f_\delta(B_y)\le u y^{-\delta}
=\frac1{4t^3\log t}=:\sigma_N.\tag{24.R8}
\]
由模型比较与 (24.R6)，\(\mathbb E[\mu^2(A)f_\delta(A)]\ll\delta\mathfrak S(N)\)，故补入 \(f_\delta(B_y)\) 的归一化费用为 \(O(\sigma_N)\)，而非 \(O(\sigma_N/\delta)\)。

补入 \(\mu^2(B_y)=1\) 时，直接计数含某个 \(\ell^2\mid m\)、\(\ell>y\) 的整数，至多
\[
\sum_{y<\ell\le\sqrt N}\left(\frac N{\ell^2}+1\right)
\ll N/y+\sqrt N.
\]
所以费用至多 \(O(L(1/y+N^{-1/2})/(\delta\mathfrak S(N)))=o(1)\)。

若 \((m,N)>1\) 且 \(p=N-m\) 为中央素数，则 p 本身整除 N；中央范围使这种 p 至多三个。补入原互素条件的费用 \(O(L/(\delta N\mathfrak S(N)))\) 趋零。最后 \(\log p/L=1+O(1/L)\)，这一步用刚证明的正质量规模，只付 \(O(1/L)\)。由 \(\Pi_NL/N=11/27+o(1)\) 及 (24.R6)，结论成立。证毕。

可把上述一致误差记为 \(\varepsilon_N\to0\)；它包含
\[
\frac{\tau_N}{\delta\mathfrak S(N)}+\sigma_N+\frac1L
+\frac{L}{\delta\mathfrak S(N)}(y^{-1}+N^{-1/2}+N^{-1})
+\left|\frac{Z_N}{\delta\mathfrak S(N)}-1\right|
+\left|\frac{\Pi_NL}N-\frac{11}{27}\right|.
\]
该升级不需要给 \(H_N\) 添加平滑性，也不把真实粗糙符号变成独立随机量。

## 3. 最小素因子的原权尺度

在归一化的 \(\nu_N^0\) 下，对每个固定 \(c>0\)，(24.R5)–(24.R7) 给
\[
\boxed{\Pr_{\nu_N^0/\nu_N^0(1)}\left(P^-(m)>e^{c/\delta}\right)
\longrightarrow \exp\{-I(c)\}.}\tag{24.R9}
\]
证明只需在产品律下将 \(\ell\le e^{c/\delta}\) 的坐标全置零：其概率为 \(\prod(1+a_\ell)^{-1}\)。固定 c 时这个阈值最终小于 y。

更一般地，若 \(2\le Z\le y\) 且 \(\delta\log Z\to0\)，则
\[
\boxed{\nu_N^0\{P^-(m)\le Z\}
\ll\delta\log Z+\delta(1+\log L)+\varepsilon_N=o(1).}\tag{24.R10}
\]
由于原 \(w_N\kappa_N\le1\)，同一坏集在原选择正质量中也为 o(1)。这是正质量的结论，不给 \(\mu(m)\) 的符号相消。

## 4. 新读原稿的具体适用障碍

Lü–Wang–Wu，*On the Hardy–Littlewood–Chowla conjecture*，arXiv:2610.20242v2，2026-11-19 修订，PDF 日期 11-20，共75页。本文实际核读：Theorem 1、Remarks 1–3、§2.3、Proposition 4.2、(4.54)、(4.62)–(4.66)、(4.110)–(4.116)、Lemma 5.2、Proposition 5.3。未审定整篇75页证明，故不把其新主定理作为本轮无条件依赖。

### 4.1 陈述层面

Theorem 1 是 \(\sum_{p\le x}\mu(p+2)=o(\pi(x))\)。Remark 3 讨论 \(h\asymp x\) 时另需 Quasi-RH，且留待补细节。此陈述既没有覆盖反射 \(N-p\)，也没有提供本原 \(w_N\kappa_N f_\delta\) 联合权及 \(o(\delta\mathfrak S(N))\) 精度。不能从固定正平移直接替换成增长反射中心。

### 4.2 原辅助权在本源下不能重构1

原稿 (2.12)–(2.13) 使用固定 K 个互不相交素数块
\[
\mathcal P_i=(e^{L^{a_i}},e^{2L^{a_i}}]\cap\mathbb P,
\quad 1/10<a_i<1/5,
\]
及 \(W(m)=\prod_i\omega_i(m)\rho^{\omega_i(m)-1}/V_i\)，其中 \(0<\rho<1\) 固定、\(V_i=\sum_{\ell\in\mathcal P_i}1/\ell\sim\log2\)。每个 W 有统一有限上界，且 W 非零必使 m 有素因子不超过 \(e^{2L^{1/5}}\)。

由 (24.R10)，这些辅助权及其任何一致有界的平均 \(\overline W\)，在本正基测度中满足
\[
\int\overline W\,d\nu_N^0=o(1),\qquad
\boxed{\int(\overline W-1)^2d\nu_N^0=11/27+o(1).}\tag{24.R11}
\]
因为 \(\delta\log(e^{2L^{1/5}})=2tL^{-4/5}\to0\)。这否决的是将原文的辅助权重构直接搬到本权；不反驳原文在其自身源上的 Proposition 2.3。

### 4.3 扩大素数块后的现有证明费用

有质量的块必须至少进入 \(\log\ell\asymp1/\delta=L/t\) 的尺度。原文使用 \(J=\lfloor L^{.01}\rfloor\)、\(R\asymp L^{1/2}\)、包含排除截点 \(B=\lceil L^{3/4}\rceil\)，并在 (4.110)–(4.116) 中把全部所需模数控制在 \(S\le\exp(O(L^{.98}))\)。新尺度中的单个 \(\ell\ge\exp(L/t)\) 已最终超出这个原范围，不能只改 (2.12) 而保留后面的定理。

还作了一次更宽松的参数压力测试：即使把算术模数入口暂放宽到 \(\log S\ll L\)，仍沿用 (4.66) 的几何费用 \((d_0Y)^{1/(2R)}\)、固定对数幂矩节省，以及 (4.112) 后对全部列表的原统一模数费用 \(\log S\ll RK(J+1)\log P_{\max}+B\log P_{\max}\)。若仅用这些现成最坏上界来保证所需的对数节省与模数范围，该账本施加的充分控制条件是
\[
R\gg\frac{K(J+1)L}{t\log L},\qquad RK(J+1)\ll t.
\]
两项合并要求 \(K^2(J+1)^2L\ll t^2\log L\)，但右侧 \(\asymp(\log L)^3\)，不可能在 \(L\to\infty\) 成立。

这只是**现有固定对数幂迹矩转换与最坏列表费用组合无法同时满足上述控制条件**。这些条件不是实际算术量必须达到的下界；它们的冲突也不是任何高矩法均不可能的定理。使用更强的实际方向估计、先利用列表重用结构、不同算术计数或更强矩节省，都可能改变这套费用，须另证。也不能把一般大模数入口本身当成已经证明。

## 5. 在真实原权中可用的新尺度辅助权

上述失败后继续改造，而非仅记录障碍。固定正整数 K。令
\[
M_N=\lfloor\log_2 v\rfloor,\qquad b_N=\lfloor M_N/K\rfloor\to\infty.
\]
对 \(0\le i<Kb_N\) 取互不相交的素数块
\[
\mathcal B_{i,N}=\{\ell\nmid N:\ e^{2^i/\delta}<\ell\le e^{2^{i+1}/\delta}\}.
\tag{24.R12}
\]
全部素数均在 \((e^{1/\delta},y]\)。记 \(\omega_i(m)=\sum_{\ell\in\mathcal B_i}1_{\ell\mid m}\)。在产品律 \(\mathbb Q_N\) 下，
\[
\lambda_i=\sum_{\ell\in\mathcal B_i}q_\ell
=I(2^{i+1})-I(2^i)+o(1)
\]
一致成立，因 (24.R5) 的全局误差不依赖 i。对 N 充分大可统一取
\[
\lambda_*:=\tfrac12(1-e^{-1})\log2\le\lambda_i\le1.
\]

取 \(g(k)=k2^{1-k}\)（\(g(0)=0\)），则 \(0\le g\le1\)。定义可直接由已知局部核算出的常数
\[
m_i=\mathbb E_{\mathbb Q_N}g(\omega_i)
=\prod_{\ell\in\mathcal B_i}(1-q_\ell/2)
\sum_{\ell\in\mathcal B_i}\frac{q_\ell}{1-q_\ell/2}.
\tag{24.R13}
\]
由 \(\log(1-q/2)\ge-q\)（\(0\le q\le1\)），有
\(m_i\ge e^{-1}\lambda_*=:m_*>0\)。这些常数未使用 \(\mu(m)\) 或原素数对数量校准。

把相邻 K 块编成第 j 组，置
\[
W_{j,N}(m)=\prod_{i=(j-1)K}^{jK-1}\frac{g(\omega_i(m))}{m_i},\quad
\overline W_N=\frac1{b_N}\sum_{j=1}^{b_N}W_{j,N}.
\tag{24.R14}
\]
在 \(\mathbb Q_N\) 下，不同组严格独立，\(\mathbb E W_j=1\)，且 \(0\le W_j\le m_*^{-K}=:C_K\)。因此
\[
\mathbb E_{\mathbb Q_N}(\overline W_N-1)^2\le(C_K-1)/b_N.
\]
这是已知产品核的独立性；没有断言实际素数样本独立。应用已经证明的实际分布比较 (24.R7)，给出
\[
\boxed{\int(\overline W_N-1)^2d\nu_N^0
\ll_K b_N^{-1}+\varepsilon_N.}\tag{24.R15}
\]

**定理 24.R2（原有符号和的合法辅助权重构）。** 对冻结的原 \(w_N,\kappa_N\)，
\[
\boxed{\begin{aligned}
\mathcal E_N={}&-\frac1{b_N}\sum_{j=1}^{b_N}
\int w_N(N-m)\kappa_N(m)\mu(m)W_{j,N}(m)\,d\nu_N^0(m)\\
&+O_K(b_N^{-1/2}+\varepsilon_N^{1/2})
+O(\delta)+O\left(\frac{DL^2}{tN\mathfrak S(N)}\right).
\end{aligned}}\tag{24.R16}
\]
证明是 (24.R15)、\(|w_N\kappa_N\mu|\le1\) 和 Cauchy–Schwarz。它对原选择权统一成立，重构误差确实趋零。代价是 \(b_N\) 增长极慢；本文不声称给出实用数值阈值。

### 5.1 精确的选定因子展开

在平方自由原源上，第 j 组每块选一个 \(\ell_i\mid m\)，写 \(a=\prod_i\ell_i\)、\(b=m/a\)。则
\[
\boxed{\mu(m)f_\delta(m)W_{j,N}(m)
=\frac{(-1)^K}{\prod_i m_i}
\sum_{\substack{\ell_i\in\mathcal B_i,\ \ell_i\mid m\\a=\prod_i\ell_i}}
f_\delta(a)\mu(b)f_\delta(b)\,2^{-\sum_i\omega_i(b)}.}\tag{24.R17}
\]
每个实际选择恰删去每块一个因子，所以幂次无误；块互不相交，\(\mu(a)=(-1)^K\)、\((a,b)=1\)。并且
\[
N^{K/t}<a\le y^K=N^{4K\log t/t}=N^{o(1)}.
\]
原被选的 q 仍满足 \(q\ge (8/27)N^{1/3}>y\)，故 q 一定位于 b 中，不能把 \(\kappa_N(ab)\) 去掉。这给出了可供 Type I/II 尝试的真实因子结构；(24.R17) 本身没有产生相消。

## 6. 停止信号与唯一优先的新输入

| 路径 | 本轮实际结果 | 停止信号 |
|---|---|---|
| 未加权小因子律 → 原正权 | (24.R7) 及实际质量 \(11/27+o(1)\) | 不能据此说带符号条件均值独立 |
| 现成较小素因子辅助权 | 原 L² 重构误差趋 \(11/27\)，见 (24.R11) | 此原样移植已明确失败 |
| 新尺度辅助权 | (24.R15)–(24.R17) 保留原联合权且误差 o(1) | 有符号的分组 Type II 尚未估计 |
| 原高矩方法直接扩大素数块 | 核出 (4.66) 与模数费用的冲突 | 需新的实际方向转换或新的算术模数估计，不能只改参数 |
| Boolean 噪声平滑 | 只是候选的条件均值正则性输入 | R9 已讨论此类产品谱；本轮未获得实际条件均值的噪声稳定性，不重复登记为成果 |

**最高价值下一步。** 在 (24.R17) 的真实选定 K 素因子卷积中，控制反射中心 N、原 \(\kappa_N(ab)\)、原中央权以及 \(\mu(b)f_\delta(b)2^{-\sum_i\omega_i(b)}\) 的带符号双线性误差。所需的是小于 \(\delta N\mathfrak S(N)\) 的总误差，并且在 \(\delta\log\ell\in[1,4\log t]\) 上统一。仅证明这句话等价于原目标没有增益；应具体攻克可独立核查的迹矩到实际方向的转换，或同模数范围中的反射 determinant 误差。当前现成论文没有供应它。

## 7. 来源、去重和证明证据

- Gorodetsky，*A Kubilius model for sieve-theoretic sequences*，https://arxiv.org/pdf/2608.14190 。使用的是 R23 已独立核算的增长中心推论；本轮定理 24.R1 继续支付罕见正权归一化、粗糙部分平方因子和原互素条件。
- Lü–Wang–Wu，https://arxiv.org/pdf/2610.20242v2 。本轮阅读范围详见 §4；只将正文中的方法与范围用于迁移审查，没有接受未审完整证明作本轮输入。
- O'Donnell，*Analysis of Boolean Functions*，作者全文 https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf ，Definitions 8.26–8.27、Proposition 8.28 的产品噪声机制已查；实际条件均值的正则性仍缺，不另计新的符号相消结果。
- Aquila，*Conditional results at N-p*，https://hexagonmath.org/pdf/2611.00959v1 。再次核对其反射估计为显式假设，R1 已读，未重复计入成果。
- OpenAI 数学仓库本轮刷新仍为提交 231fff3d84657fd4e36282e32c099d048bbe6b68。Family 011 与 R9 同稿；新增检索的是引用它的上述 LWW 修订稿及其对本权的适用性。

本稿所有有限乘积恒等式有直接证明。配套脚本只复核有限代数、概率归一化、块方差及 (24.R17)，不检验无限渐近分布或哥德巴赫结论。未消费 ABC、GRH 或其他未核准猜想。
