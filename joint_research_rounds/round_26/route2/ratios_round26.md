# Round 26 · Ratios：增长选因子数、停止时刻与可控的小因子符号

日期：2026-12-08，Asia/Shanghai。直接续接 Round 25；本稿不修改 Round 25。

**结论。** 本轮证明了新的统一准入：可取 \(K_N\asymp\lambda_N\asymp\log C_N\)，仍以 \(N^{o(1)}\) 大小的真实选定因子重构原权；重构误差可直接用 \(L^1\) 降到支撑尾概率的一次方。随机选因子与 Beta 核能精确实现为标记过程的第 \(K_N\) 个到达时刻。由此不仅得到增长形状参数的 Gamma 总变差逼近，还得到一个允许已选因子测试的**实际剩余小因子 Möbius 符号估计**。但原 \(\kappa_N(ab)\mu(B_y(ab))\) 的联合相关仍未控制；本轮没有证明原 Ratios 误差趋零，更没有完成强哥德巴赫。

本轮不重计 R25 的最小方差最优性或固定 \(K\) Gamma 弱极限。E25 已付价格 \(0.00000401\)、剩余目标 \(0.000191335\) 原样冻结；后者仍是目标。

## 1. 输入、误差与实际概率测度

沿用 R24–R25 的
\[
 L=\log N,\quad t=16\log L,\quad\delta=t/L,\quad
 v=4\log t,\quad y=e^{v/\delta},\quad h=11/27.
\]
真实正基测度为
\[
 d\nu_N^0(m)=
 \frac{\log(N-m)f_\delta(m)}{\delta N\mathfrak S(N)}
 1_{\{N-m\in[8N/27,19N/27]\cap\mathbb P,\,
            \mu^2(m)=1,\,(m,N)=1\}}.
\]
它没有吸收或删除原选择权 \(w_N,\kappa_N\)。沿用的统一输入是
\[
 \sup_{|F|\le1}
 \left|\int F(A_y(m))\,d\nu_N^0(m)
       -h\,\mathbb E_{\mathbb Q_N}F\right|
 \ll\varepsilon_N,\qquad \varepsilon_N\to0.             \tag{26.R1}
\]
这里允许 \(F=F_N\) 任意依赖 \(N\)，故已经是整个小因子向量的比较；不是逐个固定测试的弱收敛。

设 \(h_N=\nu_N^0(1)=h+O(\varepsilon_N)\)，
\[
 \mathbb P_N^0=\nu_N^0/h_N,\qquad
 e_N=d_{\rm TV}\bigl(\mathcal L_{\mathbb P_N^0}(A_y),
                           \mathbb Q_N\bigr)=O(\varepsilon_N).
 \tag{26.R2}
\]
本文 \(d_{\rm TV}=\sup_E|P(E)-Q(E)|\)，因此模长至多1的测试误差至多 \(2d_{\rm TV}\)。归一化 (26.R2) 合法，因为 \(h>0\) 固定。

取任意确定性序列 \(C_N\to\infty,\ 1<C_N\le v\)，并沿用
\[
 \mathcal P_C=\{\ell\nmid N:\ e^{1/\delta}<\ell\le e^{C_N/\delta}\},
 \quad X_\ell=1_{\ell\mid m},\quad n=\Omega_C=\sum_{\ell\in\mathcal P_C}X_\ell .
\]
所有 \(\ell\) 均指素数。产品律下 \(X_\ell\) 独立 Bernoulli，参数
\[
 q_\ell=\frac{a_\ell}{1+a_\ell},\quad
 a_\ell=\frac{\ell-1}{\ell(\ell-2)}(1-\ell^{-\delta}),\quad
 \lambda=\lambda_N=\sum_{\ell\in\mathcal P_C}q_\ell.
\]
R25 已有一致式
\[
 \lambda=I(C_N)-I(1)+o(1)\sim\log C_N,\qquad
 a_N^{(2)}:=\sum_{\ell\in\mathcal P_C}q_\ell^2=O(\delta^2).
 \tag{26.R3}
\]
以下 \(K=K_N\) 仅由 \(N,C_N,\{q_\ell\}\) 确定，**不由原符号或 \(\kappa_N\) 校准**。

## 2. 增长 \(K\) 的准入与 \(L^1\) 重构

