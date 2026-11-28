# 第二十五轮：全中央薄层的总变差消去与标记区间推进至平方根附近

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮完成两项实际算术估计。第一，利用经典 GKM 带权二阶矩、对系数一致的两素数筛和一个短除数区间引理，得到真实反射素数行上锐 Möbius 除数和的一阶绝对矩节省，从而消去整个中央薄层；不再需要限制 Ω(N−p)。第二，利用有限概率夹逼与普通 Bombieri–Vinogradov，将正标记块的实际渐近评价推进到 c≤N^{1/2−η_N}，其中 η_N=50(log t)²/t→0。两个结论均保留共同整数等式及实际素数条件。最后仍缺剩余正块在 1/t 精度上的充分单边上界，因此不宣称完整 Ratios 或整数强哥猜已获证明。

## 25.1 记号、归一化与两个结论的准确范围

```math
\begin{gathered}
L=\log N,\qquad B=\log L,\qquad t=16B,\qquad \delta=t/L,\\
a_0=8/27,\qquad b_0=19/27,\qquad
S=\mathfrak S(N)=2C_2\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2},\\
\mathscr P_N=\{n\in[a_0N,b_0N]\cap\mathbb N:
N-n\ {\rm prime},\ (N-n,N)=1\},\\
M_R(n)=\sum_{\substack{d\mid n\\d\le R}}\mu(d),\qquad
\Omega(n;R)=\sum_{\substack{\ell^j\parallel n\\\ell\le R}}j.
\end{gathered}
```

约定 R<1 时 M_R(n)=0。Ω 按重数计数，ω 只计不同素因子。固定中央权仍满足 0≤w_N≤1，支撑在 [a₀N,b₀N]，且 κ_N=N⁻¹∫w_N。下文 S 与既有稿件的 Goldbach 奇异级数完全相同，不需要另加归一化比较因子。

```math
\begin{gathered}
F_\delta(d)=\prod_{\ell\mid d}(1-\ell^{-\delta}),\qquad
h_{N,\delta}=\delta^{-1}
\prod_{\ell\nmid N}\left(1-\frac{\ell^{-\delta}}{\ell-1}\right),\\
r_N=\kappa_Nh_{N,\delta}/S,\qquad
\gamma_*=\frac32-\sqrt2>0.
\end{gathered}
```

本轮第一项结论是：存在固定 C_*，对 N^{1/3}≤R≤N^{2/3} 一致成立下式。这里的一致性覆盖每个充分大的偶整数 N，并非几乎处处结论。

```math
\boxed{\quad
\sum_{n\in\mathscr P_N}|M_R(n)|
\ll \frac{NS}{L}\,L^{-\gamma_*}B^{C_*}.
\quad}
```

其直接推论是 H=CB²、ε=H/L 时，整条中央素数行密度在 |x|≤ε 的总变差为 o(1)。第二项结论与该中央估计独立：对原 K_N 中的标记区间 5/16<log c/log N≤1/2−η_N，给出实际主项及 O(t⁻³) 的归一化误差。两条证明分别在以下各节展开。

## 25.2 已有矩定理的输入与普通二阶矩的限制

