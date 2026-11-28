# 第十九轮 真实 Euler 曲率增强与复合数亏损的定量定位

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮直接处理第十八轮四节点目标。首先证明真实素数幂因子的逐系数比较，使四点亏损至少占正节点质量的一个明确比例；由此在完整原始正核上精确补回 γ_N V_N(b/L,b/L)，不先删平方因子或非单位项。其次建立小素因子删除与按不同素因子数分组的尾界，改进较大正位移的实际均方尾部，并把 Goldbach 质量定位为实际复合数和的 t⁻² 亏损。最后给出绝对系数质量为 3 的竖线重建与固定复格点重建，并核清复位移进入实际 Ratios 时新增的微观高度比值。实际尖锐单边误差仍未证明。

## 19.1 固定四节点和本轮的精确增强

沿用 L=log N、S=S(N)、NS=N·S(N)、b=log(3/2)，并保留上一轮四节点及系数。记 ℓ_N=1−log(27/8)/L；充分大 N 时 0<ℓ_N<1。完整权重支撑中的 n,m 均位于 [8N/27,N]。

```math
(t_0,t_1,t_2,t_3)=\left(b,\frac{5b}{4},\frac{7b}{4},2b\right),\qquad
(a_0,a_1,a_2,a_3)=\frac13(70,-112,80,-35),\qquad
\gamma_N:=\frac7{864}\ell_N^4b^4.
```

新命题对任意处在上述支撑的整数 n,m>1 成立；不要求 n+m=N，也不要求两侧互素。它使用真实的整数素数幂结构。

```math
\boxed{
\sum_{j=0}^{3}a_jB_{t_j/L}(n)B_{t_j/L}(m)
+\gamma_NB_{b/L}(n)B_{b/L}(m)
\le\Lambda(n)\Lambda(m).
}
```

因此前已证的完整反射核 K_N(n,m) 逐条目非负，可直接加总。令 H₄^Lob=Σa_jV_N(t_j/L,t_j/L)，得到下列精确无条件增强。

```math
\boxed{
\mathcal H_{4,N}^{\rm Lob}
+\gamma_NV_N(b/L,b/L)\le V_N(0,0).
}
\qquad
\boxed{
G_N^{\rm prime}\ge
\mathcal H_{4,N}^{\rm Lob}
+\gamma_NV_N(b/L,b/L)
-O(\sqrt N\,L^2).
}
```

第一式没有误差。第二式仅使用既有素数幂预算；此处不出现非单位层迁移的 NS·log L/L 损失。后文接入有限 Ratios 模型时，模型校准误差仍须保留。

## 19.2 四点亏损的正系数分解

对整函数 F(z)=Σc_kz^k，定义 D₄(F)=F(0)−Σa_jF(t_j)。设 e₄=∏t_j=35b⁴/8，h_j 为四节点的完全齐次多项式，h₀=1。以下有理恒等式给出全部系数，而不只给余项的符号。

```math
1-\sum_{j=0}^{3}\frac{a_j}{1-t_jx}
=\frac{e_4x^4}{\prod_{j=0}^{3}(1-t_jx)},\qquad
D_4(F)=e_4\sum_{k\ge4}c_kh_{k-4},\qquad
h_1=6b,\quad h_j\ge b^j.
```

若 Y=(Y₀,…,Y₄) 均匀分布于四维单纯形、T=t₀Y₁+⋯+t₃Y₄，则 E[T^k]=24k!h_k/(k+4)!。逐项积分还给正 Peano 核身份 D₄(F)=e₄E[F⁽⁴⁾(T)]/24。下面在真实 Euler 块的上述正级数中保留明确项，获得相对于 F(b) 的统一下界。

## 19.3 整数素数幂的矩比较和统一曲率

记 sinhc(u)=sinh(u)/u，取其在 0 的连续值 1。对素数幂 p^k，令 u=log p/L、ℓ=ku。完成后的 Euler 因子包含如下矩母函数。

```math
Q_{k,u}(z):=
e^{(k-1)uz/2}\operatorname{sinhc}(uz/2)
=\mathbb E e^{zX_{k,u}},\qquad
X_{k,u}\sim{\rm Unif}\!\left[\frac{(k-2)u}{2},\frac{ku}{2}\right].
```

