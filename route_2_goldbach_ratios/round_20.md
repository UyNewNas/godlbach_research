# 第二十轮：复位移有限 Ratios 桥梁与正因子单纯形中的奇偶自由度

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮补上 §19.11 的实际复位移桥梁，但使用新的共同高度和完整原始字符族。实际积分的表示在 GRH_N 下成立；同一复对角上的显式 Euler 模型校准无条件成立。二者结合后，Goldbach 质量可由绝对核质量为 3 的单个复窗口误差恢复。另一条线把此前的奇偶比较函数提升为正的平方自由素因子长度模型，证明已有几何、尾界与点态曲率本身仍允许素数—素数质量为零。

## 20.1 参数、族和本轮结论的范围

```math
L=\log N,\qquad b=\log(3/2),\qquad c_0=\log(9/8),\qquad
k=2\lceil24\log L\rceil,\qquad V=\sqrt{\log L},
\qquad J=1+\log(2+V).

```

```math
T_0=\frac{2k}{c_0},\qquad
T_N=\max\!\left\{T_0,\exp\!\left(A_bJ\frac{L}{\log L}\right)\right\}
=N^{o(1)},\qquad
\mathcal F_{\rm all}(N)=\{(q,\psi):q\mid N,\ \psi\bmod q\ {\rm primitive}\}.

```

A_b 是足够大的固定常数，本轮可选到逐字符截断误差 O_b(N⁻²⁰)。保留 q=1，以及全部导子和全部字符阶。这里没有沿用原高导子、高阶子族的删区预算，也没有把新的 T_N 说成旧的 O(log L) 高度。下文 z=b+iv、|v|≤V、η=z/L；隐含常数对 N、v、q|N 一致。

```math
w_N(n)=f(n/N)f(1-n/N),\qquad
\mathsf U_N(z)=\frac1{N\mathfrak S(N)}
\sum_{\substack{n+m=N\\(n,N)=1}}
w_N(n)B_{z/L}(n)B_{z/L}(m),\qquad
\kappa_N=\int f(x)f(1-x)\,dx\in[5/27,1/3].

```

## 20.2 微观高度比值：逐零点积分给对数代价

对原始字符 ψ，令 εψ 为其奇偶性。先清除 q=1 完成函数的两处极点。所有非平凡零点按重数计入，以下没有简单零点假设。

```math
\Xi_\psi(s)=[s(s-1)]^{\mathbf1_{q=1}}
\left(\frac q\pi\right)^{(s+\epsilon_\psi)/2}
\Gamma\!\left(\frac{s+\epsilon_\psi}{2}\right)L(s,\psi),
\qquad
a=\frac b{2L},\quad \delta=\frac v{2L},\quad
H_q(t)=\log(q(3+|t|)).

```

GRH_N 下零点为 ρ=1/2+iγ。固定高度 t 的零点集合 Zψ(t)={ρ:|γ−t|≤2} 满足 #Zψ(t)≪H_q(t)。该局部计数可由 [Bennett–Martin–O’Bryant–Rechnitzer，Counting Zeros of Dirichlet L-functions，Theorem 1.1](https://arxiv.org/pdf/2005.02989) 的全局计数作差得到；q=1 使用 ζ 的相应计数。完成函数、函数方程及 Hadamard 乘积可核对 [DLMF §25.15](https://dlmf.nist.gov/25.15) 和 [Hsu–Wong §4](https://www-math.nsysu.edu.tw/~pjwong/stuff/SCLT.pdf)。

```math
\frac{\Xi_\psi'}{\Xi_\psi}(r+iu)
=\sum_{\rho\in Z_\psi(t)}\frac1{r+iu-\rho}+O(H_q(t)),
\qquad
\frac12+a\le r\le2+a,\quad |u-t|\le|\delta|\le\frac14.

```

这条展开中的零点集合沿短竖线固定不变。证明可直接把 Hadamard 对数导数在 r+iu 与 4+iu 处相减；后一处由绝对收敛级数与 Gamma 对数导数给 O(H_q(t))。集合外两项之差为 O(|γ−u|⁻²)，按单位区间计数可求和；集合内减去的参考项也只有 O(H_q(t))。

```math
\begin{aligned}
\log\left|
\frac{\Xi_\psi(r+i(t-\delta))}
{\Xi_\psi(r+i(t+\delta))}
\right|
&=\sum_{\rho\in Z_\psi(t)}
\log\frac{|r+i(t-\delta)-\rho|}{|r+i(t+\delta)-\rho|}
+O\!\left(\frac{|v|}{L}H_q(t)\right),\\
\frac{|r+i(t-\delta)-\rho|}{|r+i(t+\delta)-\rho|}
&\le1+\frac{2|\delta|}{a}
=1+\frac{2|v|}{b}.
\end{aligned}

```

因此每个附近零点只付出 log(1+2|v|/b)，而非直接对 |L′/L| 积分所得的 O(|v|)。交换 δ 与 −δ 也给反向界。对实水平方向，GRH 与 Hadamard 乘积同时给出：