写
\[
 E_K=\{n\ge K\},\quad p_Q=\mathbb Q_N(E_K),\quad r_Q=1-p_Q,
 \quad W_K=\frac{1_{E_K}}{p_Q}.
\]
此处沿用 R25 的同一辅助权，但不再假设 \(K\) 固定。

**命题 26.R1。** 只要 \(r_Q\to0\)，对任意原有界被积函数 \(J_N(m)\)，\(|J_N|\le1\)，一致有
\[
 \int |W_K-1|\,d\nu_N^0=2h r_Q+O(\varepsilon_N),
 \qquad
 \left|\int J_N(W_K-1)\,d\nu_N^0\right|
 \le2h r_Q+O(\varepsilon_N).                          \tag{26.R4}
\]
常数不依赖增长的 \(K,C_N\)。

**证明。** 最终 \(p_Q\ge1/2\)，于是 \(0\le |W_K-1|\le1\)。产品律下
\[
 \mathbb E_Q|W_K-1|
 =p_Q(r_Q/p_Q)+r_Q=2r_Q.
\]
直接使用 (26.R1)，再用 \(|J_N|\le1\) 即得。此处不必经过 Cauchy–Schwarz；R25 使用的平方根损失可以避免。证毕。

例如固定 \(0<\theta<1\)，取
\[
 K_N=\lfloor\theta\lambda_N\rfloor\ge1,\qquad
 J(\theta)=1-\theta+\theta\log\theta>0.
\]
Bernoulli 指数矩满足
\[
 \mathbb E_Qe^{-u n}
 =\prod_\ell[1+q_\ell(e^{-u}-1)]
 \le\exp\{\lambda(e^{-u}-1)\}.
\]
以 \(u=-\log\theta\) 使用 Markov 不等式，得到
\[
 r_Q\le\Pr_Q(n\le\theta\lambda)
 \le e^{-\lambda J(\theta)}=C_N^{-J(\theta)+o(1)}.       \tag{26.R5}
\]
同一界适用于 \(\operatorname{Poi}(\lambda)\) 的相同下尾。本结论也对全部 \(1\le K\le\theta\lambda\) 一致成立。

原需要估计的符号仍为 \(J_N=w_N(N-m)\kappa_N(m)\mu(m)\)。因此
\[
\begin{aligned}
 \mathcal E_N={}&-\int
 w_N(N-m)\kappa_N(m)\mu(m)W_K(m)\,d\nu_N^0(m)\\
 &+O\!\left(e^{-\lambda J(\theta)}+\varepsilon_N\right)
 +O(\delta)+O\!\left(\frac{DL^2}{tN\mathfrak S(N)}\right).
\end{aligned}                                                    \tag{26.R6}
\]
这一步完整保留了原 \(\kappa_N\)，并且比沿用 \(L^2\) 后取平方根的重构更强。

**更宽的可准入范围。** 仅用 \(\operatorname{Var}_Q n\le\lambda\)，
\[
 1\le K\le\lambda-b_N\sqrt\lambda,\quad b_N\to\infty
 \quad\Longrightarrow\quad r_Q\le b_N^{-2}\to0.          \tag{26.R7}
\]
所以增长 \(K\) 不只限于固定比例。但接近或超过均值时不能默认 \(r_Q\to0\)，更不能默认条件化费用有界；下文的固定内点结论专门使用 \(K/\lambda\to\theta\in(0,1)\)。

## 3. 真因子展开仍精确，选定乘积仍足够小

对实际平方自由 \(m\)，从其 \(n\) 个活跃素因子中选任意 \(K\) 个，乘积记作 \(a\)，\(b=m/a\)。R25 的逐整数身份不需要固定 \(K\)：
\[
 \mu(m)f_\delta(m)W_K(m)
 =\frac{(-1)^K}{p_Q}
 \sum_{\substack{a\mid m,\ a=\ell_1\cdots\ell_K\\
                  \ell_i\in\mathcal P_C,\ \ell_i\ {\rm distinct}}}
 \frac{f_\delta(a)\mu(b)f_\delta(b)}
      {\binom{K+\Omega_C(b)}K},                         \tag{26.R8}
\]
\[
 \binom{K+r}K^{-1}
 =K\int_0^1s^r(1-s)^{K-1}\,ds.                         \tag{26.R9}
\]
当 \(n<K\) 时双方为零。任何增长 \(K\) 都没有额外阶乘费用，因为每个 \(m\) 的全部选择及 Beta 核恰好归一化。

