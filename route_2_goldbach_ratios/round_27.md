# 第二十七轮：平方根临界边带的实际评价与短 Selberg 平方主界

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮完成两项新估计。第一，改用局部平均尾而非逐点尾，将平方根下方的已评价标记区推进到 q≤N^{1/2−J/t}：J 可以固定，归一化误差为 O((1+√J)e^{−√J/2}/t)。旧下支有真实主量 r_Nη_N·NS，不能整支删除。第二，在展开长度仍为 N^{1/16} 的条件下，构造逐点支配 F_δ 的随机 Selberg 平方，其实际三元组替换误差为 O(NS·B·L⁻¹/²)。最后所需的临界单边上界仍未证明。

## 27.1 记号与两个估计的范围

沿用前轮固定权重 w_N、0≤w_N≤1、TV(w_N)≤4、中央支撑 [a₀N,b₀N]，其中 a₀=8/27、b₀=19/27。S 为既定 Goldbach 奇异级数，κ_N=N⁻¹∫w_N，r_N=κ_Nh_N(δ)/S，且 h_N(δ)/S=1+O(δB)。以下 N 为充分大的偶数。

```math
\begin{gathered}
L=\log N,\quad B=\log L,\quad t=16B,\quad \delta=t/L,\quad
D_*=\exp(L/t^3),\\
\eta_{\rm old}=\frac{50(\log t)^2}{t},\qquad
b_{\rm old}=\frac12-\eta_{\rm old},\\
F_\delta(d)=\prod_{\ell\mid d}(1-\ell^{-\delta}),\quad
\mathfrak c(d)=\prod_{\substack{\ell\mid d\\\ell>2}}\frac{\ell-1}{\ell-2},\\
\mathfrak a_\delta(d)=\mathbf1_{(d,N)=1}\mathfrak c(d)F_\delta(d),\qquad
Q_\delta(D)=\sum_{d\le D}\frac{\mathfrak a_\delta(d)}d.
\end{gathered}
```

标记窗口 K_N[a,c] 的定义保持第二十五轮不变：只增加 N^a<q≤N^c，保留共同 N、两个 Mangoldt 权、互素条件、中央权、(1−q⁻δ) 和 log(dq) 分母。本轮窗口渐近首先针对这个完整正权和；任意算术 selector 的子和不自动具有相同主项。

```math
\begin{gathered}
W_N=\int\frac{w_N(x)}{\log(N-x)}\,dx,\qquad
A_N=\frac{LW_N}{\kappa_NN}=1+O(L^{-1}),\\
Q_\delta(D)=\alpha_{N,\delta}\log D+\beta_{N,\delta}
+O(\mathcal E_N(D)),\qquad
\alpha_{N,\delta}=\delta\,\frac{h_N(\delta)}S,\\
Q_\delta(D)\ll1+\delta\log D,\qquad
\mathcal E_N(D)=e^{-c\sqrt{\log D}}+
(1+\delta\log D+\delta B)e^{-\log D/(4B)}.
\end{gathered}
```

这里调用第二十三轮已证的 Q 展式。尤其在 D≥N^{1/5} 的固定幂区间内，它对本轮参数一致；下面只需要该处的 O(1) 余项及精确相同的常数项 β。

## 27.2 Euler 截断尾的正卷积

取 U≥1、z=exp(U/δ)，定义 F_{δ,z}(d) 为仅保留 ℓ≤z 的局部因子。逐点有 F_{δ,z}≥F_δ。新的关键是估计其局部调和平均差，而不使用旧的 (t/U)e⁻ᵁ 逐点相对误差。

```math
\begin{gathered}
F_{\delta,z}(d)=\prod_{\substack{\ell\mid d\\\ell\le z}}
(1-\ell^{-\delta}),\qquad
\mathfrak a_z(d)=\mathbf1_{(d,N)=1}\mathfrak c(d)F_{\delta,z}(d),\\
c_\ell=\frac{\ell-1}{\ell-2},\qquad
a_\ell=c_\ell(1-\ell^{-\delta}).
\end{gathered}
```

因为 N 为偶数、0<δ≤1/2，对允许的 ℓ≥3 有 ℓ^δ≤√ℓ<ℓ−1，从而 0<a_ℓ<1。局部生成函数之比给出一个非负乘法卷积核 g_z：

