# 第十二轮：真实正除子权相关、微位移障碍与完整局部中心化

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮继续检查真实有符号误差，而不再重复第十一轮的模型校准。新增可证明内容有三项：在 δ*=128 loglogN/logN 处，真实正除子权卷积具有无条件渐近式；在目标微位移 δ₀=log⁻⁶N 处，同一短 Möbius 截断在实际素数上的均方误差有显式下界；纳入 N 全部素因子的局部中心化可无条件恢复完整奇异级数的全部 N 依赖，并算出实际素数协方差的方差。函数方程和现有 mollified moment 输入的审查说明，现有步骤仍未给出 E_N≥−N·S(N)/12。

## 12.1 对真实相关和成立的无条件渐近式

沿用第九轮正紧支撑权重 f=fₖ，其中 k 随 N 变化。以下证明只使用其统一有界变差、支撑和中央平台性质。记：

```math
L=\log N,\qquad w(u)=f(u)f(1-u),\qquad
\kappa=\int_0^1w(u)\,du,\qquad \frac5{27}\le\kappa\le\frac13.

```

```math
0\le w\le1,\quad \operatorname{TV}(w)\le4,\quad
\operatorname{supp}w\subset[8/27,19/27],\quad
w(u)=1\quad(11/27\le u\le16/27).

```

对 0<δ≤1，定义真实的正除子权，而非 Ratios 预测系数：

```math
r_\delta(n)=\sum_{d\mid n}\frac{\mu(d)}{d^\delta}
=\prod_{p\mid n}(1-p^{-\delta}),\qquad
A_\delta(n)=\frac{r_\delta(n)}{\delta}\quad(n>1),\qquad A_\delta(1)=0.

```

```math
\mathcal U_{N,\delta}
=\sum_{\substack{1\le n<N\\(n,N)=1}}
w(n/N)A_\delta(n)A_\delta(N-n),\qquad
m_N(\delta)=\frac{\varphi(N)}{N\delta^2}
\prod_{p\nmid N}(1-2p^{-1-\delta}).

```

定理（本轮的实际算术估计）。设 N 为充分大的偶数，D=N^{1/4}。下式无条件成立，隐含常数对当前随 N 变化的权重一致：

```math
\mathcal U_{N,\delta}=N\kappa m_N(\delta)
+O\!\left(
N\delta^{-7/2}D^{-\delta/2}
+N\delta^{-5}D^{-\delta}
+\tau(N)D^2\delta^{-2}
\right).

```

特别取下列较大但仍趋于零的位移：

```math
\delta_*=\frac{128\log L}{L},\qquad
\boxed{\ \mathcal U_{N,\delta_*}
=N\kappa m_N(\delta_*)+O(N/L^4)\ }.

```

这里 m_N(δ) 正是第十一轮支撑在 N 倍数上的系数 m_{N,δ}(N)。同一个系数如今在这个位移范围内得到真实卷积的独立验证。此结论没有调用 RH、GRH 或 Ratios 猜想。

## 12.2 证明：短除子均方尾部与带单位条件的 CRT

```math
a_{\delta,D}(n)=\sum_{\substack{d\mid n\\d\le D}}\frac{\mu(d)}{d^\delta},
\qquad b_{\delta,D}(n)=r_\delta(n)-a_{\delta,D}(n).

```

展开尾部平方并取绝对值，再使用 [d,e]=de/(d,e)，得到：

```math
\sum_{n\le N}|b_{\delta,D}(n)|^2
\le N\sum_{d,e>D}\frac{(d,e)}{d^{1+\delta}e^{1+\delta}}.

```

由于两个除子都超过 D，可同时提取 D^{−δ}。令 d=ga、e=gb、(a,b)=1，余下双级数可以精确求和：

```math
\begin{aligned}
\sum_{d,e>D}\frac{(d,e)}{d^{1+\delta}e^{1+\delta}}
&\le D^{-\delta}
\sum_{d,e\ge1}\frac{(d,e)}{d^{1+\delta/2}e^{1+\delta/2}}\\
&=D^{-\delta}
\frac{\zeta(1+\delta)\zeta(1+\delta/2)^2}{\zeta(2+\delta)}
\ll\delta^{-3}D^{-\delta}.
\end{aligned}

```

