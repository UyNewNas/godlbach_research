# 第十七轮 固定正移位窗重建素数权与共同短窗 Ratios

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮把上一轮的负移位谱尾问题转为一个可以完整控制的外推问题：只在固定正参数区间 [b,2b] 取值，用缓慢增加的 Chebyshev–Lobatto 节点重建负移位，并进一步直接重建 B₀=Λ。点态插值、算术二次式和族均方的误差均有明确预算；GRH_N 下所有正移位可在同一高度 T=O(loglog N) 截断。由此得到直接对应真实素数对计数的新有限 Ratios 组合。其尖锐单边误差仍未证明；字面负移位零点和在同一高度外的尾界也未被这项替代表示证明。

## 17.1 固定窗口、沿用权重与本轮参数

沿用 L=log N、f=f_{k_N}、w_N(n)=f(n/N)f(1−n/N)、κ=∫f(u)f(1−u)du、S=S(N) 与 NS=N·S(N)。权重满足 0≤f≤1、支撑于 [8/27,3/4]、∫f=1/3、TV(f)≤2，以及 5/27≤κ≤1/3。令 b>0 固定；主线可直接取 b=log(3/2)，故所有新节点仍位于既有自然正移位范围。以下参数 u、v 为无量纲参数，实际 L 函数位移为 u/L、v/L。

```math
c_0=\log(9/8),\qquad
k_N=2\lceil24\log L\rceil,\qquad
T=\frac{2k_N}{c_0},\qquad
\ell=\log(k_N+2),\qquad
B=10,\qquad
K=\left\lceil\frac{2(B+2)\log L}{\log\log L}\right\rceil.
```

所有结论均针对充分大的偶数 N；本轮不提取数值起点。插值定理本身允许任意固定 B>0；为与沿用的 k_N 及有限积分尾部同时配合，下文统一实例化为 B=10。算术插值不使用 GRH；真实 L 比值移线使用 GRH_N；显式 Ratios 模型的校准不使用 GRH。

## 17.2 全局整函数增长：允许插值阶数随 N 增长

对 n≥2，令 r=ω(n)，并以可去值定义 z=0。B_z(1)=0。第十三轮的正 Taylor 结构可写成以下精确乘积，sinhc(0)=1。指数中的 log(n/rad(n)) 非负，所以所有 Taylor 系数非负。

```math
B_z(n)=\frac{n^{z/2}}{z}\prod_{p\mid n}(1-p^{-z})
=z^{r-1}\!\left(\prod_{p\mid n}\log p\right)
\exp\!\left(\frac z2\log\frac n{\operatorname{rad}(n)}\right)
\prod_{p\mid n}\operatorname{sinhc}\!\left(\frac{z\log p}{2}\right),
\qquad B_0(n)=\Lambda(n).
```

置 F_n(w)=B_{w/L}(n)。对实数 h>0，乘积中只保留任一素因子项，其余项都至多为 1，得到 ∏(1−p^{−h/L})≤(h/L)log n。结合 Taylor 系数非负，得到对整个复平面有效的增长界。这里不是只对每个固定复圆盘分别成立的界。

```math
\boxed{\quad
|F_n(w)|\le F_n(|w|)
\le(\log n)e^{|w|\log n/(2L)}
\le L e^{|w|/2},
\qquad 1\le n\le N,\quad w\in\mathbb C.
\quad}
```

因此后面可在半径约 K 的圆上使用 Cauchy 估计，即使 K→∞ 也不需要额外的一致性假设。

## 17.3 固定正窗口上的显式重建公式

```math
u_j=\frac b2\left(3-\cos\frac{j\pi}{K}\right)
\in[b,2b],\qquad
\ell_j(x)=\prod_{\substack{0\le r\le K\\r\ne j}}
\frac{x-u_r}{u_j-u_r},
\qquad
a_j=\ell_j(0),\qquad \beta_j=\ell_j(-b).
```

u₀=b、u_K=2b，且节点递增。对 x=0 或 −b，ℓ_j(x) 的符号为 (−1)^j。多项式 T_K(3−2u/b) 在这些节点的值也是 (−1)^j，因此插值公式给出精确的系数绝对和。

