# 第二十九轮：临界余因子的超平方根分布与实际筛上界

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮直接处理随 N 移动的临界余因子 d≤exp(v/δ)，其中 v>0 固定。完成两类正权的一致 Siegel–Walfisz 输入，并将 Fouvry–Radziwiłł 的非平衡卷积证明改写到本题的中心支撑和剩余类 a=N。由此取得任意固定小于 17/33 的全模数分布水平；保留互素主项的正 Selberg 条件化把第二十四轮的实际常数 4 降为 66/17。另给出覆盖所有整数的正分数卷积及其一致调和剖面。本轮结论无须 GRH，仍未证明完整剩余块所需的 1/t 级严格缺额。

## 29.1 实际临界块与本轮主结论

```math
\begin{gathered}
L=\log N,\qquad B=\log L,\qquad t=16B,\qquad \delta=t/L,\\
S=\mathfrak S(N),\qquad
D_v=e^{v/\delta},\qquad D_*=\exp(L/t^3),\\
F_\delta(d)=\prod_{p\mid d}(1-p^{-\delta}),\qquad
C(d)=\prod_{\substack{p\mid d\\p>2}}\frac{p-1}{p-2},\qquad
a_\delta(d)=\mathbf1_{(d,N)=1}C(d)F_\delta(d),\\
\kappa_N=\frac1N\int w_N(u)\,du,\qquad
\frac5{27}\le\kappa_N\le\frac13.
\end{gathered}
\tag{29.1}
```

沿用原中心权重：0≤w_N≤1，支持于 [8N/27,19N/27]，总变差至多 4。以下每个算术求和都保留同一个整数 N，以及 p、q 的实际素性。

```math
\begin{aligned}
\mathcal K_N^{\rm pr}(v)
&=\frac1\delta
\sum_{\substack{p+dq=N\\p,q\in\mathbb P\\1<d\le D_v\\(dq,N)=1}}
w_N(p)\log p\,
\frac{\log q}{\log(dq)}(1-q^{-\delta})F_\delta(d),\\
\mathcal P_N^{\rm pr}(v)
&=\frac1\delta
\sum_{\substack{p+dq=N\\p,q,d\in\mathbb P\\d\le D_v\\(dq,N)=1}}
w_N(p)\log p\,
\frac{\log q}{\log(dq)}(1-q^{-\delta})F_\delta(d),\\
I(v)&=\int_0^v\frac{1-e^{-u}}u\,du.
\end{aligned}
\tag{29.2}
```

```math
\boxed{\begin{aligned}
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{t\,\mathcal K_N^{\rm pr}(v)}{\kappa_NNS}
&\le \frac{66}{17}\,v,\\
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{t\,\mathcal P_N^{\rm pr}(v)}{\kappa_NNS}
&\le \frac{66}{17}\,I(v),\\
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{t\,\{\mathcal K_N^{\rm pr}(v)-\mathcal P_N^{\rm pr}(v)\}}
{\kappa_NNS}
&\le \frac{66}{17}\,[v-I(v)].
\end{aligned}}
\tag{29.3}
```

这些是实际求和的上界，不是模型等式或实际渐近式。固定 v 时，第二十四轮 K_N(D_v) 中的素数幂差是 N^{1/2+o(1)} 乘固定对数幂，故为 o(NS/t)，三条结论也传回该轮的原始记号。下面依次证明分布输入、筛主项和系数质量。

## 29.2 全整数的正分数卷积

先对任意强乘法权 A(p^k)=a_p、0≤a_p≤1 定义分数卷积。对本轮 F_δ，a_p=1−p⁻δ；对 a_δ，则 p∤N 时 a_p=C(p)(1−p⁻δ)，p∣N 时 a_p=0。充分大 N 下 δ≤1/2，后一组也满足 a_p≤1。

```math
\begin{aligned}
A_p(z)&=1+\frac{a_pz}{1-z}
=\frac{1-(1-a_p)z}{1-z},\\
\log A_p(z)&=\sum_{j\ge1}
\frac{1-(1-a_p)^j}{j}z^j,\\
\sum_{k\ge0}b_\eta^A(p^k)z^k&=A_p(z)^\eta,
\qquad 0\le\eta\le1.
\end{aligned}
\tag{29.4}
```

对数级数的系数非负。指数展开中，任何正次数项都含 η 的至少一次幂；η^j≤η 给出下式。记 b_η=b_η^F，另记 𝔟_η=b_η^{a_δ}，并约定零次权在 n=1 处为 1。

```math
\begin{gathered}
0\le b_\eta^A(n)\le\eta^{\omega(n)}A(n),\qquad
b_\theta^A*b_{1-\theta}^A=A,\\
\boxed{\quad
\theta A(d)\le
A(d)-b_{1-\theta}^A(d)
=\sum_{\substack{rs=d\\r>1}}b_\theta^A(r)b_{1-\theta}^A(s)
\le A(d)\quad(d>1).
\quad}
\end{gathered}
\tag{29.5}
```

这是一项普通 Dirichlet 卷积，允许 r 与 s 共享素数，也包含所有素数幂。它不需要删除非平方自由 d。素数 d 上左端恰取等号，所以一般的逐项覆盖常数 1/θ 不能改善。整块素因子着色则给出另一项精确身份，互素条件须保留。

```math
\begin{gathered}
c_\eta^A(n)=\eta^{\omega(n)}A(n),\\
A(d)=\sum_{\substack{rs=d\\(r,s)=1}}
c_\theta^A(r)c_{1-\theta}^A(s),\\
\bigl[1-(1-\theta)^{\omega(d)}\bigr]A(d)
\le A(d)-b_{1-\theta}^A(d)\le A(d).
\end{gathered}
\tag{29.6}
```

