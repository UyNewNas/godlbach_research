# 第十八轮 固定四节点对角 Ratios 与真实 Euler 密度中的奇偶质量

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮沿第十七轮的有限正移位表示继续，完成两项推进。第一，直接外推整个算术二次式，把所需位移对从混合方块缩到同位移对角，系数放大从 D_K² 降为 D_K；进一步以固定四节点及插值余项的有利符号，提出一个不依赖未知增长常数的明确单边充分目标。固定聚点集合上的逐点积分后渐近还足以恢复零位移渐近，无需预先给出移动节点的一致速率。第二，用保留真实 Euler 因子的乘法上包络证明单位反射量的全复平面增长界，并构造它的精确紧支撑有符号密度；素数幂对对应其中的非负三角形分量，复合数块的总质量精确为零。四节点实际误差下界尚未证明，完整 Ratios 与强哥猜仍未闭合。

## 18.1 算术整函数与条件分层

沿用 L=log N、S=S(N)、NS=N·S(N)、f=f_{k_N}、w_N(n)=f(n/N)f(1−n/N)，κ_N=∫f(u)f(1−u)du∈[5/27,1/3]。单位求和 Σᵘ 指 n+m=N、(n,N)=1；支撑使 n/N、m/N∈[8/27,19/27]。本轮用下列两个无量纲整函数，区别完整反射核与单位反射层。

```math
\mathsf F_N(z):=\frac{V_N(z/L,z/L)}{NS},\qquad
\mathsf U_N(z):=\frac{V_N^{\rm u}(z/L,z/L)}{NS},\qquad
g_N:=\mathsf U_N(0)=\frac{G_N^{\rm u}}{NS}.
```

两者的 Taylor 系数非负。第十四、十五轮已证的实参数统一上界，经 |F(z)|≤F(|z|) 和小圆盘单调性，给出整个复平面上的下列界。所有常数与 N 无关。外推的是有限算术和，不假设固定积分点上的 L 比值关于位移整解析。

```math
|\mathsf F_N(z)|\le Ce^{5|z|},\qquad
|\mathsf U_N(z)|\le C_{\rm u}e^{|z|},\qquad
\mathsf g_N(z):=\mathsf F_N(z)-\kappa_Ne^z,\qquad
|\mathsf g_N(z)|\le C'e^{5|z|}.
```

本轮插值、复参数上界和有符号密度身份均无条件。把这些算术量写成既有有限 Ratios 积分时继续使用 GRH_N；显式模型校准仍无条件。κ_N 可随 N 变化，下面不先假设它收敛。

## 18.2 直接外推整个二次式只需同位移对角

保留第十七轮的固定 b>0、Lobatto 节点 u_j=b(3−cos(jπ/K))/2 和零点外推系数 a_j=ℓ_j(0)。系数绝对和仍精确为 D_K=T_K(3)。现在只对一个变量的函数 F_N(z) 插值，不对两个振幅分别外推。

```math
u_j=\frac b2\left(3-\cos\frac{j\pi}{K}\right),\qquad
a_j=\prod_{r\ne j}\frac{-u_r}{u_j-u_r},\qquad
D_K=\sum_j|a_j|=T_K(3)\le(3+2\sqrt2)^K.
```

一般地，若 H 整解析且 |H(z)|≤C_H e^{τ|z|}，置 m=K+1，在实点 x∈[0,2b] 周围取半径 m/τ 的圆。Cauchy 估计与插值余项给出以下明确界；它没有把整函数增长错误地转换为少一个 √m 因子的逐 Taylor 系数估计。

```math
\left|H(0)-\sum_{j=0}^Ka_jH(u_j)\right|
\le C_He^{2\tau b}
\left(\prod_{j=0}^Ku_j\right)
\left(\frac{e\tau}{K+1}\right)^{K+1}
\le C_{H,b,\tau}
\left(\frac{2e\tau b}{K+1}\right)^{K+1}.
```

对完整反射函数取 τ=5，单位反射函数取 τ=1。继续使用 B=10 与 K=⌈24log L/loglog L⌉，余项为 L^{−24+o(1)}，因此一致地小于固定倍数的 L⁻¹⁰，而 D_K=L^{o(1)}。

```math
\boxed{\quad
V_N(0,0)=\sum_{j=0}^Ka_jV_N(u_j/L,u_j/L)
+O_b(NSL^{-10}).
\quad}
```

该公式只含 K+1 个同位移对，较第十七轮的至多 (K+1)² 个混合位移对减少一维。若需要单边算术夹逼，Taylor 系数非负还给余项符号：F_N(0)−Σa_jF_N(u_j) 的符号是 (−1)^{K+1}；奇数 K 给下插值，偶数 K 给上插值。这个算术符号不直接决定实际减模型误差的符号。