利用 0≤rδ≤1、a=r−b，以及反射 n↦N−n，Cauchy–Schwarz 给出卷积替换的绝对误差。加入 (n,N)=1 的限制只会缩小所用的范数：

```math
\frac1{\delta^2}
\left|\sum_{\substack{1\le n<N\\(n,N)=1}}w(n/N)
\bigl(r_\delta(n)r_\delta(N-n)
-a_{\delta,D}(n)a_{\delta,D}(N-n)\bigr)\right|
\ll N\delta^{-7/2}D^{-\delta/2}
+N\delta^{-5}D^{-\delta}.

```

短部分中，d∣n、e∣N−n 和 (n,N)=1 强制 (de,N)=1 及 (d,e)=1。插入单位条件的容斥展开；对每个 ℓ∣rad N，三个同余条件在模 deℓ 下给出唯一剩余类：

```math
\mathbf1_{(n,N)=1}
=\sum_{\ell\mid\operatorname{rad}N}\mu(\ell)\mathbf1_{\ell\mid n},
\qquad
\sum_{n\equiv a\pmod M}w(n/N)
=\frac{N\kappa}{M}+O(1).

```

```math
\sum_{\substack{1\le n<N\\d\mid n,\ e\mid N-n\\(n,N)=1}}w(n/N)
=\frac{N\kappa}{de}\frac{\varphi(N)}N+O(\tau(N)).

```

因此，归一化短卷积为：

```math
\frac{N\kappa}{\delta^2}\frac{\varphi(N)}N
\sum_{\substack{d,e\le D\\(d,e)=1\\(de,N)=1}}
\frac{\mu(d)\mu(e)}{d^{1+\delta}e^{1+\delta}}
+O(\tau(N)D^2\delta^{-2}).

```

δ>0 时双级数绝对收敛。向无穷延拓的误差至多 O(Nδ^{−4}D^{−δ})，可被定理中的第二项吸收；无限级数的局部因子是 1−2p^{−1−δ}。这证明一般估计。最后代入 δ*：

```math
D^{-\delta_*/2}=L^{-16},\qquad D^{-\delta_*}=L^{-32},
\qquad
\tau(N)D^2\delta_*^{-2}=N^{1/2+o(1)}L^2.

```

各项均小于 O(N/L⁴)，且第一项实际上为 O(N L^{−25/2}(log L)^{−7/2})。不再优化 128 或误差指数；本轮关注能够达到的位移尺度。

## 12.3 主系数趋于奇异级数，但主要质量来自非素数项

系数可改写成在 δ=0 连续的 Euler 乘积；偶数 N 排除了非分歧乘积中的 p=2 退化：

```math
m_N(\delta)
=[\delta\zeta(1+\delta)]^{-2}\frac{\varphi(N)}N
\prod_{p\mid N}(1-p^{-1-\delta})^{-2}
\prod_{p\nmid N}\left(1-\frac1{(p^{1+\delta}-1)^2}\right).

```

```math
\left|\log\frac{m_N(\delta)}{\mathfrak S(N)}\right|
\ll\delta(1+B_N),\qquad
B_N=\sum_{p\mid N}\frac{\log p}{p-1}\ll\log L.

```

最后一个界可在 p=L 处分开：小素数部分用 Chebyshev 上界及分部求和，大素数部分由 Σ_{p∣N}log p≤L 控制。因此统一有：

```math
m_N(\delta_*)=\mathfrak S(N)
\left(1+O\!\left(\frac{(\log L)^2}{L}\right)\right),

```

```math
\mathcal U_{N,\delta_*}
=N\kappa\mathfrak S(N)
+O\!\left(\frac{N\mathfrak S(N)(\log L)^2}{L}+\frac N{L^4}\right).

```

必须保留两类误差的区别：O(N/L⁴) 对应精确系数 m_N(δ*)；把它换成 S(N) 会产生上式较大的相对误差。

这仍不推出素数对下界。对于支撑中的素数 p≈N，权重与 von Mangoldt 权重的比值为：