```math
\log\left|
\frac{\Xi_\psi(\sigma-a+iu)}
{\Xi_\psi(\sigma+a+iu)}
\right|
=\frac12\sum_\gamma
\log\frac{(\sigma-\frac12-a)^2+(u-\gamma)^2}
{(\sigma-\frac12+a)^2+(u-\gamma)^2}
\le0,\qquad \sigma\ge\frac12.

```

水平比值中的线性指数因子模长为 1；远零点项绝对可求和，分子为零时按连续性解释。把 η/2=a+iδ 分成先水平、再竖直的两步，并用 [DLMF §5.11](https://dlmf.nist.gov/5.11) 的 Gamma 渐近换回 L 函数，得到本轮所需的一致界。

```math
\mathcal Q_\psi(s;z)=\frac{L(s-z/(2L),\psi)}{L(s+z/(2L),\psi)},
\qquad
\left|\mathcal Q_\psi\!\left(\frac12+it;z\right)\right|
\ll_b[q(2+|t|)]^{D_N},
\qquad D_N=C_bJ.

```

同一界在 1/2≤Re s≤2、|Im s|≥2 成立。q=1 换回 L 函数时多出的 s(s−1) 有理因子，在中心线所有高度与上述水平边上一致有界；其内部唯一相关极点仍须单独计留数。这是本轮从标准零点计数推导出的估计，文献引用本身不声称已经给出新的 T_N。

## 20.3 完整移线后统一截断

继续使用原来的 f 和准确的倾斜、正规化 Mellin 核，不改变算术权重。

```math
\Phi_k(s)=
\frac{(2/3)^s-(1/3)^s}{s}\,
\frac{\left[
\frac{\sinh(c_0(s-\frac12)/k)}{c_0(s-\frac12)/k}
\right]^k}
{\left[
\frac{\sinh(c_0/(2k))}{c_0/(2k)}
\right]^k},
\qquad
|\Phi_k(\sigma+it)|\ll\frac1{1+|t|}
\min\!\left(1,\frac{k}{c_0|t|}\right)^k.

```

该界在 1/2≤σ≤2 一致；记 ℓ=log(k+2)，则 ∫|Φ_k(1/2+it)|dt≪ℓ。右线 Re s=2 上的 Euler 级数与 f(1/N)=0 给完整 Mellin 反演。分母的移位非平凡零点在中心线左边；q=1 的分子极点给 M(z)。

```math
A_\psi(z)=\sum_{n\ge2}\psi(n)B_{z/L}(n)f(n/N),\qquad
M(z)=\frac{N^{1+z/(2L)}\Phi_k(1+z/(2L))}
{(z/L)\zeta(1+z/L)},
\qquad
I_\psi^T(z)=\frac{L}{2\pi iz}\int_{\frac12-iT}^{\frac12+iT}
\mathcal Q_\psi(s;z)N^s\Phi_k(s)\,ds.

```

水平边由 H^{D_N−k−1} 控制；D_N=o(k)，故对固定 N，所有充分高的水平边都趋零，无须逐字符挑选好高度。完成移线之后，再对所有字符取同一 T_N，得到：

```math
A_\psi(z)=\mathbf1_{q=1}M(z)+I_\psi^{T_N}(z)+\tau_\psi(z),
\qquad
|\tau_\psi(z)|
\ll_b\sqrt N\,L(2q)^{D_N}
\left(\frac{k}{c_0}\right)^k
\frac{T_N^{D_N-k}}{k-D_N}
\ll_b N^{-20}.

```

末项来自 k≈48log L 与 log T_N=A_bJL/log L：负项 −(k−D_N)log T_N 压过 D_Nlog q、L/2 和 klog(k/c₀)。分母的 ζ 极点 s=1−η/2 造成比值的零点，不增加留数。未正规化 Q 的常数 1 在完整 Mellin 积分中消失，在有限线段上不必消失；本式的 τ 已含相应尾修正。

## 20.4 完整原始族的实际双线性表示

```math
P_N(z)=\frac{M(z)^2}{\varphi(N)},\qquad
\mathcal R_{N,\rm all}^{T}(z)
=\frac1{\varphi(N)}
\sum_{q\mid N}\sum_{\psi\bmod q}^{*}
\psi(-1)I_\psi^T(z)I_{\bar\psi}^T(z).

```

```math
\mathcal R_{N,\rm all}^{T}(z)
=\frac{L^2}{z^2\varphi(N)(2\pi i)^2}
\int_{\Gamma_T}\!\int_{\Gamma_T}N^{s+t}\Phi_k(s)\Phi_k(t)
\sum_{q\mid N}\sum_{\psi\bmod q}^{*}\psi(-1)
\frac{L(s-\eta/2,\psi)L(t-\eta/2,\bar\psi)}
{L(s+\eta/2,\psi)L(t+\eta/2,\bar\psi)}\,ds\,dt,
\quad \Gamma_T=[\tfrac12-iT,\tfrac12+iT].

```

复对角的配对为 Iψ(z)·overline(Iψ(bar z))，并非 |Iψ(z)|²。实际的奇偶权 ψ(−1) 始终保留。主字符中央项和极点项分别满足：

```math
|I_1^{T_N}(z)|\ll_b\sqrt N\,L(Ck)^{D_N}\ell
=\sqrt N\,L^{1+o(1)},\qquad
M(z)=\frac N3e^{z/2}\left(1+O_b\!\left(\frac{1+|v|}{L}\right)\right).

```

这里 D_Nlog(Ck)=O_b((loglog L)²)=o(log L)。故 2M(z)I₁(z)/φ(N) 为 O_b(√N·S(N)L^{1+o(1)})。截断误差进入二次式时，用 |Aψ(z)|≤NL exp(|z|/2) 和 I=A−1_{q=1}M−τ，而非把大导子的粗积分绝对界再平方。归一化字符总数恰为 Σ_{q|N}φ*(q)/φ(N)=1。

```math
V_N(z/L,z/L)
=P_N(z)+\mathcal R_{N,\rm all}^{T_N}(z)
+O_b\!\left(\sqrt N\,\mathfrak S(N)L^{1+o(1)}+N^{-19}L^{1+o(1)}\right)
\qquad(\mathrm{GRH}_N).

```

由 |B_{z/L}(n)|≤B_{|z|/L}(n) 及 §15.1 的非单位层估计，取 ρ_N=max(1,√(b²+V²))，还可一致地迁回单位算术量：

```math
\left|V_N(z/L,z/L)-N\mathfrak S(N)\mathsf U_N(z)\right|
\ll_b N\mathfrak S(N)\rho_Ne^{5\rho_N}\frac{\log L}{L}
=N\mathfrak S(N)L^{-1+o(1)}.

```

## 20.5 同一复对角上的显式模型与全高度界

令 m_e(q) 为完整原始族中奇偶性 e 的准确计数，φ*(q)=m₀(q)+m₁(q)，Δ(q)=m₀(q)−m₁(q)，包括 φ*(1)=Δ(1)=1。沿用原文与 §14.5 的两个 Euler 项；在下式中置 a=s−η/2、d=t−η/2、w=a+d−1。

```math
\begin{aligned}
Z_q^{\rm u}(a,d;\eta)
&=\zeta_q(a+d)\prod_{p\nmid q}
(1-2p^{-a-d-\eta}+p^{-a-d-2\eta}),\\
Z_q^{\rm d}(a,d;\eta)
&=\zeta_q(2-a-d)\prod_{p\nmid q}
(1-2p^{-1-\eta}+p^{-a-d-2\eta}),\\
X_{q,e}(a)&=\left(\frac q\pi\right)^{1/2-a}
\frac{\Gamma((1-a+e)/2)}{\Gamma((a+e)/2)}.
\end{aligned}

```

```math
\mathcal M_{N,\rm all}^{T}(z)
=\frac1{\varphi(N)\eta^2(2\pi i)^2}
\int_{\Gamma_T}\!\int_{\Gamma_T}N^{s+t}\Phi_k(s)\Phi_k(t)
\sum_{q\mid N}\sum_{e=0}^1(-1)^e m_e(q)
\left[Z_q^{\rm u}+X_{q,e}(a)X_{q,e}(d)Z_q^{\rm d}\right]\,ds\,dt.

```

这是明确的有限积分模型，未假设它逼近实际 Ratios。这里的 q=1 中央模型留在求和内；其分子极点贡献仍另记为 P_N(z)。模型的 Euler 表达式按下面的 ζ 分解作解析定义，不能在未绝对收敛的位置直接使用形式 Euler 乘积。

```math
Z_q^{\rm u}
=\frac{\zeta_q(s+t-\eta)\zeta_q(s+t+\eta)}
{\zeta_q(s+t)^2}\,E_q^{\rm u},\qquad
E_q^{\rm u}=
\prod_{p\nmid q}\left(
1-\frac{p^{-2(s+t)}(1-p^{-\eta})^2}
{(1-p^{-(s+t)})^2}\right).

```

关键简化是分母参数恰为 s+t，与 Im η 无关。中心线上 Re(s+t)=1，E_q^u 的局部绝对修正为 1+O((p−1)⁻²)。使用无条件的 1/ζ(1+iy)≪log(3+|y|) 即可；t=0 处是 1/ζ 的可去零点。可核对 [Nicol Leong，Explicit estimates for the logarithmic derivative and the reciprocal of the Riemann zeta function，Corollary 4](https://arxiv.org/pdf/2405.04869)，这里只使用其 O(log t) 级别，不使用特定数值常数。

未反射项的另外两个 ζ 参数实部分别为 1−b/L 与 1+b/L，可用 Euler 求和与绝对收敛分别界为 O_b(L(1+|Im s+Im t|)) 和 O_b(L)。反射项抽出 [ηζ(1+η)]⁻² 后，两分子 ζ 参数为 1−w、1+w+2η，实部均为 1+b/L；其余无限乘积一致有界，有限 Euler 因子至多付出 O_b((q/φ(q))⁴)。Gamma 乘积至多为 O_b(q^{b/L}(1+|Im s|+|Im t|)^{b/L})。

```math
\left|\eta^{-2}Z_q^{\rm u}\right|
+\left|\eta^{-2}X_{q,e}(a)X_{q,e}(d)Z_q^{\rm d}\right|
\ll_b L^8(1+|\Im s|+|\Im t|)^2,\qquad
\Re s=\Re t=\frac12.

```

这是全高度的多项式界，对本轮全部复参数一致。这里无需把较长 T_N 与一个向左移动的 ζ 零点自由区宽度比较：那项困难属于一般混合位移，当前的同位移复对角没有该分母移动。

## 20.6 奇偶不平衡留在原线，平衡部分精确计留数

```math
\Delta(q)=\mu(q)+\mathbf1_{2\mid q}\mu(q/2),\qquad |\Delta(q)|\le2,
\qquad
m_0X_0X_0-m_1X_1X_1
=\frac{\varphi^*(q)}2(X_0X_0-X_1X_1)
+\frac{\Delta(q)}2(X_0X_0+X_1X_1).

```

未反射项只带 Δ(q)。把它和反射项中带 Δ(q) 的部分直接留在中心线上估计，利用 ∫(1+|t|)²|Φ|dt≪k²、τ(N)≤2√N，得到总量 O_b((N/φ(N))τ(N)L⁸k²ℓ)≪_b√N L¹²。这样无须为不平衡部分做可去极点附近的移线。

```math
\begin{aligned}
D_{q,\eta}(w)
&=[\eta\zeta_q(1+\eta)]^{-2}\zeta(w)
\prod_{p\nmid q}
\frac{1-2p^{-1-\eta}+p^{-1-w-2\eta}}
{(1-p^{-1-\eta})^2}
\prod_{p\mid q}(1-p^{w-1}),\\
H_{N,\eta}(w)
&=\frac1{\varphi(N)}
\sum_{q\mid N}\varphi^*(q)q^{-w}D_{q,\eta}(w)
=\sum_{h\ge1}\frac{\mathfrak S_{N,\eta}(h)}{h^w}
\quad(\Re w>1).
\end{aligned}

```

```math
f_\eta(x)=x^{\eta/2}f(x),\qquad
g_\eta=f_\eta*f_\eta,\qquad
\widetilde g_\eta(w)=\int_0^\infty g_\eta(x)x^{w-1}\,dx.

```

平衡反射部分应用 §11.5 的 Gamma 恒等式：两个奇偶 Gamma 乘积之差本身消去 w=0 的表面奇性。其 Mellin–Barnes 合并在 Re w=−b/L 已合法，条件 Re w<Re a<1 成立。于是完整平衡项恰为下式。

```math
\mathcal B_{N,\eta}^{\infty}
=\frac{N^{1+\eta}}{2\pi i}\int_{\Re w=-b/L}
N^wH_{N,\eta}(w)\widetilde g_\eta(w)\,dw.

```

```math
F_{p,\eta}(w)-1
=\frac{p^{-1-2\eta}(p^{-w}-p^{-1})}
{(1-p^{-1-\eta})^2},\qquad
F_{p,\eta}(1)=1,\qquad
\operatorname*{Res}_{w=1}D_{1,\eta}(w)
=[\eta\zeta(1+\eta)]^{-2}.

```

无限 Euler 修正在 Re w>−2b/L 解析。对 q>1，有限因子 1−p^{w−1} 消去 w=1 的 ζ 极点。故把上行竖线移至 Re w=3/2 时只穿过 q=1 的这个极点，方向为“左线上行积分＝右线上行积分−2πi·留数”。f_η 的总变差一致有界，g_η″=Df_η*Df_η，故其 Mellin 变换在固定竖条上为 O((1+|Im w|)⁻²)。ζ 的函数方程与普通凸性给该条上 O_{N,b}((1+|Im w|)^{1/2+b/L+1/8})；其余 Euler 因子对每个 N 有界。因此竖线绝对可积，水平边趋零。若为估计抽出 ζ(1+w+2η)，其极点 w=−2η 在起始线左侧，也不被跨越。

```math
\widetilde g_\eta(1)=\Phi_k(1+\eta/2)^2,\qquad
-\frac{N^{2+\eta}}{\varphi(N)}
[\eta\zeta(1+\eta)]^{-2}\widetilde g_\eta(1)=-P_N(z),

```

```math
\boxed{\quad
\mathcal B_{N,\eta}^{\infty}
=N^{1+\eta}\sum_{h\ge1}\mathfrak S_{N,\eta}(h)g_\eta(h/N)-P_N(z).
\quad}

```

与 §11.5 仅先取 q>1 的写法相比，这里没有 J_η 余项：完整族从一开始就含主导子的平衡中央积分，恰好补回此前减去的 J_η。这一抵消是完整族的一个实际好处。

## 20.7 复 Euler 系数用绝对主控完成校准

以下不对复系数声称非负。写 A=1/p、u=p⁻η、x=p⁻ʷ，提取全局 a_{1,η}=[ηζ(1+η)]⁻² 后，完整导子局部代数仍精确成立：

```math
\mathcal A_p(x)=\frac{1-2Au+Au^2x}{(1-Au)^2(1-x)}
\quad(p\nmid N),\qquad
\mathcal B_{p,e}(x)=
\frac{(1-A)x^e+\frac{A(1-u)}{\varphi(p^e)}(2-(1+u)x)}
{(1-Au)^2(1-x)}
\quad(p^e\parallel N).

```

把每个 B 因子拆成 M_p=C_pxᵉ/(1−x) 与 R_p，其中 C_p=(1−A)/(1−Au)²。全选 M_p 得 m_{N,η}(h)，其支撑满足 N|h；其他选择之和记 r_{N,η}(h)。

```math
m_{N,\eta}(N)=
\eta^{-2}\frac{\varphi(N)}N\prod_{p\nmid N}(1-2p^{-1-\eta})
=\mathfrak S(N)\left[1+O\!\left(|\eta|(1+B_N)\right)\right],
\qquad
B_N=\sum_{p\mid N}\frac{\log p}{p-1}\ll\log L.

```

该相对估计先抽出 [ηζ(1+η)]⁻²，再比较解析非零的局部因子：N 外的对数导数由 Σ(log p)/p² 控制，N 内由 B_N 控制。本轮 |η|B_N=o(1)，因此参数可随 N 增长。

```math
|1-p^{-\eta}|\le\min(2,|\eta|\log p),\qquad
t_p=\frac{2A|1-u|}{\varphi(p^e)(1-A)},\qquad
p^et_p\le4|\eta|\frac{\log p}{p-1}.

```

R_p 的常数系数为 2A(1−u)/(φ(pᵉ)(1−Au)²)，每个正次系数为 A(1−u)²/(φ(pᵉ)(1−Au)²)，故逐系数绝对值受 |C_p|t_p/(1−x) 控制。N 为偶数，p∤N 时 p≥3，其正次系数相对于常数系数的模长至多 (p−1)/(p−2)。

```math
\gamma_N(j)=\prod_{\substack{p\mid j\\p\nmid N}}\frac{p-1}{p-2},
\qquad \sum_{j\le X}\gamma_N(j)\le\frac X{C_2},\qquad
\sum_{h\le3N/2}|r_{N,\eta}(h)|
\le\frac{3|m_{N,\eta}(N)|}{2C_2}
\left(e^{4|\eta|B_N}-1\right)
\ll\mathfrak S(N)\frac{|z|\log L}{L}.

```

最后一界可按非空的酉因子 d∥N 展开选用 R_p 的素数集合：基支撑从 N 变为 N/d，γ_N 的部分和给出至多 3d/(2C₂)，再将 ∏pᵉt_p 求和即可。这保留了 §13.4 去掉 log²N 损失的机制。

```math
g_\eta(1)=\kappa_N+O(|\eta|),\qquad |g_\eta(u)|\le g(u),\qquad
N^{1+\eta}\sum_h\mathfrak S_{N,\eta}(h)g_\eta(h/N)
=\kappa_NN\mathfrak S(N)e^z
+O_b\!\left(N\mathfrak S(N)\frac{(1+|z|)\log L}{L}\right).

```

g_η 的支撑仍为 [16/27,3/2] 的子集，只含一个正整数倍 h/N=1。模型从完整中心线截到任何 T≥T₀，尾部至多 O_b(NL⁸kℓ2⁻ᵏ)=O_b(NL⁻²⁰)。因此新的更长高度同样适用。

```math
\boxed{\quad
P_N(z)+\mathcal M_{N,\rm all}^{T_N}(z)
=\kappa_NN\mathfrak S(N)e^z+
O_b\!\left(
N\mathfrak S(N)\frac{(1+|z|)\log L}{L}
+\sqrt N L^{12}+\frac N{L^{20}}
\right).
\quad}

```

此模型校准无条件成立。另有 Σ_{q|N}Δ(q)=Σ_{χ mod N}χ(−1)=0（N>2），所以未反射模型的公共常数 1 在有限矩形上也精确相消。这不等于逐字符实际 Q 的有限常数项消失，两项审核分别进行。

## 20.8 已闭合的复窗口恒等式与仍未证的单边输入

```math
\mathcal E_N^{\rm cx}(z)=
\mathcal R_{N,\rm all}^{T_N}(z)-\mathcal M_{N,\rm all}^{T_N}(z),\qquad
K_b(v)=\frac{(2b)^3e^{b+iv}}
{2\pi(b+iv)(b-iv)^3},\qquad
\int_{\mathbb R}|K_b(v)|\,dv=3.

```

在有限窗口内先合并实际表示、无条件模型校准与非单位迁移，再应用 §19.9 对单位算术整函数的竖线重建。不能直接把完整核的 e^{5|z|} 上界拿去做无限竖线积分。模型误差中的 1+|z| 对 |K_b| 可积，实际单位重建的尾部为 O_b(1/V)。 重建始终作用于积分后迁回的整函数 U_N；没有把单个固定 s 的亚纯 L 比值当作 z 的整函数。

```math
\begin{aligned}
\mathcal W_N^{\rm cx}
&=\Re\int_{-V}^{V}K_b(v)\,
\mathcal E_N^{\rm cx}(b+iv)\,dv,\\
\boxed{\qquad
G_N^{\rm prime}
&=\kappa_NN\mathfrak S(N)+\mathcal W_N^{\rm cx}
+O_b\!\left(\frac{N\mathfrak S(N)}{\sqrt{\log L}}\right).
\qquad} \qquad(\mathrm{GRH}_N)
\end{aligned}

```

这里 G_N^prime 是当前权重 w_N 下的有序素数对计数。U_N(0) 与它之间的真素数幂及非单位对误差为 O(√N L²)，已吸收进上框。重建模型 e^z 的窗口尾实际为 O_b(V⁻³)；显示的 V⁻¹ 总余项来自一般实际 U_N 的多项式竖线增长。

```math
\boxed{\quad
\mathcal W_N^{\rm cx}\ge-\frac1{12}N\mathfrak S(N)
\quad\Longrightarrow\quad
G_N^{\rm prime}\ge
\left(\frac{11}{108}-O_b((\log L)^{-1/2})\right)N\mathfrak S(N).
\quad}

```

最后的单边不等式尚未证明。GRH_N 现在足以完成复位移的共同有限表示，但没有提供实际积分相对 Euler 模型的这个符号界。核的绝对质量 3 给稳定的误差传递；它并不自动控制被传递的误差。新的事实是桥梁本身已完成，而实际加性相关输入仍清晰地留在 W_N^cx 中。

## 20.9 正单纯形恒等式：奇偶函数由 Euler 因子精确合成

下面固定 κ>0。对 a≥1，令 Δ_{a−1}={t_i≥0:Σt_i=1}。使用坐标 Lebesgue 测度 dt₁…dt_{a−1}，不是带 √a 因子的欧氏超平面面积；令 ν_a=dt/a!，ν₁=δ_(1)。这保留平方自由整数在极限中每侧总对数长度为 1 的几何。

```math
\operatorname{sinhc}(x)=\frac{\sinh x}{x},\quad \operatorname{sinhc}(0)=1,\qquad
\nu_a(\Delta_{a-1})=\frac1{a!(a-1)!},\qquad
J_a(z)=\frac{z^{a-1}}{a!}\int_{\Delta_{a-1}}
\prod_{i=1}^{a}\operatorname{sinhc}(t_i z/2)\,dt.

```

```math
\boxed{\qquad
\sum_{a\ge1}J_a(z)=e^{z/2},\qquad
\sum_{a\ge1}(-1)^{a-1}J_a(z)=e^{-z/2}.
\qquad}

```

证明先取 z>0，令 f_z(x)=sinhc(zx/2)。总长度为 x 的单纯形积分等于 f_z 的 a 重加性卷积。对 s>z/2，Laplace 变换直接可算：

```math
\widehat f_z(s)=\frac1z\log\frac{s+z/2}{s-z/2},\qquad
\sum_{a\ge1}\frac{z^{a-1}}{a!}\widehat f_z(s)^a
=\frac{e^{z\widehat f_z(s)}-1}{z}=\frac1{s-z/2},

```

```math
\sum_{a\ge1}\frac{(-1)^{a-1}z^{a-1}}{a!}\widehat f_z(s)^a
=\frac{1-e^{-z\widehat f_z(s)}}{z}=\frac1{s+z/2}.

```

反演并取 x=1 即得两式。随后由 |J_a(z)|≤exp(|Re z|/2)|z|^{a−1}/(a!(a−1)!) 的局部一致收敛，推广到所有复 z。这一步是完整的生成恒等式，不依赖对有限项的数值拟合。

## 20.10 非负的双边耦合仍保留全部奇偶参数

```math
0\le g\le2\kappa,\qquad
c_{a,d}=\kappa+(g-\kappa)(-1)^{a+d}
=\begin{cases}g,&a+d\ {\rm even},\\2\kappa-g,&a+d\ {\rm odd},\end{cases}
\qquad d\mu_{a,d}=c_{a,d}\,d\nu_a\,d\nu_d.

```

```math
\mathcal K_{a,d}(u,v;t,s)
=u^{a-1}v^{d-1}
\prod_{i=1}^a\operatorname{sinhc}(t_i u/2)
\prod_{j=1}^d\operatorname{sinhc}(s_j v/2).

```

```math
\boxed{\quad
\sum_{a,d\ge1}\int\mathcal K_{a,d}(u,v;t,s)\,d\mu_{a,d}(t,s)
=\kappa e^{(u+v)/2}+(g-\kappa)e^{-(u+v)/2}.
\quad}

```

所有 μ_{a,d} 都是非负测度，且 μ₁,₁ 的总质量恰为 g。对角函数因此为 F_g(z)=κe^z+(g−κ)e⁻ᶻ；素数—素数块精确为 g·sinhc(z/2)²。在 g=0 时，所有占用层满足 a+d 为奇数且至少为 3，只含复合数块，素数—素数质量为零。

```math
\sum_{a\ {\rm odd}}J_a(z)=\cosh(z/2),\qquad
\sum_{a\ {\rm even}}J_a(z)=\sinh(z/2).

```

| 两侧不同素因子数的奇偶性 | 对应正块的生成式 |
| --- | --- |
| 奇、奇 | g cosh(u/2)cosh(v/2) |
| 偶、偶 | g sinh(u/2)sinh(v/2) |
| 奇、偶 | (2κ−g)cosh(u/2)sinh(v/2) |
| 偶、奇 | (2κ−g)sinh(u/2)cosh(v/2) |

这里“正”指测度非负和实非负参数时各块非负，不声称双线性核半正定。该构造把此前只写成整函数的奇偶模态，落实为正的平方自由 Euler 形状混合。

## 20.11 小因子、因子数尾和复增长均不能删去此模型

先看小因子边界。对 a≥2，单纯形中至少一个 t_i≤α 的质量有精确体积式，并有线性上界。

```math
\nu_a(\min_i t_i\le\alpha)
=\frac{1-(1-a\alpha)_+^{a-1}}{a!(a-1)!}
\le\frac{\alpha}{(a-1)!(a-2)!},\qquad
H(A)=\sum_{j\ge0}\frac{A^j}{j!(j+1)!}.

```

```math
\sup_{|z|\le A}
\sum_{a,d}\int_{\min(t_i,s_j)\le\alpha}
|\mathcal K_{a,d}(z,z;t,s)|\,d\mu_{a,d}
\le4\kappa e^A A H(A)^2\alpha.

```

其次，每个 a+d≥R 的块最低次数至少为 R−2，且 Taylor 系数非负。取辅助实参数 T=R−2 并使用 F_g(T)≤2κeᵀ，得到与真实单位层同型的阶乘尾。该模型完全平方自由，因此平方因子层质量为零。

```math
\sup_{|z|\le A}|F_{g,\ge R}(z)|
\le2\kappa\left(\frac{eA}{R-2}\right)^{R-2},
\qquad R-2\ge\max(1,A).

```

还可以控制所有块取绝对值之后的总和，而不只控制最终相消后的 F_g。对 y=|z|>0，使用 |sinhc(zt/2)|≤exp(|Re z|t/2)min(1,2/(yt)) 和下面的正卷积主控：

```math
q_y(t)=\min(y,2/t)
\le q_0(t)+q_1(t),\qquad
q_0(t)=\frac{2(1-e^{-yt})}{t},\quad q_1(t)=ye^{-yt}.

```

记 exp_*q=δ₀+Σ_{a≥1}q^{*a}/a!。因为 q₀ 的 Laplace 变换为 2log((s+y)/s)，exp_*q₀=δ₀+(2y+y²t)dt。另写 exp_*q₁=δ₀+h_y(t)dt，则 h_y(t)≤y，且 exp_*q₁ 的总质量为 e。两者卷积在 t=1 的密度至多 y+e(2y+y²)。

```math
\sum_{a\ge1}\int
|z|^{a-1}\prod_i|\operatorname{sinhc}(t_i z/2)|\,d\nu_a(t)
\le e^{|\Re z|/2}(1+2e+e|z|),

```

```math
\boxed{\quad
\sum_{a,d\ge1}\int|\mathcal K_{a,d}(z,z;t,s)|\,d\mu_{a,d}
\le2\kappa e^{|\Re z|}(1+2e+e|z|)^2.
\quad}

```

因此，对这些测度作任意正的限制，包括保留有限因子层、删去边界，仍有统一的 O_κ((1+|z|)²e^{|Re z|}) 增长。其 Fourier 变换在每个 H^{−s}、s>5/2 的预算下可受同一个可积函数控制；截断随着边界消失、因子数增加，甚至在该空间中强收敛。

§19.3 的矩比较只使用正因子长度与每侧总长度下界，因此对当前单纯形块逐一成立，再对正测度积分。令 γ∞=7b⁴/864，H₄^Lob 使用原四节点 b、5b/4、7b/4、2b 与系数 (70,−112,80,−35)/3，则：

```math
H_4^{\rm Lob}(F_g)+\gamma_\infty F_g(b)\le g,\qquad
C_g(z)=F_g(z)-g\,\operatorname{sinhc}(z/2)^2,\qquad
D_4(C_g)\ge\frac{27}{8}\gamma_\infty C_g(b),

```

其中 D₄(F)=F(0)−H₄^Lob(F)。g=0 也满足这些增强不等式。由此可见，新增的整数因子曲率与真实因子数截断本身，并没有固定这一个奇偶参数。

## 20.12 有限内部近似、密度端点与算术实现的边界

固定 α>0 后只保留每个因子长度至少 α 的区域，就自动只剩 a,d≤1/α 的有限多个紧内部层；常数项 g 完全保留，固定复盘上的误差为 O_A(α)。在这些紧层上再作正求积，可得到有限个平方自由 Euler 形状的正混合，并在任意指定紧参数集上逼近；这里不声称求积离散化自动保留一个与网格无关的全高度常数。

每个固定因子形状的对角函数都是 z^{a+d−2} 乘以 a+d 个中心均匀分布的 Laplace 变换。这些分布的卷积是 B 样条；取 a+d−2 阶分布导数后，得到紧支撑的连续分段线性有符号密度。有限个固定形状的混合保留此性质；连续地混合形状时则使用上节的分布空间控制。完整极限有一个简单的表示：

```math
F_g(z)=\int e^{zx}\,dT_g(x),\qquad
T_g=\kappa\delta_{+1}+(g-\kappa)\delta_{-1},
\qquad
T_g^{\rm pp}=g(1-|x|)_+\,dx.

```

```math
T_g^{\rm comp}
=\kappa\delta_{+1}+(g-\kappa)\delta_{-1}
-g(1-|x|)_+\,dx,\qquad
\langle T_g^{\rm comp},1\rangle=0.

```

这与先前的 H^{−s} 紧性相容：连续密度的极限可以出现端点原子，无须、也没有推出统一总变差界。如需严格的 [-σ_N,σ_N] 支撑，可把全部函数缩放为 F_g(σ_Nz)，σ_N=1−log2/L；对应因子长度和正权重一并缩放，仍保留常数项 g，且在固定复盘上趋回 F_g。因 σ_N≥1−log(27/8)/L，原曲率下界的长度条件也保持。

实际算术测度还包含一个本构造没有实现的约束：同一偶数 N 上的 n+m=N。对平方自由的 a、d 因子层，它具体是下式；其中 t_p=log p/L、s_q=log q/L，有限 N 时两侧长度和分别为 log n/L 与 log m/L。

```math
d\mu_{N;a,d}^{\rm arith}
=\frac{L^2}{N\mathfrak S(N)}
\sum_{\substack{n+m=N,\ (n,N)=1\\
n,m\ {\rm squarefree}\\\omega(n)=a,\ \omega(m)=d}}
w_N(n)\!
\left(\prod_{p\mid n}\frac{\log p}{L}\right)
\left(\prod_{q\mid m}\frac{\log q}{L}\right)
\delta_{((t_p)_{p\mid n},(s_q)_{q\mid m})}.

```

自由的 μ_{a,d} 没有被证明是这些完整算术经验测度的极限，也没有被证明满足全部可能的边际或同 N 相关身份。故本节得到的是一个有精确适用范围的“不蕴含”结论：所列正因子几何、尾界、复增长和点态曲率共同成立，仍不足以推出 g>0。它没有构造 Goldbach 反例或异常偶数。

## 20.13 把尚缺的相关投影明确写出

```math
F_g(z)-\kappa e^z=(g-\kappa)e^{-z},\qquad
\int_{\mathbb R}K_b(v)e^{-(b+iv)}\,dv=1,
\qquad
\int_{\mathbb R}K_b(v)\bigl[F_g(b+iv)-\kappa e^{b+iv}\bigr]\,dv=g-\kappa.

```

因此，复竖线能稳定读出远正窗中相对大小为 e⁻²ᵗ 的奇偶自由度；重建没有丢失它。在 g=0 的正因子模型中，该加权误差就是 −κ，若 κ≥5/27，则确实越过 −1/12 的充分阈值。要证明实际 W_N^cx 的单边界，必须从真实共同 N 的加性耦合中排除这种情形。

| 本轮事项 | 已证明的范围 | 仍保留的边界 |
| --- | --- | --- |
| 微观复高度比值 | GRH_N 下逐字符多项式界，指数 O_b(log(2+V)) | 不给实际 Ratios 与模型之差的符号 |
| 共同有限实际积分 | 完整原始族，T_N=N^{o(1)}，逐字符尾 O(N⁻²⁰) | 不声称旧短高度或原删区可直接复用 |
| 复对角显式模型 | 无条件，对所有 T≥T₀ 一致校准，主极点 −P 精确 | 同位移对角结论不自动扩展到任意复混合位移 |
| 复窗口 Goldbach 身份 | GRH_N 下 G_N^prime=κ_NN·S+W_N^cx+O(N·S/√log L) | W_N^cx≥−N·S/12 尚未证明 |
| 正平方自由因子模型 | 精确实现所有 0≤g≤2κ，含 g=0 | 未实现完整整数条件 n+m=N |
| 小因子、因子数尾、曲率及复增长 | 上述模型全部满足，并有有限内部近似 | 这些条件自身不能迫使 g>0 |
| 完整 Ratios 假设与整数强哥猜 | 未证明 | 未提取任何新的有限核验阈值 |

下一步的实质目标可以固定为：在真实经验测度 μ_N^arith 或等价的实际复 Ratios 误差中，对 e⁻ᶻ 奇偶方向证明逐 N 的单边排除。另一项同样直接检测 g_N 的实际量仍是 §19.7 的 t_N²[κ_N−W_N^comp(t_N)]。本轮已把复位移表示的技术缺口闭合，后续不再把这项桥梁误当成尚缺的算术相关估计。
