# 第一轮：固定权重及 Ratios 初始判据

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


# 文献入口和条件边界

核对版本为 Gou、Wang、Xu 的 [Landau’s problems through ratios of L-functions，arXiv 2611.18825v1](https://arxiv.org/abs/2611.18825)，2026 年 11 月 13 日提交，46 页。Hypothesis 1.1 与 Theorem 1.1 把 Dirichlet GRH 加一项对所有本原导子一致的 2/2 Ratios 假设，转化为逐个偶数的带幂次误差渐近式：

```math
\sum_{m+n=N}\Lambda(m)\Lambda(n)
=N\mathfrak S(N)+O_\varepsilon(N^{1-\omega_D+\varepsilon}).
```

其中 Ratios 假设覆盖合数导子，分子在临界线，分母实部为 1/2 加固定小位移，高度范围为对数级。本文继续缩减需要估计的投影，保留其未证性质。引用的权重、导子拼接和留数处理见 [原文第 3 节](https://arxiv.org/html/2611.18825v1)。

# 计数及局部因子

以下 N 为偶数且至少为 4，所有对均按有序对计数，自然对数记为 log。定义：

```math
R_\Lambda(N)=\sum_{m+n=N}\Lambda(m)\Lambda(n),\qquad
G(N)=\sum_{\substack{p+q=N\\p,q\ {\rm prime}}}\log p\log q.
```

奇异级数为：

```math
\mathfrak S(N)
=2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},
\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
```

局部因子来自排除模 p 的两个位置 0 和 N；当 p 整除 N 时这两个位置重合。无限乘积收敛，并有下列足够用于预算的初等界：

```math
\mathfrak S(N)\ge1,\qquad
\frac{\mathfrak S(kN)}{\mathfrak S(N)}
=\prod_{\substack{p\mid k\\p\nmid N}}\frac{p-1}{p-2}
\le 2^{\omega(k)}\le\tau(k).
```

第一式可由 C₂ 不小于从 j=2 开始的乘积 ∏(1−1/j²)=1/2 得到。第二式中的新素因子均为奇素数，每个比值至多为 2。

# 一个无条件的精确特征标恒等式

设 R_u 只保留 m 与 N 互素的项，并令 Ψχ 为截至 N−1 的 von Mangoldt 特征标和。则：

```math
\Psi_\chi=\sum_{1\le n<N}\Lambda(n)\chi(n),\qquad
R_u(N)=\frac1{\varphi(N)}
\sum_{\chi\bmod N}\chi(-1)|\Psi_\chi|^2.
```

证明：展开平方并用特征标正交性，得到 m+n 被 N 整除；由于两变量均在 1 至 N−1 之间，唯一可能的正倍数是 N。去掉 χ(−1) 则得到平方能量：

```math
\frac1{\varphi(N)}\sum_{\chi\bmod N}|\Psi_\chi|^2
=\sum_{\substack{1\le n<N\\(n,N)=1}}\Lambda(n)^2.
```

因此普通均方上界不能代替所需的带符号差。对互素项，字面上的 m=n 对角线在 N>2 时也不能满足 m+n 被 N 整除。

# 非互素项及真素数幂

非互素贡献可以精确写为：

```math
R_\Lambda(N)-R_u(N)
=\sum_{p\mid N}(\log p)^2
\#\{(a,b)\in\mathbb Z_{\ge1}^2:p^a+p^b=N\}
\le2(\log N)^2.
```

若一个变量为 p 的幂且 p 整除 N，另一个变量有非零 von Mangoldt 权重时也只能是 p 的幂。固定 p 至多有两组有序指数解：不等指数中较小者由 p 进赋值确定；相等指数对应 N=2p^a。

另一个独立的误差是去除所有真素数幂。每个不超过 √N 的素数底数贡献的 von Mangoldt 总质量至多为 log N，因而：

```math
0\le R_\Lambda(N)-G(N)\le2\sqrt N(\log N)^2.
```

因此线性量级的 RΛ 下界足以给出真素数表示；仅证明 RΛ 为正还不够。

# 两种固定有理权重

定义固定函数及相应计数：

```math
f_j(u)=(1+u)^{-j},\qquad
B_{ij}(N)=
\sum_{\substack{m,n\ge1\\N\mid m+n}}
\Lambda(m)\Lambda(n)f_i(m/N)f_j(n/N).
```

取：

```math
W(u,v)=\frac{2-u-v}{(1+u)^8(1+v)^8}
=4f_8(u)f_8(v)-f_7(u)f_8(v)-f_8(u)f_7(v),
```

并令：

```math
H_N=\sum_{\substack{m,n\ge1\\N\mid m+n}}
\Lambda(m)\Lambda(n)W(m/N,n/N)
=4B_{88}(N)-2B_{78}(N).
```

最后一个等号使用交换两变量的对称性。各级数绝对收敛。这里只需两种固定加权计数，无需遍历所有测试函数。

# 权重的单边抽取性质

在 m+n=kN 上，W 的符号由 2−k 决定。k=1 时为正，k=2 时为零，k≥3 时为负。因此所有非目标倍数只能降低 H_N。

在目标直线上，把 u=m/N 代入，有：

```math
W(u,1-u)=[(1+u)(2-u)]^{-8}
=[2+u(1-u)]^{-8}\le2^{-8}.
```

由非负的 von Mangoldt 权重得到无条件不等式：

```math
H_N\le\frac{R_\Lambda(N)}{256},
\qquad R_\Lambda(N)\ge256H_N.
```

这是一项单边判据，不要求逐项消去所有更大倍数。

# 预测主项具有一致正余量

定义卷积及对应主项系数：

```math
F_8(k)=\int_0^k\frac{du}{(1+u)^8(1+k-u)^8},
\qquad
\mathfrak m_N=\sum_{k\ge1}\mathfrak S(kN)(2-k)F_8(k).
```

本节证明的是这个显式模型的正性；尚不声称实际 H_N 已接近该模型。

因为目标区间的分母至多为 (9/4)^8，且一般 k 的分母至少为 (k+1)^8，所以：

```math
F_8(1)\ge(4/9)^8,\qquad
F_8(k)\le \frac{k}{(k+1)^8}.
```

k=2 项为零；k=3 的负贡献至多为 6/4^8 乘以 S(N)。对 k≥4，使用 τ(k)≤k 得：

```math
(k-2)\tau(k)F_8(k)
\le\frac{(k-2)k^2}{(k+1)^8}
\le\frac1{(k+1)^5}.
```

递减函数的积分比较给出：

```math
\sum_{j=5}^{\infty}j^{-5}
\le 5^{-5}+\frac1{4\cdot5^4}.
```

合并以上界：

```math
\frac{\mathfrak m_N}{\mathfrak S(N)}
\ge
\left(\frac49\right)^8-\frac6{4^8}
-\frac1{5^5}-\frac1{4\cdot5^4}
=\frac{3133574744737}{4407984230400000}
>\frac1{2048}.
```

最后的不等式以精确有理数计算核对；差值为 981238694737 / 4407984230400000，严格为正。小数约为 0.000710886106。

# 一个明确的算术充分条件

定义实际偏差：

```math
E_N=H_N-N\mathfrak m_N.
```

若对所有足够大的偶数有下列单边下界：

```math
E_N\ge-\frac{N\mathfrak S(N)}{4096},
```

则主项正余量与权重不等式立即给出：

```math
H_N\ge\frac{N\mathfrak S(N)}{4096},
\qquad
R_\Lambda(N)\ge\frac{N\mathfrak S(N)}{16}.
```

再去除真素数幂，足够大时有：

```math
G(N)\ge\frac{N\mathfrak S(N)}{32},
\qquad
\#\{(p,q):p+q=N\}\ge
\frac{N\mathfrak S(N)}{32(\log N)^2}.
```

该充分条件要求对每个目标 N 成立。定义 E_N 本身没有证明任何新的相关估计；以下把它进一步拆成可独立指定的 L 函数积分。

# Ratios 的混合导数

对本原导子 q>1 定义带反射权重的比值平均：

```math
\mathcal R_q^-(s,t;u,v)=
\sum_{\chi\bmod q}^{*}\chi(-1)
\frac{L(s+u,\chi)L(t+v,\bar\chi)}
{L(s,\chi)L(t,\bar\chi)}.
```

对分子位移各微分一次：

```math
K_q(s,t)=
\left.\partial_u\partial_v\mathcal R_q^-(s,t;u,v)\right|_{u=v=0}
=\sum_{\chi\bmod q}^{*}\chi(-1)
\frac{L'}{L}(s,\chi)\frac{L'}{L}(t,\bar\chi).
```

若从未微分的比值误差推出此式的误差界，需要位移圆盘上的全纯一致估计；仅知道 u=v=0 的值完全不足。圆盘半径 r 的双重 Cauchy 估计要支付 r 的负二次方。

# 作为比较对象的显式核

以下比较核采用原文式 3.10。它在此作为显式定义，不将其对实际平均的近似性当作已证事实。令 z=s+t−1，M_e(q) 为奇偶性 e 的本原特征标数，Δ=M_0−M_1：

```math
X_{q,e}(s)=\left(\frac q\pi\right)^{1/2-s}
\frac{\Gamma((1-s+e)/2)}{\Gamma((s+e)/2)},
\qquad
P_q(z)=\sum_{(n,q)=1}\frac{\Lambda(n)^2}{n^{1+z}}.
```

再定义：

```math
F_p(z)=\frac{1-2/p+p^{-1-z}}{(1-1/p)^2},
```

```math
C_q(z)=
\left(\frac q{\varphi(q)}\right)^2
\zeta(1-z)\prod_{p\nmid q}F_p(z)
\prod_{p\mid q}(1-p^{z-1}),
```

```math
\mathcal K_q(s,t)=\Delta(q)P_q(z)+
\bigl(M_0(q)X_{q,0}(s)X_{q,0}(t)
-M_1(q)X_{q,1}(s)X_{q,1}(t)\bigr)C_q(z).
```

固定 Re s=Re t=1/2+η 时，Re z=2η>0，涉及的 Euler 乘积在此收敛。记真正需要控制的误差为 D_q=K_q−𝒦_q。

# 固定权重的解析投影

固定 0<η<1/4，记 σ=1/2+η。权重的 Mellin 变换是显式的：

```math
\widehat f_j(s)=\frac{\Gamma(s)\Gamma(j-s)}{\Gamma(j)},
```

```math
\widehat W(s,t)=
4\widehat f_8(s)\widehat f_8(t)
-\widehat f_7(s)\widehat f_8(t)
-\widehat f_8(s)\widehat f_7(t).
```

定义实值积分投影：

```math
\mathcal J_N=
\Re\frac1{\varphi(N)(2\pi i)^2}
\sum_{\substack{q\mid N\\q>1}}
\int_{(\sigma)}\int_{(\sigma)}
N^{s+t}\widehat W(s,t)
\bigl(K_q(s,t)-\mathcal K_q(s,t)\bigr)\,dt\,ds.
```

此处 N 始终固定，导子只在它的因子上求和。没有平均掉 N。Gamma 因子使固定权重在两方向上指数衰减。

# 在 GRH 下分离已控制项

在 Dirichlet GRH 下，按原文第 3.3 节的移线及导子恒等式，保留实际误差积分而不调用 Ratios 误差假设，得到：

```math
H_N=N\mathfrak m_N+\mathcal J_N+
O_{\eta,\varepsilon}(N^{1/2+\eta+\varepsilon}).
```

理由要点如下。先在绝对收敛线上使用模 N 的全部特征标，再按本原导子 q|N 分组。诱导特征标缺失的 Euler 因子必须补回；其加权贡献在 GRH 下是上述误差量级。q=1 的主特征标在移线时产生留数，该留数与模型 Dirichlet 级数的相应极点抵消。两个与 Δ(q) 成比例的模型项总计为 O(N^{2η+ε})，被展示的误差吸收。导子投影把模型系数重建为 S(kN)，正是定义的 𝔪_N。

这里使用 GRH 只为移线和标准增长界。尚未对 𝒥_N 给出足以证明 Goldbach 的下界。

# 小导子可以在 GRH 下控制

令 𝒥_{N,≤Q} 表示上述投影只保留 1<q≤Q 的部分。在固定线 σ 上，GRH 给出对数导数的多对数增长；显式模型也满足相同的可积粗界：

```math
\iint
|\widehat W(s,t)|
\bigl(|K_q(s,t)|+|\mathcal K_q(s,t)|\bigr)
\,|ds\,dt|
\ll_{\eta,\varepsilon}q^{1+\varepsilon}.
```

利用导子只跑过 N 的因子，有：

```math
|\mathcal J_{N,\le Q}|
\ll_{\eta,\varepsilon}
\frac{N^{1+2\eta}}{\varphi(N)}
\sum_{\substack{q\mid N\\1<q\le Q}}q^{1+\varepsilon}
\ll_{\eta,\varepsilon}N^{2\eta+\varepsilon}Q.
```

因此任取 θ+2η<1，都可把 q≤N^θ 的部分吸收为 o(N)。具体取：

```math
\eta=\frac1{100},\qquad\theta=\frac9{10},
\qquad
\mathcal J_{N,\le N^{9/10}}\ll_\varepsilon N^{23/25+\varepsilon}.
```

这里 23/25=0.92。这项缩减只使用 GRH 和显式粗界，不假定 Ratios 的幂次节省。

# 第一轮的解析目标（GRH 下）

在 Re s=Re t=0.51 上定义大导子部分：

```math
\mathcal J_N^{\rm large}=
\Re\frac1{\varphi(N)(2\pi i)^2}
\sum_{\substack{q\mid N\\q>N^{9/10}}}
\int_{(0.51)}\int_{(0.51)}
N^{s+t}\widehat W(s,t)
\bigl(K_q(s,t)-\mathcal K_q(s,t)\bigr)\,dt\,ds.
```

待证明目标是存在 N₀，使所有偶数 N≥N₀ 满足：

```math
\boxed{\mathcal J_N^{\rm large}
\ge-\frac{N\mathfrak S(N)}{8192}.}
```

在 GRH 下，其余项是 o(N)。利用 S(N)≥1，足够大时这些已控制项的绝对值至多为 N S(N)/8192，于是 E_N≥−N S(N)/4096，前面的定量素数表示下界成立。

这给出了单一、固定权重、逐个 N 的研究接口。该框中的不等式仍未证明。GRH 也仍是本节条件；若目标是无条件强哥猜，需要消除该依赖或用已证输入替代。

# 不能省略的检查

特征标的 χ(−1) 奇偶性与筛法中素因子个数的奇偶障碍不是同一个定义。恢复反射权重是精确代数步骤；证明其微分平均的误差才承载未解决的素数相关信息。

未扭曲 Ratios 经过函数方程可重建反射加权平均，但反向高度会导致指数放大。固定有理 Mellin 核提供衰减；不能先抛开权重再断言统一误差不变。

固定 η 的归一化 o(1) 误差，移线后可能变成 o(N^{1+2η})，不足以支付 o(N)。若直接用每导子的 q^{1−ω} 误差，需要 ω>2η；从临界线插值还要记入额外损失。示例 η=0.01 不代表任意很小的文献节省都能直接在该线上使用。

N≡2 mod 4 时没有导子恰为 N 的本原特征标，故只估计 q=N 会漏掉整个计数。必须按所有 q|N 拼接。

对 N=2p、p 为奇素数，非平凡本原导子只有 q=p。该族已有 p+p 这个 Goldbach 表示；这里检验的是量级为 N 的加权表示数和非平凡反向相关，不能把它当作表示存在性的突破。它能检查所需估计是否错误依赖不同大导子之间的平均抵消。

对一个只支撑在 n≤H<N/2 的系数序列，其完整 χ(−1) 加权平方平均恰为零，因为不存在 n+m=N。短多项式近似若没有记录恢复加法尺度的误差或反射项，会直接丢掉目标。

只证明对几乎所有 N、或对 N 的平均，不满足本研究的逐个偶数目标。

# 推进记录与验收标准

第二至二十八轮的推导与条件边界全部保留。本轮直接覆盖 d≤exp(v/δ)、v固定的完整临界余因子权，不依赖固定 N^η 素因子窗口。强 SW 对额外互素参数 D 的损失为 τ₄(D)，p∣N 的局部修正仅为 1+O(δB)。中心窄支撑保持 N−mn≈N，固定参数的 FR 误差给出 17/33 以下分布；平方筛主项精确为条件期望，G_N(R)∼log R/S，得到实际全窗、素数层和复合层的 66/17 包络。另建立全整数分数卷积、显式 M_η 剖面与 O(δ²) 共享素数误差的实际转移。第二十八轮 J_*=ceil(4log t+4loglog t) 的提取式继续有效，但其全块 1/t 级严格缺额仍未证明。

N=2p 子族的反向 covariance 恒等式及模型符号已核对：原始非主 primitive 块的模型主项本身是负的。应控制减去模型后的余项，不能要求原始带符号矩非负或为 o(N)。该子族仍只用于稠密相关与导子范围的检验。

对任何提出的估计，必须记录适用导子、两个高度、分子位移圆盘、是否逐个 N、绝对值放置位置，以及最终占用的 N S(N) 预算。可接受的是单边下界或足够小的积分绝对误差；不要求完整 Ratios 的所有参数渐近式。

完整强哥猜还需要有效的 N₀ 及覆盖其以下偶数的验证，或另一个覆盖所有小 N 的证明。当前没有大导子解析下界，也没有与之对应的长除子核心下界及有效阈值。