以 ≼ 表示 Taylor 系数逐项比较。k=1 时，上式就是长度 ℓ 的对称均匀分布。k≥2 时，在同一 U∼Unif[0,1] 上取 X=(k−2)u/2+uU、Y=kuU/2，则 X−Y=(k−2)u(1−U)/2≥0。X 的偶矩至少为 Y 的偶矩，后者等于长度 ℓ 的对称均匀分布的偶矩；X 的奇矩也非负。故整数指数给出：

```math
Q_{k,u}(z)\succeq\operatorname{sinhc}(ku z/2)
\qquad(k\in\mathbb Z_{\ge1}).
```

两侧的素因子分别带标签；即使同一个素数同时整除 n,m，也保留两份因子。令 r=ω(n)+ω(m)，可将任意块写成下式。

```math
F_{n,m}(z):=B_{z/L}(n)B_{z/L}(m)
=C_{n,m}z^{r-2}Q_{n,m}(z),\qquad
C_{n,m}=L^2
\prod_{p\mid n}\frac{\log p}{L}
\prod_{q\mid m}\frac{\log q}{L}.
```

```math
Q_{n,m}(z)=
\prod_{p^k\parallel n}Q_{k,\log p/L}(z)
\prod_{q^l\parallel m}Q_{l,\log q/L}(z)
\succeq
\prod_{p^k\parallel n}\operatorname{sinhc}\!\left(\frac{k\log p}{2L}z\right)
\prod_{q^l\parallel m}\operatorname{sinhc}\!\left(\frac{l\log q}{2L}z\right).
```

右侧替代乘积中，每一侧的长度总和至少为 ℓ_N。另一方面，Q_{n,m} 是独立均匀变量之和的矩母函数，总变量支持于 [−log(nm)/(2L),log(nm)/(2L)]⊂[−1,1]。它的全部 Taylor 系数非负，每阶矩又至多为 1，所以 Q_{n,m}≼eᶻ，特别有 Q_{n,m}(b)≤eᵇ。

```math
[z^2]\prod_i\operatorname{sinhc}(\lambda_i z/2)
=\frac1{24}\sum_i\lambda_i^2,\qquad
[z^4]\prod_i\operatorname{sinhc}(\lambda_i z/2)
=\frac1{1920}\sum_i\lambda_i^4
+\frac1{576}\sum_{i<j}\lambda_i^2\lambda_j^2.
```

记 a=ℓ_N。r=2 时两侧各一条长度，四次系数至少为 a⁴/360。r=3 时长度分布为 1+2；单侧总长固定后，四次系数在双因子等分时最小，至少为 a⁴/640。具体地，当单长度与双长度之和都缩为 a 时，令双长度乘积为 v，则四次系数等于 a⁴(1−v/a²)²/360，而 v/a²≤1/4。r=4、5 时用 Cauchy 不等式，二次系数分别至少为 a²/24、5a²/144。

| r=ω(n)+ω(m) | 保留的系数 | D₄(F_{n,m})/F_{n,m}(b) 的下界 |
| --- | --- | --- |
| 2 | Q 的四次系数≥a⁴/360 | 7a⁴b⁴/(576eᵇ)=γ_N |
| 3 | Q 的四次系数≥a⁴/640，乘 h₁=6b | 21a⁴b⁴/(512eᵇ)=(27/8)γ_N |
| 4 | Q 的二次系数≥a²/24 | 35a²b²/(192eᵇ) |
| 5 | Q 的二次系数≥5a²/144，乘 h₁ | 175a²b²/(192eᵇ) |
| r≥6 | 整块从至少四次开始，h_j≥b^j | 35/8 |

表中各行均至少为 γ_N，且 r≥3 时均至少为 (27/8)γ_N。这证明 §19.1，并得到复合数块的更大间隙。这里复合数块指至少一边含两个不同素因子；素数幂仍属于 r=2。

```math
\boxed{
r\ge3\quad\Longrightarrow\quad
D_4(F_{n,m})\ge\frac{27}{8}\gamma_NF_{n,m}(b),\qquad
\sum_j a_jF_{n,m}(t_j)+\gamma_NF_{n,m}(b)
\le-\frac{19}{8}\gamma_NF_{n,m}(b).
}
```

因此自然尺度的复合数质量必然在四点组合中留下定量负贡献。这个结论控制每块的亏损比例；它没有给完整实际 Ratios 误差提供尚缺的尖锐单边界。