## 29.3 短因子权的一致 Siegel–Walfisz 引理

固定 C₀>0。取 f=b_η，或 f(n)=η^{ω(n)}F_δ(n)，并令 β_N(n)=f(n)1_{(n,N)=1}。对 X≥exp(L/t^{C₀})、任意子区间 V⊆[X,2X]、任意正整数 k,D，以及 (a,k)=1，有下列一致估计。它包含 η=0、1；常数不依赖 η、δ、N、区间端点或 D。

```math
\boxed{
\sum_{\substack{n\in V\\n\equiv a\pmod k\\(n,D)=1}}\beta_N(n)
-\frac1{\varphi(k)}
\sum_{\substack{n\in V\\(n,Dk)=1}}\beta_N(n)
\ll_{A,C_0}\tau_4(D)\frac{X}{(\log 2X)^A}.
}
\tag{29.7}
```

对 k≤(log X)^{B₀}，可以将右端加强为 τ₄(D)X exp(−c√log X)，其充分大阈值依赖 B₀、C₀ 且一般不可有效。这正是 Fouvry–Radziwiłł Definition 1 的 SW 形式，包括额外互素参数 D；并非仅对固定模数的一致性。

## 29.4 Euler 分支与零点自由区

对非主字符 χ 模 k，分数权的扭转 Dirichlet 级数有以下精确表示。log L 从 Re s>1 的 Euler 分支延拓。这里先处理非主字符，因此移线过程中没有 ζ 的主极点。

```math
\sum_{n\ge1}\frac{b_\eta(n)\chi(n)}{n^s}
=\exp\!\left(\eta\{\log L(s,\chi)-\log L(s+\delta,\chi)\}\right).

\tag{29.8}
```

令 Y=log X，T=exp(√Y)，H=log(k(T+4))，取 η₀=c₀/(100H)。经典零点自由区结合 Siegel 定理，使 Re s>1−4η₀、|Im s|<T+1 成为无零点的单连通区域。若 k≤Y^{B₀}，取 Siegel 指数 ε=1/[4(B₀+1)]，可能的例外零点也在该区域左边。

```math
\begin{gathered}
1-\beta_{\rm exc}\gg_\varepsilon k^{-\varepsilon}
\ge Y^{-B_0/[4(B_0+1)]}\gg Y^{-1/4},
\qquad \eta_0\asymp Y^{-1/2},\\
\Re s\ge1-\eta_0,\quad |\Im s|\le T
\quad\Longrightarrow\quad
|\log L(s,\chi)|\ll\log H.
\end{gathered}
\tag{29.9}
```

最后的 log L 界可直接取得：在 Re s≥1−2η₀，将字符级数截到 k(T+4)，用字符部分和的 k 界得 |L|≪H。以 1+2η₀+iu 为中心、半径 4η₀ 作圆盘；中心的 Euler 对数为 O(log H)，Borel–Carathéodory 在内圆盘给出同阶 log L 界。s+δ 向右移动，始终留在同一无零点域。因此分数幂没有分支穿越，级数在移线矩形上仅有固定对数幂增长。

