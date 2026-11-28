# 第十轮：单个有限 Ratios 积分与统一主弧正余量

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


研究日期：2026 年 11 月 27 日。沿用第九轮的正紧支撑权重。本轮把 Goldbach 加权计数进一步写成一次实位移、有限矩形上的单个 2/2 Ratios 积分；在整除导子族 GRH 下，总误差为 O(N/log²N)，不需要取混合导数或四点差分。另无条件建立统一主弧正余量，证明固定对数截断不能对所有 N 自动替换成完整奇异级数，并把 RH 下每个对数平方区间中的线性余量好点加强为正比例。指定例外偶数的单侧相关下界仍未证明。

## 10.1 记号与当前算术量

```math
L=\log N,\quad c=\log(9/8),\quad
k=k_N=2\lceil24\log L\rceil,\quad T=T_N=2k/c,\quad
\sigma_N=\frac12+\frac1L,\quad \delta=\delta_N=L^{-6}.
```

N 始终为充分大的偶数。f=f_k、Φ=Φ_k 为第九轮的权重及 Mellin 变换：0≤f≤1，支撑为 [8/27,3/4]，∫f=1/3，TV(f)=TV(f²)=2；f(u)f(1−u)=1 于 [11/27,16/27]。所有下列一致性估计只使用这些性质及已证的 Mellin 尾界。

```math
\mathcal G_N=\sum_{n+m=N}\Lambda(n)\Lambda(m)f(n/N)f(m/N),
\qquad P_N=\frac{N^2}{9\varphi(N)},\qquad
\kappa_k=\int f(u)f(1-u)\,du,\quad
\frac5{27}\le\kappa_k\le\frac13.
```

GRH_N 表示所有原始导子 q|N 的 Dirichlet L 函数满足 GRH，包括 q=1 的 ζ。它不自动涵盖所有 q≤N^θ 的字符；涉及其他导子族时另行标明。

## 10.2 正的有限位移系数直接逼近 von Mangoldt 权

对模 N 的字符 χ，暂时使用其非本原 L 函数。对 Re s>1，有绝对收敛的精确 Euler 展开：

```math
Q_{N,\chi}(s;\delta)=\frac{L(s,\chi)}{L(s+\delta,\chi)}
=\sum_{n\ge1}\frac{r_\delta(n)\chi(n)}{n^s},
\qquad
r_\delta(1)=1,\quad
r_\delta(n)=\prod_{p\mid n}(1-p^{-\delta}).

```

每个 rδ(n) 都非负。对 n>1 令 Aδ(n)=rδ(n)/δ。若 n=p^a，Taylor 不等式给 0≤Λ(n)−Aδ(n)≤δ(log p)²/2；若 ω(n)=r≥2，用不同素因子的对数和不超过 log n 及 AM–GM，得到下式。

```math
A_\delta(n)
\le\delta^{r-1}\left(\frac{\log n}{r}\right)^r
=\delta(\log n)^2
\frac{(\delta\log n)^{r-2}}{r^r}
\le\frac{\delta(\log n)^2}{4},
\qquad
|A_\delta(n)-\Lambda(n)|\le\frac{\delta L^2}{2}
\quad(2\le n\le N).
```

令 Aχ 为 Aδ 加权字符和。f(1/N)=0，所以比值中的常数系数根本不进入该和；不必通过四点差分另外消去它。支撑中没有相差 N 的两个不同整数，而支撑和中唯一的 N 倍数是 N，因而字符正交同时给出有符号配对与无符号均方。

```math
A_\chi=\sum_{n>1}A_\delta(n)\chi(n)f(n/N),
\qquad
\mathbb E_N X=\frac1{\varphi(N)}\sum_{\chi\bmod N}X_\chi,
\quad \mathbb E_{\rm par}X=\mathbb E_N[\chi(-1)X_\chi],

```