## 19.4 接回有限 Ratios 并保留原目标

沿用 E_N(u,v)=R_N^fin(u,v)−M_N^fin(u,v)，A₃=Σa_je^{t_j}>79/80。在 GRH_N 下，只需把已有四点模型校准加上第一个节点的正项，得到：

```math
\widetilde{\mathcal E}_{4,N}
:=\mathcal E_{4,N}^{\rm Lob}
+\gamma_N\mathcal E_N(b,b),
```

```math
\boxed{
G_N^{\rm prime}\ge
\kappa_NNS(A_3+\gamma_Ne^b)
+\widetilde{\mathcal E}_{4,N}
-O_b\!\left(
NS\frac{\log L}{L}+\frac N{L^4}+\sqrt N\,L^2
\right)
\quad(\mathrm{GRH}_N).
}
```

新组合满足 Ẽ₄≥−NS/12 是一个充分条件，但本轮未证明它。也可以不把新增项换成模型，继续保留第十八轮的原误差目标：

```math
G_N^{\rm prime}\ge
\kappa_NNS A_3+\mathcal E_{4,N}^{\rm Lob}
+\gamma_NV_N(b/L,b/L)-o(NS)
\quad(\mathrm{GRH}_N).
```

第十四轮粗数下筛已给一个固定 α>0 的中央单位粗数族，权计数≫_αNS/L²。其各素因子 p≥N^α、因子数有界，故 B_{b/L}(n)≥c_{α,b}L，两边相乘后 V_N(b/L,b/L)≫_bNS。因 γ_N 趋于正常数，本轮补回量是自然尺度的严格正量。原 E₄^Lob≥−NS/12 与新组合条件均仍未证明，也不因算术下界更强就宣称误差估计更容易。

## 19.5 小素因子删除与有限因子扇区

固定 A>0 和 0<α≤1/4。在单位对 n+m=N、(n,N)=1 中，含有 p≤N^α 的素因子者，其真实 Euler 权总贡献在整个固定复圆盘上一致可控。这个删除不要求先取平方自由部分。

```math
\boxed{
\sup_{|z|\le A}
\frac1{NS}
\sum_{\substack{n+m=N,\ (n,N)=1\\P^-(nm)\le N^\alpha}}
w_N(n)\left|B_{z/L}(n)B_{z/L}(m)\right|
\ll_A\alpha+\frac1L.
}
```

证明取 T=max(1,A)，用 Taylor 正性以 B_{T/L}(n)B_{T/L}(m) 控制模长。记 r_q=1−q^{−T/L}、R(v)=∏_{q∣v}r_q。标记 p∣n、p≤N^α，单位条件保证 p∤N；写 n=pv，并精确移除该素数的局部权：

```math
R(pv)=r_pR^{(p)}(v),\qquad
R^{(p)}(v)=\prod_{\substack{q\mid v\\q\ne p}}r_q.
```

即使 p∣v，上式仍只计一次 r_p。对 Q₁(v)=v、Q₂(v)=N−pv 应用 [Henriot 2014 勘误，New Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum-uniform-with-respect-to-the-discriminanterratum.pdf)。取两个区间 (N/(4p),N/(2p)] 与 (N/(2p),3N/(4p)]；它们满足 x≈y≈N/p≥N^{3/4}/4、∥Q₁Q₂∥=N+p≪N。定理参数可固定为 g=2、α₀=δ₀=1/2、ε=1/1600；非负乘法函数≤1，函数类参数独立于 p、N、α。

| 局部素数 q | 根数 | 内部 Euler 因子 |
| --- | --- | --- |
| q∤Np | 2 | 1+2r_q/q |
| q∣N | 1 | 1 |
| q=p | 1 | 1+1/p |

标记 p 的完整局部因子是 1−p⁻²，相对普通单位局部因子的代价至多 8/3。筛积≪S/L²，剩余 Euler 乘积≪_T1。因此固定 p 的贡献≪_TNS·r_p/p，求和得到下式；在 m 上标记的处理相同。

```math
\sum_{p\le N^\alpha}\frac{r_p}{p}
\le\frac TL\sum_{p\le N^\alpha}\frac{\log p}{p}
\ll_T\alpha+\frac1L.
```

