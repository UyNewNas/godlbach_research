# 第二十六轮：实际剩余块的短 Möbius 化与唯一大素因子归约

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮得到两项新的实际算术估计。第一，整个剩余正块的 Euler 因子可在真实两素数三元组的总变差意义下，替换成长度 N^{1/16} 的短 Möbius 和；直接提取式仍保留 O(t⁻²) 精度。第二，正权下可以删去双大素因子行、平方根窄带及若干坏余因子，留下平方自由、粗、素因子数较少且只有一个大素因子的实际子和。这条结构化路径另有明确的非负删项误差。两个结果均未给出最后需要的 1/t 级单边上界。

## 26.1 记号、现有恒等式与本轮精度

N 为充分大的偶数。沿用固定权重 w_N：0≤w_N≤1、总变差至多 4，支撑在 [a₀N,b₀N]，其中 a₀=8/27、b₀=19/27。反射变量 m=N−p 也在此区间。S 是本文既定 Goldbach 奇异级数，κ_N=N⁻¹∫w_N，r_N=κ_Nh_N(δ)/S；此前已证 h_N(δ)/S=1+O(δB)，故 r_N 上下有正的固定界。

```math
\begin{gathered}
L=\log N,\quad B=\log L,\quad t=16B,\quad \delta=\frac tL,\quad
\eta=\frac{50(\log t)^2}{t},\\
b=\frac12-\eta,\quad Z_0=N^b,\quad
D_*=\exp(L/t^3),\quad D_N=b_0N^{1-b}<N^{2/3},\\
F_\delta(d)=\prod_{\ell\mid d}(1-\ell^{-\delta}),\qquad F_\delta(1)=1,\\
g_N^{\rm prime}=\frac1{NS}
\sum_{\substack{p+q=N\\p,q\in\mathbb P}}
w_N(p)\log p\log q .
\end{gathered}
```

以下均取 N 足够大，使 b>1/3、η≤1/10。剩余块记为 𝒦_N，即第二十五轮的 K_tail；变量 c 在原定义中允许高次素数幂。

```math
\begin{aligned}
\mathcal K_N
={}&\frac1\delta
\sum_{\substack{d>D_*\\(d,N)=1}}F_\delta(d)
\sum_{\substack{c>Z_0\\(c,N)=1\\N-dc\ge2}}
\Lambda(c)\Lambda(N-dc)w_N(N-dc)
\frac{1-c^{-\delta}}{\log(dc)},\\
g_N^{\rm prime}
={}&r_N\left[\left(\frac12+\eta\right)t+1\right]
-\frac{t\mathcal K_N}{NS}+O(t^{-2}).
\end{aligned}
```

第二行是第二十五轮已经建立的实际提取式，本轮从它继续。ηt=50(log t)² 仍须完整保留。下面分别给出保持 O(t⁻²) 的短和路径，以及误差较大但算术支撑更简单的正规化路径。

## 26.2 两素数筛转移与一次性的素数幂预算

定义 𝒦_N^pr 为 𝒦_N 中 p=N−dq 与 q 都为普通素数的部分。先在原正权中删除高次素数幂，有

```math
\begin{aligned}
\mathscr T_N
&=\{(p,d,q):\ p+dq=N,\ p,q\in\mathbb P,\ d>D_*,
\ q>Z_0,\ (dq,N)=1\},\\
\mathcal W_N(p,d,q)
&=w_N(p)\log p\,
\frac{\log q}{\log(dq)}(1-q^{-\delta}),\\
\mathcal K_N^{\rm pr}
&=\frac1\delta\sum_{\mathscr T_N}\mathcal W_N(p,d,q)F_\delta(d),\\
0\le\mathcal K_N-\mathcal K_N^{\rm pr}
&\ll\frac{\sqrt N+N^{1-b/2}}{\delta}.
\end{aligned}
```

这里 p 为高次素数幂时，固定 p 后使用 Σ_{c|N−p}Λ(c)=log(N−p)，再对所有高次素数幂的 Λ 权求和，得到 √N/δ。c 为高次素数幂时，使用 Σ_{c>Z₀, c=ℓʲ, j≥2}Λ(c)/c≪Z₀⁻¹/²，得到 N^{1−b/2}/δ。两项都是全局一次支付，没有按每个 d 累加一个 √N。

固定奇数 d 且 (d,N)=1，使用 [Ford《Basic sieve methods and applications》Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf) 于线性式 q 与 N−dq。该定理的隐常数只依赖线性式个数；局部根数给出的因子在本题恰为 S·𝔠(d)。