```math
\begin{aligned}
\frac{1+(c_\ell-1)X}{1-(1-a_\ell)X}
&=1+\frac{c_\ell\ell^{-\delta}X}{1-(1-a_\ell)X},
\qquad \ell>z,\ \ell\nmid N,\\
g_z(\ell^k)
&=c_\ell\ell^{-\delta}(1-a_\ell)^{k-1}\quad(k\ge1),\\
g_z(\ell^k)&=0\quad(\ell\le z\text{ 或 }\ell\mid N,\ k\ge1),\\
g_z(1)&=1,\qquad
\boxed{\ \mathfrak a_z=\mathfrak a_\delta*g_z,\qquad g_z\ge0.\ }
\end{aligned}
\tag{27.1}
```

记 E₁(U) 为从 U 到无穷的指数积分 ∫ e⁻ᵛdv/v。Euler 乘积与对数导数给出两个一致的正矩估计：

```math
\begin{aligned}
G_z-1
&:=\sum_{e\ge1}\frac{g_z(e)}e-1
\ll E_1(U)\ll\frac{e^{-U}}U,\\
H_z
&:=\sum_{e\ge1}\frac{g_z(e)\log e}e
\ll\delta^{-1}e^{-U}.
\end{aligned}
\tag{27.2}
```

证明只需 g_z 在 ℓ 处的调和局部增量及其对数导数均为 O(ℓ⁻¹⁻δ)，再用 Chebyshev 与部分求和：Σ_{ℓ>z}ℓ⁻¹⁻δ≪E₁(U)、Σ_{ℓ>z}(log ℓ)ℓ⁻¹⁻δ≪δ⁻¹e⁻ᵁ。删去 ℓ|N 的因子只会减小这些正量，常数不随 N 的素因子结构增长。

## 27.3 一个自然宽度区间的尾误差

设 N^{2/5}≤D₋≤D₊≤N^{3/4}，且 log(D₊/D₋)≤L/t+O(1)。先用半开区间，避免遗漏端点；约定 Q_δ(x)=0 于 x<1。由 (27.1) 精确得到

```math
\sum_{D_-<d\le D_+}
\frac{\mathfrak a_z(d)-\mathfrak a_\delta(d)}d
=
\sum_{e>1}\frac{g_z(e)}e
\left\{Q_\delta(D_+/e)-Q_\delta(D_-/e)\right\}.
\tag{27.3}
```

当 e≤√D₋ 时，两个 Q 自变量至少为 N^{1/5}。β 精确相消，区间质量为 O(1+δlog(D₊/D₋))=O(1)，故这一部分至多 O(G_z−1)。当 e>√D₋ 时，用 Q≤O(t) 和对数矩，有

```math
\begin{aligned}
t\sum_{e>\sqrt{D_-}}\frac{g_z(e)}e
&\le\frac{tH_z}{\log\sqrt{D_-}}
\ll e^{-U},\\
\boxed{\ 
\sum_{D_-<d\le D_+}
\frac{\mathfrak c(d)\mathbf1_{(d,N)=1}}d
\{F_{\delta,z}(d)-F_\delta(d)\}
\ll e^{-U}.\ }
\end{aligned}
\tag{27.4}
```

闭区间也成立：小 e 部分补回一个原子，因 𝔞_δ(n)≤1，其质量至多 e/D₋，仍被 O(1) 的区间界涵盖；大 e 部分照旧使用 Q。这里没有另乘 𝔠(d)≪B，因为完整局部因子已在正卷积中支付。

## 27.4 按距平方根的自然坐标分段

```math
\begin{gathered}
u(q)=t\left(\frac12-\frac{\log q}{L}\right),\\
I_j=\{q:j\le u(q)<j+1\}
=\left(N^{1/2-(j+1)/t},\,N^{1/2-j/t}\right],\\
D_{-,j}=a_0N^{1/2+j/t},\qquad
D_{+,j}=b_0N^{1/2+(j+1)/t}.
\end{gathered}
```

q∈I_j 且 m=dq∈[a₀N,b₀N] 时，d 位于上述包络中，log(D₊,j/D₋,j)=L/t+O(1)。在 q≥N^{5/16} 的范围，包络满足 27.3 的固定幂条件。固定 d 的统一两素数筛给出计数 ≪NS·𝔠(d)/(dL²)，而其余权至多 L/δ。因此 (27.4) 转移为实际两素数和的估计