取 \(K\le\theta\lambda\) 时
\[
 N^{K/t}<a\le N^{KC_N/t},\qquad
 \frac{KC_N}{t}
 =O\!\left(\frac{\log t\log\log t}{t}\right)=o(1).       \tag{26.R10}
\]
所以 \(a\le N^{o(1)}\) 一致成立。原 \(\kappa_N\) 标记的素因子 \(q\) 满足
\[
 q\ge\frac{8N}{27D}\ge\frac8{27}N^{1/3}>y
\]
（沿用 \(D\le N^{2/3}\)），故它不可能被选进 \(a\)，始终留在 \(b\)。这些事实没有把 \(\kappa_N(ab)\) 分离成关于 \(a,b\) 的乘积。

## 4. 从 Beta 核到停止的带标签 Poisson 过程

本节给出对增长 \(K\) 有效的全过程总变差界，而不只证明计数的弱极限。

### 4.1 标记实现及实际归一化

给每一个活跃真素因子独立附上 \((0,1)\) 均匀标记。若 \(n\ge K\)，取标记最小的 \(K\) 个因子；第 \(K\) 小标记记为 \(T\)，令
\[
 s=1-T,\qquad Z=\lambda T,\qquad R=n-K.
\]
给定活跃因子集合，选出的 \(K\) 元子集均匀分布，且与有序标记值独立。\(T\) 的密度是
\[
 K\binom nK T^{K-1}(1-T)^{n-K}.
\]
这就是 (26.R9) 合并全部选择后的核，因此标记实验**精确实现**原因子展开，没有另造辅助源。

在实际源上应使用的条件概率是
\[
 \mathbb P_N^*=\mathbb P_N^0(\,\cdot\mid E_K)
 =\frac{W_K\,d\nu_N^0}{\int W_K\,d\nu_N^0},
 \qquad M_N:=\int W_K\,d\nu_N^0
 =h+O(\varepsilon_N/p_Q).                              \tag{26.R11}
\]
在固定比例准入范围内 \(M_N=h+O(\varepsilon_N)\)。人工标记是独立条件核；它不改变这个实际 \(m\) 的分布。

### 4.2 逐坐标 Poisson 化，保持全部其余小因子

一个 Bernoulli\((q)\) 与一个 Poisson\((q)\) 的总变差恰为
\[
 q(1-e^{-q})\le q^2.
\]
因为在整数1处 Bernoulli 的质量比 Poisson 多 \(q(1-e^{-q})\)，其余位置均相反。独立耦合每个活跃坐标得到整个向量的界 \(a_N^{(2)}\)。

保留全部非活跃小素数坐标为原产品律，只把活跃坐标换成独立 Poisson\((q_\ell)\)，再对每个点独立标记。这得到 \([0,1]\) 上速率 \(\lambda\) 的 Poisson 过程，每个点带素数标签，标签概率为 \(q_\ell/\lambda\)。允许同一标签重复是比较模型的定义；其与实际0–1向量的差异已经计入 \(a_N^{(2)}\)。

归一化实际源的整个小因子向量距离此模型至多
\[
 d_N:=e_N+a_N^{(2)}=O(\varepsilon_N+\delta^2).            \tag{26.R12}
\]
共同附加独立标记或取可测函数都不增加总变差。

设 \(p_P=\Pr\{\operatorname{Poi}(\lambda)\ge K\}\)。对共同条件事件 \(E_K\)，若实际条件事件概率非零，则
\[
 d_{\rm TV}(P(\cdot\mid E_K),Q(\cdot\mid E_K))
 \le 2\,d_{\rm TV}(P,Q)/Q(E_K).
\]
这由对 \(B\subset E_K\) 展开 \(P(B)/P(E_K)-Q(B)/Q(E_K)\) 直接得到。于是实际条件标记过程与 Poisson 条件标记过程的距离至多
\[
 \boxed{\ \Delta_N\le 2d_N/p_P.\ }                     \tag{26.R13}
\]
在 \(K\le\theta\lambda\) 下，\(p_P\ge1-e^{-\lambda J(\theta)}\to1\)，故
\(\Delta_N=O(\varepsilon_N+\delta^2)\)，**没有依赖 \(K\) 或标签数量的额外放大**。这正是 \(K_N,C_N\) 同时增长时所需的统一性。
这里的过程只包括小素因子坐标及人工标记；比较没有包含 \(B_y(m)\)、反射素数或原 \(\kappa_N(m)\)。