另记 U_{N,≥R} 为归一化单位和中仅保留 ω(nm)≥R 的部分。其每块最低次数至少为 R−2。对 T≥max(1,A)，由正系数与已有 U_N(T)≪eᵀ：

```math
\sup_{|z|\le A}|\mathsf U_{N,\ge R}(z)|
\le\left(\frac AT\right)^{R-2}\mathsf U_N(T).
\qquad
\boxed{
\sup_{|z|\le A}|\mathsf U_{N,\ge R}(z)|
\ll\left(\frac{eA}{R-2}\right)^{R-2}
\quad(R-2\ge\max(1,A)).
}
```

因此可以先取有限 R，使高因子数尾部任意小，再取固定小 α，使含小素因子的部分任意小，最后令 N 增大。剩余是有限个素因子均大于 N^α 的真实扇区。此结论定位需估计的有限相关，并未给出它们的尖锐主项或单边常数。

## 19.6 较大正位移的实际均方尾部改进

这一节保留第十二轮未完成权 A_δ=r_δ/δ、r_δ(n)=∏_{p∣n}(1−p⁻δ)，并固定 D=N^{1/4}。新增估计针对真实算术尾部，不使用 GRH 或 Ratios。设 1/L≤δ≤1，则中央支持上的一变量均方满足：

```math
\sum_{n\asymp N}r_\delta(n)^2\ll N\delta.
```

证明用同一 Henriot 上界的一变量情形，函数 F_δ(p^ν)=(1−p⁻δ)²≤1。所得上界为 (N/L)exp(Σ_{p≤N}(1−p⁻δ)²/p)。在 e^{1/δ} 处分段，前段用 (1−p⁻δ)²≤δ²log²p 得 O(1)，后段素数倒数和≤log(δL)+O(1)。这比第十二轮直接使用 r_δ≤1 的均方界多保留一个 δ。

记 a_{δ,D}(n)=Σ_{d∣n,d≤D}μ(d)d⁻δ、b_{δ,D}=r_δ−a_{δ,D}。展开平方后，令 d=ga、e=gc，并放宽 (a,c)=1。对 g≤D 与 g>D 分开，得到更强的双尾估计。

```math
\sum_{n\le N}|b_{\delta,D}(n)|^2
\le N\sum_{d,e>D}\frac{(d,e)}{d^{1+\delta}e^{1+\delta}},
\qquad
\boxed{
\sum_{d,e>D}\frac{(d,e)}{d^{1+\delta}e^{1+\delta}}
\ll\delta^{-3}(1+\delta\log D)D^{-2\delta}.
}
```

具体地，g≤D 时两条 a,c 尾和各为 O(δ⁻¹(D/g)⁻δ)，留下 δ⁻²D⁻²δΣ_{g≤D}g⁻¹；g>D 时用 ζ(1+δ)² 和 Σ_{g>D}g^{−1−2δ}，得到 O(δ⁻³D⁻²δ)。与前述真实均方配合，Cauchy–Schwarz 控制两个交叉项和一个双尾项。

还必须重新控制短 Euler 和向无穷延伸的误差，不能沿用原先较粗的 Nδ⁻⁴D⁻δ 后将它遗漏。先把另一 Möbius 变量求尽，记 H_N(δ)=∏_{p∤N}(1−p^{−1−δ})，则：

```math
\frac{\varphi(N)}N H_N(\delta)
=\frac1{\zeta(1+\delta)}
\prod_{p\mid N}\frac{1-p^{-1}}{1-p^{-1-\delta}}
\le\delta,\qquad
\sum_{d>D}\frac{d/\varphi(d)}{d^{1+\delta}}
\ll\delta^{-1}D^{-\delta}.
```

第二式由 Σ_{d≤x}d/φ(d)≪x 分部求和。故一个变量长、另一个任意的区域，在 δ⁻² 归一化后为 O(δ⁻²D⁻δ)；两长区域另为 O(δ⁻⁴D⁻²δ)，均被下面的实际误差吸收。单位 CRT 主项及 τ(N)D² 计数误差沿用第十二轮，最终得到：

```math
\boxed{
\begin{aligned}
\mathcal U_{N,\delta}
={}&N\kappa_Nm_N(\delta)\\
&+O\!\left(
N\delta^{-3}\sqrt{1+\delta\log D}\,D^{-\delta}
+N\delta^{-5}(1+\delta\log D)D^{-2\delta}
+\tau(N)D^2\delta^{-2}
\right),
\end{aligned}
}
```

