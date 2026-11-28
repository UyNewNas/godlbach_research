# 第二十二轮：正对数标记的实际评价与素数行密度定位

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮在真实共同 N 的算术和上新增两项无条件估计。其一，复合数 Euler 权可精确分配为非负的素数幂标记，小标记块能评价到 o(N·S/t)，并确定 −κ_NN·S/t 的次项；剩余块完整保留两个素数权。其二，真实素数行的阶梯 Laplace 密度在正半轴内部具有任意固定对数节省，其右分支有一致有界总变差并集中到质量 κ_N 的右端点。两项估计仍未给出长相关的充分单边界。

## 22.1 非负的对数标记恒等式

沿用 §21 的 N、L=log N、S=𝔖(N)、w_N、κ_N、g_N^prime 与 H_δ。令 F_δ(n)=∏_{q|n}(1−q⁻δ)，但明确约定 F_δ(1)=1；A_δ(n)=F_δ(n)/δ 只在 n≥2 时使用。

```math
\boxed{
F_\delta(m)\log m
=\sum_{cd=m}F_\delta(d)\Lambda(c)(1-c^{-\delta})
\qquad(m\ge2).
}
```

证明可逐素数幂核对，也可对下式取对数导数后比较系数。与直接的 Möbius 截断不同，标记恒等式的每一项都非负。

```math
\sum_{m\ge1}\frac{F_\delta(m)}{m^s}
=\frac{\zeta(s)}{\zeta(s+\delta)},\qquad
-\frac{d}{ds}\log\frac{\zeta(s)}{\zeta(s+\delta)}
=\sum_{c\ge1}\frac{\Lambda(c)(1-c^{-\delta})}{c^s}
\quad(\Re s>1).
```

固定 t=16log L、δ=t/L、C=N^(5/16)，并记 r_N=κ_Nh_N(δ)/S。5/16 用于匹配本轮的绝对尾预算；它不是新的分布水平极限。

## 22.2 实际复合数和的正块分解

```math
\begin{aligned}
\mathcal J_N(C)
={}&\frac1\delta
\sum_{\substack{p+m=N\\p\ {\rm prime}\\(p,N)=1}}
\frac{w_N(p)\log p}{\log m}
\sum_{\substack{cd=m\\c\le C}}
F_\delta(d)\Lambda(c)(1-c^{-\delta}),\\
\mathcal K_N^{\rm prime}(C)
={}&\sum_{\substack{d\ge2\\(d,N)=1}}A_\delta(d)
\sum_{\substack{c>C\\p=N-dc\ {\rm prime}\\(p,N)=1}}
w_N(p)\log p\,
\frac{\Lambda(c)(1-c^{-\delta})}{\log(dc)}.
\end{aligned}
```

中央支撑保证 m≥8N/27>C，因此小标记 c≤C 必有 d≥2，J_N 完全来自复合数。一个整数可以贡献多个正标记；J_N 的质量比例不等于一个不相交整数集合的占比。

```math
\begin{aligned}
\mathcal H_{N,\delta}^{\rm comp}
&=\mathcal J_N(C)+\mathcal K_N^{\rm prime}(C)+\mathcal P_N,\\
\mathcal P_N
&=\frac1\delta
\sum_{\substack{p+m=N,\ (p,N)=1\\p\ {\rm prime}\\m=q^a,\ a\ge2}}
w_N(p)\log p\,
\frac{\Lambda(m)(1-m^{-\delta})}{\log m},\\
0\le\mathcal P_N&\ll\frac{\sqrt N L^2}{t}.
\end{aligned}
```

P_N 正是复合数中 d=1 的标记，即第二侧为真素数幂的部分。它没有被遗漏，也没有把旧 comp 定义改成只含平方自由数。

## 22.3 小标记的模数合并与 BV

先把 J_N 中的 1/log m 换成 1/L，所得量记为 J̄_N。由正标记恒等式、中央支撑及 §21.3 的 H_δ≪N·S，改变为 O(N·S/L)。展开 F_δ(d)=Σ_{e|d}μ(e)e⁻δ 后，实际模数是 ce。