### 4.3 精确截断 Gamma 律及残余 Poisson 律

在比较过程里，第 \(K\) 个到达时间满足
\[
 Z=\lambda T\ \sim\
 \operatorname{Gamma}(K,1)\mid\{Z\le\lambda\},           \tag{26.R14}
\]
其中 \(\Pr(\operatorname{Gamma}(K,1)\le\lambda)=p_P\)。给定截至第 \(K\) 次到达的全部标签、标记和非活跃小素数坐标，余下活跃点是独立未来，特别地
\[
 R\mid\mathscr G_K\sim\operatorname{Poi}(\lambda-Z).
 \tag{26.R15}
\]
这里 \(\mathscr G_K\) 正是上述已经揭示的信息。

可不依赖抽象停止时刻定理直接核验：\(Z\in dz,\ R=r\) 的条件联合密度是
\[
 \frac1{p_P}
 \frac{z^{K-1}e^{-z}}{(K-1)!}
 \frac{e^{-(\lambda-z)}(\lambda-z)^r}{r!}\,dz,
 \quad0<z<\lambda,\quad r\ge0.                         \tag{26.R16}
\]
先按 \(n=K+r\) 取 Poisson 质量，再乘 Beta 密度和变量替换的 Jacobian，即得该式；先前标签的密度与未来独立。公式对每一个正整数 \(K\) 精确成立。

因此，(26.R14) 与实际正混合之间的总变差不超过 (26.R13)。这不是把固定 \(K\) 的极限交换成增长 \(K\)。

## 5. 主体参数移入固定内点

取 \(K=\lfloor\theta\lambda\rfloor,\ 0<\theta<1\)。未截断 Gamma 变量的均值、方差分别为 \(K,K\)，故对任意 \(\eta>0\)，
\[
 \Pr_{\mathbb P_N^*}
 \left(\left|s-\left(1-\frac K\lambda\right)\right|>\eta\right)
 \le\frac{K}{p_P\lambda^2\eta^2}+\Delta_N.              \tag{26.R17}
\]
从而
\[
 s\longrightarrow1-\theta
\]
在真实条件正混合下依概率成立。还可取
\[
 \mathcal J_N=
 \left\{s:\left|s-\left(1-\frac K\lambda\right)\right|
                         \le\lambda^{-1/4}\right\},
\]
其外正质量为
\[
 O(\lambda^{-1/2}+\varepsilon_N+\delta^2)=o(1).          \tag{26.R18}
\]
原 \(|w_N\kappa_N\mu|\le1\)，故同一尾预算适用于原带符号混合。

**参数交换的实际含义：**固定 \(K\) 导致 R25 的近1移动窗；允许 \(K\sim\theta\lambda\) 后，主体到达固定内点 \(1-\theta\)。后续数论估计必须在实际所选参数序列上证明误差趋零：这既可由显式统一界实现，也可在源和参数均匹配时由 §8.1 的合法对角化实现。只写一个固定 \(K\) 的界而不核对其适用范围或所选增长序列，仍不足以完成转移。

## 6. 一个真正传到实际源的小因子符号估计

记
\[
 A_{\rm out}(m)=\prod_{\substack{\ell\le y,\ \ell\notin\mathcal P_C\\\ell\mid m}}\ell,
 \qquad B_y(m)=m/A_y(m).
\]
选定 \(a\) 后，
\[
 \mu(b_{\le y})=\mu(A_y(m)/a)=(-1)^R\mu(A_{\rm out}).
\]
在 \(\mathscr G_K\) 中，\(A_{\rm out}\)、选定素因子及其标记已经揭示；未选活跃因子和 \(B_y\) 没有揭示。

**定理 26.R2。** 对每个随 \(N\) 变化的 \(\mathscr G_K\)-可测测试 \(|F_N|\le1\)，在实际条件标记源上一致有
\[
 \left|\mathbb E_{\mathbb P_N^*}
             [\mu(b_{\le y})F_N]\right|
 \le D(\lambda,K)+2\Delta_N
 \le\frac{\Pr(\operatorname{Poi}(\lambda)<K)}{p_P}
                              +2\Delta_N.             \tag{26.R19}
\]
特别地，当 \(K\le\theta\lambda\) 时，上式为
\[
 O\!\left(e^{-\lambda J(\theta)}
                     +\varepsilon_N+\delta^2\right)=o(1).
 \tag{26.R20}
\]
测试可以任意依赖被选出的真因子 \(a\) 和非活跃小因子；没有要求它只依赖计数或参数 \(s\)。