## 18.3 新的有限对角 Ratios 恒等式与输入预算

继续使用同一 Γ₀={1/2+it:|t|≤T}、T=2k_N/c₀、k_N=2⌈24log L⌉，以及同一高导子高阶原始族 F_N。第十七轮已建立整个正方块上的一致校准，本轮仅使用其对角。令 E_N(u,v)=R_N^fin(u,v)−M_N^fin(u,v)，新组合定义如下。

```math
\mathcal E_N^{\rm diag}
:=\sum_{j=0}^K a_j\mathcal E_N(u_j,u_j).
```

```math
\boxed{
G_N^{\rm prime}
=\kappa_NNS+\mathcal E_N^{\rm diag}
+\mathcal R_N^{\rm diag},
\qquad(\mathrm{GRH}_N)
}
```

```math
|\mathcal R_N^{\rm diag}|
\ll_b
NSD_K\frac{\log L}{L}
+NSL^{-10}
+\frac{ND_K}{L^4}
+\sqrt N\,L^2
=o(NS).
```

证明只需将实际有限积分表示与显式模型的对角校准相减，对 u↦eᵘ 使用同一个插值公式，再加上 V_N(0,0)=G_N^prime+O(√N L²)。若先外推单位层，再在节点处换回完整核，额外代价也是 O_b(NSD_K log L/L)，不改变上述预算。

```math
\boxed{\quad
\mathcal E_N^{\rm diag}\ge-\frac1{12}NS
\quad\Longrightarrow\quad
G_N^{\rm prime}\ge
\left(\frac{11}{108}-o(1)\right)NS.
\quad}
```

该单边条件仍未证明，推论保留 GRH_N，并只针对充分大的偶数。第十七轮的 E_N^(0)、本轮的 E_N^diag 都等于 G_N^prime−κ_NNS 加可控 o(NS)，但它们是不同的有限组合，不逐项等同。

```math
\sum_j a_j\mathcal R_N^{\rm fin}(u_j,u_j)
=
\frac1{\varphi(N)}
\sum_{(q,\psi)\in\mathcal F_N}\psi(-1)
\sum_j a_j|I_\psi^T(u_j)|^2.
```

此处是平方模的有符号和，不是 |Σa_jI_ψ^T(u_j)|²。对角仅指两个位移参数相等；两个 Mellin 变量 s、t 仍独立变化，仍然是有限 2/2 Ratios 输入。

| 项目 | 第十七轮振幅外推 | 第十八轮二次式外推 |
| --- | --- | --- |
| 位移参数对 | 全部 (u_i,u_j) | 仅 (u_j,u_j) |
| 最多使用的对数 | (K+1)² | K+1 |
| 独立误差的系数放大 | D_K² | D_K |
| 实际二次式 | 带 ψ(−1) 的外推振幅平方 | 带 ψ(−1) 的各节点能量有符号和 |
| 充分单边输入 | E_N^(0)≥−NS/12 | E_N^diag≥−NS/12 |
| 实际单边估计状态 | 未证明 | 未证明 |

若归一化 1/φ(N) 后、保留 ψ(−1) 的实际族和减模型族和满足 |Δ_N(u,u;s,t)|≤Sε_N，则两个位移倒数贡献 L²，两个 Mellin 绝对质量贡献 ℓ²，ℓ=log(k_N+2)。

```math
|\mathcal E_N^{\rm diag}|
\ll_b NS\,L^2\ell^2D_K\varepsilon_N,\qquad
\varepsilon_NL^2\ell^2D_K=o(1)
\ \text{充分；}\qquad
\varepsilon_N=L^{-3}\ \text{仍然足够}.
```

这里仍是需求预算，不是已证的实际 Ratios 误差。原始被积函数上的 o(1) 必须另检查 L² 的归一化；下节的无速率定理直接针对积分后误差，二者不可混用。

### 固定四个对角位移即可给出明确正性判据

为直接攻取正下界，可固定 K=3、b=log(3/2)，不必令节点数增长。此处使用 Lobatto 四节点，与第十五轮的等距差分组合不同。节点、零点外推系数及其绝对和均可精确写出。

```math
\left(t_0,t_1,t_2,t_3\right)
=\left(b,\frac{5b}{4},\frac{7b}{4},2b\right),\qquad
(a_0,a_1,a_2,a_3)=\frac13(70,-112,80,-35),\qquad
\sum_j|a_j|=99.
```

```math
\mathcal H_{4,N}^{\rm Lob}
:=\frac13\!\left[
70V_N(b/L,b/L)
-112V_N(5b/(4L),5b/(4L))
+80V_N(7b/(4L),7b/(4L))
-35V_N(2b/L,2b/L)
\right]
\le V_N(0,0).
```