```math
m_N(\delta)
=\frac{\varphi(N)}{N\delta^2}
\prod_{p\nmid N}(1-2p^{-1-\delta}),
\qquad D=N^{1/4},\quad L^{-1}\le\delta\le1.
```

这里的推进是实际均方与双尾指数的改进；具体选择 t=δL=12log L 只是供下一节使用。将误差除以 NS，记为 η_N(t)，在 t=C log L 上有：

```math
\eta_N(t)\ll_C
L^{3-C/4}(\log L)^{-5/2}
+L^{5-C/2}(\log L)^{-4}
+N^{-1/2+o(1)}L^2(\log L)^{-2}.
\qquad
t_N=12\log L\ \Longrightarrow\ t_N^2\eta_N(t_N)=o(1).
```

## 19.7 Goldbach 质量是实际复合数和的二阶亏损

定义未完成的归一化实际和 W_N(t)=U_{N,t/L}/(NS)，按两边均为素数幂与其余整数对精确拆成 W_N^pp+W_N^comp。保留 g_N=G_N^u/(NS)。对于 1≤t≤L：

```math
\boxed{
t^2\mathcal W_N^{\rm pp}(t)
=g_N(1-e^{-t})^2
+O\!\left(\frac1L+\frac{L^2}{\sqrt N}\right).
}
```

对真正素数 n,m≈N，使用 L²/(log n log m)=1+O(1/L) 及 (1−n^{-t/L})(1−m^{-t/L})=(1−e^{-t})²+O(1/L)。误差对 1≤t≤L 一致，因为 te^{-ct} 有界。涉及真素数幂的对有 O(√N) 个，乘 t² 后每对权≤L²，给第二项。

置 𝔞_N(t)=κ_Nm_N(t/L)/S。前一节的实际全和估计给出精确的残差定位：

```math
\boxed{
t^2\!\left[\mathfrak a_N(t)-\mathcal W_N^{\rm comp}(t)\right]
=g_N(1-e^{-t})^2
+O\!\left(
t^2\eta_N(t)+\frac1L+\frac{L^2}{\sqrt N}
\right).
}
```

取 t_N=12log L，则右侧误差趋零。还可使用第十二轮已证的 m_N(t/L)/S=1+O(t log L/L)：在当前 t_N 上，乘 t_N² 后这项仍趋零。因此得到一个直接针对实际复合数子和的无条件身份。

```math
\boxed{
g_N=t_N^2\!\left[\kappa_N-\mathcal W_N^{\rm comp}(t_N)\right]+o(1),
\qquad t_N=12\log L.
}
```

上述 o(1) 可具体取为 O((log L)⁻¹/²)。实际尾部乘 t_N² 后的主误差为 O((log L)⁻¹/²)，模型系数替换为 O((log L)⁴/L)，其余除子计数、真素数幂与 e^{−t_N} 项均更小；隐常数对充分大偶数 N 一致。

相应的实质性待证输入是 W_N^comp(t_N)≤κ_N−(c+o(1))/t_N²，其中 c>0 固定。若取得它，才得到 g_N≥c+o(1)。这里只把所需的次主项精确识别出来，并未证明该正亏损。

必须区分实际删除与解析模态变化：若 g_N 有固定正下界，字面删除素数幂对改变全和约 g_N/t_N²，大于本节的 o(t_N⁻²) 误差。因此不能声称复合数截断仍满足同一个高精度主项。它满足的正确公式正是上面的二阶亏损身份。

## 19.8 较大正窗口上的奇偶模态为何仍不可见

第十五轮在额外广义联合输入下出现的固定参数残差，完成后沿对角为 (g−κ)e⁻ᵗ。仅用于分析已有解析约束的比较族可写为 F_g(z)=κeᶻ+(g−κ)e⁻ᶻ，0≤g≤2κ；其偶阶导数为 g，奇阶导数为 2κ−g，均非负。

```math
F_{g_1}(t)-F_{g_2}(t)=(g_1-g_2)e^{-t},\qquad
\sup_{T\le t\le2T}
e^{-t}|F_{g_1}(t)-F_{g_2}(t)|
=|g_1-g_2|e^{-2T}.
```