```math
D_K^{(0)}:=\sum_{j=0}^K|a_j|=T_K(3)
=\frac{(3+2\sqrt2)^K+(3-2\sqrt2)^K}{2},
\qquad
D_K^{(-)}:=\sum_{j=0}^K|\beta_j|=T_K(5)
\le(5+2\sqrt6)^K.
```

这里使用的 Chebyshev 显式公式见 [DLMF 18.5.1](https://dlmf.nist.gov/18.5.E1)；系数绝对和的恒等式由上述节点符号和多项式插值直接推出。对任何支撑于 [b,2b]、对次数≤K 的多项式精确重建零点值的线性公式，把 T_K(3−2u/b) 代入即可得到总变差至少 T_K(3)。本构造在这一明确类别内达到该下界；这不表示已优化真实 Ratios 误差。

令 m=K+1。对实数 x∈[−b,2b]，在中心 x、半径 2m 的圆上使用 §17.2，得到 |F_n^(m)(x)|/m!≤L eᵇ(e/(2m))ᵐ。实变量插值余项分别乘 ∏u_j≤(2b)ᵐ 或 ∏(b+u_j)≤(3b)ᵐ，因而：

```math
\boxed{\quad
\sup_{n\le N}\left|\Lambda(n)-\sum_{j=0}^K a_j B_{u_j/L}(n)\right|
\le Le^b\left(\frac{eb}{K+1}\right)^{K+1},
\quad}
```

```math
\boxed{\quad
\sup_{n\le N}\left|B_{-b/L}(n)-\sum_{j=0}^K\beta_j B_{u_j/L}(n)\right|
\le Le^b\left(\frac{3eb}{2(K+1)}\right)^{K+1}.
\quad}
```

固定 b、B，采用 §17.1 的 K 后，这两个误差对充分大 N 均至多 L⁻ᴮ。与此同时，两种系数绝对和都只增长为 L^{o(1)}。无需在节点数之外再额外乘 K²：二次组合的完整系数绝对和就是 D_K²。

```math
K+1=O_B\!\left(\frac{\log\log N}{\log\log\log N}\right),
\qquad
D_K^{(0)},D_K^{(-)}
\le L^{\,O_B(1/\log\log L)}=L^{o(1)}.
```

相同余项估计应用于 e^{u/2} 和 e^{−u/2} 时不含前面的 L。因此零点重建同时保留正、负指数方向；负点重建则交换相应指数。

```math
\sum_j a_j e^{u_j/2}=1+O_b(L^{-B-1}),
\qquad
\sum_j a_j e^{-u_j/2}=1+O_b(L^{-B-1}),
\qquad
\sum_j\beta_j e^{\pm u_j/2}=e^{\mp b/2}+O_b(L^{-B-1}).
```

若仍需上一轮 O_b=(B_{b/L}+B_{−b/L})/2，令 d_j=(β_j+1_{j=0})/2 即可；其系数绝对和为 (T_K(5)+1)/2，模型标量为 cosh(b/2)。但本轮主线直接重建 Λ，因而无需再付出 O(b²NS) 的奇数—奇数提取损失。节点全部为正，系数交替有符号；不把这个插值公式称为正组合。

## 17.4 两个核的精确行和与算术二次误差

本节区分无符号 Gram 核 K_N⁺ 与带 ψ(−1) 的反射核 K_N⁻。对 1≤n,m≤N，定义 D_N(n,m)=∏_{p∣N,p∣nm}p^{v_p(N)}。局部原始字符正交给出以下两个精确公式。

```math
K_N^\pm(n,m)
=\frac1{\varphi(N)}\sum_{q\mid N}\sum_{\psi\bmod q}^{*}
\begin{cases}1,&+,\\ \psi(-1),&-,\end{cases}
\psi(n)\overline{\psi(m)}
=
\begin{cases}
\mathbf1_{N/D_N(n,m)\mid n-m}/\varphi(D_N(n,m)),&+,\\
\mathbf1_{N/D_N(n,m)\mid n+m}/\varphi(D_N(n,m)),&-.
\end{cases}
```

```math
\sum_{m=1}^N K_N^\pm(n,m)
=\frac N{\varphi(N)}=:R_N,\qquad
C_2R_N\le\mathfrak S(N)\le R_N.
```

行和可以逐素数核对：若 p∣n，pᵉ 个 m 的局部总量为 p/(p−1)；若 p∤n，一个匹配单位剩余类贡献 1，其余 p^{e−1} 个非单位剩余类共贡献 1/(p−1)。两个核逐条目都非负；K_N⁺ 是 Gram 核，K_N⁻ 一般不是半正定核。单位限制下，反射核的行和为 1。

记 f_n=f(n/N)，并令 Q_N[h]=Σ_{n,m}K_N⁻(n,m)f_nf_m h(n)h(m)，对本节实值 h 使用此记号。若 |ĥ(n)−h(n)|≤ε，直接展开两个交叉项，用条目非负、对称性和精确行和，可得：

```math
|Q_N[\widehat h]-Q_N[h]|
\le
2\varepsilon R_N\sum_{n\le N}f_n|h(n)|
+\varepsilon^2R_N\sum_{n\le N}f_n.
```

目标 h=Λ 时，只需无条件 Chebyshev 界 Σ_{n≤N}Λ(n)≪N。目标为 B_{−b/L} 或 O_b 时，使用第十六轮已证的 Σf_nB_{b/L}(n)≪_bN 和绝对值支配。故误差为 O_b(NS(ε+ε²))，没有插值系数绝对和的放大。单位版的同一误差更小，为 O_b(N(ε+ε²))。

```math
\boxed{\quad
\sum_{i,j=0}^K a_i a_j
V_N(u_i/L,u_j/L)
=
V_N(0,0)+O_b(NSL^{-B}).
\quad}
```

沿用完整核与单位核的素数幂修正，V_N(0,0)=G_N^{prime}+O(√N L²)。因此本轮已经无条件把真实素数对计数重建为固定正移位窗上的混合算术二次式，误差为 O_b(NSL⁻ᴮ+√N L²)。此处没有使用 Ratios 猜想。

## 17.5 族均方桥梁：单独使用无符号 Gram 核

```math
\|X\|_{\rm av}^2
:=\frac1{\varphi(N)}
\sum_{q\mid N}\sum_{\psi\bmod q}^{*}|X_\psi|^2,
\qquad
A_\psi(u):=\sum_{n\le N}\psi(n)f_nB_{u/L}(n).
```

K_N⁺ 的 Schur 界给任意复序列 r_n 的均方估计。它来自行列和，且保留所有原始导子，不需要逐个字符的点态抵消。

```math
\left\|\sum_{n\le N}\psi(n)r_n\right\|_{\rm av}^2
\le R_N\sum_{n\le N}|r_n|^2.
```

```math
\left\|A_\psi(0)-\sum_j a_jA_\psi(u_j)\right\|_{\rm av}
+\left\|A_\psi(-b)-\sum_j\beta_jA_\psi(u_j)\right\|_{\rm av}
\ll_b\sqrt{NS}\,L^{-B}.
```

另由 B_{b/L}≤Le^{b/2}、其已证单均值，以及 ΣΛ²≤LΣΛ，得到目标振幅的均方尺度 O_b(NSL)。任意模长≤1 的字符乘子二次式可用 Cauchy–Schwarz 传递，代价 O_b(NS(L^{1/2−B}+L^{−2B}))。对实际反射二次式，§17.4 的逐条目论证给出更强的 O_b(NSL⁻ᴮ)。这两条误差传递各用其适用的核，不把 K_N⁻ 的条目非负误写成半正定。

## 17.6 GRH_N 下共同短窗口的正移位表示

对 u∈[b,2b]，置 z=u/L>0，仍使用未正规化比值 Q_{z,ψ}(s)=L(s−z/2,ψ)/L(s+z/2,ψ)。先作完整 Mellin 移线，再截取共同中心线段 Γ₀={1/2+it:−T≤t≤T}。主字符极点始终保留。

```math
M(u)=\frac{N^{1+u/(2L)}\Phi(1+u/(2L))}
{(u/L)\zeta(1+u/L)},\qquad
I_\psi^T(u)=\frac1{2\pi i(u/L)}
\int_{\Gamma_0}\mathcal Q_{u/L,\psi}(s)N^s\Phi(s)\,ds.
```

```math
A_\psi(u)
=\mathbf1_{q=1}M(u)+I_\psi^T(u)+\tau_\psi(u),
\qquad
\sup_{\substack{q\mid N,\ \psi\ {\rm primitive}\\u\in[b,2b]}}
|\tau_\psi(u)|
\ll_b\sqrt N\,L\,\frac{2^{-k_N}}{k_N}.
```

共同高度不依赖于字符的良好零点高度。原因是：在完整移线成立后，正移位中心线上分母位于 Re(s)=1/2+u/(2L)，GRH_N 排除其零点；函数方程把比值模长化为 Gamma 商。对所有高度 t，有 |Q_{u/L,ψ}(1/2+it)|≪_b(q(1+|t|))^{u/(2L)}，其 Gamma 商增长可由 [DLMF 5.11.12](https://dlmf.nist.gov/5.11.E12) 核对。将此界与现有 Φ 尾衰减积分，得到上式。这里没有把负移位的逐字符良好高度强行统一。

```math
\int_T^\infty t^{u/(2L)-1}
\left(\frac{k_N}{c_0t}\right)^{k_N}dt
=
\frac{T^{u/(2L)}2^{-k_N}}{k_N-u/(2L)},
\qquad
2^{-k_N}\le L^{-48\log2}.
```

q≤N、u≤2b，使 q^{u/(2L)} 与 T^{u/(2L)} 一致有界。乘上 D_K^(0) 或 D_K^(−)=L^{o(1)} 后，插值的中心线尾仍为 O_b(√N L⁻³¹)；归一化原始字符总数恰为 1，故其族均方至多 O_b(NL⁻⁶²)。这一步提供共同短窗口表示，且不要求零点简单。

主字符项也可直接外推。令 h(z)=1/[zζ(1+z)]，h(0)=1，则 M(w)=Ne^{w/2}Φ(1+w/(2L))h(w/L)。它在 |w|≤r₀L 的固定比例圆盘内解析有界；本轮 Cauchy 半径 O(K) 远小于 r₀L。因此用同一插值余项估计得到以下结果。这里仅使用局部解析性，不声称 M(w) 是全局整函数。

```math
M(0)=\frac N3,\qquad
M(-b)=-\frac{N^{1-b/(2L)}\Phi(1-b/(2L))}
{(b/L)\zeta(1-b/L)},\qquad
\sum_j\ell_j(x)M(u_j)=M(x)+O_b(NL^{-B-1})
\quad(x=0,-b).
```

```math
\boxed{\quad
\left\|A_\psi(x)-\mathbf1_{q=1}M(x)
-\sum_{j=0}^K\ell_j(x)I_\psi^T(u_j)\right\|_{\rm av}
\ll_b\sqrt{NS}\,L^{-10},
\qquad x\in\{0,-b\}.
\quad}
```

主字符外推误差在族二范数中带 1/√φ(N)，所以 N L^{−B−1} 变为 O(√(NS)L^{−B−1})。完整比值的 n=1 常数项只在完整 Mellin 积分中精确消失；取消有限线段常数漏项所需的尾部修正已包含在 τ 内，本轮没有把 Q 改成 Q−1 后漏掉这项。

## 17.7 对上一轮分组负移位零谱的具体推进

第十六轮在 GRH_N 下已经得到 A_ψ(−b)=1_{q=1}M(−b)+Z_{ψ,∞}+C_{ψ,∞}，其中 Z 保留所有非平凡移位零点的重数及真实留数振幅，按良好高度分组；C 是完整中央积分，逐字符 O_b(1)。将此精确身份与 §17.6 合并，主字符项相消。

```math
H_\psi^-:=\sum_j\beta_jI_\psi^T(u_j),\qquad
\boxed{\quad
\|Z_{\psi,\infty}+C_{\psi,\infty}-H_\psi^-\|_{\rm av}
\ll_b\sqrt{NS}\,L^{-10}.
\quad}
```

```math
\|Z_{\psi,\infty}-H_\psi^-\|_{\rm av}
\ll_b\sqrt{NS}\,L^{-10}+1.
```

这给完整分组负移位谱一个共同短窗口的正比值替代表示。再进入带 ψ(−1) 的二次式时，可用上一轮的 O_b(NSL) 目标均方和本轮误差预算，合法控制替换误差。关键边界仍然保留：H⁻ 中的低高度 L 比值编码了所有零点的信息；上式没有证明 Z_{ψ,∞}−Z_{ψ,|γ|≤T} 小。字面的负移位留数截断尾与本轮有限正比值表示是不同的命题。

## 17.8 混合模型从两个节点提升为整个固定参数方块

第十四轮 §14.5 的陈述最初只列 η、ξ∈{δ,2δ}；仅凭那项有限集合陈述，不能代入本轮随 N 增长的节点。本节沿其逐素数代数和有限矩形证明检查参数依赖，建立对全部 u,v∈[b,2b]、η=u/L、ξ=v/L 的一致版本，包括 η=ξ 和节点间距趋于零的情形。

实际一侧，§17.6 给 |I_ψ^T(u)|≪_b√N Lℓ。保留原高导子、高阶族 F_N，其删去字符数至多 φ(N)L⁻¹⁴+N^{1/2+o(1)}。删区二次预算不涉及两个位移之差；q=1 的主极点交叉项单独计算。

```math
\frac{\#(\mathcal F_{\rm all}\setminus\mathcal F_N)}{\varphi(N)}
\sup_{\psi,u}|I_\psi^T(u)|^2
\ll_b \frac{N\ell^2}{L^{12}}+N^{1/2+o(1)}L^2\ell^2
=o(N/L^4),
\qquad
\frac{M(u)I_1^T(v)}{\varphi(N)}
\ll_b\sqrt N\,\mathfrak S(N)L\ell=o(N/L^4).
```

```math
\boxed{\quad
V_N(u/L,v/L)=P_N(u,v)+\mathcal R_N^{\rm fin}(u,v)
+O_b(N/L^4),
\qquad
P_N(u,v)=\frac{M(u)M(v)}{\varphi(N)},
\quad u,v\in[b,2b].
\quad}\qquad(\mathrm{GRH}_N)
```

显式模型一侧，§14.5 的局部因子及非负额外系数公式对任意 η、ξ>0 都是代数恒等式。主系数的误差只依赖 η+ξ≤4b/L；额外系数质量由 e^{2(η+ξ)B_N}−1 控制，B_N≪log L。因此其算术部分一致为 O_b(S log L/L)。归一化因子 1/(ηξ)≤L²/b²，也没有节点间距损失。

解析部分置 a=s−η/2、d=t−ξ/2、v₀=a+d。以 ζ_q(s)=∏_{p∤q}(1−p⁻ˢ)⁻¹ 记去掉 ramified 因子的 ζ 函数。未反射 Euler 项的以下分解显示，可能出现的倒数 ζ 参数只有 v₀+η 和 v₀+ξ；附加乘积在所需窄条带一致有界。

```math
Z_q^{\rm u}
=
\frac{\zeta_q(v_0)\zeta_q(v_0+\eta+\xi)}
{\zeta_q(v_0+\eta)\zeta_q(v_0+\xi)}
\prod_{p\nmid q}
\left(
1-\frac{p^{-2v_0-\eta-\xi}(1-p^{-\eta})(1-p^{-\xi})}
{(1-p^{-v_0-\eta})(1-p^{-v_0-\xi})}
\right).
```

只在 |Im(s)|、|Im(t)|≤T 的有限矩形内移动模型。经典 ζ 零点自由区宽度为固定倍数的 1/log(2T)，远大于本轮 O_b(1/L) 的横向移动；原始来源仍为 [Mossinghoff–Trudgian–Yang，Explicit zero-free regions for the Riemann zeta-function](https://link.springer.com/article/10.1007/s40993-023-00498-y)。在 η=ξ 时，1/ζ(1±(η−ξ)/2) 为解析可去值 0，不发生爆炸。不能先把这些量误估为 1/|η−ξ|，再用连续性弥补。

反射项可相应分解为 ζ_q(2−v₀)ζ_q(v₀+η+ξ)/[ζ_q(1+η)ζ_q(1+ξ)] 乘一致收敛的局部修正。中心线上，两个分子 ζ 参数互为共轭，实部为 1+(η+ξ)/2；其模由正系数与 Hölder 控制，不超过分母。因此 η 与 ξ 接近时仍一致有界。

v₀=1 的两个模型极点必须先合并。写 ζ_q(v₀)=r_q/(v₀−1)+g_q(v₀)、ζ_q(2−v₀)=−r_q/(v₀−1)+g_q(2−v₀)，并把其余解析因子记为 F_u、F_d，完成因子乘积记为 X。因为 F_u(1)=F_d(1)、X|_{v₀=1}=1，奇异部分成为可去的差商；其导数只付出既有对数预算，绝不付出 1/(η−ξ)。

```math
\frac{r_q\bigl(F_{\rm u}(v_0)-X(v_0)F_{\rm d}(v_0)\bigr)}{v_0-1},
\qquad
F_{\rm u}(1)-X(1)F_{\rm d}(1)=0.
```

可去极点附近还可量化：取 |v₀−1|≤b/(8L)，在其双倍圆盘内，两个 Euler 剩余因子满足 |F_u|+|F_d|≪_b(q/φ(q))/L，完成因子乘积一致有界。Cauchy 估计把差商控制为 O_b(q/φ(q))；乘留数 r_q=φ(q)/q 后为 O_b(1)。ζ_q 的解析剩余项也只付出既有 B_N 预算。因而极点碰撞附近的完整模型在除以 ηξ 前为 O_b(1)，归一化后为 O_b(L²)，该估计覆盖所有相近节点。

在这个合并表达式上估计水平边，原 L⁵poly(k_N) 预算一致保留，由 2^{−k_N} 吸收。完成权 u^{η/2}f(u)、u^{ξ/2}f(u) 的总变差一致有界；Mellin–Barnes 剩余项仍是 O_b(N^{1/4+(η+ξ)/2}N/φ(N))。故 §14.5 的模型结论真正提升为整个固定方块上的一致估计，无需另假设正窗口 Ratios 渐近。

```math
\boxed{\quad
P_N(u,v)+\mathcal M_N^{\rm fin}(u,v)
=
\kappa NS\,e^{(u+v)/2}
+O_b\!\left(NS\frac{\log L}{L}\right),
\qquad u,v\in[b,2b].
\quad}
```

此框是显式模型的无条件校准；前一框实际有限积分的表示使用 GRH_N。两框均没有声称实际积分接近模型。这个区分在节点数增加以后仍然保持。

## 17.9 直接 Goldbach 恒等式与完整误差预算

```math
\mathcal E_N(u,v)
:=\mathcal R_N^{\rm fin}(u,v)-\mathcal M_N^{\rm fin}(u,v),
\qquad
\mathcal E_N^{(0)}
:=\sum_{i,j=0}^K a_i a_j\,\mathcal E_N(u_i,u_j),
\qquad D_K:=T_K(3).
```

将 §17.8 的两个一致估计乘 a_i a_j 后求和，并使用 §17.3 的 Σa_je^{u_j/2}=1+O_b(L^{−B−1})、§17.4 的直接算术误差和素数幂修正，得到本轮主恒等式。这里的 E_N^(0) 是新定义的实际减模型误差，绝未假设它小。

```math
\boxed{
G_N^{\rm prime}
=
\kappa N\mathfrak S(N)+\mathcal E_N^{(0)}+\mathcal R_N^{(0)},
\qquad(\mathrm{GRH}_N)
}
```

```math
|\mathcal R_N^{(0)}|
\ll_b
NS\,D_K^2\frac{\log L}{L}
+NSL^{-10}
+\frac{ND_K^2}{L^4}
+\sqrt N\,L^2
=o(NS).
```

主字符外推误差 O_b(NSL⁻¹¹) 和共同短窗尾都已经被上述较大的项覆盖。只有对独立模型误差、删区误差求绝对值求和时才出现 D_K²；算术重建误差本身没有这个因子。由于 D_K²=L^{o(1)}，领先余项为 NS·L^{−1+o(1)}log L，仍严格趋于小于自然尺度。

外推的整函数对象是有限算术和 A_ψ(u)，不是固定 s 上作为 u 的函数的 L 比值。后者可能具有不同的参数奇点。本轮先对已移线的积分身份作有限线性组合；有限求和与共同积分线的交换是精确的，不假设逐点 Q 在零位移附近满足同样的整函数增长界。

这也给真实零点权一个具体的共同短窗二次表达。定义下面的外推比值与单积分振幅；Q 仍是未正规化比值，两个参数因子 L/u_j 已经放入外推定义。

```math
\widetilde{\mathcal Q}_{\psi,N}^{(0)}(s)
:=\sum_{j=0}^K a_j\frac L{u_j}\,
\mathcal Q_{u_j/L,\psi}(s),
\qquad
H_{\psi,N}^{(0)}
:=\frac1{2\pi i}\int_{\Gamma_0}
N^s\Phi(s)\widetilde{\mathcal Q}_{\psi,N}^{(0)}(s)\,ds.
```

```math
\sum_{i,j}a_i a_j\mathcal R_N^{\rm fin}(u_i,u_j)
=
\frac1{\varphi(N)}
\sum_{(q,\psi)\in\mathcal F_N}\psi(-1)
\left|H_{\psi,N}^{(0)}\right|^2,
\qquad
\sum_{i,j}a_i a_jP_N(u_i,u_j)
=
\frac{N^2}{9\varphi(N)}+O_b(NSL^{-11}).
```

平方模身份使用共同对称线段、实权重和实系数：I_{barψ}^T(u)=overline{I_ψ^T(u)}。原双积分必须保留 Q_ψ(s)Q_{barψ}(t) 的共轭字符方向。右侧仍带 ψ(−1)，不是一个非负能量。

有限常数漏项还能显式审计。插值恒等式给 Σa_j/u_j=Σ1/u_j=O_b(K)，而非 0。令 J_Γ(N)=(2πi)⁻¹∫_{Γ₀}NˢΦ(s)ds；完整线积分是 f(1/N)=0，故 |J_Γ|≪√N2^{−k_N}/k_N。外推比值中 n=1 的公共漏项为 L(Σa_j/u_j)J_Γ，其大小 O_b(√N L K2^{−k_N}/k_N)，包含在前述有限尾预算内。本轮保留这个项，不凭符号求和将其交叉项删除。

## 17.10 新的单边充分目标与实际输入精度

§17.9 将上一轮需要先提取奇数—奇数块的路线，推进为直接的素数对恒等式。一个方便而足够强的新输入是以下单边估计；它仍然是待证目标。

```math
\boxed{\quad
\mathcal E_N^{(0)}
\ge-\frac1{12}N\mathfrak S(N).
\quad}\qquad\text{待证}
```

```math
\mathcal E_N^{(0)}\ge-\frac1{12}NS
\quad\Longrightarrow\quad
G_N^{\rm prime}
\ge\left(\frac5{27}-\frac1{12}-o(1)\right)NS
=\left(\frac{11}{108}-o(1)\right)NS
\ge\frac1{12}NS
\quad(N\ \text{充分大}).
```

该推论还保留 GRH_N，且只覆盖充分大的偶数；有限起点另行处理。原交叉目标 2E₁₂−3E₁₁≤NS/12 与新的 E_N^(0) 下界是不同的充分输入，本轮没有证明任一输入，也没有因新表示更直接就断言新不等式更容易。

若希望以逐点有限 Ratios 族误差保证新目标，设 Δ_N(u,v;s,t) 是归一化 1/φ(N) 后、保留 ψ(−1) 的实际比值乘积族和减显式模型族和。对所有 u,v∈[b,2b] 和 s,t∈Γ₀，以下绝对一致输入是足够条件；它比只控制最终组合更强。

```math
|\Delta_N(u,v;s,t)|
\le\mathfrak S(N)\varepsilon_N
\quad\Longrightarrow\quad
|\mathcal E_N^{(0)}|
\ll_b NS\,L^2\ell^2D_K^2\varepsilon_N.
```

```math
\varepsilon_NL^2\ell^2D_K^2=o(1)
\quad\text{即为一项充分精度；特别地}\quad
\varepsilon_N=L^{-3}
\quad\Longrightarrow\quad
|\mathcal E_N^{(0)}|=o(NS).
```

这里 L² 来自两个正位移的倒数，ℓ² 来自两个 Mellin 核的绝对质量，D_K² 来自插值系数绝对和。节点虽增加，后两项只有 L^{o(1)} 增长，所以既有的 L⁻³ 精度预算仍足够。此行是需求计算，尚非已证的真实族误差。仅有各固定参数的 o(NS)，甚至未给速度的紧集一致 o(NS)，都不能在未经检查的情况下乘上增长的 D_K²。 逐点仅有单边界也不足以替代这里的绝对界，因为插值系数和复积分核都有符号或相位；真正的一侧需求应直接施加于积分后的 E_N^(0)。

若只知道某个误差函数在正方块上绝对值≤ε，则 D_K² 是可达到的最坏放大：取 ε·T_K(3−2u/b)T_K(3−2v/b) 即在方块内有界，但其零点外推值为 εT_K(3)²。要减少这个放大，需要额外的解析或算术结构，不能只换用另一个三角不等式。

## 17.11 奇偶残余保留：新增表示没有消除核心相关

第十五轮在未证的全广义联合输入下识别了秩一奇偶方向 (g_N−κ)e^{−(u+v)/2}。本轮插值对 e^{u/2} 和 e^{−u/2} 都重建为 1+小量，因此这个方向并不会被外推消除。这里只对显式秩一项作代数计算，不将旧的固定参数 o(1) 残差直接累加到随 N 增长的网格。

```math
\sum_{i,j}a_i a_j(g_N-\kappa)e^{-(u_i+u_j)/2}
=(g_N-\kappa)\left(\sum_i a_ie^{-u_i/2}\right)^2
=(g_N-\kappa)(1+O_b(L^{-11})).
```

更稳妥的真实结论由 §17.9 自身给出：令 g_N=G_Nᵘ/(NS)，素数幂及非单位素数幂修正都是 o(NS)，于是有下式。它不依赖第十五轮未证的广义联合输入；仍按实际有限 Ratios 身份保留 GRH_N。

```math
\boxed{\quad
\frac{\mathcal E_N^{(0)}}{NS}
=g_N-\kappa+o(1).
\quad}
```

当真实素数对量很小时，E_N^(0) 就可以接近 −κNS，并抵消模型正主项。单个 |H_ψ|² 非负、局部 Euler 正系数、单均值以及可去极点处理，都未给带 ψ(−1) 的组合新增足够的正余量。因而本轮完成的是可控的自然正位移表示和误差传递，缺失的逐 N 单边相关被精确保留下来。

## 17.12 本轮完成项与继续主攻的对象

| 项目 | 本轮结论 | 条件与边界 |
| --- | --- | --- |
| 固定正参数窗重建 Λ 与负移位 | 点态误差≤L⁻¹⁰，节点数 O(loglog N/logloglog N) | 无条件；一般固定 B 亦可用于插值 |
| 插值系数绝对和 | 零点 T_K(3)、负点 T_K(5)，均为 L^{o(1)} | 多项式精确重建类别内的系数范数下界达到 |
| 算术二次式外推 | O_b(NSL⁻¹⁰)，无 D_K 放大 | 无条件；使用反射核的条目非负 |
| 字符族均方外推 | O_b(NSL⁻²⁰) | 无条件；使用无符号 Gram 核 |
| 同一个正移位短窗 | 高度 T=O(loglog N)，全部字符及节点一致 | GRH_N；保留主极点和有限常数漏项 |
| 完整分组负零谱的替代表示 | Z_∞+C_∞ 由有限正比值在族均方中逼近 | GRH_N；不等同于字面零点尾截断 |
| 混合模型的一致方块扩展 | O_b(NS log L/L)，包括对角和趋近节点 | 模型无条件；实际积分移线仍用 GRH_N |
| 真实 Goldbach 与新误差组合 | G_N^prime=κNS+E_N^(0)+o(NS) | GRH_N；全部余项定量列出 |
| 新单边输入 E_N^(0)≥−NS/12 | 若成立则得到 (11/108−o(1))NS 下界 | 尚未证明 |
| 字面负移位零尾、完整 Ratios、强哥猜 | 无新增完成声明 | 仍未证明 |

继续主攻的对象现在可以固定为 H_{ψ,N}^(0) 的带奇偶号相关，或等价地直接控制 E_N^(0) 的单边下界。所有取值参数都在 [log(3/2),2log(3/2)] 内，所有实际正位移都在自然的 1/log N 尺度，共同积分高度仍为 O(loglog N)。外推误差、主字符极点、有限常数漏项、删区及模型碰撞均已有明确预算；下一步需要的是该真实有符号组合的额外算术或谱信息。