```math
\begin{aligned}
\overline{\mathcal J}_N(C)
&=\frac1{\delta L}\sum_{\substack{c\le C\\(c,N)=1}}
\Lambda(c)(1-c^{-\delta})
\sum_{\substack{d\ge1\\N-cd\ {\rm prime}\\(N-cd,N)=1}}
w_N(N-cd)\log(N-cd)F_\delta(d),\\
a_{C,\delta}(r)
&=\sum_{\substack{ce=r\\c\le C}}
\Lambda(c)(1-c^{-\delta})\mu(e)e^{-\delta},\\
|a_{C,\delta}(r)|
&\le\sum_{c\mid r}\Lambda(c)=\log r.
\end{aligned}
```

取 D=N^(1/2)L⁻¹²，先保留 e≤D/c。Vaughan 的[最大前缀 Bombieri–Vinogradov 版本，第 3 页](https://personal.science.psu.edu/rcv4/Bombieri.pdf)及 TV(w)≤4 给出下式；可直接使用真素数 θ 版本。合并系数的 log r 与外面的 1/L 抵消，未产生第二个素数相关的替代假设。

```math
\overline{\mathcal J}_{N,\rm trunc}(C)
=\frac{\kappa_NN}{\delta L}
\sum_{\substack{c\le C\\(c,N)=1}}
\Lambda(c)(1-c^{-\delta})
\sum_{\substack{e\le D/c\\(e,N)=1}}
\frac{\mu(e)e^{-\delta}}{\varphi(ce)}
+O\!\left(\frac{N}{\delta L^6}\right).
```

这里小标记 c 的 Λ(c) 一直保留在外层；展开后内层只要求 N−cer 为素数，确实是一项等差数列素数和。不能把同样步骤直接用于尚未展开、且需要保留两个素数条件的大标记块。

## 22.4 绝对长尾已经小于所需的一阶精度

```math
\begin{aligned}
|E_{\rm tail}|
&\le\frac1\delta\sum_{c\le C}\Lambda(c)
\sum_{d\le N/c}\sum_{\substack{e\mid d\\e>D/c}}e^{-\delta}\\
&\le\frac N\delta\sum_{c\le C}\frac{\Lambda(c)}c
\sum_{e>D/c}e^{-1-\delta}\\
&\ll N\delta^{-2}D^{-\delta}
\sum_{c\le C}\Lambda(c)c^{\delta-1}\\
&\ll N\delta^{-3}(D/C)^{-\delta}.
\end{aligned}
```

最后一步只用 Chebyshev 上界和部分求和。延长上一节的主项至全部 e≥1，误差更小一个 L 因子；可用 φ(ce)≥φ(c)φ(e) 及 Σ_{e>R}μ²(e)e⁻δ/φ(e)≪δ⁻¹R⁻δ 核对。

```math
\delta^{-3}(D/C)^{-\delta}
=\frac{L^3}{t^3}
\exp\!\left(-\frac3{16}t+12\delta\log L\right)
=\frac{1+o(1)}{t^3}.
```

因此实际长尾为 O(N/t³)，归一化后为 O(t⁻³)，已经比检测 Goldbach 质量所需的 1/t 精度小。这个结论不依赖剩余因子取素数的渐近式。

## 22.5 精确局部密度与小标记的次项

```math
\boxed{
\sum_{\substack{e\ge1\\(e,N)=1}}
\frac{\mu(e)e^{-\delta}}{\varphi(q^ae)}
=
\delta h_N(\delta)
\frac{q-q^{-\delta}}{q^a(q-1-q^{-\delta})}
\qquad(q\nmid N).
}
```

证明将 q∤e 与 q|e 两种项分开：局部和为 (1−q⁻¹⁻δ)/φ(qᵃ)，其余素数恢复 h_N，并除去原来的 q 因子。因为 N 偶，参与的 q≥3，分母不会出现 q=2、δ→0 的退化。

```math
\begin{aligned}
\mathfrak B_N(C,\delta)
&=\sum_{\substack{q^a\le C\\q\nmid N}}
\log q\,(1-q^{-a\delta})
\frac{q-q^{-\delta}}{q^a(q-1-q^{-\delta})},\\
\overline{\mathcal J}_N(C)
&=\frac{\kappa_NNh_N(\delta)}L\,\mathfrak B_N(C,\delta)
+O\!\left(N\delta^{-3}(D/C)^{-\delta}
+\frac{N}{\delta L^6}\right).
\end{aligned}
```

相对于 Λ(c)/c 的局部修正总共为 O(1)；删除 q|N 的贡献为 O(B_N)=O(log L)。由 Σ_{n≤x}Λ(n)/n=log x+O(1) 分部求和，得一致的精确次项。

```math
\mathfrak B_N(C,\delta)
=\log C-\frac{1-C^{-\delta}}\delta+O(\log L).
```

```math
\boxed{
\frac{\mathcal J_N(N^{5/16})}{NS}
=r_N\left[
\frac5{16}-\frac{1-e^{-5t/16}}t
\right]+O(t^{-3}).
}
```

这是一项实际共同 N 的正块评价：主项约为 (5/16)κ_NN·S，−r_NN·S/t 的下一项也已确定。保留 r_N 时局部校正精确；若换成 κ_N，其差 O((log L)²/L) 在这里可吸收到 O(t⁻³)，但这不允许在 §21.3 更精细的总和公式中作同样替换。

同一证明适用于任意固定 0<α<1/2：取 C=N^α、t=A_αlog L，A_α≥max(16,3/(1/2−α))，右侧的 5/16 换为 α 即可。因此当前 5/16 是一个已固定的可用分块，不是需要继续微调的小数指标。

## 22.6 剩余正块完整保留两个素数权

```math
\boxed{
\begin{aligned}
\mathcal K_N
={}&\sum_{\substack{d\ge2\\(d,N)=1}}A_\delta(d)
\sum_{\substack{c>N^{5/16}\\(c,N)=1\\N-dc\ge2}}
\Lambda(c)\Lambda(N-dc)w_N(N-dc)\\
&\hspace{25mm}\times\frac{1-c^{-\delta}}{\log(dc)}.
\end{aligned}
}
```

将第一侧的真素数权换为 Λ(N−dc) 只增加真素数幂。正标记恒等式保证每个第二侧整数的全部标记质量至多 A_δ(m)≤δ⁻¹，故增加量 O(√N L²/t)，可以并入当前预算。Λ(c) 中的素数幂属于标记恒等式本身；若另删大标记中的真素数幂，其倒数尾也远小于 N·S/t³，但本式不需要这一步。

```math
\begin{aligned}
\frac{\mathcal H_{N,\delta}^{\rm comp}}{NS}
&=r_N\left[\frac5{16}-\frac{1-e^{-5t/16}}t\right]
+\frac{\mathcal K_N}{NS}+O(t^{-3}),\\
g_N^{\rm prime}
&=r_N\left[\frac{11}{16}t+1-e^{-5t/16}\right]
-\frac{t\mathcal K_N}{NS}+O(t^{-2}).
\end{aligned}
```

```math
\boxed{
\frac{\mathcal K_N}{NS}
\le\frac{11}{16}r_N+\frac{r_N-1/12}{t}
\quad\Longrightarrow\quad
g_N^{\rm prime}\ge\frac1{12}-O(t^{-2}).
}
```

充分上界尚未证明。仅从已知 g_N^prime≥0 得到的是 K_N/(NS)≤r_N[11/16+(1−e⁻⁵ᵗ/¹⁶)/t]+O(t⁻³)，恰停在零素数对质量的边界。所缺的是再压出固定的 1/t 份额。大标记 c>N^(5/16) 允许 d 到 N^(11/16)；即使某个 d<√N，内层仍要求 c 与 N−dc 两个线性式同时具有素数权。

## 22.7 真实素数行的阶梯密度

为避免与 Dickman 函数 ρ 混淆，把本节的实际密度记为 𝔥_N。以下构造包含所有第二侧整数，不删去非平方自由数。

```math
\begin{aligned}
a_m&=\frac{\log m}{2L},&
F_m(x)&=\sum_{\substack{d\mid m\\d\le\sqrt m\,N^{-x}}}\mu(d),\\
\mathfrak h_N(x)
&=\frac L{NS}
\sum_{\substack{p+m=N\\p\ {\rm prime}\\(p,N)=1}}
w_N(p)\log p\,F_m(x).
\end{aligned}
```

由 Σ_{d|m}μ(d)=0，先对 Re z>0 积分，再用整函数延拓。阶梯在跳点处的单点取值不影响积分。

```math
\begin{aligned}
\int_{\mathbb R}e^{zx}F_m(x)\,dx
&=\frac1z\sum_{d\mid m}\mu(d)
e^{z(a_m-\log d/L)},\\
\operatorname{supp}F_m
&\subseteq
\left[a_m-\frac{\log\operatorname{rad}(m)}L,\ a_m\right]
\subseteq[-1/2,1/2],\\
\mathsf H_N(z)
&=\int_{-1/2}^{1/2}e^{zx}\mathfrak h_N(x)\,dx.
\end{aligned}
```

z=0 取可去值。密度有符号；此处没有宣称全密度的一致总变差界。负半区可以对全部 m 直接换为长余因子，不需要平方自由特例。

```math
\begin{aligned}
F_m(-y)
&=-\sum_{\substack{d\mid m\\d>\sqrt m\,N^y}}\mu(d)
=-\sum_{\substack{e\mid m\\e<\sqrt m\,N^{-y}}}\mu(m/e),\\
\mathfrak h_N(-y)
&=-\frac L{NS}
\sum_{\substack{p+ed=N\\p\ {\rm prime},\ (p,N)=1\\
e<dN^{-2y}}}
w_N(p)\log p\,\mu(d)
\qquad(y>0).
\end{aligned}
```

原阈值的 ≤ 对应负半区公式的严格 <。固定 y>0 时，e≪N^(1/2−y)，d≫N^(1/2+y)；虽然 e 小，μ(d) 仍与 N−ed 的素数条件耦合。若 m=qᵃ、a≥2，其非零 Möbius 除子只有 1、q，故它在负半区内部的贡献精确为零。

## 22.8 对 N 一致的互素 Möbius 部分和

```math
\begin{aligned}
M_N^\flat(D)&=\sum_{\substack{d\le D\\(d,N)=1}}\frac{\mu(d)}{\varphi(d)},
& m_0(X)&=\sum_{n\le X}\frac{\mu(n)}n,\\
\beta_N(p^j)&=
\begin{cases}
p^{-j},&p\mid N,\\
-\dfrac1{p^j(p-1)},&p\nmid N
\end{cases}
\quad(j\ge1),\\
\mathbf1_{(d,N)=1}\frac{\mu(d)}{\varphi(d)}
&=\left(\frac{\mu(n)}n*\beta_N\right)(d).
\end{aligned}
```

β_N 按乘法延拓且 β_N(1)=1。逐素数比较即可证明卷积式。对 0<τ≤min(1/4,1/log L)，其绝对指数矩一致有界：

```math
\begin{aligned}
\sum_{k\ge1}|\beta_N(k)|k^\tau
={}&\prod_{p\mid N}(1-p^{-1+\tau})^{-1}\\
&\times\prod_{p\nmid N}
\left(1+\frac1{(p-1)(p^{1-\tau}-1)}\right)
\ll\frac N{\varphi(N)}\ll S.
\end{aligned}
```

非 ramified 乘积在 τ≤1/4 时一致收敛。ramified 乘积相对 N/φ(N) 的对数增量至多 CτΣ_{p|N}log p/p^(1−τ)。按 p≤L² 与 p>L² 分开，前者 O(log L)，后者至多 L(L²)^(−1+τ)≤e²/L，因此增量 O(1)，没有把固定 N 的常数当成一致常数。

经典零点自由区的 Mertens 估计可从 [Lee–Leong，Theorem 1.1](https://arxiv.org/pdf/2208.06141) 核对。对 M₀(X)=Σ_{n≤X}μ(n) 的指数衰减作部分求和，并用 1/ζ(1+s)→0，得到 m₀(X)≪exp(−c√log X)；对数多项式因子吸收入稍小的 c。下面的一致互素推广由本节卷积推出。

```math
\begin{aligned}
M_N^\flat(D)&=\sum_{k\le D}\beta_N(k)m_0(D/k),\\
M_N^\flat(D)&\ll S\exp(-c_1\sqrt{\log D})
\qquad\left(D\ge\exp((\log L)^2)\right),\\
M_N^\flat(D)&\ll_{\epsilon,A}SL^{-A}
\qquad(D\ge N^\epsilon,\ \epsilon,A>0\ {\rm fixed}).
\end{aligned}
```

证明在 k=√D 处分开：前段使用 m₀ 的衰减与 Σ|β_N|≪S；后段取 τ=(log D)^(−1/2)，使用上一式的指数矩，得到 S·D^(−τ/2)。同一卷积还控制端点分析所需的绝对矩。

```math
\begin{aligned}
B_N&=\sum_{p\mid N}\frac{\log p}{p-1}\ll\log L,\\
\sum_{k\ge1}|\beta_N(k)|\log k&\ll S(1+B_N),\\
I_0(N):=\int_1^\infty |M_N^\flat(D)|\,\frac{dD}{D}
&\ll S,\\
I_1(N):=\int_1^\infty |M_N^\flat(D)|\log D\,\frac{dD}{D}
&\ll S(1+B_N),\\
\int_1^\infty M_N^\flat(D)\,\frac{dD}{D}&=S.
\end{aligned}
```

绝对矩由 ∫|m₀(u)|(1+log u)du/u<∞、卷积换序与 β_N 的前两矩给出。最后的带符号恒等式可由 Σ_{(d,N)=1}μ(d)/(φ(d)d^η)=ηh_N(η) 作部分和积分，再令 η↓0；绝对可积保证极限合法，h_N(0)=S。

## 22.9 BV 直接评价实际密度的正半区

对固定 d，把阶梯条件写成 p≤N−d²N^(2x)。于是内层是 p≡N mod d 的素数和，只增加一个随 d、x 移动的上端点。Vaughan 的最大前缀 BV 已包含这样的上端点；w_N 乘区间指示函数后总变差仍一致有界。令 M_N^♭(D)=0 对 D<1。

```math
\boxed{
\mathfrak h_N(x)
=\frac L{NS}\int_0^N w_N(y)
M_N^\flat\!\left(\sqrt{N-y}\,N^{-x}\right)\,dy
+O_{A,\epsilon}(L^{-A})
\quad(\epsilon\le x\le1/2).
}
```

这里 ε>0 固定，w_N 按连续变量理解。模数上界 O(N^(1/2−ε))；若逐项保留 BV 误差，则为 O_A(L^(1−A)/S+N^(−ε)L⁷/S+L²/(NS))，最后一项覆盖中央支撑内删去 p|N 的可能例外。端点区域 D<1 使用精确的零值，不套用大 D 的渐近。

```math
\boxed{
\sup_{\epsilon\le x\le1/2-\epsilon}
|\mathfrak h_N(x)|
\ll_{\epsilon,A}L^{-A}
\qquad(0<\epsilon<1/4,\ A>0\ {\rm fixed}).
}
```

因为此时阈值至少为常数乘 N^ε，可应用上一节的一致 Möbius 估计。也可量化两端薄层：对每个固定 A，选 B_A>A+7，再选足够大的 C_A（令 c₁√C_A>A+1 并留余量），便有

```math
\sup_{\displaystyle
 B_A\frac{\log L}{L}\le x\le
 1/2-C_A\frac{(\log L)^2}{L}}
|\mathfrak h_N(x)|\ll_A L^{-A}.
```

这一式只消去指定的内部区间。它没有控制 x≈0 的收缩薄层，更不允许先在固定 x 上取极限，再把整个中央薄层直接丢弃。

## 22.10 右分支总变差与端点质量

固定 0<ε<1/2，令 D_m=√mN⁻ε。对 BV 主项作 D=√(N−y)N⁻ˣ 的换元，dx=−dD/(LD)。这给出三个互相补足的实际测度结论：

```math
\begin{aligned}
P_N(\epsilon):=\int_\epsilon^{1/2}\mathfrak h_N(x)\,dx
&=\kappa_N+O_{A,\epsilon}(L^{-A}),\\
\int_\epsilon^{1/2}|\mathfrak h_N(x)|\,dx&\ll_\epsilon1,\\
\int_\epsilon^{1/2}(1/2-x)|\mathfrak h_N(x)|\,dx
&\ll_\epsilon\frac{1+B_N}{L}
\ll_\epsilon\frac{\log L}{L}.
\end{aligned}
```

净质量使用 ∫₁^∞M_N^♭(D)dD/D=S，再用 D_m≈N^(1/2−ε) 处的尾衰减。总变差与一阶距离分别由 I₀、I₁ 控制：保留未归一化的 y 积分时，换元后的系数为 1/(N·S)。

```math
\begin{aligned}
\int_\epsilon^{1/2}|\mathfrak h_N(x)|\,dx
&\le\frac1{NS}\int_0^N w_N(y)
\int_1^{D_{N-y}}|M_N^\flat(D)|\frac{dD}{D}\,dy
+O_{A,\epsilon}(L^{-A}),\\
\frac12-x
&=\frac{\log D-\tfrac12\log((N-y)/N)}L.
\end{aligned}
```

中央支撑使第二行中的 log((N−y)/N) 一致有界。于是对 [ε,1/2] 上任意 Lipschitz 测试函数 φ，

```math
\boxed{
\begin{aligned}
\int_\epsilon^{1/2}\phi(x)\mathfrak h_N(x)\,dx
={}&\kappa_N\phi(1/2)\\
&+O_\epsilon\!\left(
\operatorname{Lip}(\phi)\frac{1+B_N}{L}\right)
+O_{A,\epsilon}\!\left(\|\phi\|_\infty L^{-A}\right).
\end{aligned}
}
```

这证明远离原点的整个右分支集中到 κ_Nδ_{1/2}，不仅是内部逐点趋零。结论局限于右分支；没有得到全区间一致总变差。由 §21.5 的 |H_N(iv)|≪1+|v| 可得全族在 H^(−s) 中有界（s>3/2）；结合固定支撑，存在分布意义的子列极限。若 κ_N→κ、g_N^prime→g，则任何这样的极限都具有

```math
\boxed{
\mathfrak h=\kappa\delta_{1/2}+T,\qquad
\operatorname{supp}T\subseteq[-1/2,0],\qquad
\langle T,1\rangle=g-\kappa.
}
```

这里沿 N_j→∞ 取子列，§21.5 的增长常数对 N 一致。固定任一 s>3/2，Hilbert 空间 H^(−s) 的弱序列紧性即可给出分布子列；不需要同时对所有 s 抽取。总质量 〈T,1〉使用一个在 [−1/2,1/2] 邻域恒为 1 的固定光滑紧支撑函数定义，从而合法传递极限。T 可以是一般分布。模型的 T=(g−κ)δ_{−1/2} 是相容例子；本轮没有证明实际剩余项也只能位于左端点。原点及其收缩邻域仍在允许的剩余支撑内。

## 22.11 长 Möbius 相关与 Ratios 投影的对应

右分支结论也给出一个直接的标量剩余项。仍令 D_m=√mN⁻ε，定义

```math
\begin{aligned}
\mathcal T_N(\epsilon)
&=\sum_{\substack{p+m=N\\p\ {\rm prime}\\(p,N)=1}}
w_N(p)\log p
\sum_{\substack{d\mid m\\d>D_m}}\mu(d)\log\frac d{D_m},\\
P_N(\epsilon)
&=\frac1{NS}
\sum_{\substack{p+m=N\\p\ {\rm prime}\\(p,N)=1}}
w_N(p)\log p
\sum_{\substack{d\mid m\\d\le D_m}}\mu(d)\log\frac{D_m}d,\\
\mathsf H_N(0)&=P_N(\epsilon)-\frac{\mathcal T_N(\epsilon)}{NS}.
\end{aligned}
```

最后一式由 Λ(m)=−Σ_{d|m}μ(d)log d 与 Σ_{d|m}μ(d)=0 精确推出。结合右分支质量及真素数幂预算，

```math
\begin{aligned}
G_N^{\rm prime}
&=\kappa_NNS-\mathcal T_N(\epsilon)
+O_{A,\epsilon}(NSL^{-A})+O(\sqrt N L^2),\\
\mathcal T_N(\epsilon)
&=\sum_{\substack{p+ed=N\\p\ {\rm prime},\ (p,N)=1\\
d>eN^{-2\epsilon}}}
w_N(p)\log p\,\mu(d)
\left[\frac12\log\frac de+\epsilon L\right].
\end{aligned}
```

求和区域内方括号为正，而 μ(d) 的符号未被控制；ed 和 e 都没有平方自由限制。在 §21 的 GRH_N 假设下，对照已经闭合的素数行复窗口恒等式得到

```math
\boxed{
\mathcal W_N^{\rm row}
=-\mathcal T_N(\epsilon)
+O\!\left(\frac{NS}{\sqrt{\log L}}\right).
}
```

若能证明 T_N(ε)≤N·S/12，就得到 g_N^prime≥κ_N−1/12−o(1)≥11/108−o(1)。该单边界尚未证明。短除子主项与长 Möbius 余项的整体分解在早期轮次已有；这里的标量身份是与它的相容性校准，不能作为新的破奇偶估计。新内容在于 §§22.9–22.10 对实际密度的点态抵消、总变差及端点定位。

## 22.12 正模型的全部有序标记可以一致延拓

回到 §21 的正因子模型，固定 0≤g≤2κ、粗数参数 u>1，记 c_b(g)=κ+(g−κ)(−1)^(b−1)。第 b 层在 Σs_i=1、s_i≥1/u 的坐标单纯形上，测度为 c_b(g)/b! 乘 ∏s_i⁻¹ds；它的总质量是 M_g(u)=κuω(u)+(g−κ)ρ(u−1)。这里始终使用坐标单纯形测度，不混入 Euclidean 表面积系数。

标记 k 个不同且有序的因子 x₁,…,x_k，记 A=1−Σx_i，并令 P_k 为有序标记测度。组合系数 b!/(b−k)! 恰好消去原来的 b!。对非空剩余因子部分，

```math
\begin{aligned}
g_k&=\kappa+(-1)^k(g-\kappa),\\
P_k(dx_1\cdots dx_k)
&=\frac{M_{g_k}(uA)}A
\prod_{i=1}^k\frac{dx_i}{x_i},
\qquad x_i\ge1/u,\ A\ge1/u.
\end{aligned}
```

还必须保留 A=0 的终止层：在 Σx_i=1 的面上，它的系数是 c_k(g) 乘 ∏x_i⁻¹ 的坐标面测度，没有 k! 分母。若删掉此层，就会丢失素数原子及最后一个因子。

```math
\begin{aligned}
\int y\,P_{k+1}(dx,dy)
&=\left(1-\sum_{i=1}^kx_i\right)P_k(dx),\\
H_k&=\left(\prod_{i=1}^kx_i\right)P_k,\\
\int H_{k+1}(dx,dy)
&=\left(1-\sum_{i=1}^kx_i\right)H_k(dx).
\end{aligned}
```

第一式逐配置由剩余因子的对数份额总和等于 A 得到，包含终止层。在实际有限 N 的因子坐标里，应保留 ℓ=log m/L，右侧为 (ℓ−Σx_i)，而不能把有限 N 的 ℓ 精确写成 1。删除已标记因子后仍是 p+q₁⋯q_kc=N，不会变成 p+c=N。

```math
H_1(dx)
=g\,\delta_1(dx)
+\mathbf1_{\{1/u\le x\le1-1/u\}}
\frac{M_{2\kappa-g}(u(1-x))}{1-x}\,dx.
```

该对数标记测度的总质量为 M_g(u)。若 M_g(u)>0，归一化后以概率 g/M_g(u) 在 x=1 终止，否则剩余参数 v=u(1−x)∈[1,u−1] 的密度为 M_{2κ−g}(v)/(vM_g(u))；下一步参数 g 切换为 2κ−g。每次 u 至少减少 1，因此这是一致的有限标记过程，g=0 也允许。这里只建立因子模型内部全部标记守恒，未构造共同整数 N 的算术实现。

## 22.13 模型对新小标记估计的精确响应

这一节直接检验新估计是否已经排除了零素数对模型。对 t>0，定义 k_t(s)=(1−e⁻ᵗˢ)/s，k_t(0)=t，以及 W_g(t)=κ+(g−κ)e⁻ᵗ。对固定 0<α<1，定义

```math
\begin{aligned}
J_g^{\le\alpha}(t)
=\frac1t\sum_{b\ge1}\frac{c_b(g)}{b!}
\int_{\sum s_i=1}
\prod_{i=1}^bk_t(s_i)
\sum_{i=1}^b s_i\mathbf1_{\{s_i\le\alpha\}}\,ds.
\end{aligned}
```

这正是 Euler 权对数份额的小标记泛函。标记一个 x=s_i 后，剩余层的参数翻转，因为 c_{r+1}(g)=c_r(2κ−g)。令剩余总和 A=1−x，换元 s_j=Av_j；坐标测度贡献 A^(r−1)，核贡献 A^(−r)，而模型和本身贡献 tA。因此恰好消去外面的 1/t，得到

```math
\boxed{
\begin{aligned}
J_g^{\le\alpha}(t)
&=\int_0^\alpha(1-e^{-tx})
 W_{2\kappa-g}(t(1-x))\,dx\\
&=\kappa\left[\alpha-\frac{1-e^{-\alpha t}}t\right]
+(\kappa-g)P_\alpha(t),\\
P_\alpha(t)
&=\frac{e^{-t}}t(e^{\alpha t}-1-\alpha t)
=\frac{e^{-(1-\alpha)t}-e^{-t}}t-\alpha e^{-t}.
\end{aligned}
}
```

所有换序由 0≤k_t≤t、0≤c_b≤2κ 及 Σ_b 2κtᵇ/[b!(b−1)!]<∞ 直接保证；没有调用未截断逆因子边际，也没有偷换 u→∞ 极限。对 0<α<1，有 0<P_α(t)<e^(−(1−α)t)/t。

```math
\boxed{
P_{5/16}(16\log L)
=\frac{L^{-11}}{16\log L}
-L^{-16}\left(\frac5{16}+\frac1{16\log L}\right).
}
```

因此整个 0≤g≤2κ 模型族，包括 g=0，在新小标记泛函上的差异只有 O(L⁻¹¹/log L)，小于任意固定 t⁻ᴬ。实际公式中的 r_N−κ_N=O((log L)²/L) 也比本轮 O(t⁻³) 预算小；所以 §22.5 的实际评价连同 −κ/t 次项，仍与全模型族相容。这不等于模型实现了有限 N 的局部校正或 p+m=N。

端点 α=1 需要单独处理：α↑1 的左极限只得到复合数部分 W_g^comp(t)；在 α=1 处还须加入素数原子 g(1−e⁻ᵗ)/t，才恢复完整 W_g(t)。这一跳跃正是小标记观察尚未直接捕获的素数质量。

## 22.14 本轮状态与下一项真实目标

| 项目 | 本轮得到的结论 | 边界 |
| --- | --- | --- |
| 正对数标记 | 所有整数的精确非负分配 | 标记可重叠，不等于整数比例 |
| 小标记 J_N | 实际共同 N 上，主项及 −r_N/t 次项，误差 O(t⁻³) | 无条件；仍容纳 g=0 模型 |
| 剩余正块 K_N | 完整保留 Λ(c)Λ(N−dc)，精确恢复 g_N^prime 到 O(t⁻²) | 所需 1/t 严格缺额未证 |
| 实际正半区密度 | 内部任意固定对数节省 | 中央薄层不在此结论内 |
| 右分支端点质量 | 总变差 O(1)，一阶距离 O(log L/L)，净质量 κ_N | 不主张全区间总变差 |
| 长 Möbius 投影 | T_N 的精确算术式，GRH_N 下 W_row=−T_N+o(N·S) | 没有新增 T_N 单边界 |
| 模型的有序标记 | 正测度层级、终止层与守恒完整相容 | 仍不是共同 N 的算术实现 |
| 完整 Ratios 与强哥猜 | 尚未证明 | 保留全部条件边界 |

下一项实际目标已经固定：对 §22.6 的 K_N，在保留 Λ(c)Λ(N−dc) 的前提下，证明其上界比零素数对边界至少低固定的 N·S/t；或者对 §22.11 的 T_N／W_row 建立另一种充分单边控制。右端点的无条件定位与小标记的精细主项已经完成，继续工作应直接作用于这些长相关，不再把一般因子删除守恒、绝对小标记主项或已有复窗口表示当成最后缺口。