**证明。** 在 Poisson 比较过程中，由 (26.R15)，
\[
 \mathbb E[(-1)^R\mid\mathscr G_K]
 =e^{-2(\lambda-Z)}.
\]
\(\mu(A_{\rm out})F_N\) 是过去可测、模长至多1的测试，故其带符号期望的绝对值至多
\[
\begin{aligned}
 D(\lambda,K)
 &=\mathbb E[e^{-2(\lambda-Z)}\mid Z\le\lambda]\\
 &=\frac{e^{-2\lambda}}{p_P(K-1)!}
       \int_0^\lambda z^{K-1}e^z\,dz\\
 &\le\frac{e^{-\lambda}\lambda^{K-1}}{p_P(K-1)!}
 =\frac{\Pr(\operatorname{Poi}(\lambda)=K-1)}{p_P}.
\end{aligned}
\]
比较模型中的测试必须作**过去可测的延拓**：若已经揭示的前 \(K\) 个标签发生重复，就置 \(F_N=0\)；在过去标签互异时仍用原过去函数的值，不能依据未来是否出现重复而改变它。尾符号定义为未来点数奇偶，非活跃小因子保持原0–1产品律。这样延拓仍为 \(\mathscr G_K\)-可测且模长不超过1；实际0–1状态上与真实 Möbius 小因子符号完全相同。最后用 (26.R13) 的有界测试比较，得到 (26.R19)。证毕。

这是实际源上的带符号中间命题，但它只处理 \(b_{\le y}\)。它没有把 \(\mu(b)\) 换成这个小因子符号。

## 7. 把原 \(\kappa_N\) 放回：停止时刻为何尚未解开粗糙符号

在同一个实际条件实验中定义
\[
 U_N(m)=w_N(N-m)\kappa_N(m)\mu(B_y(m)),\qquad |U_N|\le1.
\]
原主体精确为
\[
 \int w_N(N-m)\kappa_N(m)\mu(m)W_K\,d\nu_N^0
 =(-1)^K M_N\,
    \mathbb E_{\mathbb P_N^*}[\mu(b_{\le y})U_N].        \tag{26.R21}
\]
这里原 \(\kappa_N\) 完整保留。但 \(U_N\) 依赖实际粗糙余因子、反射素数与原切口，**没有证据表明它是 \(\mathscr G_K\)-可测，或与未揭示活跃奇偶条件独立**。因此不能把它当成定理 26.R2 的合法测试。

### 7.1 条件期望尝试与准确缺口

设 \(A=(-1)^R\)，\(G_N=\mathbb E[U_N\mid\mathscr G_K]\)。因为 \(|G_N|\le1\)，已经证明的项满足
\[
 \left|\mathbb E[A\mu(A_{\rm out})G_N]\right|
 \le D(\lambda,K)+2\Delta_N.
\]
剩余项是
\[
 \mathbb E\!\left[\mu(A_{\rm out})
       \operatorname{Cov}(A,U_N\mid\mathscr G_K)\right].
 \tag{26.R22}
\]
本轮没有给 (26.R22) 的 \(o(1)\) 估计。它展示了条件期望法确实处理掉的项及仍需独立算术输入的项；**不能把该协方差重命名后视为已证**。

一个足够但尚未供应的真实源条件是
\[
 \mathbb E_{\mathbb P_N^*}
   |\operatorname{Cov}(A,U_N\mid\mathscr G_K)|=o(1).
 \tag{26.R23}
\]
也可直接在 (26.R18) 的 \(s\) 窗上，对保留 \(\kappa_N(ab)\mu(b)\) 的原因子积分证明可积的 \(o(1)\) 归一化估计。两者都是待证明输入，不是本稿结果。

### 7.2 对随机化与鞅的精确停止信号

固定实际 \(m\) 后，无论如何选 \(K\) 个活跃因子，
\[
 (-1)^K\mu(b)=\mu(m).
\]
原 \(\kappa_N(ab)=\kappa_N(m)\)、\(w_N(N-ab)=w_N(N-m)\) 也不变。因此人工选因子和 Beta 标记在给定 \(m\) 后没有随机化原纠正符号。条件于 \(m\) 的符号方差为零；不能据此制造均值零的鞅差。