这个不等式无条件且没有插值误差预算：F_N 的非负 Taylor 系数给 F_N⁽⁴⁾(t)≥0，而三次插值在 0 处的余项为 F_N⁽⁴⁾(ξ)∏t_j/24，符号非负。模型的指数项则有完全显式的保留比例。

```math
A_3:=\frac13\left(70e^b-112e^{5b/4}+80e^{7b/4}-35e^{2b}\right),\qquad
0<1-A_3\le\frac{e^{2b}}{24}\prod_jt_j
=\frac{105}{256}b^4<\frac1{80},\qquad
\frac{79}{80}<A_3<1.
```

最后一个有理比较只用 b<5/12：e^{5/12}>1+5/12+25/288=433/288>3/2，且 (105/256)(5/12)⁴=65625/5308416<1/80。不需要提取 Henriot 隐含常数；79/80 只是足够的证书，不是最优常数。

```math
\boxed{
\mathcal E_{4,N}^{\rm Lob}:=\frac13\left[
70\mathcal E_N(b,b)
-112\mathcal E_N(5b/4,5b/4)
+80\mathcal E_N(7b/4,7b/4)
-35\mathcal E_N(2b,2b)
\right].
}
```

```math
\boxed{
G_N^{\rm prime}\ge
\kappa_NNS\,A_3+\mathcal E_{4,N}^{\rm Lob}
-O_b\!\left(
NS\frac{\log L}{L}+\frac N{L^4}+\sqrt N\,L^2
\right)
\qquad(\mathrm{GRH}_N).
}
```

```math
\boxed{
\mathcal E_{4,N}^{\rm Lob}\ge-\frac{NS}{12}
\quad\Longrightarrow\quad
G_N^{\rm prime}\ge
\left(\frac{43}{432}-o(1)\right)NS
\ge\frac{NS}{12}
\quad\text{对充分大的偶数成立}.
}
```

推论仍保留 GRH_N，且左侧实际误差下界尚未证明。常数来自 (5/27)(79/80)−1/12=43/432，与 1/12 之间留有 7/432 的余量。固定系数范数 99 被吸收到校准误差中；并未声称这个新相关估计比旧目标容易证明。

更强而足够的替代输入，是上述四个固定节点各自满足积分后的 E_N(t_j,t_j)=o(NS)；这里无须给收敛速率，也无须整个正参数窗的一致性。四点绝对界 |E_N(t_j,t_j)|≤NS/1188 也足够，因为 99/1188=1/12。这些都是未证明的实际输入；固定有限数据能认证正下界，与它不能唯一强制完整零位移渐近并不矛盾。

## 18.4 固定聚点集合上的积分后渐近已足够

设 A⊂[b,2b] 是与 N 无关的无限集合，并有聚点。假设沿所考虑的偶数序列，实际有限表示成立，且对每个固定 t∈A 都有下面的积分后误差趋零。实际位移仍是 t/log N；这里的固定参数不是文献中不随 N 缩小的实际复位移。

```math
\forall t\in A,\qquad
\frac{\mathcal E_N(t,t)}{NS}\longrightarrow0.
\tag{18.A}
```

```math
\boxed{\quad
(18.A)\quad\Longrightarrow\quad
\frac{G_N^{\rm prime}}{NS}-\kappa_N\longrightarrow0.
\quad}
```

证明：整函数 g_N(z)=F_N(z)−κ_Neᶻ 在每个紧集上一致有界。有限实际身份和模型校准使 g_N(t)→0 对所有 t∈A 成立。任意子列都有局部一致收敛的进一步子列；极限函数在 A 上为零，由唯一性定理必恒为零。因此 g_N→0 局部一致，特别是 g_N(0)→0。只对算术整函数应用这一论证，不延拓 Q 或 E 的被积表达。所用标准 Vitali 原理可核对 [Arendt–Nikolski，Vector-valued holomorphic functions revisited，Theorem 2.1](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.020/arendt/downloads/pubbib/short/2000-AreNik-VctVldHlmFncRvs.pdf) 的标量情形。

也可不用正规族语言：先固定 m 个不同的 A 中节点，再令 N→∞。它们的外推系数虽可能很大，却是固定常数，所有样本误差因而趋零。对全部这些节点统一的整函数余项至多 C_b(10eb/m)ᵐ；最后令 m→∞ 即得结论。此顺序没有把未给速度的 o(1) 直接乘上预定增长的 D_K。

这补充了上一轮关于增长网格的边界：在预定 K(N) 上直接累加仍须速度；改用固定阶段双重极限或正规族紧性，固定聚点集合上的逐点积分后渐近已经足够。任意固定有限节点集合不具备同样的唯一确定能力；但在 §18.3 中，四点已能借助有利的余项符号认证正下界，二者的结论强度不同。本轮没有证明假设 (18.A)。

