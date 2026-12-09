# 第三十一轮：倒数 Ratios 的精确卷积指数、有限 Mangoldt 层与阶乘尾

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（第 31 轮）。保留原公式与分轮论证，未经过独立数学同行审稿、Lean 形式化或强 Goldbach 证明。  
> **输入边界**：该轮的实际双素数上界引用前轮既有工作；不依赖尚未认证的中心剩余类推广 H_FR^shift。

本轮将上一轮的倒数 Ratios 奇偶权 B_δ 从抽象带符号整数系数转成正的 prime-power marked Dirichlet 卷积的有限交错和。对临界余因子 d≤exp(v/δ)（v 固定），采用一致的调和绝对范数和原有两素数上筛，可将其真实 p+dq=N 相关在任意固定 t⁻ᴬ 精度下化成 K=O_A(log t/loglog t) 个非负、具有明确 j 级 Mangoldt 多重积分的子相关。对小 v，j=1 的 Chen 型 p+rq=N 层决定有符号相关的一阶响应，j≥2 的总余量为 O((v²+δ)/t)。该结果是严格有限化与短窗结构定位，不是新的 Goldbach 正下界，也不证明最终 1/t 单边界。

## 31.1 原实际求和域与需控制的有符号量

沿用 L=log N，B=log L，t=16B，δ=t/L，S=𝔖(N)，w_N 的中央支撑与 κ_N。令 0<v≤v₀，v₀>0 为固定常数；D_v=exp(v/δ)=N^{v/t}。N 为充分大偶数，故 D_v=N^{o(1)}。定义普通素数三元组域及非负基础权。

```math
\begin{aligned}
\mathscr T_N(v)&=\{(p,d,q):p+dq=N,\ p,q\in\mathbb P,\ 1<d\le D_v,\ (dq,N)=1,\ w_N(p)>0\},\\
W_N(p,d,q)&=w_N(p)\log p\,\frac{\log q}{\log(dq)}(1-q^{-\delta})\ge0,\\
\Sigma_N(v)&=\frac{1}{\delta NS}\sum_{\mathscr T_N(v)}W_N(p,d,q)B_\delta(d),\\
B_\delta(d)&=(-1)^{\omega(d)}F_\delta(d)\left(\frac{d}{\operatorname{rad}(d)}\right)^{-\delta}.
\end{aligned}
\tag{31.1}
```

因为 q=(N−p)/d≥(8N/27)/D_v=N^{1−o(1)}，这一短窗的 q 自动超过所有旧的 N^{1/2−J/t} 阈值；且 d>D_* 的既定下切口可按任意 0≤χ≤1 的行选择纳入估计。以下所有等式的素性和共同整数 N 均不被取消。

## 31.2 精确 Dirichlet 卷积指数，不使用平方自由假设

定义 prime-power marked 权 c_δ，约定 c_δ(1)=0，其余 n≥2 取

```math
c_\delta(n)=\frac{\Lambda(n)}{\log n}(1-n^{-\delta})
=\int_0^\delta\Lambda(n)n^{-u}\,du.
\tag{31.2}
```

因此 c_δ(p^k)=(1−p^{-kδ})/k>0，而 c_δ(n)=0 当 n 不是素数幂。对 Re s>1 绝对收敛，逐素数取对数得

```math
\begin{aligned}
\log\frac{\zeta(s+\delta)}{\zeta(s)}
&=-\sum_{p}\sum_{k\ge1}\frac{1-p^{-k\delta}}{kp^{ks}}
=-\sum_{n\ge2}\frac{c_\delta(n)}{n^s},\\
\frac{\zeta(s+\delta)}{\zeta(s)}
&=\exp\!\left(-\sum_{n\ge2}\frac{c_\delta(n)}{n^s}\right).
\end{aligned}
\tag{31.3}
```

记 c_δ^{*j} 为 j 次普通 Dirichlet 卷积，c_δ^{*0}=1_{\{1\}}。比较 Dirichlet 系数得到对每个正整数 d 精确成立的有限展开：

