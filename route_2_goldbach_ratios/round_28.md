# 第二十八轮 平方差正卷积与指数精度的临界窗口

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮把第二十七轮的随机 Selberg 平方差进一步写成精确正卷积，并利用最优二次型的参数导数控制其对数矩。由此可在每个自然宽度区间内局部化平方差，再用普通 BV 评价自适应平方权，得到关于临界距离 J 的指数误差。另证明现有短平方权在实际变分问题中已达到远小于 1/t 的精度，并为一个固定素因子标记子块完成 Fouvry 分布输入。所需的实际 1/t 级单边上界仍未证明。

## 28.1 参数与本轮主结论

沿用 L=log N、B=log L、t=16B、δ=t/L、S=𝔖(N)、r_N=κ_Nh_N(δ)/S、D_*=exp(L/t³) 与中央非负权 w_N。以下 N 为充分大的偶数；特别地 0<δ≤1/2。记

```math
\begin{gathered}
A_N=\frac{L}{\kappa_NN}\int\frac{w_N(x)}{\log(N-x)}\,dx
=1+O(L^{-1}),\\
\Phi(J)=(1+J^2)e^{-J/2},\qquad
J_{\rm old}=50(\log t)^2,\qquad
b_J=\frac12-\frac Jt.
\end{gathered}
```

K[a,c] 仍表示原非负权 F_δ 下、N^a<q≤N^c 的完整标记子和，保留 p+dq=N 及 p、q 的素数条件。高次素数幂按原正核一次性支付。对整数 16≤J≤3t/16，本轮证明

```math
\boxed{
\frac{\mathcal K[5/16,b_J]}{NS}
=
r_NA_N\left\{
\frac3{16}-\frac Jt
-\frac{e^{-5t/16}-e^{-t/2+J}}t
\right\}
+O\!\left(\frac{\Phi(J)}t\right)
+O_A(L^{-A}).
}
\tag{28.1}
```

此处保留 A_N，尤其不在整个 J≤3t/16 范围内把 O(L⁻¹) 强行吸收到更小的 Φ(J)/t 中。用于最终提取的范围是 J≤J_old=o(t)，在该范围内这项及指数端点修正均远小于所需预算。式 (28.1) 是完整标记窗口的实际渐近；任意行选择只继承下文的正替换误差，不能自动继承其主项。

## 28.2 平方差的精确正卷积

暂取任意 R≥2，并使用 (27.13) 对该 R 定义的最优系数 λ_a；其支撑为 a≤R、μ²(a)=1、(a,N)=1。定义

```math
\begin{gathered}
c_\ell=\frac{\ell-1}{\ell-2},\qquad
a_\ell=c_\ell(1-\ell^{-\delta}),\qquad
\mathfrak a_\delta(d)=\mathbf1_{(d,N)=1}\mathfrak c(d)F_\delta(d),\\
s_R(r)=\sum_{a\mid r}\lambda_a,\qquad
\rho_\delta(\ell)=\frac{\ell^{-\delta}}{\ell-1},\qquad
h_\delta(r)=\mu^2(r)\mathbf1_{(r,N)=1}
\prod_{\ell\mid r}\frac{\rho_\delta(\ell)}{1-\rho_\delta(\ell)}.
\end{gathered}
```

这里的素数 ℓ 均不整除 N，因此 ℓ≥3。由 δ≤1/2 及 ℓ−1≥√ℓ，得到 0<a_ℓ≤1。对固定 d，把独立选择的素因子集合按其乘积 r 分类，(27.15) 精确展开为

```math
U_R(d)-F_\delta(d)
=
F_\delta(d)
\sum_{\substack{r\mid\operatorname{rad}(d)\\r>1}}
s_R(r)^2
\prod_{\ell\mid r}\frac{\ell^{-\delta}}{1-\ell^{-\delta}}.
\tag{28.2}
```

定义 𝔤_R(1)=0；当 n>1、(n,N)=1 时取

```math
\boxed{
\mathfrak g_R(n)
=
s_R(\operatorname{rad}(n))^2
\prod_{\ell\mid n}c_\ell\ell^{-\delta}
\prod_{\ell^k\parallel n}(1-a_\ell)^{k-1}
\ge0.
}
\tag{28.3}
```

其余 n 令 𝔤_R(n)=0。这个函数一般不具乘法性，因为 s_R 的平方耦合不同素数；以下卷积不需要它具有乘法性。局部生成函数恒等式