Siegel 的例外零点距离及其不可有效性，可参见 [Granville–Mangerel，Three conjectures about character sums，§4.2](https://arxiv.org/pdf/2112.12339)。此处使用的是无条件零点自由区与 Siegel 定理，不假设 GRH。

## 29.5 整块着色及互素因子的统一控制

整块着色权也直接满足 SW，不能用一个 O(δ²X) 的近似误差代替任意对数节省。令 a=p⁻δ、ρ_p=1−η+ηa，其扭转级数等于上一节的分数比值乘一个解析修正。

```math
\begin{aligned}
\mathcal H_\chi(s)
&=\exp\!\left(
\sum_p\sum_{j\ge2}
\frac{(1-\eta)+\eta p^{-j\delta}
-(1-\eta+\eta p^{-\delta})^j}{j}
\frac{\chi(p)^j}{p^{js}}\right),\\
0&\le (1-\eta)+\eta a^j-(1-\eta+\eta a)^j
\le \frac{j(j-1)}2\eta(1-\eta)(1-a)^2,\\
|\log\mathcal H_\chi(s)|&\ll\delta^2
\qquad(\Re s\ge3/4).
\end{aligned}
\tag{29.10}
```

一次 Euler 项精确抵消，故修正在 Re s>1/2 绝对收敛，在所用矩形内一致有界。去掉 p∣N 的 Euler 因子，对两类权均具有下面的统一小量，而不是 τ_K(N) 损失。

```math
\begin{aligned}
|\log\mathcal R_N(s)|
&\le\eta\delta\sum_{p\mid N}\frac{\log p}{p^\sigma-1}
\ll\delta L^{1-\sigma}B,\\
(1-\sigma)B&\ll \frac{t^{C_0/2}B}{\sqrt L}=o(1),\\
\mathcal R_N(s)&=1+O(\delta B).
\end{aligned}
\tag{29.11}
```

所用素因子和界通过在 p=L 处分开取得：小素数用 Chebyshev，大素数用 Σ_{p∣N}log p≤L。再去掉 D 中尚未去掉的素数，每个局部逆因子在 σ≥3/4 的模长至多 (1+2⁻³⁄⁴)/(1−2⁻³⁄⁴)<4，总损失不超过 4^{ω(D)}≤τ₄(D)。

```math
\begin{gathered}
\left|
\sum_{\substack{n\ge1\\(n,ND)=1}}
\frac{f(n)\chi(n)}{n^s}\right|
\ll \tau_4(D)H^{C_1}
\quad(\Re s\ge1-\eta_0,\ |\Im s|\le T),\\
\sum_{\substack{n\le x\\(n,ND)=1}}f(n)\chi(n)
\ll_{B_0,C_0}\tau_4(D)X e^{-c\sqrt{\log X}}
\qquad (X\le x\le2X).
\end{gathered}
\tag{29.12}
```

第二行由尖锐 Perron 取得：将端点改成同一整数区间内的半整数，系数绝对值≤1 使截断误差为 O(X log X/T)；左竖线为 O(τ₄(D)X^{1−η₀}H^{C₁}log T)，横边为 O(τ₄(D)XH^{C₁}/T)。相减处理任意子区间，再用字符正交，因 1/φ(k) 而没有额外字符数损失。

最后，对 k>(log X)^{2A+4}，由系数≤1 直接得差值≤X/k+1+X/φ(k)，以及 φ(k)≥√(k/2)，即为所需上界。这将小模数证明补成对全部 k 的 SW 引理。

## 29.6 移动剩余类的中心支撑几何

下一步使用 [Fouvry–Radziwiłł，Level of distribution of unbalanced convolutions](https://arxiv.org/pdf/1811.08672) 的 Theorem 1.1 与 Lemma 8.1。原文主定理要求 |a|≤X/3，本题 a=N 不满足该字面条件；这里给出对原证明的中心支撑改写。页码均按 arXiv v1 的正文页码。

将长因子放在 (M,χM]，短因子放在 (Y,χY]，其中 χ=17/16，X=MY。只处理与 [8N/27,19N/27] 相交的乘积盒。Cauchy 后采用固定 ψ，其在 [1,17/16] 上恒为 1，支持在 [31/32,35/32]。固定缩放可保持原 Lemma 2.1 的 Gevrey 导数控制，仅改变 Poisson 截断的绝对常数。

```math
\begin{gathered}
\frac{27}{19}\le\frac NX\le\frac{27\chi^2}{8}
=\frac{7803}{2048}<4,\\
m/M\in\operatorname{supp}\psi,\quad Y<n\le\chi Y
\quad\Longrightarrow\quad
\frac{31}{32}X\le mn\le\frac{595}{512}X,\\
\boxed{\quad
\frac X4<
\frac{2519}{9728}X\le N-mn
\le\frac{5819}{2048}X<3X.
\quad}
\end{gathered}
\tag{29.13}
```

原证明使用 a 大小的三处均被这组固定余量覆盖。第一，p.14 式 (25) 及 pp.15–16 的 Lemma 6.1 需要 mn−a 不为零，以使用除数矩；现在 a−mn≈X，反向等差数列仍可应用 Shiu。五类公因子尾估计中必须一直保留 n 的真实窄支撑，不可先扩到 (Y,2Y] 再估计。

第二，p.20 式 (47) 后的解析相位分部求和只需 |a|/X 有界；其归一化导数仍为 D^{O(1)}log^{O(1)}X。第三，p.21 式 (49) 前的显式损失是 (1+|a|/X)^{1/2}，这里至多 √5。Bettin–Chandee 输入允许任意非零整数相位参数。Poisson 对剩余类一致，U、V、W 主项使用同一个 ψ̂(0)，主项抵消不变。

## 29.7 固定参数下的次幂短因子分布

记 ℒ=log(2X)，取固定 0<ε₁<1/66、0<ρ<1，短因子满足 exp(ℒ^ρ)≤Y≤X^{ε₁/4}。令 Q≤X^{17/33−ε₁}，并取固定 ε₀=ε₁/10。设 |α|,|β|≤1，β 满足上一节的一致 SW。写 E_ℓ 为矩形卷积在 mn≡N 模 ℓ 上与互素平均之差。

```math
\begin{aligned}
E_\ell
&=\sum_{mn\equiv N\pmod\ell}\alpha_m\beta_n
-\frac1{\varphi(\ell)}
\sum_{(mn,\ell)=1}\alpha_m\beta_n,\\
\Delta_Q&=\sum_{\substack{\ell\sim Q\\(\ell,N)=1}}|E_\ell|,\\
\left(\frac{\Delta_Q}{X}\right)^2
&\ll
\frac{E^*(\beta,Y,Q)}{QY^2}
+\mathcal L^{c_1}\frac QM
+\mathcal L^{c_1}D^{-1/2}\\
&\quad+
D^{c_2}X^{\varepsilon_0}
\left\{
X^{-17/20}Y^{9/5}Q^{33/20}
+X^{-1}(YQ)^{15/8}
\right\}.
\end{aligned}
\tag{29.14}
```

这是原 Theorem 1.1 在上述支撑改写后，利用 ||α||²₂≤M 并除以 X² 的形式。D 是本段的公因子截断参数，与余因子上端 D_v 不同。固定目标精度后取 D=ℒ^H，H 充分大且固定。于是 Y>D¹⁰，M>QX^{ε₀}，并且最终 D^{c₂}≤X^{ε₁/10}。

```math
\begin{aligned}
D^{c_2}X^{\varepsilon_0}
X^{-17/20}Y^{9/5}Q^{33/20}
&\ll X^{-\varepsilon_1},\\
D^{c_2}X^{\varepsilon_0}X^{-1}(YQ)^{15/8}
&\ll X^{-3/88},\\
Q/M&\ll X^{-16/33-3\varepsilon_1/4},\\
\frac{E^*(\beta,Y,Q)}{QY^2}
&\ll_{A_1}(\log 2Y)^{-A_1}(\log2Q)^{k^2-1}+Y^{-1/4}.
\end{aligned}
\tag{29.15}
```

最后一行是原 Lemma 8.1；它对所有 Y,Q≥1 有效，不要求 Y≥X 的固定正幂。SW 引理虽可用 k=4 表示除数参数，这只增加固定对数幂。取 A₁>(2A+c₁+k²+3)/ρ，并增大固定 H，得到任意对数节省。所有 ε₀、H、A₁ 都先固定；没有将固定指数定理的隐常数擅自延伸到 ε₀→0。

```math
\boxed{\quad
\sum_{\substack{\ell\le Q\\(\ell,N)=1}}|E_\ell|
\ll_{A,\varepsilon_1,\rho}X(\log 2X)^{-A}.
\quad}
\tag{29.16}
```

本题每个临界盒有 X≈N，L/t^{C₀}≤log Y≤vL/t。固定 v、C₀ 后，统一取 ρ=1/2 即可满足下界；log Y/log X→0 满足上界。因此对任意固定 ϑ<17/33，实际 β_d=F_δ(d)1_{(d,N)=1} 可直接取得模数 ℓ≤N^ϑ 的分布，长因子 α_q 可包含素数指标和任意有界权。这里不需要先在 d 中抽取一个固定素因子窗口。

## 29.8 除数权误差与乘积端点

后面的 Selberg 平方产生 τ₃(ℓ) 权。设 c(n)=Σ_{uv=n}α_uβ_v，则 |c(n)|≤τ₂(n)。在中心区间，Shiu 对模数 ℓ≤N^ϑ、(ℓ,N)=1 给出实际项与平均项的共同粗界 |E_ℓ|≪NL/φ(ℓ)。配合任意精度的无权分布，可闭合展开后的误差。

```math
\begin{aligned}
\sum_{\ell\le N^\vartheta}\tau_3(\ell)^2|E_\ell|
&\ll NL\sum_{\ell\le N^\vartheta}\frac{\tau_9(\ell)}{\varphi(\ell)}
\ll NL^{10},\\
\sum_{\ell\le N^\vartheta}\tau_3(\ell)|E_\ell|
&\le
\left(\sum_\ell|E_\ell|\right)^{1/2}
\left(\sum_\ell\tau_3(\ell)^2|E_\ell|\right)^{1/2}
\ll_A NL^{-A}.
\end{aligned}
\tag{29.17}
```

实际乘积限制及 w_N 用细矩形处理。先取相对网格 1+L^{−K₀}，K₀ 固定；每个细盒仍放在上一节的固定安全几何中。SW 对短因子的任意子区间一致，盒数仅为固定对数幂，因此任意精度的分布余项足以求和。

对 g_N(m)=w_N(N−m)log(N−m)/log m，中心支撑上范数和总变差均为 O(1)。在每个细盒用 g_N 的非负上包络；固定 d 后，各乘积区间的扩张长度为 O(NL^{−K₀})，重叠有界，积分超额由平移的 L¹ 模连续性控制为 O(NL^{−K₀}TV(g_N))。这样保留精确端点和 κ_N，避免给非平衡 SW 权引入不受控的高频扭转。

## 29.9 保留互素主项的 Selberg 正条件化

固定 0<ϑ<17/33，取 R=N^{ϑ/2}。本节的平方筛只检测 p=N−dq 的素性；q 的素性始终放在长因子系数内。定义新的筛密度 ρ(p)=1/(p−1)（p∤N），p∣N 时为零。它与第二十七轮含 p⁻δ 的模型密度不同。

```math
\begin{gathered}
h_N^{\rm sv}(r)=\mu^2(r)\mathbf1_{(r,N)=1}\prod_{p\mid r}\frac1{p-2},\\
G_N(R)=\sum_{r\le R}h_N^{\rm sv}(r),\qquad
G_{N,a}(x)=\sum_{\substack{r\le x\\(r,a)=1}}h_N^{\rm sv}(r),\\
\lambda_a=\mu(a)C(a)\frac{G_{N,a}(R/a)}{G_N(R)}
\quad(\mu^2(a)=1,\ (a,N)=1,\ a\le R),\\
\lambda_1=1,\qquad
\sum_{a,b\le R}\lambda_a\lambda_b\rho([a,b])=\frac1{G_N(R)}.
\end{gathered}
\tag{29.18}
```

最后一行是一般 Selberg 对角化的最小值。系数绝对值也有精确界：将所有 e∣a 与 r≤R/a、(r,aN)=1 的 er 项嵌入 G_N(R)，得到 G_N(R)≥C(a)G_{N,a}(R/a)，故 |λ_a|≤1。于是平方展开的 κ_ℓ=Σ_{[a,b]=ℓ}λ_aλ_b 满足 |κ_ℓ|≤3^{ω(ℓ)}，§29.8 的除数权误差恰好适用。

令 X_p 为均值 ρ(p) 的独立 Bernoulli 变量，X_a=∏_{p∣a}X_p，Z=Σ_{a≤R}λ_aX_a。对 (d,N)=1，事件 E_d 要求所有 p∣d、p≤R 的 X_p=0。FR 平均项中的互素条件精确成为条件期望。

```math
\begin{aligned}
Q_d&=\sum_{a,b\le R}
\frac{\lambda_a\lambda_b}{\varphi([a,b])}
\mathbf1_{([a,b],d)=1}
=\mathbb E(Z^2\mid E_d),\\
\mathbb P(E_d)&=
\prod_{\substack{p\mid d\\p\le R}}\frac{p-2}{p-1}
\ge\frac1{C(d)},\\
\boxed{\quad
0\le Q_d\le
C(d)\mathbb E Z^2=\frac{C(d)}{G_N(R)}.
\quad}
\end{aligned}
\tag{29.19}
```

不等式来自 Z²≥0，因而没有从带符号的 λ_aλ_b 和中删除互素条件。临界区内 q≥N^{1−o(1)}>R²，所以 (q,[a,b])=1 自动成立。实际 p 处于中心区间且为素数时 p>R，平方只剩 λ₁²=1；对其他 p，平方非负。因此它确实是原计数的正上界。

## 29.10 筛常数的全部 N 依赖

G_N(R) 的主常数为 1/S，不能少计 p=2 或误添因子 2。为给出统一误差，把其 Dirichlet 级数写成 ζ(1+s)J_N(s)。

```math
\begin{aligned}
\sum_{r\ge1}\frac{h_N^{\rm sv}(r)}{r^s}
&=\zeta(1+s)J_N(s),\\
J_N(s)
&=\prod_{p\mid N}(1-p^{-1-s})
\prod_{p\nmid N}
\left(1+\frac{p^{-s}}{p-2}\right)(1-p^{-1-s}),\\
J_N(0)&=\frac1S,\qquad
\frac{J_N'(0)}{J_N(0)}
=H_N:=\sum_{p\mid N}\frac{\log p}{p-1}=O(B).
\end{aligned}
\tag{29.20}
```

每个 p∤N 的局部对数导数在 s=0 恰为零。若 J_N(s)=Σj_N(r)r⁻ˢ，则对 σ=−1/4 的绝对系数乘积有 Σ|j_N(r)|r^{1/4}≤exp(O(L^{1/4}))：非 ramified 部分绝对收敛，ramified 部分由 ∏_{p∣N}(1+p⁻³⁄⁴) 控制。与调和级数卷积并估计尾项，得到以下更精确形式。

```math
\begin{aligned}
G_N(R)
&=\frac{\log R+\gamma+H_N}{S}
+O\!\left(R^{-1/8}\exp(C_2L^{1/4})\right),\\
\boxed{\quad
\frac1{G_N(R)}
=(1+o(1))\frac{S}{\log R}
=(1+o(1))\frac{2S}{\vartheta L}.
\quad}
\end{aligned}
\tag{29.21}
```

这里 R=N^{ϑ/2} 且 ϑ 固定，指数尾一致小于任意 L 的负幂，H_N/log R=O(B/L)。该证明显式保留全部 p∣N，适用于素因子很多的偶数 N。

## 29.11 从分布到真实临界块

在每个长因子区间取 α_q=1_{q为素数且(q,N)=1}(log q/L)(1−q⁻δ)，短因子取 β_d=F_δ(d)1_{(d,N)=1}。两者均在 [0,1]；外部乘积权为 (L/δ)g_N(dq)，g_N 见 §29.8。其振幅和变差只增加 O(L/δ) 的误差因子，仍可由任意对数精度支付。

```math
\begin{aligned}
\mathcal K_N^{\rm pr}(v;\ d>D_*)
&\le
\frac1{\delta G_N(R)}
\sum_{\substack{D_*<d\le D_v\\(d,N)=1}}
C(d)F_\delta(d)
\sum_{\substack{q\in\mathbb P\\(q,N)=1}}
(\log q)(1-q^{-\delta})\,g_N(dq)
+o(NS/t).
\end{aligned}
\tag{29.22}
```

严格实现时先对细盒上包络应用分布与条件化，再在素数主项中还原 g_N；上一节的积分超额是 o(NS/t)。使用 1−q⁻δ≤1 和普通素数定理，经 Stieltjes 分部求和，q≥N^{1−o(1)} 上得到下一式。删去 q∣N 的有限项只会减小正主项；它们的总量亦是幂次小量。

```math
\begin{gathered}
\sum_{q\in\mathbb P}(\log q)\,g_N(dq)
=\frac1d\int g_N(u)\,du
+O\!\left(\frac Nd e^{-c\sqrt L}\right),\\
\int g_N(u)\,du
=\int w_N(p)\frac{\log p}{\log(N-p)}\,dp
=\kappa_NN\{1+O(L^{-1})\},\\
\mathcal K_N^{\rm pr}(v;\ d>D_*)
\le\left(\frac2\vartheta+o(1)\right)
\frac{\kappa_NNS}{t}
\sum_{\substack{D_*<d\le D_v}}\frac{a_\delta(d)}d
+o(NS/t).
\end{gathered}
\tag{29.23}
```

已有的正双素数筛及本轮下述统一系数剖面给出 Σ_{1<d≤D_*}a_δ(d)/d=O(t⁻²+δB)，对应实际贡献 O(NS/t³)+o(NS/t)。固定 v 时 Σ_{1<d≤D_v}a_δ(d)/d=v+o(1)。因此固定 ϑ 后得到常数 2/ϑ；先令 N→∞，再令 ϑ↑17/33，才取得 66/17。没有在有限 N 处把 FR 的固定幂余量直接设成零。

```math
\boxed{\quad
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{t\,\mathcal K_N^{\rm pr}(v)}{\kappa_NNS}
\le\inf_{0<\vartheta<17/33}\frac{2v}{\vartheta}
=\frac{66}{17}v.
\quad}
\tag{29.24}
```

对素数余因子，β_d=(1−d⁻δ)1_{d为素数且(d,N)=1} 也满足同一强 SW：素数的 SW 经单调权分部求和，辅助 D 仅删除其素因子，损失被 τ₄(D) 吸收；N 的被删素因子数至多 L/log X。复合余因子权则是 F_δ 权减去该素数权，在 d>D_* 上没有单位项。二者均非负且≤1，故可分别重复上述筛论证。

```math
\begin{gathered}
\sum_{\substack{d\le D_v\\d\in\mathbb P}}
\frac{a_\delta(d)}d=I(v)+o(1),\\
\sum_{\substack{1<d\le D_v\\d\notin\mathbb P}}
\frac{a_\delta(d)}d=v-I(v)+o(1).
\end{gathered}
\tag{29.25}
```

素数层的质量也可由 §29.12 的测度证明：k≥2 的素数幂 log-measure 总质量为 O(δ)，局部 C 修正和 p∣N 的删除合计 O(δ(1+B))；去掉这些项后只剩首式的素数和。这证明 §29.1 的首层与复合层界。它们分别对正子和建立，不能从全窗上界中减去一个上界来推断复合层。素数幂差在传回原 Λ 权时单独支付一次。

## 29.12 调和剖面的有限参数证明

为同时控制分数卷积和增长窗口，以下给出不依赖固定 v 极限的系数证明。令 κ 为正测度，其密度为 (1−e⁻ᵘ)/u；用 I(V) 表示其累计质量。实际 a_δ 的 log-convolution 测度为 κ_{N,δ}。

```math
\begin{gathered}
u_p=1-p^{-\delta},\qquad
a_p=\begin{cases}C(p)u_p,&p\nmid N,\\0,&p\mid N,\end{cases}\\
\kappa_{N,\delta}
=\sum_p\sum_{k\ge1}
\frac{1-(1-a_p)^k}{kp^k}\,\delta_{\delta k\log p},\\
I(V)=\kappa([0,V])=\int_0^V\frac{1-e^{-u}}u\,du,\qquad
\epsilon_N\ll\delta(1+H_N),\\
\boxed{\quad
\sup_{V\ge0}\bigl|\kappa_{N,\delta}([0,V])-I(V)\bigr|
\le\epsilon_N.
\quad}
\end{gathered}
\tag{29.26}
```

证明从 W(y)=Σ_{n≤eʸ}Λ(n)/n=y+O(1) 开始。该初等估计由 log(n!)=Σ_{d≤n}Λ(d)⌊n/d⌋、Chebyshev 与 Stirling 得到。令 g_δ(y)=(1−e^{−δy})/y；它从 δ 单调下降。Stieltjes 分部积分给出 universal F_δ 的累计误差 O(δ)。

删 p∣N 的 log-measure 总质量至多 δH_N。将 u_p 换成 C(p)u_p 的总增加至多 δΣ_{p≥3}log p/[(p−1)(p−2)]，该和收敛。因此得到上式。这里控制的是累计分布距离，离散测度和连续测度的总变差距离没有被宣称为小量。

```math
\begin{gathered}
\sum_{n\ge1}\frac{\mathfrak b_\eta(n)}n\,
\delta_{\delta\log n}
=\exp_*(\eta\kappa_{N,\delta}),\qquad
\mu_\eta=\exp_*(\eta\kappa),\\
M_\eta(V):=\mu_\eta([0,V]),\\
\boxed{\quad
\left|\sum_{n\le e^{V/\delta}}\frac{\mathfrak b_\eta(n)}n-M_\eta(V)\right|
\le\eta\epsilon_N
\exp\{\eta(I(V)+\epsilon_N)\}.
\quad}
\end{gathered}
\tag{29.27}
```

累计误差的传播可直接证明。若两个正测度在 [0,V] 上的累计差≤ε，与任意正测度 σ 卷积后的累计差≤εσ([0,V])。对 k 次卷积作望远镜分解，误差≤kεM^{k−1}，其中 M=I(V)+ε。再以 η^k/k! 求和，正好得到上式，不需要离散和连续测度之间的总变差比较。

```math
\begin{aligned}
\int_0^\infty e^{-zv}\,d\mu_\eta(v)
&=\left(\frac{z+1}{z}\right)^\eta\qquad(z>0),\\
\mu_\eta&=\delta_0+f_\eta(v)\,dv,\\
f_\eta(v)
&=\frac{\sin(\pi\eta)}{\pi}
\int_0^1e^{-uv}u^{-\eta}(1-u)^\eta\,du
\qquad(0<\eta<1),\\
f_\eta(v)&=\eta\,{}_1F_1(1-\eta;2;-v),\qquad
f_0=0,\quad f_1=1.
\end{aligned}
\tag{29.28}
```

Beta 积分也可直接验证其 Laplace 变换，因而不必将特殊函数公式作为外部输入。它给出 ηe⁻ᵛ≤f_η(v)≤η，f_η 单调下降，以及 M_η(V)≤1+ηV 和 M_η(V)≤exp(ηI(V))。特别地 M₁(V)=1+V，单位项必须精确减 1。

## 29.13 把实际局部因子放回分数权

定义 c_η(n)=η^{ω(n)}a_δ(n)，g_η(n)=1_{(n,N)=1}C(n)b_η(n)。𝔟_η 是 a_δ 的分数卷积，b_η 是 F_δ 的分数卷积；二者不能混写。令下列 Q_δ、R_δ 为收敛的正局部差预算。

```math
\begin{gathered}
Q_\delta=\sum_p\frac{a_p^2}{(p-1)^2}\ll\delta^2,\qquad
R_\delta=\sum_{p\nmid N}\frac{(C(p)^2-C(p))u_p^2}{(p-1)^2}
\ll\delta^2,\\
Z(V)=I(V)+\epsilon_N+Q_\delta/2.
\end{gathered}
\tag{29.29}
```

若 B_{η,k}(a)=[z^k](1+az/(1−z))^η，则 k≥2 时 −η(1−η)(k−1)≤B″_{η,k}(a)≤0。由此对 Cu≤1 有 0≤CB_{η,k}(u)−B_{η,k}(Cu)≤η(1−η)(k−1)(C²−C)u²/2，一次项的差为零。逐素数相乘得到以下真正的算术逐项次序。

```math
\begin{gathered}
0\le\mathfrak b_\eta(n)\le g_\eta(n)\le c_\eta(n),\\
\sum_{n\le e^{V/\delta}}\frac{c_\eta(n)}n\le e^{\eta Z(V)},\\
0\le\sum_{n\le e^{V/\delta}}
\frac{c_\eta(n)-\mathfrak b_\eta(n)}n
\le\frac{\eta(1-\eta)}2Q_\delta e^{\eta Z(V)},\\
0\le\sum_{n\le e^{V/\delta}}
\frac{g_\eta(n)-\mathfrak b_\eta(n)}n
\le\frac{\eta(1-\eta)}2R_\delta e^{\eta Z(V)}.
\end{gathered}
\tag{29.30}
```

上界的有限参数依据是整块 log-measure ℓ_δ=Σ_{p,k}a_p p⁻ᵏδ_{δklog p}。有 ℓ_δ≥κ_{N,δ}，且差的总质量≤Q_δ/2，来自 a−[1−(1−a)^k]/k≤(k−1)a²/2。整块 Euler 测度逐项受 exp_*(ηℓ_δ) 控制。局部差 1+ηy−(1+y)^η≤η(1−η)y²/2，再通过乘积望远镜分解给出上述两项差预算。

```math
\boxed{\begin{aligned}
\left|
\sum_{n\le e^{V/\delta}}\frac{g_\eta(n)}n-M_\eta(V)
\right|
&\le\eta\epsilon_N e^{\eta(I(V)+\epsilon_N)}
+\frac{\eta(1-\eta)}2R_\delta e^{\eta Z(V)}.
\end{aligned}}
\tag{29.31}
```

所有差逐项非负，所以同一个 O(δ²) 预算控制任意算术子集上的差。这不是非平方自由整数的总质量；单独平方因子通常仍有 O(δ) 质量。这里的二次小量来自两种正分解之间一次局部项的抵消。

## 29.14 共享素数的误差及实际正转移

整块着色的普通卷积会重复分配共享素数，但其多出的量也有正卷积证书。存在非负乘法函数 e_θ，使 c_θ*c_{1−θ}=a_δ*e_θ，且其完整调和质量如下。

```math
\begin{gathered}
\sum_{n\ge1}\frac{e_\theta(n)}n
=\prod_p\left(
1+\frac{\theta(1-\theta)a_p^2}
{(p-1)(p-1+a_p)}\right)
\le e^{\theta(1-\theta)Q_\delta},\\
a_\delta
=\mathfrak b_\theta*\mathfrak b_{1-\theta}
\le g_\theta*g_{1-\theta}
\le c_\theta*c_{1-\theta},\\
A_\delta(V)=\sum_{d\le e^{V/\delta}}\frac{a_\delta(d)}d,\\
\sum_{d\le e^{V/\delta}}
\frac{(g_\theta*g_{1-\theta})(d)-a_\delta(d)}d
\le A_\delta(V)\{e^{\theta(1-\theta)Q_\delta}-1\}.
\end{gathered}
\tag{29.32}
```

该证书的局部因子是 1+θ(1−θ)a_p²z²/[(1−z)(1−(1−a_p)z)]，其系数非负。对原 F_δ 核，令 H_θ(d)=F_δ(d)−b_{1−θ}(d)，并在 (d,N)=1 上定义下面的乘积化标记权；其他 d 取零。

```math
\begin{gathered}
\widetilde H_\theta(d)
=\frac{(g_\theta*g_{1-\theta})(d)-g_{1-\theta}(d)}{C(d)},\\
\theta F_\delta(d)\le H_\theta(d)\le F_\delta(d),\\
\widetilde H_\theta(d)-H_\theta(d)
=\frac{(g_\theta*g_{1-\theta})(d)-a_\delta(d)}{C(d)}
\ge0.
\end{gathered}
\tag{29.33}
```

把这些逐项关系乘原非负权 W_N(p,d,q)，所有 p、q 的素性、区间和共同 N 均可原样保留。再使用已证 (26.1) 的双素数筛，只需把上式的正差作为 H(d) 代入；C(d) 正好与分母抵消。因此下面是实际求和误差，而不仅是调和模型误差。

```math
\boxed{\begin{aligned}
0&\le
\frac1\delta
\sum_{\substack{p+dq=N\\p,q\in\mathbb P,\ q>Z_0\\1<d\le e^{V/\delta},\ (dq,N)=1}}
\mathcal W_N(p,d,q)\,
\{\widetilde H_\theta(d)-H_\theta(d)\}\\
&\ll\frac{NS}{t}\,
A_\delta(V)\{e^{\theta(1-\theta)Q_\delta}-1\}\\
&\ll\frac{NS}{t}\,\theta(1-\theta)\delta^2(1+V),
\qquad e^{V/\delta}\le N^{3/4}.
\end{aligned}}
\tag{29.34}
```

式中沿用 (26.1) 的实际求和域及任意取值于 [0,1] 的行选择，尤其保留原大素数 q 下界。若再要求 P⁻(d)>Y，普通卷积标记中的每个 r>1 自动满足 Y<r≤d；素数 d 由 r=d、s=1 覆盖。因而这项正分解没有固定素因子窗口的覆盖空白。

## 29.15 小参数和增长窗口的一致性

标记质量不能先将两个 O(ε_N) 的剖面误差相减再除以 θ。直接在卷积指数级数中使用 1−(1−θ)^k≤θk，得到对 θ→0 也一致的估计。

```math
\begin{gathered}
J_\theta(V)=V-\{M_{1-\theta}(V)-1\}
=\int_0^V[1-f_{1-\theta}(u)]\,du,\\
H_{\delta,\theta}(V)
=\sum_{d\le e^{V/\delta}}\frac{a_\delta(d)-g_{1-\theta}(d)}d,\\
\left|H_{\delta,\theta}(V)-J_\theta(V)\right|
\le
\theta\epsilon_N(1+M)e^M
+\frac{\theta(1-\theta)}2R_\delta e^{(1-\theta)Z(V)},\\
M=I(V)+\epsilon_N,\qquad
\theta V\le J_\theta(V)\le V.
\end{gathered}
\tag{29.35}
```

因为 H_N=O(B)、I(V)≤1+log₊V，在 0≤V≤3t/4、0≤η≤1 上，分数及着色剖面的最坏误差为 O(B³/L)=o(1/t)。标记式先除以 θ 后仍为 O(B³(1+log B)/L)=o(1/t)，共享素数误差先除以 θ 后则为 O(δ²(1+V))。

```math
\begin{gathered}
\sum_{\substack{1<d\le e^{V/\delta}\\\omega(d)\le m}}
\frac{a_\delta(d)}d
\le\theta^{-m}\{e^{\theta Z(V)}-1\},\\
\theta=\frac1{1+Z(V)}
\quad\Longrightarrow\quad
\sum_{\substack{1<d\le e^{V/\delta}\\\omega(d)\le m}}
\frac{a_\delta(d)}d
\le(e-1)(1+Z(V))^m,\\
V\le3t/4,\quad m\ \text{固定}
\quad\Longrightarrow\quad
\sum_{\substack{1<d\le e^{V/\delta}\\\omega(d)\le m}}
\frac{a_\delta(d)}d\ll_m(1+\log t)^m.
\end{gathered}
\tag{29.36}
```

少因子层直接使用有限参数上界，没有 θ⁻ᵐ 放大渐近误差的问题。该层质量结论通过 (26.1) 只能推出相应的实际正上界，不能改说成实际双素数和的渐近式。

分数分解本身也不会降低主质量。M_η(V) 是 η 的非负系数幂级数，所以 J_θ(V) 对 θ 凹且 J₀=0，J_θ(V)/θ 随 θ 增大而下降，其最小值在 θ=1 处等于 V。新增内容是覆盖和可分解的系数接口；实际常数从 4 降低，来自 §29.6–29.11 的分布估计。

## 29.16 新输入的范围和剩余单边目标

本轮关闭了两个具体障碍：短因子指数 log d/log N 趋零时的 SW 与 dispersion 一致性，以及剩余类 a=N 的中心支撑适用性。对完整临界余因子权可直接取 β=F_δ，不再依赖固定 N^η 素因子窗口。原第 28 轮固定窗口定理仍保留，其 5/9 型指数不在本轮被当成移动参数的已证结论。

66/17 的局部上界仍容纳第二十四轮的零素数对参考响应。归一化的 g=0 窗口响应为 v+1−e⁻ᵛ≤2v，而 66v/17>2v。更重要的是，固定 v 的 d≤N^{v/t} 只覆盖完整剩余块的一部分；接近平方根的较大余因子并未由这个短因子定理处理。

```math
\begin{gathered}
J_*(t)=\left\lceil4\log t+4\log\log t\right\rceil,\\
g_N^{\rm prime}
=r_N(t/2+J_*+1)
-t(\lambda^{(0)})^{\mathsf T}\mathsf B_{N,J_*}\lambda^{(0)}
+O(t^{-2}),\\
\boxed{\quad
(\lambda^{(0)})^{\mathsf T}\mathsf B_{N,J_*}\lambda^{(0)}
\le
\frac{r_N}{2}
+\frac{r_N(J_*+1)-1/12}{t}
\quad\text{仍未证明}.
\quad}
\end{gathered}
\tag{29.37}
```

第二十八轮证明重新优化同一个实际二次型只能获得比 1/t 小得多的数值改进；本轮采用新的分布输入来估计其实际子块，与该近最优性不冲突。完整 Ratios 假设及整数强哥猜均未证明。新成果是临界区中真实两素数条件下的严格改进上界，及可继续用于其他余因子区间的全整数正分解。

| 本轮事项 | 已取得的结论 | 保留的范围 |
| --- | --- | --- |
| 移动正权的强 SW | 任意辅助 D 的 τ₄(D) 界；无 τ₄(N) 损失 | 次幂短区间；阈值一般不可有效 |
| 中心移动剩余类的 FR 改写 | 任意固定 ϑ<17/33 的全模数分布 | 固定中心余量，保留真实窄支撑 |
| 平方展开的 τ₃ 误差 | 任意固定对数节省 | 由绝对分布与除数矩共同支付 |
| 互素筛主项 | Q_d≤C(d)/G_N(R) 精确成立 | 正条件化，不删除有符号项 |
| 实际固定临界窗 | 常数 66/17 乘 v、I(v)、v−I(v) | 分别为正子和上界，无实际渐近 |
| 普通正分数卷积 | 全整数 θ 覆盖，含素数幂 | 覆盖常数不能单独创造主量收益 |
| 加权分数剖面 | 显式 M_η；增长 V≤3t/4 时误差 o(1/t) | 属于系数调和质量 |
| 共享素数的实际替换 | 正误差 O((NS/t)θ(1−θ)δ²(1+V)) | 使用既有双素数筛，保留原求和域 |
| 全剩余块的充分单边界 | 尚未证明 | 仍需固定 NS/t 缺额 |
| 完整 Ratios 与整数强哥猜 | 尚未证明 | 本轮没有给出有限核验阈值 |

本轮外部解析输入为经典零点自由区、Siegel 定理、普通素数定理、Shiu 上界，以及 [Fouvry–Radziwiłł 的 Theorem 1.1、Lemma 6.1、Lemma 8.1](https://arxiv.org/pdf/1811.08672)。中心支撑推广、正条件化及其实际筛主项、分数卷积的有限参数误差在本轮给出证明；不是把原定理的适用范围直接改写成结论。