```math
\begin{gathered}
\mathfrak c(d)=\prod_{\substack{\ell\mid d\\\ell>2}}
\frac{\ell-1}{\ell-2}
\ll\frac d{\varphi(d)}\ll B,\\
\#\{q:\ q,N-dq\in\mathbb P,\ w_N(N-dq)\ne0\}
\ll S\mathfrak c(d)\frac{N}{d\log^2(N/d)}
\ll S\mathfrak c(d)\frac{N}{dL^2}.
\end{gathered}
```

最后一步使用 d≤D_N<N^{2/3}。因此，对于任意非负系数 H(d)，以及任意额外的行选择 0≤χ≤1，都有以下转移；这一步保留了两个真实素数条件。

```math
\frac1{\delta NS}
\sum_{\mathscr T_N}
\mathcal W_N(p,d,q)\chi(p,d,q)H(d)
\ll
\frac1t\sum_{d\le D_N}\frac{\mathfrak c(d)H(d)}d.
\tag{26.1}
```

## 26.3 GKM 整数绝对矩及其调和版本

令 M_R(d)=Σ_{ℓ|d,ℓ≤R}μ(ℓ)，Ω(d;R) 按重数计数不超过 R 的素因子。[Granville–Koukoulopoulos–Maynard《Sieve weights and their smoothings》Theorem 10.2(b)](https://dms.umontreal.ca/~andrew/PDF/sieveweights.pdf) 在 k=1、A=0 时给出下式，适用范围为 X≥R≥2。取固定 v=1/√2 位于其允许区间内。

```math
\sum_{d\le X}v^{\Omega(d;R)}M_R(d)^2
\ll_v X(\log R)^{2v-2}
\{1+\log\log(3R)\}^{C_v}.
\tag{26.2}
```

倒数 Ω 权只需要整数均值，可直接用正卷积证明。令 a=1/v∈(1,2)，并定义乘法函数 h_R：当 ℓ≤R 时 h_R(ℓʲ)=(a−1)a^{j−1}；当 ℓ>R 时局部正次幂值为零，另取 h_R(1)=1。于是

```math
\begin{aligned}
a^{\Omega(d;R)}&=\sum_{e\mid d}h_R(e),\qquad h_R(e)\ge0,\\
\sum_{d\le X}a^{\Omega(d;R)}
&\le X\sum_{e\ge1}\frac{h_R(e)}e
=X\prod_{\ell\le R}\frac{\ell-1}{\ell-a}
\ll_a X(\log R)^{a-1}.
\end{aligned}
```

局部级数收敛使用 a<2；乘积估计只需 Mertens 素数调和公式，可核对 [Rudnick 讲义 Theorem 2.2](https://www.math.tau.ac.il/~rudnick/courses/analytic%20number%20theory%202022/lecture_2.pdf)。将该倒数权均值与 (26.2) 作 Cauchy–Schwarz，得到本轮所需的纯整数绝对矩。

```math
\begin{gathered}
\gamma=\frac32-\sqrt2>0,\\
\sum_{d\le X}|M_R(d)|
\ll X(\log R)^{-\gamma}
\{1+\log\log(3R)\}^{C},
\qquad X\ge R\ge2.
\tag{26.3}
\end{gathered}
```

指数由 [(2v−2)+(1/v−1)]/2=v+1/(2v)−3/2，在 v=1/√2 时取到 −γ。这里没有使用素数分布假设。又因 1<d≤R 时 M_R(d)=0，部分求和给出

```math
\begin{aligned}
J_R(D)
&:=\sum_{2\le d\le D}\frac{|M_R(d)|}d,\\
J_R(D)
&\ll
\left(1+\log\frac DR\right)(\log R)^{-\gamma}
\{1+\log\log(3R)\}^{C}\quad(D\ge R),\\
J_R(D)&=0\quad(D<R).
\end{aligned}
```

## 26.4 整个实际剩余块的短 Möbius 总变差逼近

```math
E=N^{1/16},\qquad
T_E(d)=\sum_{\substack{\ell\mid d\\\ell\le E}}
\frac{\mu(\ell)}{\ell^\delta}.
```

对 d>1，Abel 求和精确给出以下尾项。端点项的符号是负号；R≥d 后 M_R(d)=0，因此实际没有无限长的尾部。

```math
\begin{aligned}
F_\delta(d)
&=\delta\int_1^\infty M_R(d)R^{-\delta-1}\,dR,\\
F_\delta(d)-T_E(d)
&=-E^{-\delta}M_E(d)
+\delta\int_E^\infty M_R(d)R^{-\delta-1}\,dR.
\tag{26.4}
\end{aligned}
```

令 D=N^{2/3}。对 E≤R≤D，上节调和界一致给出 J_R(D)≪L^{1−γ}B^C。将 (26.4) 取绝对值后按 1/d 累加，可得

```math
\begin{aligned}
\sum_{2\le d\le D}\frac{|F_\delta(d)-T_E(d)|}d
&\le E^{-\delta}J_E(D)
+\delta\int_E^D R^{-\delta-1}J_R(D)\,dR\\
&\ll E^{-\delta}L^{1-\gamma}B^C
=L^{-\gamma}B^C,
\end{aligned}
```

最后一个等号使用 E⁻δ=exp(−t/16)=L⁻¹。再应用 (26.1)，并用 𝔠(d)≪B、B/t=1/16，即得到本轮的主要实际估计：

```math
\boxed{
\frac1{\delta NS}
\sum_{\mathscr T_N}
\mathcal W_N(p,d,q)\,|F_\delta(d)-T_E(d)|
\ll L^{-\gamma}B^C.
}
\tag{26.5}
```

这是实际三元组测度的总变差界：对任意 |χ(p,d,q)|≤1 都可在同一误差下插入 χ。共同整数 N、两个素数条件、互素限制以及完整对数权全部保留。它不要求 q>d，也不要求 q 是最大素因子，因而适用于整个剩余块和下文任何指定子集。

当 d≤E 时，T_E(d)=F_δ(d) 精确成立。因此，对每个固定 v，前轮的临界余因子窗口 d≤exp(v/δ)=N^{v/t} 最终全部被精确保留；逼近误差仅来自 d>E。

T_E(d) 可能为负，不能继续把其各个除数子和视作正块。但 (26.5) 也控制全部负质量；若确需非负系数，可用 max(T_E(d),0)，其与 F_δ 的绝对差不增，代价是失去线性 Möbius 展开。

## 26.5 保持原精度的直接短和提取式

在 𝒦_N^pr 中将 F_δ 换成 T_E，记所得有限和为 𝒮_N(E)。再将 d=ℓa 展开，得到一个长度明确的外层 Möbius 和：

```math
\boxed{
\begin{aligned}
\mathcal S_N(E)
={}&\frac1\delta
\sum_{\substack{\ell\le E\\(\ell,N)=1}}
\frac{\mu(\ell)}{\ell^\delta}
\sum_{\substack{p+\ell aq=N\\p,q\in\mathbb P,\ a\ge1\\
q>Z_0,\ \ell a>D_*\\(aq,N)=1}}
w_N(p)\log p\,
\frac{\log q}{\log(\ell aq)}(1-q^{-\delta}).
\end{aligned}
}
\tag{26.6}
```

交换求和是有限的精确操作；每个 ℓ 就是原 d 的一个除数，不引入额外阶乘或概率模型。结合 (26.5) 与素数幂预算，对每个固定 A>0 都有

```math
\begin{aligned}
|\mathcal K_N-\mathcal S_N(N^{1/16})|
&\ll NSL^{-\gamma}B^C
+\frac{\sqrt N+N^{1-b/2}}{\delta}\\
&\ll_A NS\,t^{-A},\\[2mm]
\boxed{\ 
g_N^{\rm prime}
=r_N\left[\left(\frac12+\eta\right)t+1\right]
-\frac{t\mathcal S_N(N^{1/16})}{NS}
+O(t^{-2})\ .\ }
\end{aligned}
\tag{26.7}
```

因此目前可以把缺失输入明确写成下列短 Möbius—两素数相关的单边上界。它是充分条件，尚未证明。

```math
\boxed{
\frac{\mathcal S_N(N^{1/16})}{NS}
\le r_N\left(\frac12+\eta\right)
+\frac{r_N-1/12}{t}
\quad\Longrightarrow\quad
g_N^{\rm prime}\ge\frac1{12}-O(t^{-2}).
}
\tag{26.8}
```

外层长度 N^{1/16} 的确已达到，内层 p+ℓaq=N 的实际相关仍待估计。短截断没有自动产生所需单边抵消；普通 BV 也不能仅凭外层短就直接评价该和。

## 26.6 正余因子系数的统一 Euler 上界

为在原正块中进行几何删项，定义以下非负系数与两个谐和矩。j^{ω(d)} 按不同素因子计数，所以同一素数的高次幂只带一个 j。

```math
\begin{aligned}
\mathfrak a_N(d)&=\mathbf1_{(d,N)=1}F_\delta(d)\mathfrak c(d),\\
Q_N(D)&=\sum_{d\le D}\frac{\mathfrak a_N(d)}d,\qquad
Z_j(D)=\sum_{d\le D}\frac{j^{\omega(d)}\mathfrak a_N(d)}d,\\
Z_j(D)&\le
\prod_{\substack{\ell\le D\\\ell\nmid N}}
\left(1+\frac{j(1-\ell^{-\delta})}{\ell-2}\right)
\ll_j(1+\delta\log D)^j,\qquad j=1,2 .
\end{aligned}
\tag{26.9}
```

证明取乘积对数，并对素数调和和作部分求和。所得上界为 jI(δlog D)+O_j(1)，其中 I(v)=∫₀ᵛ(1−e⁻ᵘ)du/u≤log(1+v)+O(1)。N 为偶数，故 Euler 乘积中没有分母 ℓ−2 为零的问题。特别地，d≤D_N 时 Q_N(D_N)≪t、Z₂(D_N)≪t²。

由 (26.1)，对任何余因子集合 ℰ，普通素数部分满足以下真正的正子和上界。它是上界，未把 Q_N 的系数均值冒充实际双素数和的渐近式。

```math
\mathcal K_N^{\rm pr}(d\in\mathcal E)
\ll\frac{NS}{t}
\sum_{\substack{d\le D_N\\d\in\mathcal E}}
\frac{\mathfrak a_N(d)}d.
\tag{26.10}
```

## 26.7 含两个大素因子的整行可以删除

若 m≤N 含两个不同素数 q,r>Z₀，则 m=aqr，a≤N^{2η}<Z₀。因 b>1/3，不会再有第三个超过 Z₀ 的素因子，q、r 也均不整除 a。两个原标记的正权分别满足 F_δ(m/q)(1−q⁻δ)=F_δ(m)，以及交换 q、r 后的同式。

固定 a、q，对 r 和 N−aqr 使用两素数筛；在非空范围内 N/(aq)≥Z₀，所以其对数分母仍与 L² 同阶。又有 𝔠(aq)≪𝔠(a)，因而

```math
\begin{aligned}
\#\{r>Z_0:\ r,\ N-aqr\in\mathbb P\}
&\ll S\mathfrak c(a)\frac{N}{aqL^2},\\
\sum_{\substack{q>Z_0\\q\le N/(aZ_0)}}\frac1q
&\ll\eta+L^{-1},\\
\mathcal K_{\rm two}
&\ll\frac{NS}{t}(\eta+L^{-1})Q_N(N^{2\eta})\\
&\ll NS\left(\eta^2+\frac{\eta}{t}\right)
=o(NS/t).
\end{aligned}
\tag{26.11}
```

𝒦_two 指所有具有两个不同大素因子的行中的全部普通素数标记；每行最多两个标记，只产生固定倍数。第二行由 Mertens 素数调和公式得到，第三行使用 F_δ(m)≤F_δ(a) 和 Q_N(N^{2η})≪1+ηt。最后的小量来自 tη²=2500(log t)⁴/t→0，而非仅仅 η→0。

若大素因子重复，即原标记 q 整除 d，则 q²|m。独立用整数计数 Σ_{q>Z₀}N/q²≪N/Z₀，原单项权至多 L/δ，得到碰撞预算

```math
\mathcal K_{\rm collision}
\ll \frac{L}{\delta}N^{1-b}.
\tag{26.12}
```

因此删去双大素因子行与上述碰撞后，每个保留的行恰好有一个超过 Z₀ 的素因子，其原标记就是最大素因子。这里暂不要求其大于余因子 d。

## 26.8 平方自由、粗余因子与素因子数截断

```math
Y=\exp(L/t^5),\qquad
k_t=\left\lceil\frac{6\log t}{\log2}\right\rceil,\qquad
\delta\log Y=t^{-4},\qquad
2^{-k_t}\le t^{-6}.
```

高 ω 的删除直接由 Z₂ 控制。平方因子和小素因子的删除则按一个指定素数的完整幂次拆开，再取正并集上界；不使用可能方向错误的点态乘法比较。具体地，

```math
\begin{aligned}
\sum_{\substack{d\le D_N\\\omega(d)>k_t}}
\frac{\mathfrak a_N(d)}d
&\le 2^{-k_t}Z_2(D_N)\ll t^{-4},\\
\sum_{\substack{d\le D_N\\\mu^2(d)=0}}
\frac{\mathfrak a_N(d)}d
&\le Q_N(D_N)
\sum_{\ell\nmid N}\frac{1-\ell^{-\delta}}{\ell(\ell-2)}
\ll\delta t,\\
\sum_{\substack{d\le D_N\\P^-(d)\le Y}}
\frac{\mathfrak a_N(d)}d
&\le Q_N(D_N)
\sum_{\substack{\ell\le Y\\\ell\nmid N}}
\frac{1-\ell^{-\delta}}{\ell-2}
\ll t\,\delta\log Y\ll t^{-3}.
\end{aligned}
```

平方因子投影的局部和来自 Σ_{j≥2}𝔞_N(ℓʲ)/ℓʲ=(1−ℓ⁻δ)/[ℓ(ℓ−2)]，小素因子投影来自 j≥1 的对应和。使用 1−ℓ⁻δ≤δlog ℓ 即得到以上估计。结合 (26.10)，三项实际删项代价依次为

```math
\begin{aligned}
\mathcal K_N^{\rm pr}(\omega(d)>k_t)&\ll NS/t^5,\\
\mathcal K_N^{\rm pr}(\mu^2(d)=0)&\ll NS\delta,\\
\mathcal K_N^{\rm pr}(P^-(d)\le Y)&\ll NS/t^4 .
\end{aligned}
\tag{26.13}
```

## 26.9 真实正块的平方根窄带估计

本节处理正标记和本身，不是中央 Möbius 密度。令 𝒦_band(W) 为 𝒦_N 中满足 |log(c/√(dc))|≤W 的部分，其中 0≤W≤L/10。则

```math
\boxed{
\mathcal K_{\rm band}(W)
\ll NS\,\frac{W+1}{L}+O_A(NSL^{-A})
\quad\text{对每个固定 }A>0.
}
\tag{26.14}
```

证明先按 26.2 一次性支付素数幂。由 m=dc∈[a₀N,b₀N]，窄带条件强迫 d 位于以下区间；其端点都远大于 N^{1/3}，故第二十三轮的精确仿射谐和累加式可一致使用。

```math
\begin{gathered}
D_-=\sqrt{a_0N}\,e^{-W},\qquad
D_+=\sqrt{b_0N}\,e^W,\\
Q_N(D)=\alpha_{N,\delta}\log D+\beta_{N,\delta}
+O(\mathcal E_N(D)),\qquad
\alpha_{N,\delta}=\delta\,\frac{h_N(\delta)}S,\\
\mathcal E_N(D)=e^{-c\sqrt{\log D}}
+(1+\delta\log D+\delta B)e^{-\log D/(4B)}.
\end{gathered}
```

闭区间下端若恰为整数，须补回一个端点原子，质量至多 O(B/D₋)。于是精确常数项 β 相消，得到

```math
\begin{aligned}
\sum_{D_-\le d\le D_+}\frac{\mathfrak a_N(d)}d
&=Q_N(D_+)-Q_N(D_-)+O(B/D_-)\\
&=\alpha_{N,\delta}
\left(2W+\frac12\log\frac{b_0}{a_0}\right)
+O_A(L^{-A}).
\end{aligned}
```

再乘 (26.10) 的 NS/t 即证 (26.14)。必须使用含精确常数项的 Q_N 区间差；只用 Q_N(D)≪1+δlog D 会丢掉窄带宽度。取 W=L/t³，得到

```math
\mathcal K_{\rm band}(L/t^3)\ll NS/t^3.
\tag{26.15}
```

这是对 x=log(c/√(dc))/L 宽度 1/t³ 的正 K 带估计。它比下文可删的中央 Möbius 密度带宽得多，二者不能混同。若只把 √(N−p) 换成 √N，差异被一个固定 W 的带覆盖，成本 O(NS/L)；但 ηL 宽的整个过渡区目前仅得 O(NSη)，不能据此整体删掉。

## 26.10 唯一大素因子正规子和及删项方向

取 W=L/t³。定义 𝒜_N 为满足下列条件的整数 m。P⁺、P⁻ 分别表示最大、最小素因子。

```math
\begin{aligned}
\mathcal A_N=\{m:\;&a_0N\le m\le b_0N,\ p=N-m\in\mathbb P,\ (m,N)=1,\ \mu^2(m)=1;\\
&q=P^+(m)>Z_0,\quad d=m/q>D_*,\quad P^+(d)\le Z_0;\\
&P^-(d)>Y,\quad 1\le\omega(d)\le k_t,\quad
|\log(q/\sqrt m)|>W\}.
\end{aligned}
```

定义时保留了两条支撑：q>√m·e^W 或 q<√m·e^−W。第二支并不为空于定义上；即使 q 是最大素因子，d 仍可由多个较小素数组成并大于 q。因此不能将唯一大素因子条件误写成 q>√m。

```math
\mathcal L_N^{\rm reg}
=\frac1\delta\sum_{m\in\mathcal A_N}
F_\delta(m)\,w_N(N-m)\log(N-m)
\frac{\log P^+(m)}{\log m}.
\tag{26.16}
```

平方自由保证 q∤d，从而 F_δ(m)=F_δ(d)(1−q⁻δ)。每行唯一的大标记恰为 q，故 𝓛_N^reg 是原 𝒦_N 的实际非负子和。综合前述各预算，有

```math
\begin{aligned}
0\le \mathcal K_N-\mathcal L_N^{\rm reg}
\ll{}& NS\left(\eta^2+\frac{\eta}{t}+t^{-3}+\delta\right)\\
&+\frac{\sqrt N+N^{1-b/2}}{\delta}
+\frac{L}{\delta}N^{1-b}.
\end{aligned}
\tag{26.17}
```

保留的 m 的每个素因子都大于 Y，且 Ω(m)=ω(m)≤k_t+1=O(log t)，其中恰有一个超过 Z₀。上述只是实际行的结构归约，没有把其素数相关评价成参考模型。

```math
\begin{aligned}
e_N&:=\frac{t(\mathcal K_N-\mathcal L_N^{\rm reg})}{NS}\ge0,\\
e_N&\ll t\eta^2+\eta+t^{-2}+\delta t
+LN^{-b/2}+L^2N^{-b}
\ll\frac{(\log t)^4}{t}=o(1),\\
\boxed{\ 
g_N^{\rm prime}
=r_N\left[\left(\frac12+\eta\right)t+1\right]
-\frac{t\mathcal L_N^{\rm reg}}{NS}
-e_N+O(t^{-2})\ .\ }
\end{aligned}
\tag{26.18}
```

删去正 K 子和后，所得主表达式是对 g_N^prime 的向上近似；要推下界必须扣除 e_N。因而若只控制 𝓛_N^reg，就应报告总提取误差 O((log t)⁴/t)，不能继续沿用直接短和路径的 O(t⁻²)。

## 26.11 正规子和也可短 Möbius 化，但正性分开记账

在 (26.16) 中按 m=dq 写回原权，再将 F_δ(d) 替换为 T_E(d)，得到 𝒮_N^reg(E)。由于 (26.5) 对任意行选择一致，

```math
\begin{aligned}
\mathcal S_N^{\rm reg}(E)
&=\frac1\delta
\sum_{m\in\mathcal A_N}
w_N(p)\log p\,\frac{\log q}{\log m}
(1-q^{-\delta})T_E(d),
\quad p=N-m,\ q=P^+(m),\ d=m/q,\\
|\mathcal L_N^{\rm reg}-\mathcal S_N^{\rm reg}(N^{1/16})|
&\ll NSL^{-\gamma}B^C
\ll_A NS\,t^{-A}.
\end{aligned}
\tag{26.19}
```

其完全展开形式保留所有正规条件：

```math
\mathcal S_N^{\rm reg}(E)
=\frac1\delta\sum_{\ell\le E}\frac{\mu(\ell)}{\ell^\delta}
\sum_{\substack{p+\ell aq=N\\p,q\in\mathbb P,\ a\ge1\\
m=\ell aq\in\mathcal A_N,\ q=P^+(m)}}
w_N(p)\log p\,\frac{\log q}{\log(\ell aq)}
(1-q^{-\delta}).
\tag{26.20}
```

条件 m∈𝒜_N 已包含互素、平方自由、粗余因子、ω 截断、唯一大素因子及两条带外分支，不能在交换求和时丢失。代入提取式时仍把 e_N 定义为原正块的删项，而将有符号的短截断误差单列：

```math
\begin{aligned}
g_N^{\rm prime}
&=r_N\left[\left(\frac12+\eta\right)t+1\right]
-\frac{t\mathcal S_N^{\rm reg}(N^{1/16})}{NS}
-e_N+O(t^{-2}),\\
\frac{\mathcal S_N^{\rm reg}(N^{1/16})}{NS}
&\le r_N\left(\frac12+\eta\right)
+\frac{r_N-1/12}{t}\\
&\quad\Longrightarrow\quad
g_N^{\rm prime}\ge\frac1{12}
-O\!\left(\frac{(\log t)^4}{t}\right).
\end{aligned}
\tag{26.21}
```

第二行仍是尚未证明的实际输入。不得对 𝒮_N^reg 本身写 0≤𝒦_N−𝒮_N^reg；能保证非负的是 𝒦_N−𝓛_N^reg，两个差只在另付绝对误差后接合。

## 26.12 中央密度带可扩大，但看不到离中心很远的大素因子行

第二十五轮已经得到对 N^{1/3}≤R≤N^{2/3} 一致的实际素数行绝对矩。沿用其阶梯密度 𝔥_N(x)，一次积分变量平移把该结论推广到任意 1≤H≤L/12：

```math
\begin{gathered}
\mathfrak h_N(x)=\frac L{NS}
\sum_{\substack{p\in\mathbb P\cap[a_0N,b_0N]\\(N-p,N)=1}}
w_N(p)\log p\,
M_{\sqrt{N-p}\,N^{-x}}(N-p),\\
\int_{-H/L}^{H/L}|\mathfrak h_N(x)|\,dx
\ll(H+1)B^C L^{-\gamma}.
\tag{26.22}
\end{gathered}
```

证明中 log(N−p)=L+O(1)，所以平移后积分截断 R 仍在 [N^{1/3},N^{2/3}]，积分长度 O(H+1)。取任意固定 0<θ<γ、H=L^θ，即可删去宽度 L^{−1+θ} 的中央密度带，总变差 O(B^C L^{−(γ−θ)})。这一步放宽了第二十五轮的 B²/L 带，但仍没有达到正 K 带的 1/t³ 宽度。

另一方面，设 n=dq、q 为素数、q>d>1。逐项分离含 q 的除数，得到

```math
\begin{aligned}
M_R(dq)&=M_R(d)-M_{R/q}(d),\\
M_R(dq)&=0\qquad(d\le R<q).
\end{aligned}
\tag{26.23}
```

因此若 q/d>e^{2H}，该行在 |x|≤H/L 上的 M_{√n N⁻ˣ}(n) 完全为零。中央总变差估计对这些行没有信号，而它们的 K 正权通常非零。不能从中央带已消去推出剩余正块的单边上界。

## 26.13 负半轴与余因子 Laplace 核的精确接合

以下身份只用于 q>d>1 的上支；正规集合中 q<√m 的下支仍单独保留。令 n=dq，a=log q/L、b_d=log d/L、g=(a−b_d)/2，并定义 f_d(y)=M_{√d N⁻ʸ}(d)。则

```math
\begin{aligned}
\mathcal M_n(x)
&:=M_{\sqrt n\,N^{-x}}(n)
=f_d(x-a/2)-f_d(x+a/2),\\
\operatorname{supp}f_d
&\subset[-b_d/2,b_d/2].
\end{aligned}
```

两份平移的支撑分别位于 [g,(a+b_d)/2] 与 [−(a+b_d)/2,−g]。对实数 z>0，有限除数展开后积分，得到精确的半轴公式：

```math
\begin{aligned}
\int_{x<0}e^{zx}\mathcal M_n(x)\,dx
&=-\frac1z
\left(\frac dq\right)^{z/(2L)}F_{z/L}(d)\le0,\\
\int_{x>0}e^{zx}\mathcal M_n(x)\,dx
&=\frac1z n^{z/(2L)}F_{z/L}(d)\ge0.
\end{aligned}
\tag{26.24}
```

这里没有平方自由假设，符号属于半轴积分而非阶梯函数的点态值。令 z→0，使用 F_ε(d)=εΛ(d)+O_d(ε²)，可得负半轴质量精确等于 −Λ(d)/L；加上外层素数行权后，它对应余因子为素数幂的实际相关。

对实际三元组的任意子集 𝒰⊂𝒯_N∩{q>√N}，有 d<√N。定义下面的共同余因子坐标 u 后，该子和就是一个有限区间 Laplace 积分：

```math
\begin{aligned}
\mathcal C_{N,\mathcal U}(u)
&=\frac1{\delta NS}\sum_{\mathcal U}
\mathcal W_N(p,d,q)M_{\exp(u/\delta)}(d),
\qquad 0\le u\le t/2,\\
\frac{\mathcal K_N^{\rm pr}(\mathcal U)}{NS}
&=\int_0^{t/2}e^{-u}\mathcal C_{N,\mathcal U}(u)\,du .
\end{aligned}
\tag{26.25}
```

因为 d>1、d<√N，逐行有 ∫₀ᵗ/²e⁻ᵘM_{exp(u/δ)}(d)du=F_δ(d)，直接验证 (26.25)。这把需要估计的核定位到实际两素数权下的余因子 Möbius 和；等式本身不是抵消估计。

还可量化未平移负支对大间隙行的衰减。若 𝒰 中 g(d,q)≥g₀≥0，定义 H⁻_𝒰(t) 为这些行对负半轴积分的实际密度贡献，并令 U_𝒰 为同一集合上的全正 Euler 权。则

```math
\begin{aligned}
H^-_{\mathcal U}(t)
&=\frac L{NS}\sum_{\mathcal U}w_N(p)\log p
\int_{x<0}e^{tx}\mathcal M_{dq}(x)\,dx,\\
U_{\mathcal U}
&=\frac1{\delta NS}\sum_{\mathcal U}
w_N(p)\log p\,F_\delta(dq),\\
0\le-H^-_{\mathcal U}(t)
&\le\frac{e^{-tg_0}}{1-e^{-t/2}}\,U_{\mathcal U}
\le\frac{e^{-tg_0}}{1-e^{-t/2}}\{r_N+o(1)\}.
\end{aligned}
\tag{26.26}
```

最后一步调用第二十一轮的全正权评价；q>√N 保证每行的 q 唯一，因此 U_𝒰 确实是该全正权的子和。这个真实衰减解释了未平移正参数测试对大间隙行的限制；它没有给出相应 K 权的同样衰减，也不代替 (26.8) 或 (26.21)。

## 26.14 可直接调用的分布定理边界

本轮重新核对了 [Lichtman《Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier》Definition 1.4 与 Theorem 1.7](https://arxiv.org/pdf/2309.08522)。该定理确实包含 |a|<x^{1+ε} 的一致范围，其对应分布指数为 (5−θ)/8−ε；代入该文使用的 θ=7/32 得 153/256−ε。因此不能把余类 a=N 本身误报为该定理的障碍。

尝试在 (26.6) 中直接以模数 ℓq 套用时，实际问题在权类。三重良可分解权对任意 Q=Q₁Q₂Q₃ 都须分解；取 Q₁=Q₂=Q₃=Q^{1/3} 可知，非零支撑的每个模数都必须有最大素因子至多 Q^{1/3}。本题模数含 q>N^{1/2−η}，不满足这一必要支撑条件。因此该定理不能按这个模数分组直接填补短和输入；这只说明直接调用的限制，不排除重新分组、分散方法或其他新的估计。

## 26.15 本轮结论、尚缺输入与核验范围

本轮新增的实际结果包括：整个剩余块的短 Möbius 总变差逼近；两大素因子行的 o(NS/t) 删除；宽度 W=L/t³ 的真实正 K 窄带删除；平方自由、粗余因子和 O(log t) 素因子数的同时正规化；以及更宽中央密度带和精确负支—余因子 Laplace 身份。短和路径保留原 O(t⁻²) 精度，正规化路径保留 −e_N 的方向并付 O((log t)⁴/t) 的总误差。

下一项明确义务是 (26.8) 的完整短 Möbius 和，或 (26.21) 的正规短 Möbius 和，所需 1/t 级单边上界。已有筛上界、中央总变差、精确 Laplace 身份和粗因子几何均未给出该上界。完整 Ratios 假设与整数强哥猜仍未证明。

核验包括：亲自读取 GKM Theorem 10.2(b)、Ford Theorem 2.5、Mertens 原理的讲义表述及 Lichtman 权类定义；独立检查整数倒数 Ω 权正卷积、X≥R 条件、Abel 端点负号、E⁻δ=L⁻¹、实际两素数筛转移、全局素数幂预算、Q 区间差的闭端点原子、两个大素因子的重复计数、ω 与 Ω 的区别、正规集合的上下两支，以及有符号替换和非负删项的分账。上述为文献输入下的数学推导与交叉审核，不是 Lean 或其他形式化证明。