```math
\frac{A_{\delta_*}(p)}{\log p}
=\frac{1-e^{-\delta_*\log p}}{\delta_*\log p}
\sim\frac1{128\log L}\longrightarrow0.

```

经典上界筛给出素数对数 ≪N·S(N)/L²，可参见 [Tao，254A Notes 4，Exercise 25(i)](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)。因 Aδ≤δ⁻¹，真实素数对在本卷积中的贡献满足：

```math
\mathcal U_{N,\delta_*}^{\mathrm{prime,prime}}
\ll\frac{N\mathfrak S(N)}{\delta_*^2L^2}
\ll\frac{N\mathfrak S(N)}{(\log L)^2}
=o(N\mathfrak S(N)).

```

至少一项为真素数幂 p^j（j≥2）的整数对，贡献至多 O(√N·L·δ*⁻²)=o(N)。因此已证主项的 1−o(1) 质量来自至少一项含两个不同素因子的整数对。rδ 对每个 n>1 都为正；这里没有 Ω(n) 有界的支撑条件，不能把这个结果称为固定阶几乎素数定理。

## 12.4 在目标微位移，短截断的实际素数误差很大

这一步给出实际下界，而不只是指出上界失效。取中央平台内固定区间 J；其中任何整数 p 若为素数，都不整除 N：

```math
J=[5N/12,\,9N/20]\subset[11N/27,\,16N/27],
\qquad w(p/N)=1,\quad p>D,\quad p\nmid N.

```

理由是 N/p∈[20/9,12/5]，其中没有整数。对这些素数，短除子和只留下除子 1：

```math
a_{\delta,D}(p)=1,\qquad b_{\delta,D}(p)=-p^{-\delta}.

```

素数定理给出 J 中素数个数 ≍N/L。因此下界已经在真实卷积所用的单位限制与权重内成立：

```math
\sum_{\substack{1\le n<N\\(n,N)=1}}
w(n/N)|b_{\delta,D}(n)|^2
\ge\sum_{p\in J}p^{-2\delta}
\gg \frac NL e^{-2\delta L}.

```

```math
\delta_0=L^{-6}
\quad\Longrightarrow\quad
\sum_{\substack{1\le n<N\\(n,N)=1}}w(n/N)
\left|A_{\delta_0}(n)-\frac{a_{\delta_0,D}(n)}{\delta_0}\right|^2
\gg NL^{11}.

```

这阻断了当前 sharp Möbius 截断加小均方尾部的转移办法。它没有给真实有符号卷积误差作下界，也没有排除两个交叉项与长长项之间的抵消，更没有排除其他除子逼近。

目标微位移与原计数的算术连接也可单独精确记录。由第十轮的统一点态界，设 ε=δL²/2，则 |Aδ(n)−Λ(n)|≤ε。利用 Chebyshev 的 Σ_{n≤N}Λ(n)≪N，两个乘积之差的和为 O(Nε+Nε²)，不必用 Λ≤L 对全部整数求粗界。

```math
\left|\mathcal U_{N,\delta}
-\sum_{\substack{1\le n<N\\(n,N)=1}}
w(n/N)\Lambda(n)\Lambda(N-n)\right|
\ll N\delta L^2+N\delta^2L^4.
```

中央支撑中，非单位的非零项只能由某个 p∣N 的幂产生，每个 p 至多两个幂，故原卷积与其单位部分只差 O(L²)。于是目标位移处无条件有：

```math
\boxed{\ \mathcal U_{N,\delta_0}=G_N+O(N/L^4),\qquad \delta_0=L^{-6}\ }.
```

因此，大位移与微位移确实是同一个实际相关和的两个尺度。现有渐近式没有控制这两个尺度间的差；要进入 Goldbach 目标，需要保留尾部的有符号结构。

| 位移 | δ·log N | 素数上 Aδ(p)/Λ(p) | 本轮实际控制 |
| --- | --- | --- | --- |
| δ*=128 loglogN/logN | 128 loglogN→∞ | 渐近于 1/(128 loglogN) | 无条件相关和渐近式；素数对仅占 o(1) 质量 |
| δ₀=log⁻⁶N | log⁻⁵N→0 | 趋于 1 | 同一短截断的归一化均方误差至少 ≫Nlog¹¹N；有符号抵消仍未控制 |