```math
\boxed{\quad
B_\delta(d)=\sum_{j=0}^{\Omega(d)}\frac{(-1)^j}{j!}c_\delta^{*j}(d),
\qquad c_\delta^{*j}(d)\ge0.
\quad}
\tag{31.4}
```

这里 Ω 按重数计数素因子。截断自然有限，因为每个 c_δ 因子来自一个大于 1 的素数幂，任何积为 d 的 j 元组都满足 j≤Ω(d)。这与上一轮的 B_δ=μ*id_{−δ} 完全等价。

## 31.3 平方自由层被逐个 j 精确选出

若 μ²(d)=1，设 ω(d)=r，则把 d 拆成 j 个素数幂因子时，每个因子只能是一个不同素数，因而只有 j=r 的分拆可能，并存在 r! 个有序排列。于是

```math
\boxed{\quad
\mu^2(d)=1,\ \omega(d)=r\ \Longrightarrow\ 
\frac{c_\delta^{*j}(d)}{j!}
=\begin{cases}F_\delta(d),&j=r,\\0,&j\ne r.
\end{cases}
\quad}
\tag{31.5}
```

非平方自由 d 中，允许 ω(d)≤j≤Ω(d) 的多个层同时出现；它们在 (31.4) 中真实抵消，精确恢复上一轮的重复素因子软化系数。这不是把 ω 和 Ω 混用。若只取 j≤K，每个平方自由且 ω(d)≤K 的 d 恰被完整保留，而 ω(d)>K 的该层在截断中为 0。

## 31.4 临界窗的正强度与统一主质量

定义局部奇异修正 C(d)=∏_{p|d,p>2}(p−1)/(p−2)，只在 (d,N)=1 上使用；C(ab)≤C(a)C(b)，即使 a,b 共享素因子也成立。再定义截断 prime-power 强度

```math
A_{N,\delta}(v)
:=\sum_{\substack{p^k\le D_v\\p\nmid N,\ k\ge1}}
\frac{C(p)}{kp^k}(1-p^{-k\delta}).
\tag{31.6}
```

这是正数、不是实际 p+dq=N 的平均。令 I(v)=∫₀ᵛ(1−e⁻ᵘ)du/u。素数 k=1 项由 Mertens–Chebyshev 的 Σ_{p≤x}(log p)/p=log x+O(1) 及单调 Stieltjes 权 (1−e^{−δy})/y 得到 I(v)+O(δ)。p|N 的删除至多 δΣ_{p|N}log p/p=O(δB)，额外 C(p)−1 的修正为 O(δ)，k≥2 的素数幂总量也为 O(δ)。因此对每个固定 v₀>0，一致于 0≤v≤v₀ 有

```math
\boxed{\quad
A_{N,\delta}(v)=I(v)+O_{v_0}(\delta(1+B)),
\qquad I(v)\le v.
\quad}
\tag{31.7}
```

这一尺度恰是第 24、29 轮 prime-factor 层中出现的 I(v)，但现在它是无条件、包含高次素数幂的精确正强度。

## 31.5 带 C(d) 调和权的阶乘型尾界

定义有限 K 层截断 B_{δ,≤K}(d)=Σ_{j=0}^K(−1)^j c_δ^{*j}(d)/j!。利用 c_δ≥0 与 C 的次乘法性，逐 j 有

```math
\begin{aligned}
&\sum_{\substack{d\le D_v\\(d,N)=1}}
\frac{C(d)}d c_\delta^{*j}(d)\\
&\quad=\sum_{\substack{n_1\cdots n_j\le D_v\\(n_i,N)=1}}
\frac{C(n_1\cdots n_j)}{n_1\cdots n_j}
\prod_{i=1}^j c_\delta(n_i)
\le A_{N,\delta}(v)^j.
\end{aligned}
\tag{31.8}
```

对 (31.4) 的剩余项先取绝对值，随后按正数求和，可以交换所有有限卷积项。得到显式的、对 N 一致的调和总变差界