```math
\frac{c_\ell\ell^{-\delta}X/(1-X)}
{1+a_\ell X/(1-X)}
=
\frac{c_\ell\ell^{-\delta}X}{1-(1-a_\ell)X}
=
\sum_{k\ge1}c_\ell\ell^{-\delta}
(1-a_\ell)^{k-1}X^k
```

与 (28.2) 的有限素因子集合展开逐项比较，给出

```math
\boxed{
\mathbf1_{(d,N)=1}\mathfrak c(d)
\{U_R(d)-F_\delta(d)\}
=
(\mathfrak a_\delta*\mathfrak g_R)(d).
}
\tag{28.4}
```

这一步完整保留了 λ_aλ_b 的交叉项。正性来自按被选素因子集合组织后的平方，并未把实际素数条件替换为独立模型。

## 28.3 调和质量与最优值的导数

沿用 𝒢_R=Σ_{r≤R}h_δ(r)、𝒢_∞=Σ_rh_δ(r)=(δh_N(δ))⁻¹、ε_R=𝒢_∞/𝒢_R−1。对每个固定的平方自由 r，把 (28.3) 中的素数幂几何级数求和；局部恒等式为

```math
\frac{c_\ell\ell^{-\delta}}{\ell-1+a_\ell}
=
\frac{\rho_\delta(\ell)}{1-\rho_\delta(\ell)}.

```

于是平方差的正卷积质量恰好等于模型相对尾，不只是同阶上界：

```math
\begin{aligned}
\sum_{n\ge1}\frac{\mathfrak g_R(n)}n
&=
\sum_{\substack{r>1\\\mu^2(r)=1}}h_\delta(r)s_R(r)^2\\
&=\mathcal G_\infty
\sum_{a,b\le R}\lambda_a\lambda_b\rho_\delta([a,b])-1\\
&=\frac{\mathcal G_\infty}{\mathcal G_R}-1
=\varepsilon_R.
\end{aligned}
\tag{28.5}
```