## 12.5 纳入 N 全部素因子的无条件局部中心化

为避免固定对数 Ramanujan 截断丢掉 N 的大素因子，另构造一个保留全部 N 依赖的有限局部模型。它的估计只对小模数调用素数分布定理。记：

```math
z=\frac14\log L,\qquad P(z)=\prod_{p\le z}p,\qquad
W=\operatorname{lcm}(\operatorname{rad}N,P(z)),\qquad
\lambda=\frac W{\varphi(W)},

```

```math
\mathcal A=\{1\le n<N:(n(N-n),W)=1\},\qquad
a=\prod_{\substack{p\le z\\p\nmid N}}\frac{p-2}{p-1},\qquad
\mathfrak S_z(N)=\lambda a.

```

```math
\mathfrak S_z(N)
=\prod_{p\mid N}\frac p{p-1}
\prod_{\substack{p\le z\\p\nmid N}}\frac{p(p-2)}{(p-1)^2}.

```

所有 p∣N 的正局部因子都已包含；余下只漏掉绝对可和的非分歧尾部。对全部偶数 N 一致有：

```math
\frac{\mathfrak S_z(N)}{\mathfrak S(N)}
=\prod_{\substack{p>z\\p\nmid N}}
\left(1-\frac1{(p-1)^2}\right)^{-1}
=1+\varepsilon_{N,z},\qquad
0\le\varepsilon_{N,z}\ll\frac1{z\log z}.

```

这里误差有确定的非负符号。O(1/z) 可直接求和得到，显示的稍强版本仅用 Chebyshev 上界及分部求和。

```math
T_j=\sum_{n\in\mathcal A}w(n/N)\Lambda(n)^j\quad(j=0,1,2),
\qquad \eta=\int_0^1w(u)\log u\,du.

```

对每个固定 A>0，以下三个真实矩无条件成立；j=0 时将 Λ⁰理解为 1：

```math
\begin{aligned}
T_0&=N\kappa\,a/\lambda+O_A(NL^{-A}),\\
T_1&=N\kappa a+O_A(NL^{-A}),\\
T_2&=Na(\kappa L+\eta)+O_A(NL^{-A}).
\end{aligned}

```

T₀ 的证明对 p∣N 禁止一个剩余类，对 p≤z 且 p∤N 禁止两个剩余类。容斥产生至多 2^{ω(N)}3^{π(z)}=N^{o(1)} 个等差数列，每个有统一 O(1) 的有界变差计数误差。所得密度恰为 a/λ。

T₁ 只在模 P(z) 的既约类上使用 Siegel–Walfisz；P(z)=L^{1/4+o(1)}≤L^{1/2}。额外的 p∣N、p>z 限制，只能从 Λ 和中删去 p 的幂；每个 p 在支撑内至多两个幂，合计 O(L)。无需在大模数 W 或 rad N 上使用素数定理，也未增加 GRH 假设。外部输入见 [Koukoulopoulos, The Distribution of Prime Numbers, Theorem 12.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)。

T₂ 在素数上使用 Λ(n)²=Λ(n)log n，再对 w(n/N)log n 使用同一加权素数定理；真素数幂造成 O(√N·L²) 误差。这些证明对当前权重一致，因为其支撑和总变差具有统一界。

局部限制对原 Goldbach 卷积的损失也可直接控制。任何被删掉的非零项，至少一边为某个 p∣W 的幂，而 log W≤log N+log P(z)≪L：

```math
G_{\mathcal A}
=\sum_{n\in\mathcal A}w(n/N)\Lambda(n)\Lambda(N-n),
\qquad 0\le G_N-G_{\mathcal A}\ll L^2.

```

## 12.6 实际协方差、降低后的方差与精确缺口

用确定的局部密度 λ 中心化真实 von Mangoldt 值，并定义反射差分能量：

```math
\begin{aligned}
K&=\sum_{n\in\mathcal A}w(n/N)(\Lambda(n)-\lambda)(\Lambda(N-n)-\lambda),\\
V&=\sum_{n\in\mathcal A}w(n/N)(\Lambda(n)-\lambda)^2,\\
\mathcal D&=\sum_{n\in\mathcal A}w(n/N)(\Lambda(n)-\Lambda(N-n))^2.
\end{aligned}

```