```math
\boxed{\begin{aligned}
&\sum_{\substack{d\le D_v\\(d,N)=1}}
\frac{C(d)}d\,|B_\delta(d)-B_{\delta,\le K}(d)|\\
&\quad\le\sum_{j>K}\frac{A_{N,\delta}(v)^j}{j!}
\le e^{A_{N,\delta}(v)}
\frac{A_{N,\delta}(v)^{K+1}}{(K+1)!}.
\end{aligned}}
\tag{31.9}
```

这是真正的绝对值误差，未假设各个 j 层在实际素数行中相互抵消。它在固定 v 的次幂临界窗内具有阶乘级下降。

## 31.6 传回真实两素数三元组，无需额外分布假设

此前固定 d 的两线性式上筛给出：当 1<d≤D_v=N^{o(1)}，对任何非负系数 H(d)，

```math
\frac1{\delta NS}\sum_{\mathscr T_N(v)}W_N(p,d,q)H(d)
\ll\frac1t\sum_{1<d\le D_v}\frac{C(d)H(d)}d.
\tag{31.10}
```

这里常数不依赖 d,N，且可以插入任何 |χ(p,d,q)|≤1 的行选择后对左边取绝对值。故定义有限真实正相关

```math
\mathcal T_{j,N}(v)
=\frac1{\delta NS}
\sum_{\mathscr T_N(v)}W_N(p,d,q)c_\delta^{*j}(d)
\ge0.
\tag{31.11}
```

结合 (31.9) 与 (31.10)，立即得到这一轮的实际主结论：

```math
\boxed{\begin{aligned}
\Sigma_N(v)&=\sum_{j=1}^K\frac{(-1)^j}{j!}\mathcal T_{j,N}(v)
+\mathcal E_{K,N}(v),\\
|\mathcal E_{K,N}(v)|
&\ll\frac{e^{A_{N,\delta}(v)}}t
\frac{A_{N,\delta}(v)^{K+1}}{(K+1)!},\\
0\le\mathcal T_{j,N}(v)&\ll\frac{A_{N,\delta}(v)^j}{t}.
\end{aligned}}
\tag{31.12}
```

空单位项 j=0 在 d>1 的求和域中为零。对任意固定目标精度 H>0，选择 K=ceil((H+3)log t/loglog t)（t 足够大），Stirling 估计给出 |𝔈_{K,N}(v)|=O_{v₀,H}(t^{-H-1})，且乘以提取式中的 t 后仍为 O(t^{-H})。这是 K 随 t 增长的有限显式层数，不是声称固定 K 的误差自动随 N 消失。

## 31.7 每一层都是有限移位的 Mangoldt 多重相关

由 (31.2) 与有限区间积分，可将所有层精确写成

```math
c_\delta^{*j}(d)=\int_{[0,\delta]^j}
\sum_{r_1\cdots r_j=d}
\prod_{i=1}^j\Lambda(r_i)r_i^{-u_i}
\,du_1\cdots du_j.
\tag{31.13}
```

把它代入 (31.11)，并在有限求和与积分之间换序，得到

```math
\boxed{\begin{aligned}
\mathcal T_{j,N}(v)
&=\frac1{\delta NS}
\int_{[0,\delta]^j}
\sum_{\substack{p+qr_1\cdots r_j=N\\p,q\in\mathbb P\\r_i\ge2,\ r_1\cdots r_j\le D_v\\(qr_1\cdots r_j,N)=1}}
W_N(p,r_1\cdots r_j,q)
\prod_{i=1}^j\Lambda(r_i)r_i^{-u_i}
\,d\mathbf u.
\end{aligned}}
\tag{31.14}
```

因此第 j 层确实是一个保留真实加法条件的 (j+2) 元 Mangoldt 相关，而不是只含 Euler 平均的模型。j=1 是 prime-power-marked Chen 形状，j=2 是双标记；一般 j 的所有素数幂、共享素因子及有序分拆均通过 1/j! 恰当计数。对应的解析生成函数仍是 L(s+δ,χ)/L(s,χ)；中心移线与零点留数未完成，不得把有限 j 化直接误称为 Ratios 假设已证。