```math
\mathbb E_{\rm par}|A_\chi|^2
=\sum_{\substack{n+m=N\\(nm,N)=1}}
A_\delta(n)A_\delta(m)f(n/N)f(m/N)\ge0,
\qquad
\mathbb E_N|A_\chi|^2
=\sum_{(n,N)=1}A_\delta(n)^2f(n/N)^2\ll NL.
```

设 εδ=δL²/2。乘积差不超过 εδ(Λ(n)+Λ(m))+εδ²，用 Σ_{n≤N}Λ(n)≪N 即得 O(δNL²+δ²NL⁴)。非单位的 Λ 配对只有同一素数的两个幂，支撑比 81/32<3 使每个 p 只有有界个可能，合计 O(L²)。因此：

```math
\mathbb E_{\rm par}|A_\chi|^2
=\mathcal G_N+O(\delta NL^2+\delta^2NL^4+L^2)
=\mathcal G_N+O(N/L^4).
```

这一层完全无条件。正性属于上述系数卷积，以及 Re s>1 的完整 Mellin 表达；下文提取主极点后的有限 Ratios 积分可以为负。

## 10.3 GRH 下移动到临界线右侧并截为有限矩形

```math
H_{N,\chi}(s)=\frac{Q_{N,\chi}(s;\delta)-1}{\delta},\qquad
I_{N,\chi}=\frac1{2\pi i}\int_{(\sigma_N)}
N^s\Phi(s)H_{N,\chi}(s)\,ds.
```

在 GRH_N 下，分母的非平凡零点在 Re s=1/2−δ，非本原 Euler 零点在 Re s=−δ，均位于新线左侧。主字符分母在 s=1−δ 的极点使比值产生解析零点，不是新留数。向左移线唯一需要提取的是主字符 s=1 的极点。

```math
A_\chi=\mathbf1_{\chi=\chi_0}\frac{b_{N,\delta}N}{3}+I_{N,\chi},
\qquad
b_{N,\delta}
=\frac{\varphi(N)/N}{\delta L(1+\delta,\chi_0)}
=\frac1{\delta\zeta(1+\delta)}
\prod_{p\mid N}\frac{1-p^{-1}}{1-p^{-1-\delta}}.

```

有 0<bN,δ≤1，且 bN,δ=1+O(δ(1+loglogN))；只用较粗 O(δL) 也足够。主极点平方与 P_N 的差为 O(N/L⁴)，主极点交叉项为 O(√N L³log(k+2))=o(N/L⁴)。

移线和截断所需的一致界可由局部零点展开直接证明。距离所有 GRH 零点至少 1/L，单位高度零点数为 O(log(q(|t|+2)))，因此在 σN≤Re s≤σN+δ 上：

```math
\left|\frac{L'}{L}(s,\chi)\right|
\ll L\bigl(L+\log(|t|+2)\bigr),
\qquad
|H_{N,\chi}(\sigma_N+it)|
\ll L^2(|t|+2)^{1/2}.

```