因此，在这个比较类上，由相对样本恢复零点质量的 Lipschitz 常数至少是 e^{2T}。T=C log L 时，质量差异的相对信号只有 L^{-2C}；本轮虽改进了实际尾部估计，它仍未达到这一精度。这个结论是指定解析方向上的条件数下界，不是实际误差的下界，也不将固定参数的条件生成式擅自延伸到移动窗口。

三角形质量分离与该模态相容。令 τ(x)=(1−|x|)_+、P(z)=∫e^{zx}τ(x)dx，则比较对象可分解如下：

```math
T_g=\kappa\delta_1+(g-\kappa)\delta_{-1},\qquad
T_g^{\rm pp}=g\tau(x)\,dx,\qquad
T_g^{\rm comp}
=\kappa\delta_1+(g-\kappa)\delta_{-1}-g\tau(x)\,dx.
```

复合部分总质量为零，其奇阶导数为 2κ−g、偶数 j≥2 阶导数为 g[1−2/((j+1)(j+2))]，全部非负。改变 g 时，素数三角形的变化 Δg·τ 与复合部分中的 −Δg·τ 抵消，总和只留下 Δg·δ_{−1}。因此，字面删除素数项与在完整解析族中改变奇偶质量是两个不同的操作。

```math
e^{-t}F_g^{\rm comp}(t)
=\kappa-g\frac{(1-e^{-t})^2}{t^2}
+(g-\kappa)e^{-2t}.
```

原子形式也可用有限密度逼近：置 ε=1/L、a=1−3/L，以 [κe^{az}+(g−κ)e^{-az}]P(εz) 代替 F_g。逆 Laplace 对象是两条平移三角形，支撑于 [−1+2/L,1−2/L]，保持非负 Taylor 系数、统一总变差与复参数上界；取 gP(az) 为素数分量后，剩余仍零质量且系数非负。这只检验解析兼容性，不声称实现了真实完整 Euler 平均或其精确端点计数。

## 19.9 绝对系数质量为 3 的竖线重建

第十八轮的无条件界 |U_N(z)|≤C(1+|z|)²e^{|Re z|} 还给出一种稳定的复参数重建。对任意满足该界的整函数 U 和任意 b>0，定义下列显式核。

```math
K_b(v):=
\frac{(2b)^3e^{b+iv}}
{2\pi(b+iv)(b-iv)^3},
\qquad
\boxed{
U(0)=\int_{\mathbb R}K_b(v)\,U(b+iv)\,dv.
}
```

证明对 (2b)³eᶻU(z)/[z(2b−z)³] 沿 Re z=b 向上积分，并向左闭合半圆。闭合区域仅包含 0 的极点；Re z≤b 时 |eᶻU(z)|≪_bC(1+|z|)²，四次分母使弧积分为 O(C/R)。留数即为 U(0)，直线积分绝对收敛。整个论证作用于算术整函数。

```math
|K_b(v)|=\frac{4b^3e^b}{\pi(b^2+v^2)^2},\qquad
\boxed{\int_{\mathbb R}|K_b(v)|\,dv=2e^b=3
\quad\left(b=\log\frac32\right),}

```

```math
\int_{\mathbb R}|K_b(v)|(1+|b+iv|)^2\,dv
=e^b\left(2+\frac{16b}{\pi}+4b^2\right),
```

```math
\boxed{
\left|U(0)-\int_{-V}^{V}K_b(v)U(b+iv)\,dv\right|
\le\frac{8Cb^3e^{2b}}{\pi V}
\left(1+\frac{1+b}{V}\right)^2
\qquad(V>0).
}
```

令 e_N(z)=U_N(z)−κ_Neᶻ。对模型也使用同一身份，便有 g_N−κ_N=∫K_b(v)e_N(b+iv)dv。有限竖窗内的绝对样本误差 ε_N 至多放大为 3ε_N，再加上述尾部；无须增长的插值系数。K_b 是复核，只有 Re e_N 的逐点下界不足以控制该积分。

不存在适用于所有这些函数的实非负替代核：若存在，它的 Fourier 变换应在 [−1,1] 上等于 e^{−bx}，但实测度的变换满足 F(−x)=conj(F(x))，而这个实函数不偶。因而竖线方法仍保留有符号或复误差义务。

## 19.10 无有限聚点的固定复格点也可重建