标准 Selberg 对角化及最优系数见 (27.13)–(27.14)，亦可核对 [Ford 讲义第 4 节](https://ford126.web.illinois.edu/sieve2023.pdf)。在 (28.5) 中，r=1 对应未选任何素因子的事件，恰贡献 1。δ>0 保证所有调和和及下面的对数矩收敛。

```math
\begin{aligned}
H_R&:=\sum_{n\ge1}\frac{\mathfrak g_R(n)\log n}{n}\\
&=
\sum_{r>1}h_\delta(r)s_R(r)^2
\sum_{\ell\mid r}\frac{\ell\log\ell}{\ell-1+a_\ell},\\
\frac{\ell}{\ell-1+a_\ell}
&=\frac{1-(\ell-1)^{-2}}{1-\rho_\delta(\ell)}.
\end{aligned}
\tag{28.6}
```

对 δ 求导时，先固定 N 和 R。有限模型二次型在 λ₁=1 的仿射空间内正定；其最优系数随 δ 光滑。驻点条件使所有 λ_a′ 的项消失，故

```math
\begin{aligned}
-\partial_\delta\varepsilon_R
&=
\sum_{r>1}h_\delta(r)s_R(r)^2
\sum_{\ell\mid r}\frac{\log\ell}{1-\rho_\delta(\ell)},\\
\boxed{\quad
\frac34(-\partial_\delta\varepsilon_R)
\le H_R\le-\partial_\delta\varepsilon_R.
\quad}
\end{aligned}
\tag{28.7}
```

更具体地，Σ_rh_δ(r)s_λ(r)²=𝒢_∞𝒬_ρ(λ)。其对最优 λ 的切向导数为零，而 h_δ(r) 的对数导数为 −Σ_{ℓ|r}logℓ/(1−ρ_δ(ℓ))，从而得到 (28.7)。这里只在求导后代入实际选择的 R；后面 R_j 依赖 δ，并不会额外产生 R_j′ 项。

## 28.4 一致 Rankin 尾与对数矩

令 T_R=𝒢_∞−𝒢_R。由于 𝒢_R′≤0，先有

```math
-\partial_\delta\varepsilon_R
=
\frac{-T_R'}{\mathcal G_R}
-\frac{T_R(-\mathcal G_R')}{\mathcal G_R^2}
\le\frac{-T_R'}{\mathcal G_R}.
\tag{28.8}
```

对 0<σ≤δ，删去 ℓ|N 会减小 𝒢_∞(σ)/𝒢_∞(δ)。完整奇素数乘积可写成 ζ(1+s)H(s)，其中 H 在 s=0 附近正且具有有界对数导数：其局部修正及导数分别由 Σℓ⁻²、Σ(logℓ)ℓ⁻² 控制。因此在 δ 足够小时，以下估计对 N 一致：

```math
\frac{\mathcal G_\infty(\sigma)}
{\mathcal G_\infty(\delta)}
\le 2\frac{\delta}{\sigma},
\qquad
-\frac{\mathcal G_\infty'(\sigma)}
{\mathcal G_\infty(\sigma)}
=
\sum_{\ell\nmid N}
\frac{\log\ell}{(\ell-1)\ell^\sigma-1}
\ll\frac1\sigma.
\tag{28.9}
```

后一式仅需 Chebyshev 素数上界及部分求和。置 u=δlog R≥15/2，取剩余参数 σ=δ/u、倾斜量 τ=δ−σ。逐素数有 h_δ(r)r^τ≤h_σ(r)，相应的对数导数因子也随 δ 减小而增大。于是

```math
\begin{aligned}
R^{-\tau}&=e^{1-u},\\
\frac{T_R}{\mathcal G_\infty(\delta)}
&\le 2ue^{1-u}<\frac12,\\
-T_R'(\delta)
&\le R^{-\tau}\{-\mathcal G_\infty'(\sigma)\}.
\end{aligned}
```

第二行先保证 𝒢_R≥𝒢_∞/2，才可将相对尾转为 ε_R。结合 (28.7)–(28.9)，得到

```math
\boxed{
\varepsilon_R\ll ue^{-u},\qquad
H_R\ll \delta^{-1}u^2e^{-u}
\qquad(u\ge15/2).
}
\tag{28.10}
```

这使 J≥16 的固定起点也具有统一常数；没有把一个隐含常数未知的渐近尾估计直接当成 ε_R<1/2。

## 28.5 在自然余因子区间内局部化

设 N^{2/5}≤D_-≤D_+≤N^{3/4}，且 ℓ_I=log(D_+/D_-)≪1/δ。由正卷积得到

```math
\begin{aligned}
\mathcal L_R(D_-,D_+)
&:=
\sum_{\substack{D_-<d\le D_+\\(d,N)=1}}
\frac{\mathfrak c(d)\{U_R(d)-F_\delta(d)\}}d\\
&=
\sum_{e\ge1}\frac{\mathfrak g_R(e)}e
\{Q_\delta(D_+/e)-Q_\delta(D_-/e)\}.
\end{aligned}
\tag{28.11}
```

把 e 分在 N^{1/5} 两侧。小 e 时两个自变量均至少 N^{1/5}，前轮的 Q_δ(X)=αlog X+β+O(ℰ_N(X)) 使 β 精确相消；α≍δ，故该差为 O(1)。大 e 时用 Q_δ≪1+t，以及 Σ_{e>N^{1/5}}𝔤_R(e)/e≤5H_R/L。于是

```math
\boxed{
0\le\mathcal L_R(D_-,D_+)
\ll\varepsilon_R+\delta H_R
\ll(1+u^2)e^{-u}.
}
\tag{28.12}
```

更精确的小 e 主量为 αℓ_Iε_R；尾部及 Q 误差按上述正质量估计即可。若包络需要闭端点，利用 𝔞_δ(n)≤1 控制 Q 差中的单点，仍为 O(1)，不改变 (28.12)。此式比从零累加到 D_+ 的全局估计少一个 t 因子，且 𝔠(d) 已包含在卷积内，不再额外乘 B。

固定 d 的统一两素数筛把任意非负余因子权 H(d) 转为 (NS/t)Σ𝔠(d)H(d)/d；相应系数一致性可核对 [Ford 的 Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf)。因此 (28.12) 在实际三元组中给出的平方替换代价为 O(NS(1+u²)e⁻ᵘ/t)，同时保留 p、q 两个素数条件。

## 28.6 平方展开所需的带除数权 BV

平方权的短展开为 (27.16)。由于 |λ_a|≤1，对每个平方自由 m，最小公倍数为 m 的有序因子对最多有 3^{ω(m)} 个，故

```math
U_R(d)=\sum_{\substack{m\mid d\\m\le R^2}}\beta_m,\qquad
|\beta_m|\le 3^{\omega(m)}.
\tag{28.13}
```

这里不能直接沿用 Rosser 系数绝对值至多 1 的版本。令 E_N(k) 为 θ 在模 k 的所有既约余类、所有端点 y≤N 上的最大偏差。普通 BV 的最大端点及最大余类版本见 [Wu 2019，式 (2.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on_values_taken_by_the_largest_prime_factor_of_shifted_primes.pdf)；π 与 θ 形式通过部分求和转换。对 k≤√N，平凡界 E_N(k)≪NL/k，且 τ₃(k)²≤τ₉(k)，从而

```math
\begin{aligned}
\sum_{k\le Q}\tau_3(k)E_N(k)
&\le
\left(\sum_{k\le Q}E_N(k)\right)^{1/2}
\left(\sum_{k\le Q}\tau_3(k)^2E_N(k)\right)^{1/2},\\
\sum_{k\le Q}\tau_3(k)^2E_N(k)
&\ll NL\sum_{k\le Q}\frac{\tau_9(k)}k
\ll NL^{10}.
\end{aligned}
\tag{28.14}
```

将普通 BV 的对数精度取得足够高，便得到对每个 A>0 的带 τ₃ 权 O_A(NL⁻ᴬ) 余项。该推论只增加所需的对数余量，不要求超过平方根的分布定理。

## 28.7 自适应平方权与真实单位窗

使用自然坐标 u(q)=t(1/2−log q/L)。将域 N^{5/16}<q≤N^{b_J} 与各区间 j≤u(q)<j+1 相交，得到单位窗 I_j；最后一窗按实际端点截断，空窗忽略。每窗取

```math
\boxed{
R_j=\exp\!\left(\frac{j-1}{2\delta}\right)
=N^{(j-1)/(2t)},\qquad
u_j=\delta\log R_j=\frac{j-1}{2}.
}
\tag{28.15}
```

此处 λ、U、β 随 j 改变。对于 j≥16、j≤3t/16，统一有

```math
\begin{gathered}
qR_j^2\le \sqrt N\,e^{-1/\delta}
\ll_A\frac{\sqrt N}{L^A},\\
R_j^2\le N^{3/16}<q,\qquad q>N^{5/16}.
\end{gathered}
\tag{28.16}
```

所有单位窗共同满足 (q,m)↦qm 单射：若一个模数有两个不同的这种 q，则其大小超过 N^{5/8}，与 qm≤√N 矛盾。因而即使 β 随窗变化，(28.14) 的带权 BV 余项仍可对全部窗口一次支付。中央 p 权 w_N(p)/log(N−p) 的上确界加总变差为 O(1/L)，可直接部分求和。

写 I_j=(N^{a_j},N^{c_j}]，a_j、c_j 使用与目标域相交后的真实端点。由于 q>m，φ(qm)=(q−1)φ(m)，而模型主和精确等于

```math
\sum_m\frac{\beta_m^{(j)}}{\varphi(m)}
=
\sum_{a,b\le R_j}
\frac{\lambda_a^{(j)}\lambda_b^{(j)}}{[a,b]^\delta\varphi([a,b])}
=
\frac1{\mathcal G_{R_j}}
=\delta h_N(\delta)(1+\varepsilon_{R_j}).
\tag{28.17}
```

对 q 再用 PNT 及部分求和，平方权单位窗的主项是下面括号乘以 1+ε_{R_j}。Euler 主项的偏差为 O(NS·ε_{R_j}/t)，实际正平方差由 (28.12) 控制。两者合并得到

```math
\begin{aligned}
\frac{\mathcal K[I_j;F_\delta]}{NS}
={}&r_NA_N\left\{
(c_j-a_j)-\frac{e^{-a_jt}-e^{-c_jt}}t
\right\}\\
&+O\!\left(\frac{(1+j^2)e^{-j/2}}t\right)
+\mathcal R_{N,j},\\
\sum_j|\mathcal R_{N,j}|&=O_A(L^{-A}).
\end{aligned}
\tag{28.18}
```

q|N 的模型删项、高次素数幂和端点误差均在既有预算或任意固定对数精度内。平方替换本身只应用于普通素数三元组；没有未经估计就删除 U_R 在高次素数幂行上的贡献。最后一个部分窗的主项按其真实宽度保留，不能把它丢成 O(NS/t)。

对 j≥J 累加，Σ(1+j²)e⁻ʲ/²≪(1+J²)e⁻ᴶ/²，主项端点望远镜相消，得到 (28.1)。这次无需另外构造下筛：先评价平方主界，再用已证的实际正差补回即可得到双侧渐近。

## 28.8 提取式与更窄的下侧边带

对整数 16≤J≤J_old，令 𝒦_{N,J} 保持第二十七轮的原始定义，即 q>N^{1/2−J/t}、d>D_* 的全部正块。用 (28.1) 的分段版本实际评价旧边界与新边界之间的差，得到

```math
\boxed{
g_N^{\rm prime}
=
r_N\left(\frac t2+J+1\right)
-t\,\frac{\mathcal K_{N,J}}{NS}
+O\{\Phi(J)+t^{-2}\}.
}
\tag{28.19}
```

再用上一轮固定 R₀=N^{1/32} 的全剩余块正化估计，定义 λ^{(0)} 为这一固定 R₀ 的最优系数，便有

```math
\boxed{
g_N^{\rm prime}
=
r_N\left(\frac t2+J+1\right)
-t\,(\lambda^{(0)})^{\mathsf T}\mathsf B_{N,J}\lambda^{(0)}
+O\{\Phi(J)+t^{-2}\}.
}
\tag{28.20}
```

两类 R 各有用途：R_j 用于已评价的小于平方根的单位窗；R₀ 用于整个剩余块的有限实际矩阵。两者没有混为一个截断。新的剩余块仍包括所有 q>√N 的贡献。

```math
\begin{gathered}
J_*(t)=\left\lceil4\log t+4\log\log t\right\rceil,\\
\Phi(J_*)=O(t^{-2}),\qquad
\frac{J_*}{t}=O\!\left(\frac{\log t}{t}\right).
\end{gathered}
\tag{28.21}
```

因而在保持提取误差 O(t⁻²) 时，下侧未评价边带从第二十五轮的 O((log t)²/t) 缩到 O(log t/t)。固定充分大的 J 给固定的 O(Φ(J)) 预算；若只需 o(1)，J 可以任意缓慢趋于无穷。若再切到第二十六轮的正规子和，仍须保留 −e_{N,J}；对 J=J_*，该删项预算为 O((log t)²/t)，不能冒充 O(t⁻²)。

## 28.9 实际变分问题已被短平方权逼近

以下重新固定 R₀=N^{1/32}，记 k_{N,J}=𝒦_{N,J}^{pr}/(NS)，并把同一余因子 d 的真实三元组权聚合成

```math
\begin{gathered}
\alpha_d=\frac1{\delta NS}
\sum_{\substack{(p,d,q)\in\mathscr T_{N,J}}}\mathcal W_N(p,d,q),\\
Q_{N,J}(c)=c^{\mathsf T}\mathsf B_{N,J}c
=\sum_d\alpha_d\,\mathbb E_d L_{c,d}^{\,2},\qquad
L_{c,d}=\sum_{\substack{a\le R_0\\a\mid d}}c_aX_a.
\end{gathered}
```

对任意实 c，不必先规定 c₁=1，全未选择事件都满足 L_{c,d}J_d=c₁J_d。因此

```math
\begin{aligned}
Q_{N,J}(c)-k_{N,J}c_1^2
&=\sum_d\alpha_d
\mathbb E_d(L_{c,d}-c_1J_d)^2,\\
\boxed{\quad
\mathsf C_{N,J}:=
\mathsf B_{N,J}-k_{N,J}e_1e_1^{\mathsf T}
\succeq0.
\quad}
\end{aligned}
\tag{28.22}
```

设 η_{N,J}=Q_{N,J}(λ^{(0)})−k_{N,J}。上一轮实际正化定理给出 η_{N,J}≪BL⁻¹/²。于是整个实际系数优化问题满足

```math
\begin{gathered}
\beta_{N,J}:=\min_{c_1=1}Q_{N,J}(c),\\
\boxed{
k_{N,J}\le\beta_{N,J}
\le Q_{N,J}(\lambda^{(0)})
\le k_{N,J}+\eta_{N,J},
}\\
0\le Q_{N,J}(\lambda^{(0)})-\beta_{N,J}
\ll BL^{-1/2}=o(t^{-M})
\quad\text{每个固定 }M.
\end{gathered}
\tag{28.23}
```

这不是所需的算术上界，而是对系数优化能带来多少实际改变量的定量限制。即使找到真实矩阵的精确最优系数，在 g 的提取式里最多改善 O(tBL⁻¹/²)，无法靠目标值下降本身得到固定正余量。

## 28.10 Schur 补与不依赖条件数的证书

将实际矩阵按指标 1 与其余指标分块。用 A⁺ 表示 Moore–Penrose 逆，半正定性保证 v∈ran A，并给出

```math
\begin{gathered}
\mathsf B_{N,J}=
\begin{pmatrix}b&v^{\mathsf T}\\v&A\end{pmatrix},\\
\beta_{N,J}=b-v^{\mathsf T}A^+v,\qquad
\beta_{N,J}-k_{N,J}\ge0,\\
r_\lambda=v+A\lambda_{>1}^{(0)},\\
Q_{N,J}(\lambda^{(0)})-\beta_{N,J}
=r_\lambda^{\mathsf T}A^+r_\lambda
\le\eta_{N,J}.
\end{gathered}
\tag{28.24}
```

更直接的方向证书来自在残差矩阵 C_{N,J} 上用 Cauchy–Schwarz。对每个 z₁=0，

```math
\boxed{
|z^{\mathsf T}\mathsf B_{N,J}\lambda^{(0)}|^2
\le
\eta_{N,J}\,z^{\mathsf T}\mathsf B_{N,J}z.
}
\tag{28.25}
```

小特征值不会放大可获得的目标值改进，因为相应方向上的梯度也受同一能量界控制。该结论只控制二次型能量距离，未给出系数的欧氏距离或逐项距离。

同样的结论适用于增加任意在 J_d=1 时为零的特征函数，包括依赖真实三元组的特征。所有归一化试函数仍在该事件上等于 1，故平方范数至少为 k_{N,J}；原 λ^{(0)} 仍是可行点，总改善仍不超过 η_{N,J}。这不排除换表示后更容易证明算术估计；若分析界因此改善 1/t，改进来自新的相关估计，而非实际变分目标大幅下降。

## 28.11 活跃指标与局部截断损失

称 a≤R₀ 活跃，若存在 α_d>0 且 a|d。每个实际 d 上的 Bernoulli 分布对全部有限配置均赋正概率，故不同平方自由单项式线性独立。由此

```math
\ker\mathsf B_{N,J}
=
\operatorname{span}\{e_a:a\text{ 不活跃}\}.
\tag{28.26}
```

在活跃坐标上，若所有正权 d 都满足 rad(d)≤R₀，则残差矩阵 C_{N,J} 的零空间由向量 (μ(a)) 张成，β_{N,J}=k_{N,J}。若某个正权 d 满足 rad(d)>R₀，则残差矩阵 C_{N,J} 在活跃坐标上正定，β_{N,J}>k_{N,J}。证明是比较 L_{c,d}=c₁∏_{ℓ|d}(1−X_ℓ) 的全部单项式系数；遗漏的最高平方自由除子会迫使 c₁=0。无正权行的退化情形直接另行解释。

还可以逐 d 衡量短支撑的不可避免损失。此处局部概率是 θ_ℓ=ℓ⁻δ，与模型概率 ρ_δ(ℓ) 不同。定义

```math
\begin{gathered}
G_d(R_0)=
\sum_{\substack{a\mid\operatorname{rad}(d)\\a\le R_0}}
\prod_{\ell\mid a}\frac{\theta_\ell}{1-\theta_\ell},\\
\min_{c_1=1}\mathbb E_dL_{c,d}^{\,2}
=\frac1{G_d(R_0)},\qquad
F_\delta(d)=\frac1{G_d(\infty)},\\
u_d=F_\delta(d)G_d(R_0)
=\mathbb P_d\!\left(\prod_{\ell:X_\ell=1}\ell\le R_0\right).
\end{gathered}
\tag{28.27}
```

局部最小值由同一有限 Selberg 对角化得到。逐行的最小值相加只会小于共同系数向量的最小值，所以

```math
\boxed{
0\le
\sum_d\alpha_dF_\delta(d)\frac{1-u_d}{u_d}
\le\beta_{N,J}-k_{N,J}
\le\eta_{N,J}.
}
\tag{28.28}
```

左端衡量所选素因子乘积超过 R₀ 的局部截断损失；共同系数不能同时适配所有局部最优值时还会产生非负差。这些是实际测度上的结构结论，方向仍是对正化误差的下界与控制，不是 k_{N,J} 的临界上界。

## 28.12 固定素因子窗口的精确标记分配

作为独立的算术分布输入，固定 0<η₁<η₂<1/10，令 I=(N^{η₁},N^{η₂}]，H_I(a) 为 a 在 I 内的不同素因子数。在 J≤J_old 的范围内，充分大 N 自动满足 η₁>2J/t、η₁>t⁻³、η₂<1/2−J/t。对平方自由 d，有

```math
\boxed{
F_\delta(d)\mathbf1_{H_I(d)>0}
=
\sum_{\substack{r\mid d\\r\in I\\r\ {\rm prime}}}
F_\delta(r)
\frac{F_\delta(d/r)}{1+H_I(d/r)}.
}
\tag{28.29}
```

每个求和项均为 F_δ(d)/H_I(d)，故总和精确恢复原权。这里均匀分摊所有可用标记，无须附加“r 是最小素因子”的排序约束。

```math
\begin{aligned}
\beta_r^I
&=
\mathbf1_{\substack{r\in I,\ r\ {\rm prime}\\(r,N)=1}}
F_\delta(r),\\
\alpha_b^I
&=
\mu^2(b)\mathbf1_{(b,N)=1}
\mathbf1_{b\le N^{1-\eta_1}}
\sum_{\substack{q\mid b\\q>Z_J\\q\ {\rm prime}}}
\frac{F_\delta(b/q)}{1+H_I(b/q)}
\frac{\log q}{L}(1-q^{-\delta}),\\
c_m^I&=(\alpha^I*\beta^I)(m),\qquad
0\le\alpha_b^I,\beta_r^I\le1.
\end{aligned}
\tag{28.30}
```

系数界的要点是 b≤N^{1−η₁}<Z_J²，故 b 至多含一个大于 Z_J 的素因子 q。对平方自由 m≤N，展开卷积并用 (28.29) 即得

```math
c_m^I
=
\mathbf1_{(m,N)=1}
\sum_{\substack{q\mid m\\q>Z_J\\q\ {\rm prime}}}
F_\delta(m/q)\frac{\log q}{L}(1-q^{-\delta})
\mathbf1_{H_I(m/q)>0}.
\tag{28.31}
```

若此子块含两个不同的 q>Z_J，再乘任一标记 r>N^{η₁}，其乘积将超过 N。因此该子块的平方自由行自动具有唯一大标记，且 P⁺(d)≤Z_J。由于 r>D_*，小余因子限制也自动满足。

## 28.13 非平方自由卷积增量的实际预算

当 m 非平方自由且 c_m^I>0 时，每个有贡献的表示 m=rb 都满足 b 平方自由且 r|b。因此

```math
\begin{aligned}
0\le\sum_{m\le N}(1-\mu^2(m))c_m^I
&\le
\sum_{\substack{r\in I\\r\ {\rm prime}}}
\left\lfloor\frac N{r^2}\right\rfloor
\ll N^{1-\eta_1},\\
G_N(m)&=\frac L\delta
w_N(N-m)\frac{\log(N-m)}{\log m},\\
0\le
\sum_{\substack{m\ {\rm central}\\N-m\ {\rm prime}}}
G_N(m)c_m^I-\mathcal T_I
&\ll N^{1-\eta_1}\frac{L^2}{t}.
\end{aligned}
\tag{28.32}
```

这里 𝒯_I 是原普通素数正块中 m=dq 平方自由、H_I(d)>0 的子和。该替换的方向是上界，误差对固定 η₁ 比任意固定对数负幂更小。原块的其他非平方自由行须使用前轮的另列预算，不能由此式一并删除。

## 28.14 Fouvry 定理对明确卷积系数的适用

[Fouvry 1987，Autour du théorème de Bombieri–Vinogradov II](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf) 印刷第 619–620 页的条件 (1.3) 与 Corollaire 2(i)，允许除数有界的长因子、满足 Siegel–Walfisz 条件的短因子、|a|≤x 的移动余类，以及良可分解的模数权。这里 α^I≤1；β^I 限制在任意区间 V⊂[R,2R] 后仍满足该条件，统一性如下。

素数的 Siegel–Walfisz 估计通过部分求和加入 1−r⁻δ，其绝对值和总变差均至多 1。删去 r|N 只删去 O_{η₁}(1) 个素数；条件 (1.3) 中额外的 (r,d)=1 至多删去 O(ω(d)) 项，被其允许的 τ₂(d) 因子吸收。因此可取统一的除数阶 K=2。α^I 对 N、J、δ 和 H_I 的依赖不影响其一致有界性。

为使源定理的余类范围逐字成立，使用倍率 χ=17/16 的因子区间 U⊂[M,χM]、V⊂[R,χR]，再将它们视为标准 [M,2M]、[R,2R] 支撑，取 x=4MR。若该矩形与中央乘积范围相交，则

```math
x=4MR
\ge\frac{4(8/27)}{(17/16)^2}\,N
=\frac{8192}{7803}\,N>N,
\qquad x\asymp N.
\tag{28.33}
```

于是 a=N 符合 |a|≤x。设 ν=log R/log x，固定足够小的 ζ>0，使 ζ≤ν≤1/10，且令 Q=x^{(5−5ν)/9−ζ}。可选 ζ<min{η₁/2,(1−10η₂)/18}，从而对充分大 N，分布水平严格超过 x^{1/2}。对任意一级良可分解权 γ_ℓ，定义

```math
\begin{aligned}
E_\gamma(U,V)
:={}&
\sum_{\substack{\ell\le Q\\(\ell,N)=1}}\gamma_\ell
\left\{
\sum_{\substack{b\in U,\ r\in V\\br\equiv N\pmod\ell}}
\alpha_b^I\beta_r^I\right.\\
&\left.\hspace{25mm}
-\frac1{\varphi(\ell)}
\sum_{\substack{b\in U,\ r\in V\\(br,\ell)=1}}
\alpha_b^I\beta_r^I
\right\}.
\end{aligned}
```

```math
\boxed{
|E_\gamma(U,V)|
\ll_{A,\eta_1,\eta_2,\zeta}
NL^{-A}
\qquad\text{每个固定 }A>0.
}
\tag{28.34}
```

这是对本题明确定义系数的已完成分布输入。模数上的符号和必须保留；它不是对每个模数偏差取绝对值后再求和的结论。γ 也不是前面随机 Selberg 平方的 λ，不可直接互换两种系数条件。

## 28.15 切换主核与未覆盖的临界余因子

(28.34) 中的主项仍为下列带互素约束的明确核：

```math
\begin{gathered}
K_{\gamma,N}(m)
=
\sum_{\substack{\ell\le Q\\(\ell,Nm)=1}}
\frac{\gamma_\ell}{\varphi(\ell)},\\
\sum_{b\in U,\ r\in V}
\alpha_b^I\beta_r^I K_{\gamma,N}(br).
\end{gathered}
\tag{28.35}
```

不能直接把 (ℓ,m)=1 删除成一个仅依赖 N 的常数。选择线性筛权后，素数 ℓ∤Nm 的局部密度为 1/(ℓ−1)，而 ℓ|Nm 时为零；相应 Euler 主项还带有 𝔠(m)。该核在当前标记权下的平均、中央权与耦合切口的转移，以及 H_I(d)=0 的补集，都还需要独立处理。本轮没有据此宣称全尾得到 18/5 或其他新的数值上界。

```math
\boxed{
\text{每个固定 }v>0,\qquad
d\le N^{v/t}
\ \Longrightarrow\ H_I(d)=0
\quad(N\text{ 充分大}).
}
\tag{28.36}
```

这指出一个具体的覆盖边界：任何固定 η₁>0 的这套分解，最终完全不包含原来的固定 v 临界余因子窗口。令 η₁随 N 趋零需要额外的一致分布定理，不能直接由固定参数的 Fouvry 推论取得。

另核对 [Pan 原文印刷第 150 页 Theorem 3](https://camath.fudan.edu.cn/cambcn/ch/reader/create_pdf.aspx?file_no=1B114&flag=1)：它确实允许支撑 a≤x^{1−ε} 的任意一致有界实系数 f(a)，并把 f(a) 保留在卷积偏差的绝对值内部，水平为 x^{1/2}(log x)^{−B₂}。这确认有界余因子权可以进入该卷积均值定理；并不提供本题超平方根全尾或 1/t 级常数的估计。

## 28.16 仍需证明的单边输入与成果状态

经过新的指数精度窗口评价，所需的实际单边义务保持为

```math
\boxed{
(\lambda^{(0)})^{\mathsf T}\mathsf B_{N,J}\lambda^{(0)}
\le
\frac{r_N}{2}
+\frac{r_N(J+1)-1/12}{t}.
}
\tag{28.37}
```

若对 J=J_*(t) 证明 (28.37)，则 (28.20) 给出 g_N^prime≥1/12−O(t⁻²)；若对某个允许的 J→∞ 证明它，则给出 1/12−o(1)。本轮尚未证明 (28.37)，完整 Ratios 假设与整数强哥猜也仍未证明。

新增已证内容包括：平方差的非乘法正卷积；其精确调和质量与最优值导数恒等式；对 N 一致的对数矩与局部实际正差；带除数权 BV 及自适应平方窗的 Φ(J) 误差；保持 O(t⁻²) 精度时 O(log t/t) 的下侧边界；实际变分的近最优证书、Schur 补及局部损失；以及固定素因子标记子块的精确卷积与 Fouvry 矩形分布输入。

核验逐项覆盖局部卷积、导数中固定 R 的条件、Rankin 分母下界、N 依赖、闭端点及最后部分窗、跨窗模数单射、带权 BV 的除数损失、A_N 的保留、素数幂的原核预算、实际与模型矩阵的区别，以及 Fouvry 的余类范围和符号权条件。另以有限素数集合和 320 个互素整数检查公式实现：卷积与质量误差至多 3.1×10⁻¹⁶，导数中心差分误差约 2.8×10⁻¹¹；数值检查不替代证明。数学论证已作独立交叉审查，未作 Lean 形式化验证。