同样，每个 \(m\) 的绝对核满足
\[
 \binom nK K\int_0^1s^{n-K}(1-s)^{K-1}\,ds=1.
 \tag{26.R24}
\]
固定 \(s<1\) 的阻尼被选择数和 Beta 归一化精确补偿。只有先对不同实际整数建立带符号算术估计，才能产生净相消。

### 7.3 Chen–Stein 一般定理不能无费用地保留粗糙符号

实际检索并读取 Arratia–Goldstein–Gordon (1989) 的过程版本 Theorem 2。其依赖控制含外部条件漂移 \(b_3\)，并非只给边际、方差即可保留任意附加符号。[S2]

以下精确反模型说明缺失的输入：保持全部活跃 \(X_\ell\) 为原独立 Bernoulli 产品律，附加一个“粗糙符号”变量
\[
 V=(-1)^{\sum X_\ell}.
\]
给定其余全部 \(X_j\) 与 \(V\)，单个 \(X_\ell\) 被完全确定。因此相应条件漂移为
\[
 \mathbb E\left|
 \mathbb E[X_\ell-q_\ell\mid(X_j)_{j\ne\ell},V]\right|
 =2q_\ell(1-q_\ell),
\]
求和得到 \(2\lambda-2a_N^{(2)}\)，不是 \(o(1)\)。同时
\[
 (-1)^{\sum X_\ell}V=1
\]
恒等成立。所有小因子产品律、Beta 和 Gamma 正质量结论均保持，但全符号完全不相消。若还保留非活跃小因子，可令附加符号等于 \(\mu(A_{\rm out})(-1)^{\sum X_\ell}\)，结论相同。

这只是**既有正分布输入不足以推出全符号估计的逻辑反模型**，不声称是真实反射素数序列，更不是哥德巴赫反例。它明确说明：若尝试用 Chen–Stein 的条件依赖形式把粗糙符号一起保留，必须新估计相关条件漂移，不能从已经证明的正产品律免费得到。

## 8. 现成数论输入的量词核对

本轮重新读取 Lü–Wang–Wu, arXiv:2610.20242v2 的 §2.3、Propositions 4.2/4.6 及其 \(K\) 的选择。其文字是先由所需对数节省选定 \(K\)，再令规模增长，后续界中有依赖 \(K\) 的常数和固定指数。[S3]

因此它没有直接给本稿的 \(K_N\sim\theta\log C_N\) 一致估计；其原素因子尺度、固定正平移与本稿反射中心/原选择权的差异仍沿用 R24 审计。这里只核对相关入口，**未验证该稿完整证明，也未把它的主定理作为本轮依赖**。增长 \(K\) 的常数问题本身不是绝对障碍，下面保留合法对角化的入口。

### 8.1 固定参数定理若匹配原源，可以缓慢对角化

假如将来独立证明：对每个固定正整数 \(K\) 和固定 \(C>1\)，本稿保留原 \(\kappa_N\)、反射中心及全部实际条件的带符号混合趋零；或给出足以推出该混合趋零的 \(s\) 一致估计。那么不必另有显式的 \(K\) 一致常数，也能选择一个合法的极慢增长序列。

具体取 \(K_j=j,\ C_j=\exp(j/\theta)\)，并写
\[
 \Lambda(C)=I(C)-I(1),\qquad K_j/\Lambda(C_j)\to\theta.
\]
对每个固定 \(j\)，选择足够大的 \(N_j\)，使所有 \(N\ge N_j\) 同时满足：\(C_j\le v_N\)，\(|\lambda_N(C_j)-\Lambda(C_j)|\le1/j\)，\(\varepsilon_N+\delta_N^2\le1/j\)，以及该固定 \((K_j,C_j)\) 原带符号混合的绝对值不超过 \(1/j\)。可将 \(N_j\) 依次增大，令其严格增长并趋于无穷。

在 \(N_j\le N<N_{j+1}\) 上设 \(K_N=K_j,C_N=C_j\)。于是 \(K_N/\lambda_N\to\theta\)，正混合仍集中在 \(s=1-\theta\)，支撑尾与 \(L^1\) 重构误差趋零；假定的原带符号混合也趋零。所有阈值只依赖当次固定参数，故没有交换未经证明的两重极限。对角化本身不提供显式规模阈值。