给出一个不依赖未指定光滑截断的离散版本。取 h=π/2、z_j=b+ijh。令 ρ 为四个 Unif[−1/16,1/16] 概率密度的卷积，χ=1_[−5/4,5/4]*ρ；于是 χ=1 于 [−1,1]，支撑包含于 [−3/2,3/2]。将 χ(x)e^{-bx} 以周期 4 延拓。其 Fourier 系数为：

```math
c_j=\frac12\,\frac{\sinh(5z_j/4)}{z_j}
\left(\frac{\sinh(z_j/16)}{z_j/16}\right)^4,
\qquad
\boxed{
U_N(0)=\sum_{j\in\mathbb Z}c_jU_N(z_j).
}
```

该式将周期函数的 Fourier 展开与 e^{bx}h_N(x) 配对；在 h_N 的支撑上，χ 精确为 1。指数形式的 Fourier 系数约定见 [DLMF §1.8](https://dlmf.nist.gov/1.8)。

```math
|c_j|\le D_b|j|^{-5}\quad(j\ne0),\qquad
D_b:=\frac{16^4\cosh(5b/4)\cosh(b/16)^4}{2h^5},
```

```math
\sum_{|j|>J}|c_j|(1+|z_j|)^2
\le\frac{D_b}{J^2}
\left(h+\frac{1+b}{J}\right)^2
\qquad(J\ge1).
```

因已知竖线增长至多二次，算术截断误差为 O_b(C/J²)。支配求和立即给一个无速率条件定理：

```math
\boxed{
\left[
\forall j\in\mathbb Z,\quad
U_N\!\left(b+\frac{\pi ij}{2}\right)
-\kappa_Ne^{b+\pi ij/2}\longrightarrow0
\right]
\Longrightarrow
g_N-\kappa_N\longrightarrow0.
}
```

这里格点没有有限聚点；紧谱支撑和小于 π 的间距补充了唯一性。一般固定 h<π 也可用周期 2π/h 的光滑延拓得到同类结论。本轮未证明这些实际复样本渐近，更未把它们视为已经建立的 Ratios 输入。

间距 h=π 的结论则不成立。取 F_b(z)=κeᵇsinh z/sinh b，有 F_b(0)=0，而对每个整数 j，F_b(b+ijπ)=κe^{b+ijπ}；其 Taylor 系数仍非负，增长也满足更强界。令 d_N=log2/L、a_N=1−2d_N，并将它正则化为 κeᵇsinh(a_Nz)P(d_Nz)/sinh(a_Nb)，就得到支撑于 [−σ_N,σ_N] 的连续分段线性密度，同时固定临界格点的误差趋零而零点值始终为零。这是对已知解析条件的检验，不是实际 Goldbach 反例。

## 19.11 复参数重建进入实际 Ratios 时新增的义务

正实位移的有限 Ratios 表示不能未经证明就延伸到本节的竖线。置 η=(b+iv)/L=2a+2iδ、s=1/2+it。对原始字符 ψ，使用 [DLMF 25.15.5](https://dlmf.nist.gov/25.15.E5) 的函数方程 L(w,ψ)=X_ψ(w)L(1−w,bar ψ)，精确得到：

```math
\frac{L(s-\eta/2,\psi)}{L(s+\eta/2,\psi)}
=
X_\psi\!\left(\frac12-a+i(t-\delta)\right)
\frac{\overline{L(\frac12+a+i(t-\delta),\psi)}}
{L(\frac12+a+i(t+\delta),\psi)}.
```

v=0 时，额外商的模恰为 1。v≠0 时保留下列两个微观高度之间的模长比。GRH 保证此处分母不为零，但不会使该因子消失；原 T=O(log L) 的共同截断预算需要另证。

```math
\frac{|L(\frac12+a+i(t-\delta),\psi)|}
{|L(\frac12+a+i(t+\delta),\psi)|}.
```

也不能把 §19.9 的左闭合直接作用在固定 s 的 Ratio 被积函数上：关于 z=Lη 的分母可能在 z=2L(ρ−s) 产生极点，GRH 下这些点位于 Re z=0。算术 U_N 整解析与固定积分点的 Ratio 亚纯性必须分别处理。

复参数的真实字符二次式也是双线性的。令 A_{ψ,N}(z)=Σ_nψ(n)B_{z/L}(n)f(n/N)，则实际反射和使用 A_{ψ,N}(z)A_{bar ψ,N}(z)=A_{ψ,N}(z)conj(A_{ψ,N}(bar z))。换成 |A_{ψ,N}(z)|² 会改成 B_z(n)conj(B_z(m))，改变所需的算术对象。

若为恢复模长抵消，改用 L(s−α)/L(s+bar α)，其中 α=(b+iv)/(2L)，Euler 变形参数便变成实数 b/L。其自然归一化系数如下：

```math
n^{iv/(2L)}B_{b/L}(n).
```

在当前中央支撑上，这个修补后的同相反射族只重复原正实样本。由 log(nm)=2L+O(1) 和 U_N(b)≪_b1，可得对有界 v：

```math
\frac1{NS}\sum\nolimits^{\rm u}
w_N(n)B_{b/L}(n)B_{b/L}(m)(nm)^{iv/(2L)}
=e^{iv}U_N(b)+O_b(|v|/L).
```

取共轭相位时则为 U_N(b)+O_b(|v|/L)。所以恢复函数方程模长抵消的这一替换，会同时失去真正复 Euler 变形所携带的信息。

若另行建立复位移的有限表示 NS[U_N(z)−κ_Neᶻ]=E_N^fin(z)+r_N(z)，那么竖线方法需要的桥梁预算应明确写为 ∫_{−V_N}^{V_N}|K_br_N|=o(NS)、V_N→∞。在此前提下，Re∫K_bE_N^fin≥−NS/12 才是一个充分单边输入。这个桥梁和该误差估计均未在本轮证明。

```math
\int_{\mathbb R}\frac{|K_b(v)|}{b^2+v^2}\,dv
=\frac{3e^b}{2b^2}.
```

最后一式给条件性的原始族误差预算：若保留 ψ(−1) 的归一化族差≤Sε_N，则两次 Mellin 积分和位移倒数贡献至多 [3eᵇ/(2b²)]NS·L²M_T²ε_N，其中 M_T=(2π)⁻¹∫_{Γ_T}|Φ(s)||ds|。没有增长的外推系数，但微观高度比值的实际控制仍须补上。

## 19.12 本轮状态和下一项实质输入

| 内容 | 本轮状态 | 尚缺输入 |
| --- | --- | --- |
| 素数幂因子的逐系数比较 | 无条件，使用整数指数 k 的均匀分布矩比较 | 无 |
| 完整四点下界的精确正增强 | H₄^Lob+γ_NV_b≤V₀₀；覆盖非单位项与全部素数幂 | 实际 Ratios 单边误差 |
| 非素数幂块的统一亏损 | D₄≥(27/8)γ_NF(b)，逐块精确 | 完整族中该罚项的定量相关 |
| 小素因子删除 | 固定复盘上 O_A(α+L⁻¹)，无条件 | 有限粗糙扇区的尖锐相关 |
| 高 ω 扇区尾部 | 阶乘型一致上界，无条件 | 剩余低阶扇区的有符号信息 |
| 实际较大位移估计 | 均方保留 δ，双尾保留 D⁻²δ | 仍不能直接传回零位移正性 |
| 实际复合数二阶亏损 | g_N=t_N²[κ_N−W_N^comp(t_N)]+o(1)，t_N=12log L | 一个正的 c/t_N² 缺额 |
| 远正窗的奇偶敏感度 | 指定解析模态的相对信号 e⁻²ᵀ | 真实完整 Euler 族能否排除该方向 |
| 竖线算术重建 | 精确核，绝对系数质量为 3，尾 O(1/V) | 复位移的实际有限 Ratios 桥梁 |
| 固定复格点重建 | h=π/2，明确系数，尾 O(J⁻²) | 各固定格点的实际样本渐近 |
| 复位移模长与共轭修补 | 高度比值及修补退化已精确识别 | 对该高度比值的新估计 |
| 完整 Ratios 与强哥猜 | 尚未证明 | 逐偶数的充分正余量 |

下一步可以围绕两个已经具体化的实际量推进：实四节点上的 E₄^Lob+γ_NE_N(b,b)，以及较大正位移下 W_N^comp(t_N) 相对 κ_N 的 t_N⁻² 亏损。前者已有更强的完整核算术提取，后者已有精确的次主项身份。复竖线重建提供另一种稳定表达，但在证明新增的微观高度比值控制以前，不能替代已完成的实位移有限谱表示。