使用 Granville–Koukoulopoulos–Maynard《Sieve weights and their smoothings》Theorem 10.2(b)，取 k=1、A=0。作者原稿明确允许 X≥z≥2，Ω(m;z) 按重数计数；对任意固定 1/2<v<1，有某个固定 D_v≥0 使下式成立。对有界 z，调整常数即可。来源：[GKM 作者原稿，Theorem 10.2(b)](https://dms.umontreal.ca/~andrew/PDF/sieveweights.pdf)。

```math
\sum_{m\le X}v^{\Omega(m;z)}M_z(m)^2
\ll_v X(\log z)^{2v-2}
\{1+\log\log(3z)\}^{D_v},
\qquad X\ge z\ge2.
```

这是外部已证输入；接下来到真实反射素数行的转移是本轮给出的推导。不能把无权二阶矩假设为趋零：经典 Dress–Iwaniec–Tenenbaum 常数为正，de la Bretèche–Dress–Tenenbaum 的统一平均定理保留这一常数主项。来源：[Remarques sur une somme liée à la fonction de Möbius，式 (1.2)、(1.6)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf)。本轮依靠 v<1 的带权矩，不使用无权二阶矩衰减。

```math
\sum_{d,e\le z}\frac{\mu(d)\mu(e)}{[d,e]}
\longrightarrow c_{\rm DIT}>0.
```

## 25.3 对短区间及线性系数一致的真实两素数筛

令 m 为奇数且 (m,N)=1，J 为任意长度 X≥3 的整数区间。Ford 的作者讲义 Theorem 2.5 允许任意非零整数线性系数，隐常数只依赖线性形式的个数。应用于 q 与 N−mq，得到下式。来源：[Kevin Ford，Sieve Methods Lecture Notes，Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf)。

```math
\begin{gathered}
C(m)=\prod_{\substack{\ell\mid m\\\ell>2}}\frac{\ell-1}{\ell-2},\\
\#\{q\in J:q,\ N-mq\ {\rm both\ positive\ primes}\}
\ll S\,C(m)\frac{X}{(\log X)^2},\\
C(m)\ll m/\varphi(m)\ll B\qquad(m\le N).
\end{gathered}
```

将 q 平移为 J₀+u 后，两形式是 u+J₀ 和 −mu+(N−mJ₀)，各自本原，行列式为 N。根数只由 mN 的素因子决定，区间位置不会引入新常数。

```math
\rho(2)=1,\qquad
\rho(\ell)=
\begin{cases}
1,&\ell\mid mN,\\
2,&\ell\nmid mN
\end{cases}
\quad(\ell>2),\qquad
\prod_\ell\frac{1-\rho(\ell)/\ell}{(1-1/\ell)^2}=S\,C(m).
```

C(m)≪m/φ(m) 的比较常数由收敛乘积 ∏_{ell>2}(ell−1)²/[ell(ell−2)] 控制；m/φ(m)≪log log N 可由 Mertens 乘积在 ℓ=log N 处分开取得。因此筛界对成长的 m、偶整数 N 以及后续细网格全部一致。

## 25.4 短除数区间的平方和：移动截断所需的初等引理

```math
\begin{gathered}
I_z=\left(\frac{z}{1+\Delta},z\right],\qquad
D_{I_z}(m)=\sum_{\substack{d\mid m\\d\in I_z}}1,\\
\boxed{\quad
\sum_{m\le X}D_{I_z}(m)^2
\ll X\left(\Delta+\Delta^2\log(2z)+\frac1z\right),
\quad z\ge2,\quad 0<\Delta\le\frac12.
\quad}
\end{gathered}
```

证明从正的除数相关展开开始，直接用 floor≤其自变量，不引入累计取整误差。

```math
\sum_{m\le X}D_{I_z}(m)^2
=\sum_{d,e\in I_z}\left\lfloor\frac{X}{[d,e]}\right\rfloor
\le X\sum_{d,e\in I_z}\frac{(d,e)}{de}.
```

对角和为 O(Δ+1/z)。设区间长度为 h≤Δz；非对角时 (d,e)≤|d−e|≤h。再用 gcd(d,e)=Σ_{r|d,r|e}φ(r)，以及区间内 r 的倍数至多 h/r+1 个，得到：

```math
\sum_{\substack{d,e\in I_z\\d\ne e}}\frac{(d,e)}{de}
\ll \frac1{z^2}\sum_{r\le h}
r\left(\frac{h^2}{r^2}+\frac hr\right)
\ll \Delta^2\log(2z).
```

这个估计保留非对角项，也包含 z 很小、区间可能只有一个整数的情况。1/z 项必须保留；后续网格求和将单独核对它。

## 25.5 带权二阶矩向实际反射素数行的转移

```math
\begin{gathered}
K=B^2,\qquad y=N^{1/K},\qquad \Delta=L^{-2},\\
A_v(N,R)=\sum_{n\in\mathscr P_N}
v^{\Omega(n;R)}M_R(n)^2,\\
\boxed{\quad A_v(N,R)\ll_v
NS\,L^{2v-3}B^{D_v+3},
\qquad N^{1/3}\le R\le N^{2/3}.
\quad}
\end{gathered}
```

先删除两个在加权二阶矩中可任意对数节省的集合。由 |M_R(n)|²≤4^{ω(n)}，取 σ=1−1/log y，Rankin 与 Euler 乘积给出光滑数界；最大素因子重复出现的部分由 q² 整除与 τ₄ 的平均界控制。

```math
\begin{gathered}
\sum_{\substack{n\le N\\P^+(n)\le y}}4^{\omega(n)}
\le N^\sigma\prod_{\ell\le y}
\left(1+\frac4{\ell^\sigma-1}\right)
\ll Ne^{-K}L^4,\\
\sum_{\substack{n\le N\\\exists q>y,\ q\ {\rm prime},\ q^2\mid n}}
4^{\omega(n)}
\ll NL^3\sum_{q>y}\frac1{q^2}
\ll NL^3/y.
\end{gathered}
```

前一乘积的统一性可由 Σ_{ell≤y}(ell^{1/log y}−1)/ℓ≪1 核对。两项均比 NS 乘任意固定负对数幂小。剩余 n 有唯一分解 n=mq，其中 q=P⁺(n)>y 且 q∤m，故：

```math
\begin{gathered}
M_R(n)=M_R(m)-M_{R/q}(m),\\
v^{\Omega(n;R)}\le v^{\Omega(m;R)},\qquad
(m,N)=1,\qquad m\ {\rm odd}.
\end{gathered}
```

将 q 分入 Q≤q<(1+Δ)Q，Q=y(1+Δ)^j。每格长度约为 ΔQ，而 log(ΔQ)=log Q−2B∼log Q 一致成立。固定 m 后，用 §25.3 的真实两素数筛；随后只对非负的 m 权扩大求和范围至 m≤N/Q。

```math
\#\{q\in[Q,(1+\Delta)Q):
q,\ N-mq\ {\rm prime}\}
\ll SB\,\frac{\Delta Q}{(\log Q)^2}.
```

固定截断 M_R(m) 的部分：若 N/Q≥R，直接用 GKM，得到每格 O(NS B^{D_v+1} Δ L^{2v−2}/log²Q)。对格求和使用下式。若 N/Q<R，则 m>1 时 M_R(m)=0，仅 m=1 留下素数对，上筛给出的总量为 O(NSB/L²)，可以吸收。

```math
\sum_{Q\ge y}\frac{\Delta}{(\log Q)^2}
\ll\frac1{\log y}=\frac{K}{L}.
```

移动截断 M_{R/q}(m) 的部分：对 Q≤R/2 置 z=R/Q≥2。截断落在 I_z 的两个端点之间，而且 v<1，所以：

```math
\begin{gathered}
|M_{R/q}(m)|^2\le 2M_z(m)^2+2D_{I_z}(m)^2,\\
v^{\Omega(m;R)}\le v^{\Omega(m;z)},\qquad
X=N/Q\ge R/Q=z.
\end{gathered}
```

因此 GKM 的 X≥z 条件逐格满足。记 T=log R∼L，主项的格求和归结为下面的积分。在 T/2 处分开，靠近 T 的可积性恰好使用 v>1/2。

```math
\int_{L/K}^{T-\log2}
\frac{(T-u)^{2v-2}}{u^2}\,du
\ll_v K L^{2v-3}.
```

对短区间平方和的误差，丢去不超过 1 的 v 权，使用 §25.4 后，所有格的累计界为：

```math
\begin{gathered}
O\!\left(NSB\left[
\frac{\Delta K}{L}+\Delta^2K+\frac1{L^2}\right]\right)
=O(NSB/L^2),\\
\int_{L/K}^{T-\log2}\frac{e^{u-T}}{u^2}\,du\ll L^{-2}.
\end{gathered}
```

第二行正是 1/z 项的预算，没有遗漏网格数量。R/2≤q≤R 时 R/q≤2，m 为奇数，故 M_{R/q}(m)=1；q>R 时该项为零。接触 R/2 或 R 的网格也并入 O(NSB/L²)。综合两项主和、两项剔除集与端点格，即得 A_v 的所述界。

## 25.6 倒数权重的真实素数行平均与 Cauchy–Schwarz

令 a=1/v∈(1,2)。所需的另一个因子同样保留 p=N−n 为素数。这里完整的 Ω 权上界已经足够。

```math
\begin{gathered}
B_v(N,R)=\sum_{n\in\mathscr P_N}v^{-\Omega(n;R)}
\le\sum_{n\in\mathscr P_N}a^{\Omega(n)},\\
\boxed{\quad B_v(N,R)\ll_v NS\,L^{1/v-2}B^5.\quad}
\end{gathered}
```

光滑数部分用 a^Ω 的正确 Euler 局部因子，而不是 4^ω。因为 a<2，充分大时下式中的局部级数全部收敛。

```math
\sum_{\substack{n\le N\\P^+(n)\le y}}a^{\Omega(n)}
\le N^\sigma\prod_{\ell\le y}(1-a\ell^{-\sigma})^{-1}
\ll_a Ne^{-K}L^a.
```

对剩余 n，仍抽出 q=P⁺(n)>y、写 n=mq。此处不必删除 q 的重复出现，因为 a^{Ω(mq)}=a·a^{Ω(m)} 恒成立。固定 m≤N/y 时，在中央 q 区间使用两素数上筛，并以 log(N/m)≥L/K 估计分母：

```math
\begin{gathered}
\#\{q\in[a_0N/m,b_0N/m]:q,\ N-mq\ {\rm prime}\}
\ll SB\,\frac{NK^2}{mL^2},\\
\sum_{m\le N/y}\frac{a^{\Omega(m)}}m
\le\prod_{\ell\le N}(1-a/\ell)^{-1}
\ll_a L^a.
\end{gathered}
```

由 BK²=B⁵ 得到 B_v 的界。再将 A_v 与 B_v 配对，得到：

```math
\begin{aligned}
\sum_{n\in\mathscr P_N}|M_R(n)|
&\le A_v(N,R)^{1/2}B_v(N,R)^{1/2}\\
&\ll_v \frac{NS}{L}
L^{\,v+1/(2v)-3/2}B^{D_v/2+4}.
\end{aligned}
```

函数 v+1/(2v)−3/2 在 v=1/√2 取得最小值 √2−3/2。故 §25.1 的一阶绝对矩成立，可取 C_*=D_{1/√2}/2+4。这一步同时控制所有 Ω 层，不需要真实素因子的独立分布假设。

## 25.7 移动的 √n 截断与全中央总变差

```math
\mathfrak h_N(x)=\frac{L}{NS}
\sum_{n\in\mathscr P_N}
w_N(N-n)\log(N-n)\,
M_{\sqrt n\,N^{-x}}(n).
```

先作 u=Lx，再对每一行作 s=u−(1/2)log(n/N)。此时 √n e^{−u}=√N e^{−s}，所有行的 s 区间都包含在同一个 J 内，长度只比 2H 增加一个固定常数：

```math
\begin{gathered}
J=\left[-H-\frac12\log b_0,\ H-\frac12\log a_0\right],\\
|J|=2H+\frac12\log(b_0/a_0)=2H+O(1).
\end{gathered}
```

因此只需一次变量平移，无需再把 n 离散化。对 H=CB²，J 上所有 R=√N e^{−s} 最终都位于 [N^{1/3},N^{2/3}]。

```math
\begin{aligned}
\int_{-H/L}^{H/L}|\mathfrak h_N(x)|\,dx
&\le\frac1{NS}
\sum_{n\in\mathscr P_N}\log(N-n)
\int_{-H}^{H}|M_{\sqrt n e^{-u}}(n)|\,du\\
&\le\frac{L}{NS}\int_J
\sum_{n\in\mathscr P_N}|M_{\sqrt N e^{-s}}(n)|\,ds\\
&\ll_C B^{D_{1/\sqrt2}/2+6}L^{-\gamma_*}=o(1).
\end{aligned}
```

这给出当前中央薄层的完整总变差控制，并且证明实际上先对每一条整数行的绝对值积分求和。因此可插入任何模长不超过 1 的行选择系数：高 Ω、非平方自由或其他算术子集的中央测试投影也同时受控。无需再次假设这些子集之间相互抵消。

```math
\boxed{\quad
\int_{-\varepsilon}^{\varepsilon}|\mathfrak h_N(x)|\,dx
\ll_{C,\xi}L^{-\gamma_*+\xi}
\quad(\xi>0),\qquad
\varepsilon=\frac{CB^2}{L}.
\quad}
```

例如取 ξ=γ_*/2，得到一个不带未知 log log 幂的明确节省指数 (3−2√2)/4。这里不是对指数作数值优化；保留 B^{O(1)} 的形式已足以使全部中央误差趋零。

```math
\left|\int_{-\varepsilon}^{\varepsilon}
\psi_N(x)\mathfrak h_N(x)\,dx\right|
\le \|\psi_N\|_\infty
\int_{-\varepsilon}^{\varepsilon}|\mathfrak h_N(x)|\,dx.
```

特别地，对 ψ_N(x)=e^{zx}，只要 ε·|Re z| 有界，中央复 Laplace／Ratios 投影就一致为 o(1)，Im z 无需受限。这把第二十四轮仅对低 Ω 成立的结论推广到全部真实素数行。

范围必须保留：此处没有给出完整密度的点态小量、固定宽度区间的总变差界，也没有给出整个负半区的抵消。薄层宽度随 N 缩小；仅凭这一结论，不能排除薄层外但趋近原点的质量形成分布极限中的原点原子。

在第二十四轮帽形身份中，若 C 取到足以使用既有正分支边界估计，则高 Ω 帽形相关也随之为 o(NS)：中央积分由本节控制，2ε 的边界项由正分支及既有低 Ω 边界界控制。这是对原有近对角中央量的实质消去。

## 25.8 两个独立的算术子集界

以下两条可作为独立校验；全中央估计已不依赖它们。对 P⁻(n)>Y，抽出最大素因子并使用两素数筛，余因子的正 Euler 乘积给出下式。若使用第二十三轮带显式余项的筛界，另加 O(HL⁴/[S√Y])。

```math
\begin{gathered}
\sum_{\substack{d\le N/Y\\P^-(d)>Y}}
\frac{2^{\omega(d)}C(d)}d
\ll\left(\frac{L}{\log Y}\right)^2,\\
\operatorname{TV}_{|x|\le H/L}(P^-(n)>Y)
\ll\frac{HL^3}{(\log Y)^4}
+\frac{HL^4}{S\sqrt Y}.
\end{gathered}
```

取 Y=N^{1/B^A}、任意固定 A>0，即为 O(B^{4A+2}/L)+o(1)。对重复素因子超额 E(n)=n/rad(n)>Z，令 Q=∏ℓ^{⌊v_ℓ(n)/2⌋}，则 Q²|n 且 Q²≥E(n)，从而：

```math
\begin{gathered}
\sum_{\substack{n\le N\\E(n)>Z}}2^{\omega(n)}
\ll NL\sum_{Q>\sqrt Z}\frac{\tau(Q)}{Q^2}
\ll \frac{NL(1+\log Z)}{\sqrt Z},\\
\operatorname{TV}_{|x|\le H/L}(E(n)>Z)
\ll\frac{HL^2(1+\log Z)}{S\sqrt Z}.
\end{gathered}
```

取 Z=L⁸ 时为 O(B³/L²)。这里明确支付了删去素数条件后 log p≤L 的代价。rad(n) 导致的中心位移虽可被几何地界定，却不能单凭位移小就宣称平移误差小；本轮真正的总变差控制来自 §25.7。

## 25.9 正标记块：固定宏观区间的实际渐近

现在转回原有非负块 K_N。令 K_N[a,b] 为其中限制 N^a<c≤N^b 的部分，5/16≤a<b<1/2 固定；d≥2、(d,N)=(c,N)=1、Λ(c)Λ(N−dc)、中央权以及 1/log(dc) 全部保留。定义精确的中央对数修正：

```math
\begin{gathered}
W_N=\int \frac{w_N(x)}{\log(N-x)}\,dx,\qquad
A_N=\frac{L W_N}{\kappa_N N}=1+O(L^{-1}),\\
\boxed{\quad
\frac{K_N[a,b]}{NS}
=r_N A_N\left[
(b-a)-\frac{e^{-at}-e^{-bt}}{t}
\right]+O_{a,b,M}(t^{-M})
\quad(M\ge1).
\quad}
\end{gathered}
```

这评价的是实际 Λ(c)Λ(N−dc) 加权和，不是第十二至二十四轮的非负参考族。A_N−1=O(1/L) 比任意固定 t 的负幂更小，可按所需预算吸收入误差；写出 A_N 是为保留原分母 log(dc) 的精确去向。

下面的证明只用普通 BV 与线性筛的基本引理。统一 Rosser 权见 [Jie Wu，On values taken by the largest prime factor of shifted primes，Lemma 3.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on_values_taken_by_the_largest_prime_factor_of_shifted_primes.pdf)，同文式 (2.1) 给出普通 BV 的最大余项形式。筛函数 F(s)、f(s)=1+O(e^{−s}) 的衰减见 [Tao，254A Supplement 5，式 (4) 与式 (12)–(13) 后的渐近](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)。使用的是 Wu 的统一密度条件；不把 Tao 文中较强的 g(p)=1/p+O(p⁻²) 假设直接套到本轮 g_δ。

## 25.10 用两次有限概率夹逼构造短除数权

先令 U>1、z=exp(U/δ)，只保留 q≤z、q∤N 的局部因子。对所有 (d,N)=1、d≤N，有逐点相对夹逼：

```math
\begin{gathered}
P_z=\prod_{\substack{q\le z\\q\nmid N}}q,\qquad
F_{\delta,z}(d)=\prod_{\substack{q\mid d\\q\le z}}(1-q^{-\delta}),\\
(1-\epsilon_{\rm tail})F_{\delta,z}(d)
\le F_\delta(d)\le F_{\delta,z}(d),\qquad
\epsilon_{\rm tail}=\frac{t}{U}e^{-U}.
\end{gathered}
```

因为 d 的大于 z 的不同素因子至多有 log N/log z=t/U 个，每个 q^{−δ}≤e^{−U}。这里是对实际整数 d 的逐点夹逼，不需要任何素因子独立性。

取支撑于平方自由 e≤D_s 的通用 Rosser 权 λ_e^±，满足 |λ_e^±|≤1。第一处有限概率平均仅用于代数构造：从 d 的 q≤z 素因子中独立以概率 q^{−δ} 选取 q，将 Rosser 的逐点不等式取期望，得到：

```math
\sum_{\substack{e\mid d\\e\mid P_z}}\lambda_e^-e^{-\delta}
\le F_{\delta,z}(d)
\le
\sum_{\substack{e\mid d\\e\mid P_z}}\lambda_e^+e^{-\delta},
\qquad
\lambda_e^\pm=0\quad(e>D_s).
```

第二处概率平均用于核准筛主项的两个方向。令 s=log D_s/log z，局部密度 g_δ(q)=q^{−δ}/(q−1)。N 为偶数，筛素数均至少为 3；g_δ(q)≤1/(q−1)，且删去 q|N 只会改善维数一乘积上界，所以 Wu 引理的常数对 N、δ 一致。

```math
\begin{gathered}
V_\delta(z)=\prod_{\substack{q\le z\\q\nmid N}}
\left(1-\frac{q^{-\delta}}{q-1}\right),\\
\sum_{e\mid P_z}\lambda_e^+g_\delta(e)
\le V_\delta(z)\{F(s)+O(e^{-s})\},\\
\sum_{e\mid P_z}\lambda_e^-g_\delta(e)
\ge V_\delta(z)\{f(s)-O(e^{-s})\}.
\end{gathered}
```

上述两条本身只是单边界。为补足另两个方向，在 P_z 的素数中独立以概率 g_δ(q) 选取 q，再对通用 Rosser 逐点不等式取期望，得到：

```math
\sum_{e\mid P_z}\lambda_e^-g_\delta(e)
\le V_\delta(z)\le
\sum_{e\mid P_z}\lambda_e^+g_\delta(e).
```

结合 F(s)、f(s)=1+O(e^{−s})，才得到真正的双侧主项评价。Wu 引理的附加误差为 O(e^{√C₀−s}(log D_s)^{−1/3})，C₀ 是固定维数常数，可收入这里的 O(e^{−s})。

```math
\begin{gathered}
\sum_{e\mid P_z}\frac{\lambda_e^\pm e^{-\delta}}{\varphi(e)}
=V_\delta(z)\{1+O(e^{-s})\},\\
V_\delta(z)=\delta h_{N,\delta}
\left\{1+O\!\left(\frac{e^{-U}}U\right)\right\}.
\end{gathered}
```

最后一行由 Σ_{q>z}q^{−δ}/(q−1)≪e^{−U}/U 得到。两个概率空间均为有限的辅助构造，作用分别是夹住实际 F_{δ,z}(d) 和补齐 Euler 主项的方向；没有把实际素数行当作独立随机整数。

## 25.11 素数幂、BV 模数重数与精确主项

先核算两个 Mangoldt 变量中 proper prime powers 的代价。对 p=N−cd 为真素数幂的项，逐 p 使用 Σ_{c|N−p}Λ(c)=log(N−p)。对 c 为真素数幂的项，使用中央支撑上 Λ(p)/log(cd)≪1 及 Chebyshev 的素数幂尾和。

```math
\begin{gathered}
E_{p,{\rm pp}}\ll\delta^{-1}
\sum_{\substack{p\le N\\p=\ell^j,\ j\ge2}}\Lambda(p)
\ll\frac{\sqrt N}{\delta},\\
E_{c,{\rm pp}}\ll\frac{N}{\delta}
\sum_{\substack{c>N^a\\c=\ell^j,\ j\ge2}}\frac{\Lambda(c)}c
\ll\frac{N^{1-a/2}}{\delta}.
\end{gathered}
```

从此 p、c 均为普通素数。因 c<√N、p 在中央区间，d≥2 自动成立；若 p|N，则对充分大偶数只能有 p=N/2，此时 N−p 是素数，不能含有本窗口中的因子 c。因此存在表示时 (cd,N)=1 自动保留。

令 v_N(x)=w_N(x)/log(N−x)，则 sup|v_N|+TV(v_N)≪1/L。由于 c>z，e|P_z 保证 (c,e)=1。普通 θ 版本 BV 加部分求和给出：

```math
\sum_{\substack{p\ {\rm prime}\\p\equiv N\pmod{ce}}}
\log p\,v_N(p)
=\frac{W_N}{\varphi(c)\varphi(e)}
+O\!\left(\frac{E_\theta(N;ce)}{L}\right),
```

E_θ 取所有初始区间和所有既约剩余类的最大误差。要求 N^b D_s≤N^{1/2}/L^{B_J}。每个 ce≤N^{1/2} 至多含有一个 c>N^{5/16} 的素因子，因为两个这样的因子之积超过 N^{5/8}。因此 (c,e)↦ce 是单射，BV 余项可以直接求和，不产生模数重数损失。外部 log c/δ 与上式的 1/L 相消：

```math
\frac1\delta
\sum_{q\le N^bD_s}E_\theta(N;q)
\ll_J \frac{N}{\delta L^J}.
```

放入 §25.10 的双侧主项，得到实际 K_N[a,b] 的主项：

```math
h_{N,\delta}W_N
\sum_{\substack{N^a<c\le N^b\\c\ {\rm prime},\,c\nmid N}}
\frac{\log c\,(1-c^{-\delta})}{c-1}.
```

c 的局部因子没有遗漏：短筛中 c>z，故 c∤e；若写完整 Euler 因子，在固定模 c 的素数序列中 c|d 的密度为 1/c，对应修正比 (1−c^{−δ}/c)/(1−c^{−δ}/(c−1))=1+O(c^{−2−δ})，已经小于尾部预算。

最后对外层 c 素数和作 PNT 部分求和：

```math
\sum_{\substack{N^a<c\le N^b\\c\ {\rm prime},\,c\nmid N}}
\frac{\log c\,(1-c^{-\delta})}{c-1}
=L\left[(b-a)-\frac{e^{-at}-e^{-bt}}t\right]
+O\!\left(Le^{-c_0\sqrt L}+LN^{-a}\right).
```

删去 c|N 的量至多 N^{−a}Σ_{c|N}log c≤LN^{−a}。结合 W_N 的定义，就得到 §25.9 的 r_N A_N 主项。固定 b<1/2 时取 U=√t、D_s=N^θ、0<θ<1/2−b 固定；于是 s=θ√t，截断尾和筛误差都小于任意固定 t 的负幂。

## 25.12 可审核的移动边界与统一误差预算

在 z<N^a、s≥2、N^bD_s≤N^{1/2}L^{−B_J} 和 ε_tail<1/2 下，归一化误差可统一写为：

```math
O\!\left(
r_N\left\{\frac tUe^{-U}+e^{-s}
+\frac{e^{-U}}U+e^{-c_0\sqrt L}\right\}
+\frac{L^{1-J}}t+N^{-a/2}\frac Lt
\right).
```

为取得 O(t⁻³)，采用以下明确参数。η_N 表示与 1/2 的距离，不与密度 𝔥_N 或 Euler 常数 h_{N,δ} 混用。

```math
\begin{gathered}
U=5\log t,\qquad s=5\log t,\qquad
z=\exp(5\log t/\delta),\\
D_s=z^s=N^{25(\log t)^2/t},\qquad
\eta_N=\frac{50(\log t)^2}{t},\qquad b_N=\frac12-\eta_N,\\
N^{b_N}D_s=N^{1/2-25(\log t)^2/t}
\le N^{1/2}L^{-B_J}
\quad\text{for all sufficiently large }N.
\end{gathered}
```

```math
\frac tUe^{-U}=\frac{t^{-4}}{5\log t},\qquad
e^{-s}=t^{-5},\qquad
\boxed{\quad
\frac{K_N[5/16,b_N]}{NS}
=r_N\left(\frac3{16}-\eta_N\right)+O(t^{-3}).
\quad}
```

充分大时 b_N>5/16 且 z<N^{5/16}；A_N−1、e^{−5t/16}/t 和 e^{−b_Nt}/t 都可收入 O(t⁻³)。这是渐近命题，参数 50 不意在给出可计算的小 N 门槛。

本窗口中的 d≥a₀N^{1−b_N}=a₀N^{1/2+η_N}。故它与第二十三轮已删除的小余因子 d≤D_* 完全不相交，D_*=exp(L/t³)。实际渐近可直接从 K_N^♯ 中扣除。

## 25.13 剩余正块与新的充分单边目标

```math
\begin{aligned}
\mathcal K_N
={}&\frac1\delta
\sum_{\substack{d>D_*\\(d,N)=1}}F_\delta(d)
\sum_{\substack{c>N^{b_N}\\(c,N)=1\\N-dc\ge2}}
\Lambda(c)\Lambda(N-dc)w_N(N-dc)
\frac{1-c^{-\delta}}{\log(dc)}
\ge0,\\
&D_*=\exp(L/t^3),\qquad b_N=\frac12-\eta_N.
\end{aligned}
```

将已知标记窗口从原提取式减去，保留 η_N t 而不把它当作小误差，得到：

```math
\boxed{\quad
g_N^{\rm prime}
=r_N\left[\left(\frac12+\eta_N\right)t+1\right]
-\frac{t\mathcal K_N}{NS}
+O(t^{-2}).
\quad}
```

未知求和区现在满足 D_*<d≤b₀N^{1/2+η_N}。因此一个足以产生固定正余量、但尚未证明的单边输入是：

```math
\boxed{\quad
\frac{\mathcal K_N}{NS}
\le r_N\left(\frac12+\eta_N\right)
+\frac{r_N-1/12}{t}
\quad\Longrightarrow\quad
g_N^{\rm prime}\ge\frac1{12}-O(t^{-2}).
\quad}
```

这把未评价的标记区间从 c>N^{5/16} 收缩到了 c>N^{1/2−o(1)}，但没有提供右侧要求的真实方向性节省。η_N→0 并不允许删除 η_N t=50(log t)²。

在 c>√N 且 c 为普通素数的主要子区中，c 是 m=dc 唯一的大于 √N 的素因子，且 c∤d。因此不需要 m 平方自由，就有 F_δ(d)(1−c^{−δ})=F_δ(m)。对于本节已经删除 d≤D_* 的块，得到精确结构：

```math
\left.\mathcal K_N\right|_{\substack{c>\sqrt N\\c\ {\rm prime}}}
=\frac1\delta
\sum_{\substack{m\ {\rm composite}\\P^+(m)>\sqrt N\\
m/P^+(m)>D_*\\(m,N)=1,\ 2\le N-m}}
F_\delta(m)\Lambda(N-m)w_N(N-m)
\frac{\log P^+(m)}{\log m}.
```

求和默认 2≤N−m，中央权保证实际有限支撑。c 为真素数幂的对应部分至多 O(N^{3/4}/δ)。此区中两个不同 >√N 素数的多重标记恒为零，因此仅增加这种大标记不能产生新的抵消；仍须控制唯一大素因子与实际加性素数行的相关。

## 25.14 本轮闭合项、仍缺的输入及核验范围

已闭合的是当前宽度 ε=CB²/L 的全中央薄层：高 Ω 与一般有界测试均可一并删除。已评价的是实际 K_N 中直到平方根指数附近的一段成长标记区间。负半区在薄层以外的双长 Möbius—素数相关，以及 §25.13 所需的 1/t 级方向性缺额，仍未被上述论证控制。

当前截断加通用筛实现还有一个明确的尺度限制。若 b=1/2−η，要将逐点尾与筛误差分别压到 O(t⁻ᴹ)，本参数预算分别要求 U 至少为 (M+1+o(1))log t、s 至少为 M log t，而 BV 要求 sU≤ηt+o(1)。所以这一实现留下 ηt 为 (log t)² 量级的边带；它不能直接同时达到 η=O(1/t) 与 O(t⁻³) 误差。这是当前误差支付方式的限制，不是所有方法的不可能定理。

```math
U\ge(M+1+o(1))\log t,\qquad
s\ge M\log t,\qquad
\eta t\ge\{M(M+1)+o(1)\}(\log t)^2.
```

核验包括：亲自读取 GKM 与 Ford 的原始定理；独立交叉检查 X≥z 的适用范围、Ω 重数、v 权方向、最大素因子重复项、移动网格的 1/z 累计误差与两个端点；检查两次有限概率夹逼各自的方向、q=2 的排除、BV 模数单射、两个素数幂预算、中央 log 分母及 η_N t 项。上述结论是以已引文献为输入的数学推导与交叉审核，不是 Lean 或其他形式化证明，也不包含完整 Ratios 假设或整数强哥猜的证明。