该入口的关键前提是**针对本原源的固定参数定理已经存在**，不是“任意固定 \(K\) 都可在不同源中证明某件事”。目前没有供应此前提；固定参数下原素因子尺度、反射中心和 \(\kappa_N\) 的失配不会被对角化修复。

下一步的真实需求已经变得更具体：在选定的增长 \(K_N\)、\(a\le N^{o(1)}\)、\(s\in\mathcal J_N\) 的同时，保留原 \(\kappa_N(ab)\)、反射素数及 \(\mu(B_y(ab))\)，供应 (26.R22) 或等价实际因子和的独立算术估计。该序列可由统一界或上面的固定参数对角化取得。只在平均 \(N\) 上成立的结果、或去掉 \(\kappa_N\) 的产品计算，不能替代此输入。

## 9. 本轮停止信号

| 推进尝试 | 本轮可准入结果 | 停止信号或下一门槛 |
|---|---|---|
| 增长选因子数 | \(K\le\theta\lambda\) 及更宽的 (26.R7)，误差常数统一 | 超过该范围必须另证 \(p_Q\to1\)，不能默认条件化无费用 |
| 原有界权的重构 | \(L^1\) 误差 \(O(r_Q+\varepsilon_N)\) | 这不是原符号和的相消 |
| Gamma 参数窗 | 全过程 TV 界，\(s\to1-\theta\) | 需由统一界或匹配原源的固定参数对角化覆盖所选增长序列 |
| 随机选因子/停止时刻 | 任意过去可测测试下的实际小因子符号界 (26.R19) | 原 \(\kappa_N\mu(B_y)\) 不已知过去可测 |
| 条件期望、鞅 | 显式分离可控项和 (26.R22) | 不能假设条件协方差为零 |
| Chen–Stein 保留粗糙符号 | 给出相关条件漂移的精确反模型 | 需要真实序列上的新 \(b_3\) 型输入 |
| 强哥德巴赫闭合 | 未完成 | 本轮没有供应最后的原带符号估计 |

## 10. 来源、文件与有限证书

### 实际读取的本地输入

1. research_work/route2/ratios_round25.md，SHA-256：
   58f7cdfb073088b62fe173138769e821ffbcfe4d2fba5f34b4cc8f24d582c5d7。
2. research_work/route3/review_ratios_round25.md。
3. research_work/inputs/round24_bundle/research_round24/ratios_round24.md，
   尤其 (24.R3)–(24.R8)、原 \(\kappa_N\) 与 §4。
4. 同轮 review_quaternion_ratios_round24.md 的 Ratios 审查。

### 原始文献及使用边界

- **[S1]** Lucien Le Cam, *An approximation theorem for the Poisson binomial distribution*, Pacific J. Math. 10 (1960), 1181–1197. [原文 PDF](https://msp.org/pjm/1960/10-4/pjm-v10-n4-p11-p.pdf)。检索/读取 ref：turn440402126view0、turn187344616view0。用作 Poisson 近似的原始来源；本稿所需的逐坐标界已自证，并明确了 TV 的因子2约定。
- **[S2]** R. Arratia, L. Goldstein, L. Gordon, *Two Moments Suffice for Poisson Approximations: The Chen–Stein Method*, Ann. Probab. 17 (1989), 9–25. [作者站原文 PDF](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/AGG-1.pdf)，DOI 10.1214/aop/1176991491。ref：turn330531167view0；实际核读 §2，Theorems 1–3 及 \(b_3\) 定义。其过程比较需要依赖控制；没有给本题粗糙符号的控制。
- **[S3]** Lü–Wang–Wu, *On the Hardy–Littlewood–Chowla Conjecture*, [arXiv:2610.20242v2](https://arxiv.org/html/2610.20242v2)，2026-11-19 版。ref：turn440402126view1、turn440402126view2、turn187344616view1。本轮仅核对固定 \(K\) 与所需增长 \(K\) 的量词差异，不把该预印本当作已审定数论依赖。

所有新数学主张均由上文证明及明确沿用的 R24 输入支持，不需 RH、GRH 或 Ratios 猜想。

ratios_round26_certificate.py 用有理数和整数精确核查：支撑权 \(L^1\) 身份、增长 \(K\) 的 Beta 核矩、均匀选子集的计数、Poisson–Beta 联合密度系数、剩余奇偶的指数级数系数、逐整数纠正符号恒定，以及 Chen–Stein 条件漂移反模型。证书检查有限代数实例；统一渐近结论来自正文证明，未声称 Lean 内核核验。