由于 A 对 n↦N−n 不变，且 w 对称，前节三个矩给出：

```math
\boxed{G_N=N\kappa\mathfrak S_z(N)+K+O_A(NL^{-A})},

```

```math
\boxed{V=N\mathfrak S_z(N)
\left[\kappa\left(\frac L\lambda-1\right)+\frac\eta\lambda\right]
+O_A(NL^{-A})},\qquad
\boxed{K=V-\frac12\mathcal D}.

```

N/2 不属于 A，因此这个反射相关在当前大偶数范围内没有固定点对角。上式的 V 则仍是实际边际方差，不能因反射没有固定点就将它删除。

Mertens 乘积与在 p=L 处的分拆给出 log z≪λ≪log L。上界中 p>L 的因子全部整除 N，故 Σ1/p≤1/log L；不会多出一个 log z 因子。因此方差获得真实的统一缩减：

```math
V\sim \frac{\kappa N\mathfrak S(N)L}{\lambda},
\qquad
V\ll\frac{N\mathfrak S(N)L}{\log z}
\asymp\frac{N\mathfrak S(N)\log N}{\log\log\log N}.

```

结合第十一轮 GRH_N 下对真实 Ratios 误差的识别，得到：

```math
\boxed{E_N
=K+\kappa N(\mathfrak S_z(N)-\mathfrak S(N))+O(N/L^2)}.

```

这一式中的局部矩、协方差定义及方差估计全是无条件的；只有将它们与第十一轮的有限谱残差 E_N 认同，使用原有 GRH_N。

非负性只能给 K≥−NκS_z+O_A(NL^{−A})，代入时正 Euler 余量恰好抵消，仍只有 E_N≥−NκS+O(N/L²)。Gram/Cauchy 的 K≥−V 更弱，量级仍差 L/λ。

为清楚记录符号与误差，令 R_N 为满足下式的实际余项；这里 |R_N|≪N/L²。则目标 E_N≥−N·S(N)/12 精确等价于后一不等式：

```math
E_N=V-\frac{\mathcal D}{2}
+\kappa N(\mathfrak S_z(N)-\mathfrak S(N))+R_N,
\qquad |R_N|\ll N/L^2,

```

```math
\mathcal D\le
2V+2\kappa N(\mathfrak S_z(N)-\mathfrak S(N))
+\frac{N\mathfrak S(N)}6+2R_N.

```

如欲给出独立的充分条件，应在右侧预留 −C·N/L² 的误差预算，而不能把未知符号的 O 项当成可用正余量。单靠原卷积非负，允许的差分能量则是 2V+2NκS_z+O_A(NL^{−A})；两者在 N·S(N) 主尺度上的间距为：

```math
2N\mathfrak S(N)\left(\kappa-\frac1{12}\right)
\in\left[\frac{11}{54},\,\frac12\right]N\mathfrak S(N).

```

这段缺口不依赖局部 Euler 尾部，约占主方差的 λ/L。新的中心化确实降低了无符号方差，也把剩余问题放到实际素数的反射差分能量上；它尚未跨过需要的单边系数。

## 12.7 函数方程的相关消去：可去零点之后仍有指数因子

固定分母参数 c,d，在分母不为零的区域考虑完整原始字符族的模型误差。用 a,b 表示分子参数，并引入法向变量 z 与切向变量 v；为保留复参数，以下记切向变量为 ξ：

```math
a=\frac{1+z}{2}+\xi,\qquad b=\frac{1+z}{2}-\xi,\qquad
h_e(z,\xi)=X_{q,e}(1-b)X_{q,e}(1-a).

```

反射 (a,b)↦(1−b,1−a) 恰为 z↦−z。普通误差 E 与奇偶有符号误差 E⁻ 的精确关系是：

```math
E^-(z,\xi)
=\frac{2E(-z,\xi)-(h_0+h_1)E(z,\xi)}{h_0-h_1},
\qquad h_0(0,\xi)=h_1(0,\xi)=1.

```