```math
0\le
K_{N,j}^{\rm pr}(F_{\delta,z})-K_{N,j}^{\rm pr}(F_\delta)
\ll \frac{NS}{t}e^{-U}.
\tag{27.5}
```

这个步骤保留了 p=N−dq 与 q 同时为素数的条件。高次素数幂在完整正块中只支付一次，预算仍为 δ⁻¹(√N+N^{27/32})，因为这里最小标记指数为 5/16。

对每个 j≥16，取随区间变化的参数

```math
\begin{gathered}
U_j=s_j=\frac{\sqrt j}{2},\qquad
z_j=\exp(U_j/\delta)=N^{\sqrt j/(2t)},\\
D_j=z_j^{s_j}=N^{j/(4t)},\\
q_{\max,j}D_j=N^{1/2-3j/(4t)}
\le N^{1/2-12/t}\ll_A\frac{\sqrt N}{L^A}.
\end{gathered}
\tag{27.6}
```

第二十五轮的两次有限概率 Rosser 夹逼对每个区间分别使用，筛密度仍为 ρ(ℓ)=ℓ⁻δ/(ℓ−1)。统一权与误差可由 [Wu，Lemma 3.1 及式 (2.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on_values_taken_by_the_largest_prime_factor_of_shifted_primes.pdf) 核对；筛函数 F(s)、f(s)=1+O(e⁻ˢ) 见 [Tao，线性筛讲义式 (12)–(13) 后](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)。使用的是 Wu 的统一维数乘积条件，不把较强的 ρ(ℓ)=1/ℓ+O(ℓ⁻²) 假设套到本题。 这里先夹逼 F_{δ,z_j}，再用 (27.5) 支付其与 F_δ 的差；不要求旧逐点尾条件 (t/U_j)e^{−U_j}<1/2。

```math
\begin{aligned}
V_\delta(z_j)
&:=\prod_{\substack{\ell\le z_j\\\ell\nmid N}}
\left(1-\frac{\ell^{-\delta}}{\ell-1}\right)
=\delta h_N(\delta)\{1+O(E_1(U_j))\},\\
\sum_{e\mid P(z_j)}
\frac{\lambda_{j,e}^{\pm}e^{-\delta}}{\varphi(e)}
&=V_\delta(z_j)\{1+O(e^{-s_j})\},
\qquad |\lambda_{j,e}^{\pm}|\le1,\quad e\le D_j .
\end{aligned}
```

在 j≤3t/16 时，D_j≤N^{3/64}<N^{5/16}≤q。每个模数 qe≤√N 至多含有一颗这样的标记素数 q，故 (q,e)↦qe 在所有区间合并后仍单射。系数随 j 变化不会产生额外模数重数；普通 BV 的最大余项可一次性累计支付。

令 a_j=1/2−(j+1)/t、c_j=1/2−j/t。结合 (27.5) 与两侧筛主项，一个完整单位窗满足

```math
\frac{K_N[a_j,c_j]}{NS}
=
r_NA_N\left[
\frac1t-\frac{e^{-a_jt}-e^{-c_jt}}t
\right]
+
O\!\left(\frac{e^{-\sqrt j/2}}t\right)
+\mathcal R_{N,j}.
\tag{27.7}
```

对单位窗内的任意子区间，同式使用实际对数宽度和相应指数端点。所有所用区间的 BV、PNT、端点原子和全局素数幂余项可以合计为 O_A(L⁻ᴬ)，任意固定 A 均可。A_N−1 及指数核则保留在上式中，不把它们单独误记成任意对数节省。

## 27.5 已评价区达到 J 除以 t 的临界距离

对整数 16≤J≤3t/16，将从 J 开始的单位窗累计至标记下端 N^{5/16}。最后不足一个单位窗时，主项按真实宽度计算。由于 Σ_{j≥J}e^{−√j/2}≪(1+√J)e^{−√J/2}，得到

```math
\begin{gathered}
\Psi(J)=(1+\sqrt J)e^{-\sqrt J/2},\\
\boxed{
\begin{aligned}
\frac{K_N[5/16,\;1/2-J/t]}{NS}
={}&r_NA_N\left[
\frac3{16}-\frac Jt
-\frac{e^{-5t/16}-e^{-t/2+J}}t
\right]\\
&+O\!\left(\frac{\Psi(J)}t\right)+O_A(L^{-A}).
\end{aligned}}
\end{gathered}
\tag{27.8}
```

常数对上述 J 范围一致。若简写为 r_N(3/16−J/t)，中央对数修正与指数核可以吸收入 Ψ(J)/t，因为在 J≤3t/16 内，L⁻¹ 和 e^{−5t/16} 均比 e^{−√J/2} 小得多。

这个结论允许先固定 J，再令 N→∞；提取后的误差为 O(Ψ(J))，而 Ψ(J)→0。它也允许 J=J_N 任意缓慢地趋于无穷。原先要求 ηt 约为 (log t)² 的限制来自逐点尾支付方式，本轮用局部平均尾与可求和的分段误差绕过了该限制。

这不等于在固定 J 下获得 O(t⁻²) 的提取误差，也不等于评价到了 q=√N：固定 J 的核心仍有常数级提取预算。

## 27.6 旧平方根下支具有实际主量

令 K_{-,old} 为第二十六轮正规子和中 q<√m·e^{−W} 的下支，W=L/t³，旧阈值仍为 q>N^{1/2−η_old}。则本轮得到

```math
\boxed{
\frac{K_{-,{\rm old}}}{NS}
=r_N\eta_{\rm old}+O(t^{-1}).
}
\tag{27.9}
```

证明先对完整原正权的 q∈(N^{1/2−η_old},√N] 分段。固定 J₀≥16 后，u(q)≥J₀ 的部分由 (27.8) 评价，主项为 r_N(η_old−J₀/t)，误差 O(1/t)。剩余 0≤u<J₀ 对应的 d 区间质量为 O(J₀)，固定 d 两素数筛给贡献 O(NS·J₀/t)。

把 q≤√N 换成 q<√m·e^{−W}，差别被 |log(q/√m)|≤W+O(1) 的正 K 带覆盖，成本 O(NS/t³)。再执行第二十六轮正规化删项，其总成本为 o(NS/t)，故得到 (27.9)。这里没有把任意 selector 的渐近直接套上去，正规化成本是另行支付的。

由于 r_N 有正的固定下界，tK_{-,old}/(NS)=50r_N(log t)²+O(1) 趋于无穷。所以下支不能整支删成 O(NS/t)；本轮实际评价掉的是它的 r_Nη_old 主量，剩余不确定性才位于 1/t 级别。

## 27.7 新剩余块和提取式

对整数 16≤J≤η_old t，定义新的实际剩余块 𝒦_{N,J}，只把大标记阈值改为 N^{1/2−J/t}，其余原权保持不变。

```math
\begin{aligned}
b_J&=\frac12-\frac Jt,\qquad Z_J=N^{b_J},\\
\mathcal K_{N,J}
&=\frac1\delta
\sum_{\substack{d>D_*\\(d,N)=1}}F_\delta(d)
\sum_{\substack{c>Z_J\\(c,N)=1\\N-dc\ge2}}
\Lambda(c)\Lambda(N-dc)w_N(N-dc)
\frac{1-c^{-\delta}}{\log(dc)} .
\end{aligned}
\tag{27.10}
```

新旧阈值之间的标记都小于 √N，故对应 d≥a₀√N>D_*；新增窗口与已删除的小余因子不重叠。将 (27.8) 的实际窗口主项从旧提取式扣去，η_old t 项通过真实评价抵消，得到

```math
\boxed{
g_N^{\rm prime}
=
r_N\left(\frac t2+J+1\right)
-\frac{t\mathcal K_{N,J}}{NS}
+O\{\Psi(J)+t^{-2}\}.
}
\tag{27.11}
```

该式对上述 J 范围一致。对任何 J_N→∞ 且 J_N≤η_old t，误差趋零。例如可取最终满足 J_N≥16 的 J_N=ceil((log log t)²)，从而已评价区的边界距离由 50(log t)²/t 改为约 (log log t)²/t；其提取误差为 O((1+log log t)/√(log t)+t⁻²)。这是用误差可求和得到的临界尺度推进，不保持旧的 O(t⁻²) 速率。

若还要沿用唯一大素因子正规化，把第二十六轮各定义中的 η 替换为 J/t 即可。其非负删项误差满足

```math
\begin{aligned}
e_{N,J}
&=\frac{t(\mathcal K_{N,J}-\mathcal L_{N,J}^{\rm reg})}{NS}\ge0,\\
e_{N,J}
&\ll
\frac{J^2+J}{t}+t^{-2}+\delta t
+LN^{-b_J/2}+L^2N^{-b_J}.
\end{aligned}
\tag{27.12}
```

因此 J_N=o(√t) 时，正规化仍只损失 o(1) 的提取误差；两条 q 大于或小于 √m 的带外分支继续保留。若使用正规子和，式 (27.11) 中必须另写 −e_{N,J}，不能把它并入有符号的截断替换项。

## 27.8 在相同短水平内构造非负 Selberg 平方

以下是与临界窗口估计独立的第二项主结果。它对原来的完整剩余块及新 𝒦_{N,J} 均适用。取 R=N^{1/32}，平方展开的最小公倍数仍只到 R²=N^{1/16}。

```math
\begin{gathered}
\rho(\ell)=\frac{\ell^{-\delta}}{\ell-1}\quad(\ell\nmid N),\\
h(m)=
\begin{cases}
\displaystyle\prod_{\ell\mid m}\frac{\rho(\ell)}{1-\rho(\ell)},
&\mu^2(m)=1,\ (m,N)=1,\\
0,&\text{其他},
\end{cases}
\qquad h(1)=1,\\
\mathcal G_R=\sum_{m\le R}h(m),\qquad
\mathcal G_a(x)=\sum_{\substack{m\le x\\(m,a)=1}}h(m).
\end{gathered}
```

在允许的平方自由 a≤R 上定义下式，其余 λ_a=0。标准 Selberg 对角化可核对 [Ford 讲义第 4 节](https://ford126.web.illinois.edu/sieve2023.pdf)；下面把本题所需的系数、随机化和一致尾界直接展开证明。

```math
\boxed{
\lambda_a
=
\mu(a)\prod_{\ell\mid a}(1-\rho(\ell))^{-1}
\frac{\mathcal G_a(R/a)}{\mathcal G_R},
\qquad \lambda_1=1,\quad |\lambda_a|\le1.
}
\tag{27.13}
```

系数界来自 𝒢_R≥𝒢_a(R/a)Σ_{k|a}h(k)：这些 k 与余因子互素、乘积均不超过 R，并且分解唯一。对于任意具有同样支撑且 λ₁=1 的实系数，记 y_r=Σ_{r|a,a≤R}λ_aρ(a)，则

```math
\begin{aligned}
\mathcal Q_\rho(\lambda)
&:=\sum_{a,b\le R}\lambda_a\lambda_b\rho([a,b])
=\sum_{r\le R}\frac{y_r^2}{h(r)},\\
\sum_{r\le R}\mu(r)y_r&=1,\\
\mathcal Q_\rho(\lambda)-\frac1{\mathcal G_R}
&=
\sum_{r\le R}\frac1{h(r)}
\left(y_r-\frac{\mu(r)h(r)}{\mathcal G_R}\right)^2.
\end{aligned}
\tag{27.14}
```

这些 r 求和只取允许的平方自由指标，避免除以 h(r)=0。第一行由 1/ρ((a,b))=Σ_{r|(a,b)}1/h(r) 得到；第二行是 Möbius 反演。式 (27.13) 正好使最后一行取零，因此模型二次型的精确最小值为 1/𝒢_R。

## 27.9 逐点平方恒等式给出真正的正主界

对允许素数独立取 Bernoulli 变量 X_ℓ，P(X_ℓ=1)=ℓ⁻δ；固定 d 时只涉及其有限多个素因子。写 X_a=∏_{ℓ|a}X_ℓ，并令

```math
\begin{aligned}
J_d&=\prod_{\ell\mid d}(1-X_\ell),\\
L_{R,d}&=\sum_{\substack{a\le R\\a\mid d}}\lambda_aX_a,\\
U_R(d)&=\mathbb E L_{R,d}^2
=\sum_{\substack{a,b\le R\\a\mid d,\ b\mid d}}
\frac{\lambda_a\lambda_b}{[a,b]^\delta}.
\end{aligned}
```

在 J_d=1 时 L_{R,d}=λ₁=1，所以 L_{R,d}J_d=J_d。由此不是仅有一个粗上界，而是精确的非负平方差：

```math
\boxed{
U_R(d)-F_\delta(d)
=\mathbb E(L_{R,d}-J_d)^2\ge0
\qquad((d,N)=1).
}
\tag{27.15}
```

随机选择只用于证明有限代数身份，不把实际素数行假设成独立分布。平方中 λ_aλ_b 的符号抵消完整保留。展开可写为

```math
\begin{aligned}
U_R(d)&=\sum_{\substack{m\mid d\\m\le R^2}}\beta_m,\\
\beta_m&=m^{-\delta}
\sum_{\substack{a,b\le R\\[a,b]=m}}\lambda_a\lambda_b .
\end{aligned}
\tag{27.16}
```

β_m 可以有符号，U_R(d) 则逐点非负并支配 F_δ(d)。这里改善的是新平方主界的误差；没有把第二十六轮原 T_E 的误差指数直接从 3/2−√2 改写为 1/2。

## 27.10 对 N 一致的 Selberg 尾界

```math
\begin{gathered}
\mathcal G_\infty=\sum_{m\ge1}h(m)
=\prod_{\ell\nmid N}(1-\rho(\ell))^{-1}
=\frac1{\delta h_N(\delta)},\\
\varepsilon_R=\frac{\mathcal G_\infty}{\mathcal G_R}-1,\qquad
u=\delta\log R.
\end{gathered}
```

δ>0 保证该 Euler 积绝对收敛。对 0<σ<δ，有精确倾斜乘积

```math
\frac{\sum_m h(m)m^\sigma}{\mathcal G_\infty}
=
\prod_{\ell\nmid N}
\left(1+\frac{\ell^{\sigma-\delta}-\ell^{-\delta}}{\ell-1}\right)
\ll
\frac{\zeta(1+\delta-\sigma)}{\zeta(1+\delta)}
\ll\frac{\delta}{\delta-\sigma}.
\tag{27.17}
```

每个局部因子至少为 1，删去 ℓ|N 只会减小乘积。将 ℓ−1 换成 ℓ 的误差乘积由 Σℓ⁻² 控制；随后逐素数比较于 ζ 比值，得到常数对 N 一致的中间不等式。取 σ=δ(1−1/u)，Rankin 尾界给出

```math
\begin{aligned}
\frac{\mathcal G_\infty-\mathcal G_R}{\mathcal G_\infty}
&\ll R^{-\sigma}\frac{\delta}{\delta-\sigma}
\ll ue^{-u},\\
\varepsilon_R&\ll ue^{-u}\qquad(u\text{ 充分大}),\\
R=N^{1/32}
&\Longrightarrow u=B/2,\quad
\boxed{\ \varepsilon_R\ll B L^{-1/2}.\ }
\end{aligned}
\tag{27.18}
```

从相对尾质量转成 ε_R 时先取 u 足够大，使尾质量小于 1/2；本题 u=B/2→∞ 自动满足。特别地，模型最优值精确为 1/𝒢_R=δh_N(δ)(1+ε_R)。

## 27.11 平方差的精确 Mellin 单边比较

对每个 ε>0，本轮得到以下非负比较，它不仅给出整数均值，也保留后续谐和累加的常数项。

```math
\boxed{
\sum_{\substack{d\ge1\\(d,N)=1}}
\frac{\mathfrak c(d)\{U_R(d)-F_\delta(d)\}}{d^{1+\varepsilon}}
\le
\varepsilon_R
\sum_{\substack{d\ge1\\(d,N)=1}}
\frac{\mathfrak c(d)F_\delta(d)}{d^{1+\varepsilon}}.
}
\tag{27.19}
```

证明取整数概率权正比于 𝔠(d)d⁻¹⁻ε、(d,N)=1。其归一化和 Z_ε 有限，素数赋值独立。再执行 27.9 的随机选择后，被选中的整除素数集合 𝒮 的独立参数为

```math
\rho_\varepsilon(\ell)
=
\ell^{-\delta}\frac{c_\ell}{\ell^{1+\varepsilon}-1+c_\ell}
\le\frac{\ell^{-\delta}}{\ell-1}=\rho(\ell).
\tag{27.20}
```

另直接定义参数 ρ(ℓ) 的 Bernoulli 乘积概率 P₀。δ>0 使 Σρ(ℓ)<∞，故选中集合几乎必然有限，V₀=∏(1−ρ)>0。这里 P₀ 是合法的素数集合概率；它不要求把 ε=0 时发散的整数和 Σ𝔠(d)/d 归一化。

```math
\begin{aligned}
V_\varepsilon&=\prod_{\ell\nmid N}(1-\rho_\varepsilon(\ell)),\\
\frac{\mathbb P_\varepsilon(\mathcal S)}{V_\varepsilon}
&=\prod_{\ell\in\mathcal S}
\frac{\rho_\varepsilon(\ell)}{1-\rho_\varepsilon(\ell)}
\le
\prod_{\ell\in\mathcal S}\frac{\rho(\ell)}{1-\rho(\ell)}
=\frac{\mathbb P_0(\mathcal S)}{V_0}.
\end{aligned}
```

将这个逐个有限集合的比较应用于下面的非负平方。只需非负性，不要求该平方随集合包含关系单调。

```math
\begin{aligned}
H_\lambda(\mathcal S)
&=\left(
\sum_{\substack{a\le R\\\ell\mid a\Rightarrow\ell\in\mathcal S}}\lambda_a
-\mathbf1_{\mathcal S=\varnothing}
\right)^2,\\
\mathbb E_0H_\lambda
&=\mathcal Q_\rho(\lambda)-V_0
=\frac1{\mathcal G_R}-V_0=V_0\varepsilon_R,\\
\mathbb E_\varepsilon H_\lambda
&\le\frac{V_\varepsilon}{V_0}\mathbb E_0H_\lambda
=V_\varepsilon\varepsilon_R.
\end{aligned}
```

乘回 Z_ε，并用 Z_εV_ε=Σ_{(d,N)=1}𝔠(d)F_δ(d)/d^{1+ε}，就得到 (27.19)。中间的 V_ε/V₀ 完全相消，没有留下额外的 δ⁻¹ 因子。

局部 Euler 因子还给出

```math
\begin{aligned}
\sum_{\substack{d\ge1\\(d,N)=1}}
\frac{\mathfrak c(d)F_\delta(d)}{d^{1+\varepsilon}}
&\ll
\frac{\zeta(1+\varepsilon)}{\zeta(1+\delta+\varepsilon)},\\
\sum_{\substack{d\le D\\(d,N)=1}}
\frac{\mathfrak c(d)\{U_R(d)-F_\delta(d)\}}d
&\ll
(1+\delta\log D)\varepsilon_R
\ll(1+\delta\log D)ue^{-u},
\qquad D\ge e^2.
\end{aligned}
\tag{27.21}
```

第一行的局部修正为 1+O(ℓ⁻²)，常数一致；第二行取 ε=1/log D，利用平方差非负及 d^ε≤e。它不要求 D≥R。故以 U_R 取代 F_δ 后，Q_δ(D) 的 αlog D+β 连同常数 β 一起保留，附加误差至多 O((1+δlog D)ue⁻ᵘ)。

## 27.12 转移到真实剩余块与任意行选择

令 𝒯_{N,J} 为新剩余块的普通素数三元组；p、q 均为素数，d>D_*、q>Z_J、p+dq=N、(dq,N)=1。沿用基础正权

```math
\mathcal W_N(p,d,q)
=w_N(p)\log p\,\frac{\log q}{\log(dq)}(1-q^{-\delta}).

```

固定 d 的两素数筛及 𝒲_N≤L，把 (27.21) 转成以下实际非负差估计。

```math
\begin{aligned}
\widehat{\mathcal K}_{N,J}
&:=\frac1\delta\sum_{\mathscr T_{N,J}}\mathcal W_N(p,d,q)U_R(d),\\
0&\le
\widehat{\mathcal K}_{N,J}-\mathcal K_{N,J}^{\rm pr}\\
&=
\frac1\delta\sum_{\mathscr T_{N,J}}
\mathcal W_N(p,d,q)\{U_R(d)-F_\delta(d)\}\\
&\ll
\frac{NS}{t}(1+\delta\log D_{\max})\varepsilon_R
\ll NS\,B L^{-1/2},\\
D_{\max}&=b_0N^{1/2+J/t}<N^{2/3}.
\end{aligned}
\tag{27.22}
```

对 0≤χ≤1 的任何行选择，同样的差逐项非负并满足相同上界；对 |χ|≤1，相应绝对差也由同一正总差控制。因此这是实际三元组测度上的一致正主界，而非只对参考分布成立的模型比较。

高次素数幂仍在原正核中先一次性支付。不能未经估计就把平方权在素数幂行上的和直接忽略；本节定义的宽帽 K 只含普通素数三元组，原 Mangoldt 块与其普通素数部分的差已有 δ⁻¹(√N+N^{1−b_J/2}) 预算。

## 27.13 有限正二次型和新的单边义务

在允许的平方自由 a,b≤R 上定义归一化实际矩阵

```math
\begin{aligned}
\mathsf B_{N,J}(a,b)
&=\frac{[a,b]^{-\delta}}{\delta NS}
\sum_{\substack{(p,d,q)\in\mathscr T_{N,J}\\[a,b]\mid d}}
\mathcal W_N(p,d,q),\\
\frac{\widehat{\mathcal K}_{N,J}}{NS}
&=\lambda^{\mathsf T}\mathsf B_{N,J}\lambda,\qquad
\boxed{\ \mathsf B_{N,J}\succeq0.\ }
\end{aligned}
\tag{27.23}
```

半正定性逐行成立：向量 v_{d,X}(a)=1_{a|d}X_a 的随机外积，按 𝒲_N/(δNS) 非负加权并求和，恰给这个矩阵。实际矩阵完整保留 p+dq=N 的相关。式 (27.14) 优化的是局部概率模型矩阵 ρ([a,b])；现有论证没有把 𝔅_{N,J} 替换成该模型矩阵。

由于 t·B·L⁻¹/² 比任意固定 t 的负幂更小，(27.11) 现在可以写成

```math
\boxed{
g_N^{\rm prime}
=
r_N\left(\frac t2+J+1\right)
-t\,\lambda^{\mathsf T}\mathsf B_{N,J}\lambda
+O\{\Psi(J)+t^{-2}\}.
}
\tag{27.24}
```

方向也可直接核算：平方主界超过普通素数块的部分，在 g 的重建式中产生非负回补项；原块的素数幂删除产生另一个已支付的小负项。因此使用这个平方主界的上界来推出 g 的下界是合法的。

```math
\boxed{
\lambda^{\mathsf T}\mathsf B_{N,J}\lambda
\le
\frac{r_N}{2}
+\frac{r_N(J+1)-1/12}{t}
\quad\Longrightarrow\quad
g_N^{\rm prime}
\ge\frac1{12}-O\{\Psi(J)+t^{-2}\}.
}
\tag{27.25}
```

左侧的临界上界尚未证明。若对某个 J_N→∞、16≤J_N≤η_old t 建立它，即得到固定正余量 1/12−o(1)。固定 J 时则保留 O(Ψ(J)) 的预算；可以先选充分大的固定 J 使预算任意小，再令 N→∞，但不能把这一顺序写成固定 J 下误差自动趋零。

本轮将旧下支的 η_old 主量实际评价掉，并将剩余 Euler 权转为展开长度 N^{1/16} 的非负平方。实际临界矩阵上的方向性上界仍是核心义务；半正定性、模型最小值或短展开长度都不自动提供它。

## 27.14 成果状态与核验

新增的已证步骤是：Euler 截断的正卷积与局部调和尾；自然坐标单位窗的双侧实际评价；距平方根 J/t 的统一窗口公式；旧正规下支 r_Nη_old+O(1/t) 的主量；显式随机 Selberg 平方主界；精确 Mellin 单边比较及 NS·B·L⁻¹/² 的实际正化误差；以及有限实际半正定二次型的提取式。完整 Ratios 假设、(27.25) 所需单边界与整数强哥猜仍未证明。

核验覆盖正卷积的每个局部系数、两个正矩、Q 常数项相消及闭端点、普通 BV 在变参数区间上的统一余量与模数单射、部分窗的主项、原权和任意 selector 的区别、素数幂的全局预算、Selberg 系数反演和界、Rankin 相对尾归一化、ε>0 整数概率与合法 Bernoulli 基准的区别，以及所有正负误差方向。另作有限数值检查，验证优化二次型值、|λ_a|≤1 和逐点主界的公式实现；它仅用于检查公式，不替代上述证明。文献输入与数学推导已交叉审核，未作 Lean 形式化验证。