## 18.5 定量外推与单边样本信息的边界

若整个正窗口上已有积分后误差的绝对精度，可选择与该精度相配的插值阶数。一般地，对 |H(z)|≤Me^{τ|z|} 且 sup_{[b,2b]}|H|≤ε 的函数，有下式。

```math
|H(0)|
\le T_K(3)\varepsilon+
C_{M,b,\tau}
\left(\frac{2e\tau b}{K+1}\right)^{K+1}.
```

取 K 与 log(1/ε)/loglog(1/ε) 同阶，平衡两个项，得到几乎线性的传播。用阶数取其固定倍数已足以得到下列带 O 常数的版本，不需要给 Lambert W 的数值。

```math
|H(0)|
\le C_{M,b,\tau}\,\varepsilon
\exp\!\left(
O_{b,\tau}\!\left(
\frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)}
\right)\right)
=\varepsilon^{\,1-o(1)}
\qquad(\varepsilon\downarrow0).
```

应用到 g_N 时，ε 至少要覆盖正窗口模型校准的 O_b(log L/L) 和实际删区误差；再单独加 O(L²/(√N S)) 的素数幂预算。因此没有宣称可以突破这些已知校准误差而获得任意精度。

单边样本下界不能替代绝对小量。一个在更强增长类别中仍成立的明确检验函数为：

```math
F_b(z):=\kappa\,\frac{e^b}{\sinh b}\sinh z,\qquad
F_b(0)=0,\qquad
\frac{F_b(t)}{\kappa e^t}
=\frac{1-e^{-2t}}{1-e^{-2b}}\ge1
\quad(t\ge b).
```

F_b 的 Taylor 系数非负，且 |F_b(z)|≤C_be^{|Re z|}；整个正窗口上 F_b(t)−κeᵗ 都非负，零点质量仍为零。它只说明上述解析条件不足，不是构造真实 Goldbach 反例。由于 a_j 交替有符号，下界组合需要在 a_j>0 的节点控制下界、a_j<0 的节点控制上界，或直接估计 E_N^diag。下一节将进一步保留真实 Euler 因子，而非停留在抽象整函数例子。

若还要求 t→+∞ 时 e^{−t}F(t)→κ，同样可以使用 κ(eᶻ−1+z/b)：它在 t≥b 时也高于 κeᵗ、常数项仍为零，并满足下一节的多项式乘 e^{|Re z|} 增长界。因此只补上正实轴远端的领先系数，也不能替代所需有符号误差控制。

## 18.6 保留真实 Euler 因子的全复参数增长界

本节新增一个比径向 e^{|z|} 更强的实际算术估计。它控制虚轴上的多项式增长，而非指数增长。令 r=|z|≥1，σ_N=1−log2/L，并定义下列乘法函数。

```math
a_p(r,N):=\min\!\left(\frac{r\log p}{L},2\right),\qquad
F_{r,N}(k):=\prod_{p\mid k}a_p(r,N),\qquad
G_{r,N}(k):=\mathbf1_{(k,N)=1}F_{r,N}(k).
```

当 Re z≥0 时，|1−e^{−w}|≤min(|w|,2) 直接适用。Re z<0 时先把 1−p^{−z/L} 写成 −p^{−z/L}(1−p^{z/L})，再利用 rad(n)≤n。两种情形统一得到：

```math
|B_{z/L}(n)B_{z/L}(m)|
\le
\frac{L^2}{r^2}
(nm)^{|\Re z|/(2L)}
F_{r,N}(n)F_{r,N}(m)
\le
\frac{L^2}{r^2}e^{\sigma_N|\Re z|}
F_{r,N}(n)F_{r,N}(m).
```

最后一步使用 n+m=N⇒nm≤N²/4。在单位层，(n,m)=1，故 F_{r,N}(n)F_{r,N}(m)=G_{r,N}(n(N−n))。为此应用 [Henriot 2014 勘误的 New Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum-uniform-with-respect-to-the-discriminanterratum.pdf)，这次允许局部值 a_p 大于 1。