在 |t|≤T 时，后一界可加强为 O(L²)。积分表示 Q=exp(−∫₀δ L'/L(s+u)du) 给出 H 的界；非本原 Euler 补项只增加 O(L)。该论证保留了随 1/L 缩小的零点距离，没有把固定半平面的隐含常数当成一致常数。局部展开可见 Montgomery–Vaughan《Multiplicative Number Theory I》Lemmas 12.1、12.6。

```math
I_{N,\chi,T}
=\frac1{2\pi i}\int_{\sigma_N-iT}^{\sigma_N+iT}
N^s\Phi(s)H_{N,\chi}(s)\,ds,\qquad
|I_{N,\chi}-I_{N,\chi,T}|
\ll\sqrt N\,L^2\frac{2^{-k}}{\sqrt k}
\ll\sqrt N\,L^{-30}.

```

完整的常数 Mellin 积分为 f(1/N)=0。有限高度造成的常数漏项也有明确上界，因此最后可以恢复单个比值，而不必留下 Q−1 的乘积。

```math
J_T=\frac1{2\pi i}\int_{\sigma_N-iT}^{\sigma_N+iT}
N^s\Phi(s)\,ds,\qquad
|J_T|\ll\sqrt N\,\frac{2^{-k}}k\ll\sqrt N\,L^{-32}.

```

由上节无符号正交及主极点分离，E_N|I_N,χ,T|²≪NL。因 δ⁻¹=L⁶，恢复原始比值所带来的 J_T/δ 漏项及交叉项仍为 o(N/L²)。全字符常数平方还因 Epar1=0 精确消去，但证明不依赖把所有交叉项误写为零。

## 10.4 积分后删除非本原 Euler 修正并得到单个原始 Ratios 公式

χ 由导子 q|N 的原始字符 ψ 诱导。逐点的有限比值含有依赖 ψ(p) 的 Euler 因子，不能直接将它删去或改成纯标量。这里改在 Mellin 积分及平均平方之后比较。令 Qq,ψ=L(s,ψ)/L(s+δ,ψ)，Hq,ψ=(Qq,ψ−1)/δ，并定义相应 Iq,ψ,T。

```math
E_\chi(s)=
\sum_{\substack{p\mid N\\p\nmid q}}
\frac{\psi(p)\log p\,p^{-s}}{1-\psi(p)p^{-s}},
\qquad
\frac{L_N'}{L_N}(s,\psi)
=\frac{L_q'}{L_q}(s,\psi)+E_\chi(s).

```

在有限矩形上 |Eχ|≪L、|Eχ′|≪L²，且 |Lq′/Lq|≪L²。展开指数比值只在这一有限矩形上进行，得到 HN,χ−Hq,ψ=−Eχ+O(δL³)。Eχ 的完整 Mellin 积分恰是被删去的素数幂和，绝对值不超过 2Σ_{p|N}log p≤2L；有限高度尾部同样由 2⁻ᵏ 控制。

```math
\max_\chi|I_{N,\chi,T}-I_{q,\psi,T}|
\ll L+\sqrt N\,L\,2^{-k}
+\delta\sqrt N\,L^3\log(k+2)=:\Delta_N.

```

用已证 E_N|I_N,χ,T|²≪NL 比较二次式，而不逐点取平方的大界：

```math
\left|\mathbb E_{\rm par}
\bigl(|I_{N,\chi,T}|^2-|I_{q,\psi,T}|^2\bigr)\right|
\le 2\sqrt{\mathbb E_N|I_{N,\chi,T}|^2}\,\Delta_N+\Delta_N^2
\ll \frac{N\log(k+2)}{L^{5/2}}+\sqrt N\,L^{3/2}
\ll\frac N{L^2}.

```

这解释了选 δ=L⁻⁶ 的用途：有限位移足够小，使 Euler 修正在积分后的均方比较中降到目标误差以内。此结论不等价于逐点删除 Euler 因子。

继续取第九轮 F_N：q|N、q>Q0=floor(φ(N)/(τ(N)L¹⁴))、ord(ψ)>L。逐字符 |Iq,ψ,T|≪√N L²log(k+2)，故低导子部分为 O(Nlog²(k+2)/L¹⁰)，低阶整族为 N^{1/2+o(1)}。J_T/δ 的漏项更小。这些删区都被 O(N/L²) 吸收。

```math
\mathscr R_N(s,t;\delta)
=\frac1{\varphi(N)}
\sum_{\psi\in\mathcal F_N}\psi(-1)
\frac{L(s,\psi)L(t,\bar\psi)}
{L(s+\delta,\psi)L(t+\delta,\bar\psi)},

```

```math
\mathcal R_N^{\rm fin}
=\frac1{\delta^2(2\pi i)^2}
\int_{\sigma_N-iT}^{\sigma_N+iT}
\int_{\sigma_N-iT}^{\sigma_N+iT}
N^{s+t}\Phi(s)\Phi(t)
\mathscr R_N(s,t;\delta)\,ds\,dt,
\qquad
\boxed{\mathcal G_N=P_N+\mathcal R_N^{\rm fin}+O(N/L^2).}

```

有限积分为实数：每个字符的两个单积分互为共轭，外部 ψ(−1) 为 ±1。这是 GRH_N 下的归约定理，尚未调用 Ratios 猜想。它使用一次固定于 N 的正实位移，不需要导数、四点差分、中心不消失或简单零点。与第九轮的有限零点量相连时，有 C_N°=c_kN+R_N^fin+O(NloglogN/logN)。

```math
\boxed{\mathcal R_N^{\rm fin}\ge-P_N+\frac N{48}}
\quad\Longrightarrow\quad
\mathcal G_N\ge\frac N{96}\ \text{最终成立}.
\qquad
\mathcal R_N^{\rm fin}\ge-P_N-O(N/L^2)
\quad\text{是目前由非负性得到的基线。}

```

充分条件一旦对全体充分大偶数证明，扣除 O(√Nlog²N) 的真素数幂后可得到线性量级的实际素数加权表示。基线本身没有新增严格正余量。

## 10.5 Ratios 模型需要多高精度，以及哪些主项已经算清

在有限矩形上，∫|Φ(σN+it)|dt≪log(k+2)，且 N^{2σN}=e²N。若某个候选模型 M_N(s,t;δ) 对当前有符号家族平均满足逐点绝对误差 ε_N，则它在本轮单个投影中造成的误差不超过：

```math
|\mathcal R_N^{\rm fin}-\mathcal R_{N,\rm model}^{\rm fin}|
\ll N\delta^{-2}\log^2(k+2)\,\varepsilon_N.
\qquad
\varepsilon_N=o\!\left(\frac{L^{-12}}{\log^2(k+2)}\right)
\ \Longrightarrow\ 
\text{投影误差 }o(N).

```

这给出一个明确的足够精度，而不是已证明的 Ratios 误差界。逐点双侧逼近比实际需要更强；足够的是该单个实投影的一侧下界。但无论采用哪一种，都还需要证明候选模型的有限矩形投影确有足够正余量。

完整、未截断、已取混合导数的反射算术模型可以独立求值。写 z=s+t−1，其核的算术部分为：

```math
D_q(z)=
\left(\frac q{\varphi(q)}\right)^2
\zeta(z)
\prod_{p\nmid q}\frac{1-2/p+p^{-1-z}}{(1-1/p)^2}
\prod_{p\mid q}(1-p^{z-1}).

```

令 φ*(q) 为原始字符数。逐素数的 Ramanujan 和计算，包括 p=2 的 φ*(2)=0，给出完整导子投影；高次素因子的依赖在求和中精确消去。

```math
\frac1{\varphi(N)}
\sum_{q\mid N}\varphi^*(q)q^{-z}D_q(z)
=
\sum_{N\mid h}\frac{\mathfrak S(h)}{h^z}
\qquad(\Re z>1).

```

与 f*f 的 Mellin 变换配对后，支撑只留下 h=N，得到总算术主项 N·S(N)κ_k。单独剥离 q=1 时，其 z=1 留数为 P_N，恰解释反射项里的 −P_N。于是第九轮异标签相关的自然完整模型是 c_kN−P_N+N·S(N)κ_k。这里评价的是完整导数模型，不能将它无证明地当成有限 δ、有限矩形模型的已经求得值。

Gou–Wang–Xu 的整数结论仍使用 GRH 与额外 RC_D 假设。其 §3.2 明确指出紧支撑 Mellin 权的幂次衰减不足以直接吸收奇偶反演的指数损失；§3.4 式 (3.18) 对固定连续紧支撑函数给出 o_f,g(N·S(N)) 误差。对本轮 k_N→∞，可以先用固定内外连续截断夹逼 f_k，再令截断宽度趋零，合法推出条件性结论 G_N=N·S(N)(κ_k+o(1))。这不提供指定的 O(N/log²N) 模型误差，也不把 o(N·S(N)) 自动加强为 o(N)。

## 10.6 无条件的统一主弧正余量

为了直接检查反射主项在指定 N 上能保留多少，采用圆法的真实主弧，并全程保留截断奇异级数。令 e(x)=exp(2πix)，Q=L¹⁶：

```math
S_f(\alpha)=\sum_n\Lambda(n)f(n/N)e(n\alpha),\qquad
\mathfrak M=\bigcup_{\substack{q\le Q\\0\le a<q\\(a,q)=1}}
\left\{\alpha\in\mathbb R/\mathbb Z:
\left\|\alpha-\frac aq\right\|\le\frac QN\right\},
\qquad \mathfrak m=(\mathbb R/\mathbb Z)\setminus\mathfrak M.

```

2Q³<N 时各弧不交。设 F_f(t)=∫f(u)e(tu)du、V_f(β)=NF_f(Nβ)。有 |F_f(t)|≤min(1/3,1/(π|t|))，并且 TV(f(x/N)e(βx))≤2+(2π/3)N|β|。所以 Siegel–Walfisz 加一次有界变差分部求和便适用于增长的 k，不需要其高阶导数一致有界。

例如取 AP 误差 O(NL⁻¹⁰⁰)，在 q≤Q、|β|≤Q/N 上得到 S_f(a/q+β)=μ(q)V_f(β)/φ(q)+O(NL⁻⁶⁸)。主弧总测度≤2Q³/N，平方积分误差为 O(NL⁻²⁰)。Fourier 卷积的尾部≤2N/(π²Q)，故：

```math
\mathfrak S_Q(N)=\sum_{q\le Q}\frac{\mu(q)^2c_q(N)}{\varphi(q)^2},
\qquad
I_{\mathfrak M}(N)
:=\int_{\mathfrak M}S_f(\alpha)^2e(-N\alpha)\,d\alpha
=N\kappa_k\mathfrak S_Q(N)
+O\!\left(\frac{N(1+\log L)}{L^{16}}\right).

```

该主弧积分为实数，因为弧集在 α→−α 下不变。误差对 k 一致。为了比较完整奇异级数，不能直接把约数函数的上界当成固定对数幂；下面给出不含 τ(N) 损失的相对尾界。

```math
a_N(q)=\frac{\mu(q)^2c_q(N)}{\varphi(q)^2},
\quad A_N^{\rm abs}=\sum_q|a_N(q)|,\qquad
a_N(p)=
\begin{cases}(p-1)^{-1},&p\mid N,\\
-(p-1)^{-2},&p\nmid N.
\end{cases}

```

```math
\frac{A_N^{\rm abs}}{\mathfrak S(N)}
=\prod_{p\nmid N}\frac{1+(p-1)^{-2}}{1-(p-1)^{-2}}
\le
\prod_{j\ge1}\frac{1+(2j)^{-2}}{1-(2j)^{-2}}
=\sinh(\pi/2).

```

对绝对 Euler 乘积求第一对数矩，得到下式。第二个素数和收敛；第一个和在 p=L 处分开，使用 Σ_{p≤L}(log p)/p=logL+O(1) 及 Σ_{p|N}logp≤L，因此总矩≤logL+O(1)。

```math
\frac1{A_N^{\rm abs}}\sum_q|a_N(q)|\log q
=
\sum_{p\mid N}\frac{\log p}{p}
+\sum_{p\nmid N}\frac{\log p}{(p-1)^2+1}
\le\log L+O(1).

```

```math
\sum_{q>L^B}|a_N(q)|
\le
\frac{\sinh(\pi/2)}B
\left(1+O\!\left(\frac1{\log L}\right)\right)\mathfrak S(N).

```

取 B=16，利用 sinh(π/2)/16<1/5，足以吸收主弧的 o(N) 误差并保留四分之三的完整主项。

```math
\boxed{
I_{\mathfrak M}(N)
\ge\frac34N\kappa_k\mathfrak S(N)
\ge\frac5{36}N\mathfrak S(N)
}
\qquad\text{无条件，对全部充分大偶数一致。}

```

## 10.7 为什么固定对数截断不能统一替换为完整奇异级数

取真实偶数族 N_y=∏_{p≤y}p，固定 B>0，令 Q_y=(logN_y)^B=y^{B+o(1)}。选固定整数 r>2B。任何 d₀|∏_{p≤√y}p 与 r 个不同的 √y<p_i≤y 所组成的 q=d₀p₁⋯p_r 都满足 q>Q_y、q|N_y，且 a_Ny(q)=1/φ(q)>0。

这些正尾项的和为 D_{√y}e_r(y)，其中 D_y=∏_{p≤y}p/(p−1)，e_r(y) 是区间 (√y,y] 内的 1/(p−1) 的 r 阶初等对称和。Mertens 估计给 D_{√y}/D_y→1/2、Σ_{√y<p≤y}1/(p−1)→log2，重复指标的贡献趋零，所以 e_r(y)→(log2)^r/r!。所有含 p>y 的项的总绝对质量仅为 O(D_y/y)。因此：

```math
\boxed{
\liminf_{y\to\infty}
\frac{\mathfrak S(N_y)-\mathfrak S_{Q_y}(N_y)}
{\mathfrak S(N_y)}
\ge\frac{(\log2)^r}{2r!}>0.
}

```

对每个固定 B，不能把第 10.6 节的截断主项统一改成 Nκ_kS(N)+o(N·S(N))，更不能声称 O_A(N/log^A N)。这只限制固定对数分母截断，既不否定完整反射 Euler 模型，也不否定取更大主弧范围的可能。Goldston–Hunts–Ngotiaoco 对经典尾界的记录含有 d(N) 因子，正与这一边界一致。

## 10.8 扩大导子假设后可恢复完整主弧主项

固定对数截断的限制可以通过扩大主弧范围修复，但所需 GRH 范围也随之扩大。假设所有原始导子 d≤Q 的 Dirichlet L 函数均满足 GRH，取 Q=N^{1/20}，主弧仍用公共宽度 Q/N。它不是只假设 d|N 的 GRH_N。

GRH 的 AP 误差为 O(√Nlog²N)。对当前 BV 权重分部求和后，单弧误差≤C√NQ²L²；平方并积分的误差分别为 O(√NQ⁵L²) 与 O(Q⁷L⁴)。Fourier 尾部为 O(NlogQ/Q)，而经典奇异级数尾界为 O(d(N)(loglog(3Q))²/Q)。利用 d(N)=N^{o(1)}，得到：

```math
\boxed{
I_{\mathfrak M_{1/20}}(N)
=N\kappa_k\mathfrak S(N)+O_\varepsilon(N^{19/20+\varepsilon})
}
\quad(\varepsilon>0\ \text{固定}),
\qquad
\int_{\mathfrak m_{1/20}}|S_f(\alpha)|^2\,d\alpha
=\frac{19}{20}\rho_kN\log N+O(N),
\quad \rho_k=\int f^2.

```

这说明完整主项本身可以在更大导子族 GRH 下恢复；恢复后，无符号小弧能量仍是 NlogN 量级，尚未获得所需的 N 级有符号下界。此处 1/20 只是一个便于核算的固定选择，不作指数最优性主张。标准 GRH 字符与 AP 估计见 Montgomery–Vaughan《Multiplicative Number Theory I》Theorem 13.7、Corollary 13.8。

## 10.9 主弧扣除后还剩多少真实能量

精确的算术分解是 G_N=I_M(N)+E_N^minor，其中 E_N^minor=Re∫_m S_f(α)²e(−Nα)dα。第 10.6 节已证主项意味着下面这个单侧界足够：

```math
\boxed{
\mathcal E_N^{\rm minor}\ge-\frac19N\mathfrak S(N)
}
\quad\Longrightarrow\quad
\mathcal G_N\ge\frac1{36}N\mathfrak S(N).
\qquad\text{该小弧单侧界尚未证明。}

```

这里可以精确检查通常的绝对值方法损失多少。记 ρ_k=∫f²。由支撑长度 49/108、∫f=1/3 与 Cauchy 不等式，12/49≤ρ_k≤1/3。PNT 加 TV(f²)=2 给全圆能量 ρ_kNL+O(N)。同一主弧计算给 Nρ_kΣ_{q≤Q}μ²(q)/φ(q)+O(N)，而该和为 logQ+O(1)。

```math
\boxed{
\int_{\mathfrak m}|S_f(\alpha)|^2\,d\alpha
=
\rho_kN\bigl(\log N-16\log\log N\bigr)+O(N).
}

```

所以扣除这些真实主弧只移除了 NloglogN 量级的无符号能量；剩余仍为 NlogN。将有符号小弧积分换成负的 L² 范数不能得到上面的 N 级下界。

另须区分两种对角。Goldbach 卷积 S_f(α)² 中的字面对角是 Σ_n[Λ(n)f(n/N)]²e(2nα)，其全圆第 N 个系数只有 [Λ(N/2)f(1/2)]²=O(L²)。它在主弧上的积分绝对值≤meas(M)ΣΛ²f²≪Q³L，因此小弧字面对角为 O(L⁴⁹)=o(N)。它已经可忽略，不能靠删掉它来消除 Parseval 无符号范数中的 NlogN 对角。

## 10.10 每个对数平方区间中的好点有正比例

第九轮在 RH 下已证明：对 h=ceil(Klog²X)、K 为充分大的固定常数，Σ_{X<M≤X+2h,2|M}G_M^prime≥Xh/12。这里从始至终只计实际素数。用一次统一短区间的奇异级数二阶矩，可以把至少一个好点加强为正比例。

```math
\mathfrak S(2m)^2=(2C_2)^2\sum_{d\mid m}g(d),\qquad
g(p)=\frac{2p-3}{(p-2)^2}\quad(p>2),

```

g 非负且只支撑于奇平方自由数。令 b(p)=g(p)−2/p=(5p−8)/(p(p−2)²)，同样作非负平方自由乘性扩张。因 Σb(n)<∞，且 g≤(τ(n)/n)*b，得到 Σ_{d≤y}g(d)≪(1+logy)²；另一方面 Σg(d)/d 收敛。对区间中的倍数直接计数便得：

```math
\sum_{x<m\le x+H}\mathfrak S(2m)^2
\ll H+\log^2(2x+2H).

```

这个结论无条件，并且没有隐藏的 d(N) 因子。Goldston 1990 年论文式 (26) 已给出同一短区间二阶矩，证明 Corollary 2 时也使用筛上界与 Cauchy 推出正比例；本节是该经典机制对当前中央权重及 M/24 阈值的应用。

筛上界给 G_M^prime≤C_s M·S(M)。在 h≥log²X、h≤X/108 时，Σ S(M)²≤Dh，其中 D 为绝对常数。因此 Σ(G_M^prime)²≤C_s²(55/54)²D X²h。令 good 为 G_M^prime≥M/24 的偶数集合，扣去其补集的贡献后：

```math
\sum_{M\in{\rm good}}\mathcal G_M^{\rm prime}
\ge\frac{Xh}{12}-\frac{(X+2h)h}{24}
\ge\frac{53}{1296}Xh,
\qquad
\#\,{\rm good}\ge
\frac{(53/1320)^2}{C_s^2D}\,h.

```

```math
\boxed{
\mathrm{RH}\Longrightarrow
\exists C,c_0>0,\ \forall X\ \text{充分大},\quad
\#\left\{M\in(X,X+C\log^2X]\cap2\mathbb N:
\mathcal G_M^{\rm prime}\ge M/24\right\}
\ge c_0\log^2X.
}

```

这仍不选择任意指定的 M，也不声称每个该短区间中几乎所有偶数都达到阈值。若要得到后者，需要相对于正主项的中心化误差控制；仅增加若干无中心化高阶矩上界并不足够。

## 10.11 当前结果与仍需突破的单侧估计

| 项目 | 已完成内容 | 条件与边界 |
| --- | --- | --- |
| 单个有限实位移 2/2 积分 | G_N=P_N+R_N^fin+O(N/log²N) | GRH_N；高导子、高阶原始字符；高度 O(loglogN) |
| 非本原 Euler 因子处理 | 积分后均方比较误差 O(N/log²N) | 不作逐点删因子 |
| 完整反射算术模型 | N·S(N)κ_k；q=1 留数精确对应 P_N | 模型求值不等于实际 Ratios 误差已证 |
| 固定对数主弧 | I_M≥5N·S(N)/36 | 无条件、所有充分大偶数一致 |
| 完整奇异级数替换 | 固定 Q=log^B N 的统一 o(N·S(N)) 替换被 primorial 族否定 | 保留截断级数与相对尾界即可 |
| 幂次主弧的完整主项 | Q=N^{1/20} 时误差 O_ε(N^{19/20+ε}) | 需要所有 d≤Q 的 GRH；仍缺小弧单侧界 |
| 主弧外绝对能量 | ρ_kN(logN−16loglogN)+O(N) | 无条件；不能给出所需 N 级单侧界 |
| 短区间线性余量好点 | 每个 Clog²X 区间至少 c₀log²X 个 | RH；经典机制对当前权重的应用 |
| 指定偶数上的充分单侧界 | R_N^fin≥−P_N+N/48，或 E_N^minor≥−N·S(N)/9 | 尚未证明 |

新归约减少了 Ratios 输入的形式复杂度，并把非本原修正、有限高度和取实位移的误差具体化。它没有估计仍未知的奇偶有符号混合项。下一步可直接针对有限矩形的单个真实 Ratios 投影，或等价的反射 Fourier 系数，寻求保留符号的下界；不能用已证平方非负、主弧正性或邻近好点替代这一项。

主要来源：[Montgomery–Vaughan, Multiplicative Number Theory I, Chapter 12](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/16.0_pp_397_418_Explicit_formulae.pdf)，局部零点展开；[Chapter 13](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf)，GRH 字符及 AP 估计；[Multiplicative Number Theory II, Chapter 18](https://personal.science.psu.edu/rcv4/571s25/montgomery-vaughanII.pdf)，Siegel–Walfisz 与主弧方法；[Goldston–Hunts–Ngotiaoco, The Tail of the Singular Series for the Prime Pair and Goldbach Problems](https://arxiv.org/pdf/1409.2151)，截断奇异级数及其均方边界。

Ratios 来源：[Gou–Wang–Xu, Landau’s problems through ratios of L-functions](https://arxiv.org/html/2611.18825v1)，§§2.1–2.2、3.1–3.4。短区间来源：[Goldston, Linnik’s theorem on Goldbach numbers in short intervals](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F73ED944781B38B244B14ADD72AD7B24/S001708950000937Xa.pdf/linniks-theorem-on-goldbach-numbers-in-short-intervals.pdf)，Glasgow Math. J. 32 (1990), 285–297，式 (26) 与 Corollary 2 的证明；[Languasco–Perelli 1994](https://www.numdam.org/item/10.5802/aif.1399.pdf)，Selberg 积分的 RH 输入。归约、系数误差、有限矩形、Euler 修正和主弧统一性均已逐项推导与独立复核；完整 Ratios 猜想及强哥猜仍未证明。