## 31.8 小临界窗口的真正一层主导

现在限制 0<v≤1，v 可以依 N 变化，但只需 0<v≤1。由 (31.7) 有 A_{N,δ}(v)≤v+O(δB)。因此二层及更高的正总质量满足

```math
\sum_{j\ge2}\frac{\mathcal T_{j,N}(v)}{j!}
\ll\frac{e^{A_{N,\delta}(v)}-1-A_{N,\delta}(v)}t
\ll\frac{v^2+\delta}{t},
\tag{31.15}
```

后一式用 δ²B²≪δ。第一层 cδ(d) 只支持素数幂：其中 d 为普通素数时 cδ(d)=Fδ(d)，故恰为原第 24 轮的实际 p+rq=N 三素数子和（除以 NS）。高次素数幂 d=p^k、k≥2 的系数调和质量为 O(δ)，再由 (31.10) 支付 O(δ/t)。由此得本轮的新符号化小窗公式：

```math
\boxed{\quad
\Sigma_N(v)=-\frac{\mathcal P_N^{\rm pr}(v)}{NS}
+O\!\left(\frac{v^2+\delta}{t}\right),
\qquad 0<v\le1.
\quad}
\tag{31.16}
```

这个负号来自倒数 Ratios 的奇偶系数，而不是对真实双素数和作统计独立性假设。公式并未评价正的三素数子和 𝒫_N；其取值仍由现有筛上界约束，所以目前不能由 (31.16) 推出 Goldbach 正余量。

## 31.9 与 30 轮奇偶软投影的接合

第 30 轮已建立：Bδ(d) 与 Pδ(d)=(-1)^ω(d)Fδ(d) 的带 C(d) 调和绝对差为 O(δ²(1+δlog D))。在本轮短窗 δlog D_v=v≤v₀ 的情况下，实际奇偶差为 O(δ²/t)。因此 (31.12) 与 (31.16) 同样适用于硬 ω 奇偶权的实际带标记相关，只需另付 O(δ²/t)；这个误差与阶乘尾独立列账。高次素数幂贡献在 (31.16) 列为 O(δ/t)，不可重复计为 O(δ²/t)。

用前轮定义的真实非负奇偶软分量 k_N^±(v)，有 2k_N^−(v)=k_N(v)−Σ_N(v)；所以这条有限分解可以将固定 v 子块的奇偶方向写成有限个真实 Mangoldt 多重相关。但第 28–30 轮的充分单边目标作用于包含大余因子的整个剩余块；仅固定 v 的有限化不能自动将其闭合，也没有将 g=0 参考族排除。

## 31.10 新结论的边界、资料来源和审计

新增可重复检查的身份：ζ 比值的卷积指数、cδ 的 prime-power 显式系数、对平方自由层的 j 层精确选取、C(d) 次乘法与调和阶乘尾，以及 (31.13) 的有限 Mangoldt 位移积分。实际 p+dq=N 的转移只调用以前证明并标明条件的统一两素数上筛，不需要 H_FR^shift；故本轮结果不继承第 29 轮 FR 余类限制争议。解析部分的外部参考是经典 Euler 乘积、Mertens/Chebyshev 估计，以及 Chen 型 switching 文献 [Matomäki–Zuniga-Alterman, Weighted sieves with switching (2025)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/986429394BA969687D48224E177E2F1C/S0305004125000258a.pdf/weighted_sieves_with_switching.pdf)（仅用来界定已知 P2/P3 switching 的范围，不将其视为二元 Goldbach 的现成证明）。

对 n=1,2,4,6,8,12,15,30,60,72,210 做了独立有限系数检验，(31.4) 的数值与 (30.3) 一致至浮点舍入精度；验证既不替代解析尾估计，也不代替实际素数相关的独立估计。后续主攻应针对 (31.14) 中 j=1 与 j=2 的差额取得有方向的算术信息，或在所有 d 范围内证明原实际二次型的 1/t 上界。没有证明完整 Ratios、H_FR^shift 或强 Goldbach。