```math
h_0-h_1
=-4q^z(2\pi)^{-z-1}\Gamma(a)\Gamma(b)\sin(\pi z/2),
\qquad
\partial_z(h_0-h_1)(0,\xi)=-\frac{\pi}{\cos(\pi\xi)}.

```

定义局部解析完成误差 C=(h₀h₁)^{1/4}E，四次根在 z=0 取值 1。分子在 z=0 的精确零点可以除掉；微分后的公式为：

```math
\mathcal C(z,\xi)=(h_0h_1)^{1/4}E(z,\xi),\qquad
\boxed{E^-(0,\xi)=\frac{4\cos(\pi\xi)}{\pi}
\,\partial_z\mathcal C(0,\xi)}.

```

```math
\xi=iv\quad\Longrightarrow\quad
E^-(0,iv)=\frac{4\cosh(\pi v)}{\pi}\,
\partial_z\mathcal C(0,iv).

```

因此，真实相关关系已经消除了表面的 0/0，但仍需要对完成误差的法向导数给出相应小的算术估计，或者直接控制其有符号加权积分。本计算不把两个误差当成独立向量，也不声称实际 L 函数误差一定达到这个放大因子。函数方程与模型关系来源于 [Gou–Wang–Xu, §§3.1–3.3](https://arxiv.org/html/2611.18825v1)；以上法向微分是本轮代入计算。

## 12.8 现有 mollified moment 输入：单段倒数逼近的定量审计

审查直接能用于固定导子的已证定理。[Bui–Pratt–Robles–Zaharescu, Theorem 1.1](https://arxiv.org/pdf/1808.10803) 在素数导子 q 下给出按奇偶分开的移位二阶矩，任意 Dirichlet 多项式长度 q^θ，固定 0<θ<51/101；实位移 O(1/log q)、虚位移 O(log q)，归一化误差有 q 的幂次节省。它不直接包含两个倒数 L 因子。

为检查用经典单段 mollifier 替换倒数的办法，只需考察 t=0。设 ξ>0 固定，P 为固定实多项式，P(0)=0、P(1)=1：

```math
\sigma=\frac12+\frac{\xi}{\log q},\qquad y=q^\theta,\qquad
M_{\sigma,P}(\chi)=
\sum_{n\le y}\frac{\mu(n)\chi(n)}{n^\sigma}
P\!\left(\frac{\log(y/n)}{\log y}\right).

```

用 ⟨·⟩₊ 表示素数模 q 的偶本原字符平均。[Bui, Lemma 3.3](https://arxiv.org/pdf/1006.0930) 的移位一阶矩给出 ⟨L(σ,χ)M_{σ,P}(χ)⟩₊=1+o(1)。将其与 BPRZ 的两个二阶矩主项结合，可推导下式；这是本轮由原定理作出的计算，并非论文直接陈述的公式：

```math
\left\langle|L(\sigma,\chi)M_{\sigma,P}(\chi)-1|^2\right\rangle_+
=
\frac{1-e^{-2\xi}}{2\xi\theta}
\int_0^1 e^{-2\xi\theta(1-x)}P'(x)^2\,dx+o(1).

```

更具体地，写 P_m=P(log(y/m)/log y)、h=ξ/log q，二阶矩的两个主项分别为下面两项，外加 o(1)；X_q(h) 是偶字符 gamma 因子的乘积，满足 X_q(h)=e^{−2ξ}(1+O(1/log q))。

```math
\zeta(1+2h)\sum_{m,n\le y}\frac{\mu(m)\mu(n)P_mP_n}{[m,n]^{1+2h}}
+
X_q(h)\zeta(1-2h)\sum_{m,n\le y}
\frac{\mu(m)\mu(n)P_mP_n(m,n)^{1-2h}}{mn}.
```

插入 P 的 Mellin 表示后，两个算术双级数分别具有下列 zeta 商，剩余 Euler 乘积 H₊、H₋ 在原点附近解析，且 H₊(0,0,0)=H₋(0,0,0)=1。固定剖面下，标准 Mellin 展开把这些解析因子的非恒定部分归入 o(1)。

```math
\frac{\zeta(1+2h+u+v)}
{\zeta(1+2h+u)\zeta(1+2h+v)}H_+(h,u,v),
\qquad
\frac{\zeta(1+2h+u+v)}
{\zeta(1+u)\zeta(1+v)}H_-(h,u,v).
```

核查推导的关键是令 h=ξ/log q。双 Mellin 主核化为下式；第一项给 P(1)²=1，第二项经 Laplace 表示给上式的导数能量：

```math
\frac{(2h+u)(2h+v)-e^{-2\xi}uv}{2h(2h+u+v)}
=1+\frac{(1-e^{-2\xi})uv}{2h(2h+u+v)}.

```

在绝对连续剖面类中，加权 Cauchy–Schwarz 可精确优化；固定多项式在相应加权 H¹ 范数下可逼近最优剖面。因此固定多项式类的下确界为：

```math
\inf_P V_{\xi,\theta}(P)
=\frac{1-e^{-2\xi}}{e^{2\xi\theta}-1},\qquad
P_*(x)=\frac{1-e^{-2\xi\theta x}}{1-e^{-2\xi\theta}}.

```

P* 通常不是多项式；上述说的是可逼近的下确界。定理应用时 θ 和多项式先固定，不允许 θ 随 q 向端点移动而直接沿用误差。

在高导子素数 q∣N 子族中，(1/L+δ₀)log q→1。先固定 θ<51/101，再取 θ 的端点极限，所得下确界仍为正：

```math
\frac{1-e^{-2}}{e^{102/101}-1}>0.

```

这说明这种标准单段 Möbius 剖面的 unsigned L² 替换误差不会消失。它不能与 E_N 所需的 1/12 直接比较：两者归一化与交叉项不同。此结论也不覆盖全部合数导子、所有 mollifier，或有符号误差的真实抵消；并非每个 N 都含有这样的素数导子。

[Dickinson, Theorems 1.2–1.3](https://arxiv.org/pdf/2211.06264) 的一般导子结果具有平滑 t 积分，要求 T≫q^ε。当前窗口 T=O(loglogN)、q=N^{1−o(1)} 不满足这一前提，不能把该定理移入本轮有限框。这里只记录已核查定理的适用范围，不把有限文献核查说成穷尽性不存在结论。

## 12.9 本轮结论与下一条需要证明的算术估计

| 对象 | 本轮结果 | 条件与限度 |
| --- | --- | --- |
| δ*=128 loglogN/logN 的真实正除子权卷积 | Nκm_N(δ*)+O(N/log⁴N) | 无条件；主质量来自非素数项 |
| 目标微位移与原 Goldbach 计数 | Uδ₀=G_N+O(N/log⁴N) | 无条件；目标确为同一真实相关和 |
| δ₀=log⁻⁶N 的同一短截断 | 实际素数已给归一化均方下界 ≫Nlog¹¹N | 无条件；不排除有符号抵消 |
| 含 N 全部素因子的局部密度与前三矩 | S_z/S=1+o(1)，两个线性项独立算清 | 无条件；只用小模数素数分布 |
| 实际反射协方差 | G_N=NκS_z+K+可控误差；V≈NκS·L/λ | 无条件；较低方差仍大于 N·S 尺度 |
| K 与有限 Ratios 残差 E_N 的对应 | E_N=K+Nκ(S_z−S)+O(N/log²N) | 使用原有 GRH_N |
| 函数方程相关零点的除去 | 得到完成误差的法向导数公式 | 解析恒等式；未给导数的算术小量界 |
| 标准单段 mollifier 的最优化缺陷 | 素数导子子族中下确界保持正值 | 已证矩公式的推论；不是所有替换法的否定 |
| E_N≥−N·S(N)/12 | 仍未证明 | 需要实际反射能量或有符号 Ratios 的额外单边估计 |

下一步的算术重点是对实际 D 能量取得超出非负性基线的单边改进，主尺度所需节省为 2N·S(N)(κ−1/12)。另一个等价的解析方向是保留奇偶符号，直接估计有限 Ratios 积分，或估计完成误差法向导数的对应加权平均。大位移渐近式、有限 Euler 正性和标准短 mollifier 的绝对误差，均未提供这段节省。完整强哥猜及本路线的逐点充分目标仍保留为未证。