统一性逐项核对如下：使用单个 primitive 多项式 Q(X)=X(N−X)、总次数 g=2，x=y=N/4、α=δ=1/2、ε=1/1600<1/800。由 G≤2^{ω}≤2^{Ω} 且 G(k)≤B_εk^ε，函数类参数 A=2、B_ε 均独立于 r、N。区间和多项式大小条件对充分大 N 一致成立。M₁ 类定义使用 [Henriot 原论文](https://arxiv.org/pdf/1102.1643)；无须 G 的正下界，也不使用其下界定理。对称性将完整单位和控制为上述半区间和的两倍。

勘误后的精确局部赋值计数，在 p∤N 处给 1+2a_p/p；p∣N 的所有正赋值被单位指标杀掉，局部和为 1。外筛积的根数是 p∣N 时 1、其余时 2，因此外积至多为固定倍数的 S/L²。p=2 因 N 为偶数而在内和中被排除，且不在外积的 g<p 范围内。于是：

```math
\sum\nolimits^{\rm u}w_N(n)F_{r,N}(n)F_{r,N}(m)
\ll
\frac{NS}{L^2}
\exp\!\left(2\sum_{p\le N}\frac{a_p(r,N)}p\right).
```

Mertens 估计对全部 r≥1 给统一界。r≤2 时和为 O(1)；2<r≤L 时以 Y=N^{2/r} 分开，前段为 (r/L)Σ_{p≤Y}log p/p=O(1)，后段为 2Σ_{Y<p≤N}1/p≤2log r+O(1)；r>L 时直接用 2Σ_{p≤N}1/p≤2log L+O(1)。

```math
\sum_{p\le N}\frac{a_p(r,N)}p
\le2\log(1+\min\{r,L\})+O(1).
```

```math
\boxed{\quad
|\mathsf U_N(z)|
\ll
\frac{(1+\min\{|z|,L\})^4}{|z|^2}
e^{\sigma_N|\Re z|}
\quad(|z|\ge1),
\qquad
|\mathsf U_N(z)|\ll(1+|z|)^2e^{|\Re z|}
\quad(z\in\mathbb C).
\quad}
```

单位圆内由最大模原理补齐，故不需要新增的小参数假设。这一结论无条件，常数及 N 的起点与 z 无关。特别地，虚轴上仅有 O((1+|t|)²) 的统一增长；固定 N 而 |t|>L 时还保留 O(L⁴/t²) 的衰减。

## 18.7 精确的有符号原子测度及其二次原函数

把每个真实 Euler 乘积完全展开。记 a_{n,m}=log(nm)/(2L)，以下 ν_N 是一个有限有符号原子测度，未替换任何素数因子，也未改变 n+m=N 的方程。

```math
\nu_N
:=
\frac{L^2}{NS}
\sum\nolimits^{\rm u}w_N(n)
\sum_{\substack{d\mid\operatorname{rad}(n)\\e\mid\operatorname{rad}(m)}}
\mu(d)\mu(e)\,
\delta_{\,a_{n,m}-\log(de)/L},
\qquad
z^2\mathsf U_N(z)=\int e^{zx}\,d\nu_N(x).
```

每个受支持的 n,m 都大于 1，故每一边的 Möbius 除子和为零。由此 ν_N 的第零、一阶矩精确为零。各原子的坐标介于 −a_{n,m} 与 a_{n,m} 之间，且 a_{n,m}≤σ_N<1。

```math
\int d\nu_N=0,\qquad
\int x\,d\nu_N(x)=0,\qquad
\operatorname{supp}\nu_N\subset[-\sigma_N,\sigma_N].
```

```math
h_N(x)
:=
\int(t-x)_+\,d\nu_N(t)
=
\int(x-t)_+\,d\nu_N(t),\qquad
D^2h_N=\nu_N.
```

两个原函数表达式因上述两个消失矩而相同。h_N 连续、分段线性，并在同一紧区间外为零。对分布导数积分分部两次，得到精确 Laplace 身份，包括 z=0 的可去值。

```math
\boxed{\quad
\mathsf U_N(z)=\int_{-1}^1e^{zx}h_N(x)\,dx,\qquad
\int h_N(x)\,dx=g_N.
\quad}
```

```math
\int x^j h_N(x)\,dx
=
\frac1{(j+1)(j+2)}
\int x^{j+2}\,d\nu_N(x)
=\mathsf U_N^{(j)}(0)\ge0
\qquad(j\ge0).
```

所有幂矩非负，并不使 h_N 成为非负密度。这里第零矩恰好就是尚需下界的 Goldbach 质量；把非负 Taylor 系数解读成正测度，会丢掉本轮保留的符号结构。

## 18.8 统一分布拓扑与极限的正确范围

令 T_N=h_N(x)dx，并取 Fourier 约定 T̂_N(ξ)=U_N(−iξ)。§18.6 的虚轴界给统一负 Sobolev 范数。

```math
\boxed{\quad
\sup_N\|T_N\|_{H^{-s}(\mathbb R)}<\infty
\quad\text{对每个 }s>\frac52,
\qquad
\operatorname{supp}T_N\subset[-1,1].
\quad}
```

理由是 ∫(1+ξ²)^{−s}(1+|ξ|)⁴dξ 在 s>5/2 时收敛。取 s=3、再乘一个在 [−1,1] 邻域恒为 1 的固定光滑截断，可将对测试函数的作用一致控制到三阶导数。每个有限 N 的 T_N 本来都是零阶有符号密度，但本轮只得到较弱拓扑中的统一界，没有得到统一总变差界，更没有把二次 Fourier 增长等同于精确二阶分布。

若 U_{N_j} 局部一致收敛到 U，则 Fourier 侧的支配收敛给 T_{N_j} 在每个 H^{−s}、s>5/2 中强收敛到某个 T，且 supp(T)⊂[−1,1]、U(z)=〈T,e^{zx}〉。这与 [Dyatlov 的 MIT 分布论讲义，Theorem 11.31](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf) 的 Paley–Wiener 支撑刻画相符。上述极限身份不提供 T 的正性，也不能直接用于宽度随 N 缩小的端点测试。

## 18.9 素数幂对的三角形质量与复合数块的精确零质量

对单位对记 r=ω(nm)。由于 (n,m)=1 且二者大于 1，r≥2。r=2 当且仅当两边都是不同底数的素数幂；r≥3 时至少一边不是素数幂，其 B₀ 为零。按这两个集合分解原始算术和与精确密度。

```math
\mathsf U_N
=\mathsf U_N^{\rm pp}+\mathsf U_N^{\rm comp},
\qquad
T_N=T_N^{\rm pp}+T_N^{\rm comp},
\qquad
\mathsf U_N^{\rm pp}(0)=g_N,\qquad
\mathsf U_N^{\rm comp}(0)=0.
```

这一零质量也能直接在 Euler 密度中看到。设 t_p=log p/L、c=log(nm/rad(nm))/(2L)，χ_t=1_{[−t/2,t/2]}，T_c 表示平移。单个未归一化 Euler 块的二次原函数为 (−1)^r T_c D^{r−2}(∗_{p∣nm}χ_{t_p})。r≥3 时是紧支撑函数或分布的导数，积分精确为零；r=2 时是两个非负区间函数的卷积，恢复 L² 因子后的质量为 Λ(n)Λ(m)。

更具体地，令 τ(x)=(1−|x|)_+，其积分为 1。对真正的素数 n，置 a_n=log n/L；归一化后的 B 权是长度 a_n 的对称均匀分布的 Laplace 变换。

```math
q_a(x):=\frac1a\mathbf1_{[-a/2,a/2]}(x),\qquad
B_{z/L}(n)=\Lambda(n)\int e^{zx}q_{a_n}(x)\,dx
\quad(n\ \text{为素数}),\qquad
q_1*q_1=\tau.
```

支撑使 a_n=1+O(1/L)，且 ||q_{a_n}−q₁||₁=O(1/L)，所以两边卷积与 τ 的 L¹ 差也是 O(1/L)。素数对总归一化质量至多 g_N≪1；涉及真素数幂的对至多 O(√N) 个，其 Λ 加权归一化质量为 O(L²/√N)。因此得到总变差意义下的质量分离。

```math
\boxed{\quad
\left\|T_N^{\rm pp}-g_N\tau(x)\,dx\right\|_{\rm TV}
\ll \frac1L+\frac{L^2}{\sqrt N}.
\quad}
```

```math
\mathcal P(z):=\int_{-1}^1e^{zx}\tau(x)\,dx
=\left(\frac{2\sinh(z/2)}z\right)^2
=\frac{2(\cosh z-1)}{z^2},\qquad \mathcal P(0)=1,
```

```math
\mathsf U_N(z)
=g_N\mathcal P(z)+\mathsf U_N^{\rm comp}(z)+R_N(z),
\qquad
\mathsf U_N^{\rm comp}(0)=R_N(0)=0,\qquad
\sup_{|z|\le A}|R_N(z)|
\ll_A L^{-1}+L^2N^{-1/2}.
```

复合数截断仍使用原来的全部 n+m=N 单位对中的相应子集、原权重和真实 Euler 因子。它保留非负 Taylor 系数、紧支撑有符号密度、以及所有经逐项绝对值和同一 Henriot 上包络证明的增长界，同时常数项精确为零。它改变了完整和，因为删除的恰是需要证明存在的素数幂对；因此这是对这些结构性条件证明能力的精确检验，不是给实际完整和下反例结论。

## 18.10 端点薄层的精确公式与 Möbius 反射相关

有限 N 的端点结构还能直接算清。置 β_N=1−1/L，并令 Q(θ)=1+½log(θ(1−θ))。因 θ∈[8/27,19/27]，所有顶端原子 a_{n,m}=1+½log(θ(1−θ))/L 都位于 (β_N,1)。任何非顶端项满足 de≥2，从顶端至少下降 log2/L；结合 a_{n,m}≤1−log2/L，它严格低于 β_N。

```math
\nu_N\big|_{(\beta_N,1]}
=
\frac{L^2}{NS}
\sum\nolimits^{\rm u}w_N(n)\,\delta_{a_{n,m}}.
```

左侧将原子坐标改写为 −a_{n,m}+log(nm/(de))/L。除非 de=nm，否则 nm/(de)≥2，原子严格高于 −β_N。等号 de=nm 只可能在 n,m 都平方自由时成立，其系数正是 μ(n)μ(m)。因此另一侧保留一个真实的二点 Möbius 符号。

```math
\nu_N\big|_{[-1,-\beta_N)}
=
\frac{L^2}{NS}
\sum\nolimits^{\rm u}w_N(n)\mu(n)\mu(m)\,\delta_{-a_{n,m}}.
```

```math
h_N(x)=\frac{L^2}{NS}
\sum\nolimits^{\rm u}w_N(n)(a_{n,m}-x)_+
\quad(x>\beta_N),
```

```math
h_N(x)=\frac{L^2}{NS}
\sum\nolimits^{\rm u}w_N(n)\mu(n)\mu(m)(x+a_{n,m})_+
\quad(x<-\beta_N).
```

积分后，L² 与端点宽度的平方精确抵消，得到两项无需渐近的有限 N 身份。

```math
\boxed{
J_N^+:=\int_{\beta_N}^{1}h_N(x)\,dx
=
\frac1{2NS}\sum\nolimits^{\rm u}
w_N(n)Q(n/N)^2,
}
```

```math
\boxed{
J_N^-:=\int_{-1}^{-\beta_N}h_N(x)\,dx
=
\frac1{2NS}\sum\nolimits^{\rm u}
w_N(n)\mu(n)\mu(N-n)Q(n/N)^2.
}
```

右侧薄层严格为正，其量级也可由普通单位剩余类计数求出。w_N·Q² 的总变差一致有界；记 d(N) 为除子个数，用 Möbius 展开单位指标并作有界变差求和，得到：

```math
J_N^+
=
\frac{\varphi(N)}{2NS}
\int_0^1f(u)f(1-u)Q(u)^2\,du
+O\!\left(\frac{d(N)}{NS}\right)
\asymp\frac{\varphi(N)}{NS}.
```

Q 在支撑上有固定正下界，且 κ_N≥5/27，所以比较常数绝对一致。但 φ(N)/(NS) 不是统一的正常数；不能把这个正薄层直接当作所需的自然尺度 Goldbach 质量。左薄层的符号则留在上式逐 N 的 Möbius 反射相关中，本轮未给其额外抵消估计。

更直接的检验是删除 §18.9 的 r=2 素数幂对。真正素数对满足 Λ(n)Λ(m)≈L²，且 g_N≪1，所以删除它们仅使 J_N⁺ 改变 O(L⁻²)；真素数幂另贡献 O(N⁻¹/²)。复合数截断因而仍有几乎相同的正右薄层，而其总质量精确为零。正端点薄层可以被内部有符号质量完全抵消。

这些薄层宽度为 1/L，其测试函数随 N 变化。§18.8 的局部一致收敛或固定负 Sobolev 范数收敛，不能自动通过这些薄层指标；上面的端点结论来自精确有限 Euler 展开，而非一次未经控制的弱极限交换。

## 18.11 连真实奇数奇数 Euler 块也允许端点与内部抵消

取大素数 p>5，按 Bertrand 定理选素数 15p<q<30p，置 n=15p、m=q、N=n+m。此时 N 偶、(n,m)=1，n/N∈(1/3,1/2)、m/N∈(1/2,2/3)，且两边平方自由、Ω(n)=3、Ω(m)=1，故真实 Liouville 奇偶都为负。考察单个真实 Euler 块 F_N^*(z)=B_{z/L}(15p)B_{z/L}(q)。

```math
\alpha=\frac{\log3}{L},\quad
\beta=\frac{\log5}{L},\quad
u=\frac{\log p}{L},\quad
v=\frac{\log q}{L},\qquad
F_N^*(z)=\frac{L^2}{z^2}
\prod_{t\in\{\alpha,\beta,u,v\}}2\sinh(tz/2).
```

它是偶整函数，Taylor 系数非负，F_N^*(0)=0。对两个小因子用 |2sinh(tz/2)|≤t|z|e^{t|Re z|/2}，对另两个因子用 2e^{t|Re z|/2}，得到甚至没有多项式损失的统一界。

```math
|F_N^*(z)|\le4\log3\log5\,e^{|\Re z|}.
```

令 χ_t=1_{[−t/2,t/2]}，k_N^*=L²χ_α*χ_β，s_+=(u+v)/2、s_-=(u−v)/2。这个块的精确逆 Laplace 密度为下式：两个外侧正凸起减两个中央正凸起。

```math
h_N^*(x)
=
k_N^*(x-s_+)+k_N^*(x+s_+)
-k_N^*(x-s_-)-k_N^*(x+s_-).
```

k_N^* 非负且质量为 log3·log5，因此该密度总质量精确为零，总变差至多 4log3·log5。由于 q/p 位于固定区间，u,v→1，α,β→0。得到一个仍保留真实 Euler 来源的明确极限。

```math
F_N^*(z)\longrightarrow
2\log3\log5\,(\cosh z-1),
\qquad
h_N^*(x)\,dx\ \rightharpoonup\
\log3\log5\,(\delta_1+\delta_{-1}-2\delta_0).
```

这个检验保留了加法方程、互素、中央几何位置、平方自由性，以及单独的奇数—奇数 Ω 扇区；外侧正质量仍可被中央负质量抵消。它是完整归一化平均中的单个真实块的正重标度，不是该完整平均本身，更不是 Goldbach 反例。它说明还必须利用完整反射族的定量分布，不能从每块都具备的解析与 Euler 性质直接推出正总质量。

与三角形分量对应的另一项解析检验也很直观。它不声称是实际平均的已证极限，只用于检查增长、支持和正矩条件。

```math
F_\kappa(z):=\kappa(e^z-\mathcal P(z)),\qquad
T_\kappa=\kappa\delta_1-\kappa(1-|x|)_+\,dx,\qquad
F_\kappa(0)=T_\kappa(\mathbb R)=0.
```

其总变差为 2κ、|F_κ(z)|≤2κe^{|Re z|}，且除常数项为零外所有 Taylor 系数都严格为正：三角形的奇数矩为零，偶数 j 阶矩为 2/((j+1)(j+2))。因此，即使右端有一个正原子且总变差有界，内部三角形负质量仍可精确抵消全部总质量。

## 18.12 本轮结论与下一项实质输入

| 内容 | 本轮状态 | 仍需保留的边界 |
| --- | --- | --- |
| 固定正窗直接外推二次式 | 无条件；仅 K+1 个同位移对，算术余项 O_b(NSL⁻¹⁰) | 外推系数有符号 |
| 有限对角 Ratios 恒等式 | GRH_N 下 G_N^prime=κ_NNS+E_N^diag+o(NS) | 显式模型校准仍无条件 |
| 新组合的系数预算 | 从 D_K² 降为 D_K，D_K=L^{o(1)} | 两个 Mellin 变量仍独立 |
| 固定四节点的下插值 | 无条件，节点 b、5b/4、7b/4、2b，系数 (70,−112,80,−35)/3 | 范数 99，模型保留比例 A₃>79/80；无未知增长常数 |
| 固定四节点的实际误差目标 | E₄^Lob≥−NS/12 尚未证明 | 保留 GRH_N 时足以推出 (43/432−o(1))NS 下界 |
| 固定聚点集合上的输入 | 每个固定 t 的积分后 E_N(t,t)=o(NS) 已足以推出渐近 | 该实际输入尚未证明；原始被积误差须另计 L² |
| 正窗口绝对精度的传播 | ε·exp(O(log(1/ε)/loglog(1/ε))) | 单边样本下界不足以代替绝对精度 |
| 真实 Euler 的复参数上界 | 无条件 U_N(z)≪(1+|z|)²e^{|Re z|} | 采用勘误后的 Henriot 上界，常数对全部 z 一致 |
| 精确逆 Laplace 对象 | 有符号连续分段线性密度，支持于 [−σ_N,σ_N] | 正矩不保证密度非负 |
| 密度的统一拓扑控制 | 每个 H^{−s}、s>5/2 中一致有界 | 没有统一总变差结论；不自动控制缩小薄层 |
| 素数幂质量分离 | 总变差下 T_N^pp=g_Nτdx+O(L⁻¹+L²N⁻¹/²) | g_N 的正下界仍缺 |
| 复合数 Euler 块 | 精确零总质量，保留增长界及非负 Taylor 系数 | 删除了目标素数幂对，不能当作完整和反例 |
| 两端薄层 | 右端正局部计数；左端精确为 μ(n)μ(N−n) 加权和 | 内部有符号质量可以抵消端点 |
| 对角尖锐单边目标 | E_N^diag≥−NS/12 尚未证明 | 若成立，保留 GRH_N 推出 (11/108−o(1))NS 下界 |
| 完整 Ratios、强哥猜 | 尚未证明 | 本轮未取得全体偶数的新正余量 |

继续主攻时，可把有限谱目标固定为四个位移上的 E₄^Lob≥−NS/12，其实际部分为带 ψ(−1) 的 70、−112、80、−35 节点能量组合除以 3。算术对象则是从真实有符号 Euler 密度中控制非负三角形分量的质量 g_N。已有的上界、正矩、正端点与奇数—奇数筛选都容许复合数块的精确零质量抵消。需要新增的是能约束完整族中这种抵消的定量相关信息，而不是再次提高插值精度或重复有限窗口归约。
