# 第二十三轮：小余因子排除与双长相关的定位

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮继续处理 §22 留下的实际正块 K_N。无条件排除 d≤exp(L/t³) 的全部贡献至 O(N·S/t³)，保持原来提取 g_N^prime 的 O(t⁻²) 精度；并用精确 Euler 卷积识别自然余因子尺度 v=δlog d，其系数仍与 h_N(δ) 完全一致。对负半区的实际 Möbius—素数和，短短卷积部分可用 BV 与一致 Möbius 抵消消去，未控项被写成两个长变量的有符号相关。模型显示 v=O(1) 能保留 1/t 级奇偶信号；实际充分单边界仍未证明。

## 23.1 参数与本轮排除的实际范围

沿用 L=log N、S=𝔖(N)、t=16log L、δ=t/L、F_δ、w_N、κ_N 与 r_N=κ_Nh_N(δ)/S。新增 B=log L。K_N(D) 指 §22.6 的 K_N 中仅取 2≤d≤D 的正块，不改变 c>N^(5/16)、互素条件或两个 Λ 权。

```math
\begin{aligned}
\mathcal K_N(D)
={}&\sum_{\substack{2\le d\le D\\(d,N)=1}}
\frac{F_\delta(d)}{\delta}
\sum_{\substack{c>N^{5/16}\\(c,N)=1\\N-dc\ge2}}
\Lambda(c)\Lambda(N-dc)w_N(N-dc)
\frac{1-c^{-\delta}}{\log(dc)},\\
D_N&=\exp(L/t^3)=N^{1/t^3}.
\end{aligned}
```

```math
\boxed{
\mathcal K_N(D)
\ll_{c_0}NS\frac{\log D}{L}
+\frac{L^2D\sqrt N}{t}
\qquad
(3\le D\le e^{c_0/\delta},\ c_0>0\ {\rm fixed}).
}
```

特别地，δlog D_N=t⁻²，故 K_N(D_N)≪N·S/t³。以下各节证明该估计，包括局部因子对 d 的依赖及素数幂预算；没有将 Λ(c) 删除后把所得单素数和当作双素数相关。

## 23.2 两线性式的局部因子

因 N 偶且 (d,N)=1，d 为奇数。对 P_{N,d}(x)=x(N−dx)，模素数 q 的根数为 ν_{N,d}(q)。当 q|N 时两根重合；当 q|d 时第二式是非零常数；其余素数有两个不同根。因此

```math
\begin{aligned}
\nu_{N,d}(q)&=
\begin{cases}
1,&q\mid Nd,\\
2,&q\nmid Nd,
\end{cases}\\
C(d)&=\prod_{q\mid d}\frac{q-1}{q-2},\\
\sigma_{N,d}
&=\prod_q\frac{1-\nu_{N,d}(q)/q}{(1-1/q)^2}
=S\,C(d).
\end{aligned}
```

这里 C(d) 只对允许的奇数 d 使用。例外素数必须包括 q|d，不能只看两线性式的行列式 N。上式只是精确局部因子，不是两素数渐近式。

## 23.3 对系数一致的有限 Selberg 上界

记 X=N/d、W_d(x)=w_N(N−dx)，则支持在 [8X/27,19X/27]，0≤W_d≤1，TV(W_d)≤4，∫W_d=κ_NX。有限 Selberg 筛的权及其绝对值界见 [Green–Tao 原论文 §7，Lemmas 7.7–7.8](https://arxiv.org/pdf/math/0405581)。以下把同余余项和奇异级数的一致性直接保留。

```math
\begin{aligned}
G_{N,d}(z)
&=\sum_{r\le z}\mu^2(r)
 \prod_{q\mid r}\frac{\nu_{N,d}(q)}{q-\nu_{N,d}(q)},\\
\lambda_1&=1,\qquad |\lambda_r|\le1,\qquad
\lambda_r=0\quad(r>z\ {\rm or}\ \mu^2(r)=0),\\
\sum_{r,s\le z}\lambda_r\lambda_s
\frac{\nu_{N,d}([r,s])}{[r,s]}
&=\frac1{G_{N,d}(z)}.
\end{aligned}
```

每个模根所在等差数列的有界变差求和，误差至多 TV(W_d)。故对平方自由 m，余项绝对值至多 4ν_{N,d}(m)。两个真素数都大于 z 时，Selberg 平方等于 1，于是

```math
\begin{aligned}
\sum_{\substack{c\ {\rm prime}\\N-dc\ {\rm prime}}}W_d(c)
&\le\frac{\kappa_NX}{G_{N,d}(z)}
+4\sum_{r,s\le z}\nu_{N,d}([r,s])\\
&\le\frac{\kappa_NX}{G_{N,d}(z)}
+4z^2(1+\log z)^2.
\end{aligned}
```

后一式使用 ν([r,s])≤2^{ω(r)+ω(s)} 与 Σ_{r≤z}2^{ω(r)}≤z(1+log z)。为使 G 的下界也对 N,d 一致，取 y=z^(1/16)，按有限乘积 ∏_{q≤y}(1+ν(q)/(q−ν(q))) 归一化成正概率。其 log r 均值为 Σ_{q≤y}ν(q)log q/q≤4log y=(log z)/4，Markov 不等式使 r≤z 的部分至少占一半。

```math
\begin{aligned}
G_{N,d}(z)
&\ge\frac12\prod_{q\le y}
 \left(1-\frac{\nu_{N,d}(q)}q\right)^{-1},\\
\prod_{q\le y}
 \left(1-\frac{\nu_{N,d}(q)}q\right)^{-1}
&\ge\frac{\log^2y}{2\sigma_{N,d}},\\
G_{N,d}(z)&\ge
\frac{\log^2z}{1024\,\sigma_{N,d}}.
\end{aligned}
```

第二行用 ∏_{q≤y}(1−1/q)⁻¹≥Σ_{n≤y}1/n≥log y，以及奇异级数尾乘积至少为 ∏_{q>y}(1−1/(q−1)²)>1/2。ramified 尾因子大于 1，只会增大该尾；这一步没有隐藏随 Nd 增长的常数。

```math
\boxed{
\sum_{\substack{c\ {\rm prime}\\N-dc\ {\rm prime}}}W_d(c)
\le
2^{14}\kappa_N\sigma_{N,d}\frac{X}{\log^2X}
+
4\sqrt X\left(1+\frac14\log X\right)^2
}
```

取 z=X^(1/4) 即得上式，对所有充分大的 X 一致成立。常数 2¹⁴ 刻意保守，仅用于把小余因子压入误差预算，不用于宣称主项常数已经达到所需单边界。乘上 log c·log(N−dc)≤Llog X，并吸收筛余项，得

```math
\sum_{\substack{c\ {\rm prime}\\N-dc\ {\rm prime}}}
\Lambda(c)\Lambda(N-dc)W_d(c)
\le
2^{15}\kappa_N\sigma_{N,d}\frac Nd
\frac L{\log(N/d)}.
```

若 c 或 N−dc 是指数至少为 2 的素数幂，固定 d 时分别有 O(√(N/d)) 与 O(√N) 个可能。每项连同原 K 权至多 O(L²/t)，故 2≤d≤D 的两类贡献合计 O(L²D√N/t)。

## 23.4 正 Euler 质量与无损排除小余因子

```math
\begin{aligned}
\mathfrak a_{N,\delta}(d)
&=\begin{cases}
F_\delta(d)C(d),&(d,N)=1,\\
0,&(d,N)>1,
\end{cases}\\
Q_{N,\delta}(D)
&=\sum_{d\le D}\frac{\mathfrak a_{N,\delta}(d)}d,
\qquad \mathfrak a_{N,\delta}(1)=1,\\
Q_{N,\delta}(D)-1
&\le
\prod_{\substack{3\le q\le D\\q\nmid N}}
\left(1+\frac{1-q^{-\delta}}{q-2}\right)-1\\
&\le \exp\bigl(\delta\log D+O(\delta)\bigr)-1
\ll_{c_0}\delta\log D
\quad(D\le e^{c_0/\delta}).
\end{aligned}
```

正系数允许直接以 Euler 乘积为上界；Σ_{q≤D,q>2}log q/(q−2)=log D+O(1)。将上一节的双素数筛界代入 K_N(D)，再用 log(dc)=L+O(1)，得到 §23.1 的一般估计。

```math
\begin{aligned}
\mathcal K_N(D)
&\ll
\frac{NS}{t}
\frac L{\log(N/D)}
\bigl(Q_{N,\delta}(D)-1\bigr)
+\frac{L^2D\sqrt N}{t},\\
\mathcal K_N(D_N)&\ll\frac{NS}{t^3},\\
\mathcal K_N^\sharp
&:=\mathcal K_N-\mathcal K_N(D_N)\ge0.
\end{aligned}
```

```math
\boxed{
g_N^{\rm prime}
=
r_N\left[\frac{11}{16}t+1-e^{-5t/16}\right]
-\frac{t\mathcal K_N^\sharp}{NS}
+O(t^{-2}).
}
```

原提取精度不变。K_N^♯ 的支持为 exp(L/t³)<d<(19/27)N^(11/16)，仍保留 c>N^(5/16) 和 Λ(c)Λ(N−dc)。因此 d≤exp(L/t³) 的贡献不足以承载 N·S/t 级的缺额；这一排除没有给剩余区间的充分上界。

## 23.5 余因子系数的精确 Dirichlet 分解

为识别何时小余因子的系数质量不再趋零，进一步评价 Q，而不仅使用 Euler 上界。对 Re s>1，逐素数因子给出

```math
\begin{aligned}
\mathcal D_{N,\delta}(s)
&:=\sum_{d\ge1}\frac{\mathfrak a_{N,\delta}(d)}{d^s}
=\frac{\zeta(s)}{\zeta(s+\delta)}R_{N,\delta}(s),\\
R_{N,\delta}(s)
&=
\prod_{p\mid N}\frac{1-p^{-s}}{1-p^{-s-\delta}}
\prod_{p\nmid N}
\left(
1+\frac{(1-p^{-\delta})p^{-s}}
{(p-2)(1-p^{-s-\delta})}
\right).
\end{aligned}
```

```math
\begin{aligned}
R_{N,\delta}(s)&=\sum_{k\ge1}\frac{u_{N,\delta}(k)}{k^s},\\
u_{N,\delta}(p^j)&=
\begin{cases}
-(1-p^{-\delta})p^{-(j-1)\delta},&p\mid N,\\
\dfrac{1-p^{-\delta}}{p-2}p^{-(j-1)\delta},&p\nmid N,
\end{cases}
\qquad j\ge1,\\
\mathfrak a_{N,\delta}&=F_\delta*u_{N,\delta}.
\end{aligned}
```

取 η=1/B，B=log L≥4，并取 N 足够大使 δB≤1；当前 δ=16B/L 自动满足。非 ramified 残差绝对可和；ramified 部分满足 Σ_{p|N}log p/p^(1−η)≪B：p≤L 用 Chebyshev 与部分求和，p>L 用 Σ_{p|N}log p≤L，得到至多 L^η=e。因此

```math
\begin{aligned}
\sum_{k\ge1}\frac{|u_{N,\delta}(k)|}{k^{1-\eta}}
&\le e^{C\delta B}=1+O(\delta B),\\
R_{N,\delta}(1)&=1+O(\delta B),\\
R'_{N,\delta}(1)&=O(\delta B^2).
\end{aligned}
```

导数界用 (log k)k⁻η≤1/(eη)。这一证明允许 N 含很大的素因子，不要求每个 p|N 都满足 δlog p 小。

## 23.6 谐和累加的常数项及与 h_N 的接合

基础核的计算只需经典 Mertens 衰减 M(x)≪xexp(−c√log x)，可核对 [Lee–Leong 原论文 Theorem 1.1](https://arxiv.org/pdf/2208.06141)。对 0≤δ≤1/2 一致地，双曲线法给出

```math
\begin{aligned}
Q_\delta^{(0)}(x)
&:=\sum_{n\le x}\frac{F_\delta(n)}n\\
&=
\frac{\log x+\gamma}{\zeta(1+\delta)}
-\frac{\zeta'(1+\delta)}{\zeta(1+\delta)^2}
+O(e^{-c\sqrt{\log x}}).
\end{aligned}
```

证明令 M_δ(y)=Σ_{a≤y}μ(a)/a^(1+δ)、y=√x，使用下面的精确双曲线分解。第一项中调和数的 O(a/x) 误差仅 O(x⁻¹/²)；后两项的 1/ζ(1+δ) 调和主部抵消。Mertens 的部分求和控制所有尾，避免直接对 a≤x 的调和余项取绝对值而留下过大的误差。

```math
\begin{aligned}
Q_\delta^{(0)}(x)
={}&
\sum_{a\le y}\frac{\mu(a)}{a^{1+\delta}}
 H_{\lfloor x/a\rfloor}
+\sum_{b\le y}\frac1b M_\delta(x/b)
-H_{\lfloor y\rfloor}M_\delta(y),\\
M_\delta(y)
&=\frac1{\zeta(1+\delta)}
+O\!\left(y^{-\delta}e^{-c\sqrt{\log y}}\right).
\end{aligned}
```

δ=0 按可去值理解：1/ζ(1)=0，而 −ζ′(1+δ)/ζ(1+δ)²→1。这正对应 F₀(1)=1、F₀(n)=0 对 n>1。

```math
\begin{aligned}
\alpha_{N,\delta}
&=\frac{R_{N,\delta}(1)}{\zeta(1+\delta)},\\
\beta_{N,\delta}
&=\frac{\gamma R_{N,\delta}(1)+R'_{N,\delta}(1)}
{\zeta(1+\delta)}
-\frac{R_{N,\delta}(1)\zeta'(1+\delta)}
{\zeta(1+\delta)^2},\\
Q_{N,\delta}(D)
&=\alpha_{N,\delta}\log D+\beta_{N,\delta}
+O(\mathcal E_N(D)),\\
\mathcal E_N(D)
&=e^{-c\sqrt{\log D}}
+(1+\delta\log D+\delta B)e^{-\log D/(4B)}.
\end{aligned}
```

卷积在 k=√D 处分开即可证明上式：前段用基础核，后段用 u 的绝对指数矩。常数项的 R′(1) 为正号，因为 −Σu(k)log k/k=R′(1)。更关键的是局部因子精确抵消为

```math
\boxed{
S\alpha_{N,\delta}
=
\prod_{p\nmid N}\left(1-\frac{p^{-\delta}}{p-1}\right)
=\delta h_N(\delta).
}
```

p|N 的局部因子相乘为 1；p∤N 的局部因子相乘为 1−p⁻δ/(p−1)。因此这里没有引入另一个未经校准的主系数。又因 ζ′/ζ(1+δ)=−1/δ+γ+O(δ)，常数项中的 γ 完全抵消，得到

```math
\begin{aligned}
\beta_{N,\delta}-\frac{\alpha_{N,\delta}}{\delta}
&=
\alpha_{N,\delta}
\left[
\gamma+\frac{R'_{N,\delta}(1)}{R_{N,\delta}(1)}
-\frac{\zeta'(1+\delta)}{\zeta(1+\delta)}
-\frac1\delta
\right]
=O(\delta^2B^2),\\
\boxed{
Q_{N,\delta}(D)
=\frac{h_N(\delta)}S(1+\delta\log D)
+O(\delta^2B^2+\mathcal E_N(D)).
}
\end{aligned}
```

最后一个方框中的等式对 D≥4 成立；D 太小时显式余项未必小。令 D=exp(v/δ)，固定 v>0，则 Q(D)=1+v+o(1)。排除 d=1 后必须减去精确的 1：

```math
\boxed{
Q_{N,\delta}(e^{v/\delta})-1
=
v\frac{h_N(\delta)}S
+\left(\frac{h_N(\delta)}S-1\right)
+O(\delta^2B^2+\mathcal E_N(e^{v/\delta})).
}
```

所以自然尺度是 v=δlog d，完整谐和测度的极限为原点单位原子加 dv。该结论评价的是系数质量；它既不等于 K_N(D) 的渐近式，也不提供实际双素数相关的正下界。

## 23.7 负半区的精确短长 Möbius 分解

返回 §22 的实际阶梯密度。固定 0<y<1/2，令 E=N^(1/2−y)、U=V=N^(y/4)，并定义 μ_{≤U}(n)=μ(n)1_{n≤U}、μ_{>U}=μ−μ_{≤U}。由 μ*1=δ₁ 得精确恒等式

```math
\boxed{
\mu=\mu_{\le U}+\mu_{\le V}
-\mu_{\le U}*1*\mu_{\le V}
+\mu_{>U}*1*\mu_{>V}.
}
```

在 p+ed=N、e<dN⁻²ʸ 及中央支撑内，有 e<E、d≫N^(1/2+y)>U,V，所以前两个短支撑项完全消失。记

```math
\begin{aligned}
S_N(y)
&=\sum_{\substack{p+ed=N\\p\ {\rm prime},\ (p,N)=1\\
e<dN^{-2y}}}w_N(p)\log p\,\mu(d),\\
I_N(y)
&=\sum_{\substack{e<E,\ a\le U,\ b\le V\\(eab,N)=1}}
\mu(a)\mu(b)
\sum_{\substack{p+eabc=N\\p\ {\rm prime},\ (p,N)=1\\
e<abcN^{-2y}}}w_N(p)\log p,\\
\beta_V(r)&=\sum_{\substack{b\mid r\\b>V}}\mu(b).
\end{aligned}
```

```math
\begin{aligned}
\mathcal B_{II,N}(y)
&=\sum_{\substack{e,a,r\ge1\\a>U,\ r>V\\
e<arN^{-2y}\\p=N-ear\ {\rm prime}\\(p,N)=1}}
w_N(p)\log p\,\mu(a)\beta_V(r),\\
S_N(y)&=-I_N(y)+\mathcal B_{II,N}(y),\\
\mathfrak h_N(-y)&=-\frac L{NS}S_N(y).
\end{aligned}
```

这里 1 表示恒等于 1 的算术函数，卷积均为 Dirichlet 卷积。没有增加 (a,r)=1，也没有将 μ(a)β_V(r) 改成 μ(ar)β_V(r)；重复素因子的贡献已经包含在精确恒等式中。

## 23.8 短短项的 BV 误差与主项都可消去

对固定 e，把几何截止写入素数变量：F_{e,y}(p)=w_N(p)1_{p<N−e²N²ʸ}。它只增加一个跳跃，总变差统一有界，且与 a,b 完全无关。模数 q=eab≤EUV=N^(1/2−y/2)，因此最大前缀 BV 给

```math
\begin{aligned}
J_{e,y}&=\int_{\mathbb R}F_{e,y}(v)\,dv,\\
I_N(y)
&=\sum_{\substack{e<E\\(e,N)=1}}J_{e,y}
\sum_{\substack{a\le U,\ b\le V\\(ab,N)=1}}
\frac{\mu(a)\mu(b)}{\varphi(eab)}
+\mathcal R_N(y),\\
\mathcal R_N(y)&\ll_{A,y}NL^{-A}.
\end{aligned}
```

这里可一直使用真素数 θ 版本；[Vaughan 的 BV 讲义，第 1–3 页](https://personal.science.psu.edu/rcv4/Bombieri.pdf)明确包含最大前缀并允许 θ 替换 ψ。相同模数的三元表示至多 τ₃(q) 次，不能直接把这个权忽略。它可由 Cauchy–Schwarz 和普通 BV 吸收：

```math
\begin{aligned}
\Delta(q)&=\max_{v\le N}\max_{(a,q)=1}
\left|\vartheta(v;q,a)-\frac v{\varphi(q)}\right|,\\
\sum_{q\le Q}\tau_3(q)\Delta(q)
&\le
\left(\sum_{q\le Q}\Delta(q)\right)^{1/2}
\left(\sum_{q\le Q}\tau_3(q)^2\Delta(q)\right)^{1/2},\\
\Delta(q)&\ll\frac{NL\tau(q)}q\quad(q\le\sqrt N),\\
\sum_{q\le Q}\tau_3(q)^2\Delta(q)&\ll NL^{19}.
\end{aligned}
```

最后一式用 τ₃²τ₂≤τ₁₈ 和相应调和和界。普通 BV 的任意对数节省吸收这个固定损耗；去除 p|N 的总误差至多 Σ_{p|N}log p·τ₄(N−p)≪N^{o(1)}L。

主项也有一致抵消。固定 (eb,N)=1，定义 f_{N,eb}(a)=μ(a)1_{(a,N)=1}φ(eb)/φ(eba)。它与 μ(a)/a 的卷积核 β_{N,eb} 满足

```math
\begin{aligned}
f_{N,eb}&=(\mu/\mathrm{id})*\beta_{N,eb},\\
\beta_{N,eb}(q^j)&=
\begin{cases}
q^{-j},&q\mid N,\\
0,&q\nmid N,\ q\mid eb,\\
-\dfrac1{q^j(q-1)},&q\nmid Neb,
\end{cases}\qquad j\ge1.
\end{aligned}
```

相对于 §22.8 的绝对 Euler 乘积，q|eb 只会删去正的局部因子。取 η≈1/√log U≤1/log L，绝对指数矩仍为 O(S)，统一于 e,b。与经典 Σ_{n≤x}μ(n)/n 的抵消卷积，得

```math
\begin{aligned}
\sum_{\substack{a\le U\\(a,N)=1}}
\frac{\mu(a)}{\varphi(eba)}
&\ll
\frac S{\varphi(eb)}
e^{-c\sqrt{\log U}},\\
\left|
\sum_{\substack{e<E\\(e,N)=1}}J_{e,y}
\sum_{\substack{a\le U,\ b\le V\\(ab,N)=1}}
\frac{\mu(a)\mu(b)}{\varphi(eab)}
\right|
&\ll NSL^2e^{-c_y\sqrt L}.
\end{aligned}
```

第二行使用 |J_{e,y}|≪N、φ(eb)≥φ(e)φ(b) 和 Σ_{n≤X}1/φ(n)≪log(2X)。故 I_N(y)≪_{A,y}N·S·L⁻ᴬ：这一项的主项和素数分布余项都已无条件消去。

## 23.9 未控负密度成为明确的双长相关

```math
\boxed{
\mathfrak h_N(-y)
=
-\frac L{NS}\mathcal B_{II,N}(y)
+O_{A,y}(L^{-A}),
\qquad 0<y<1/2\ {\rm fixed}.
}
```

这是一项实际算术归约，右侧保留共同 N 和真实素数 p=N−ear。两个长变量满足 a>N^(y/4)、r>N^(y/4)，系数精确为 μ(a)β_V(r)。本轮没有证明该 Type II 和小；一般的除数有界性也不会自动给出带符号抵消。

```math
\frac{L|I_N(y)|}{NS}
\ll
L^3e^{-c\sqrt{yL}}+O_A(L^{-A}).
```

保留参数可将结论推到 y≥C_A(log L)²/L，C_A 取足够大即可满足 Euler 指数矩与 BV 余量。宽度约 (log L)²/L 的中央薄层仍未受控，不能据此删掉其质量。

同一证明可用于 T_N(ε) 中 d>√mN^η₀ 的部分，η₀>0 固定：其权 log[d/(√mN⁻ε)]=(1/2)log(N−p)−log e+εL，在 p 变量中与 a,b 无关，总变差仅增为 O(L)。因此该远离中央的标量部分也等于相应双长和加 O_{A,η₀,ε}(N·S·L⁻ᴬ)，但没有覆盖 T_N 的全部范围。

## 23.10 模型在自然余因子尺度上的精确响应

本节只讨论 §22 的正因子模型。固定 0≤g≤2κ，W_g(t)=κ+(g−κ)e⁻ᵗ。标记一个素因子的对数份额 x 后，非空余因子的连续密度为 (1−e⁻ᵗˣ)W_{2κ−g}(t(1−x))dx。d=1 对应 x=1 的终止原子，质量 g(1−e⁻ᵗ)/t，须另行排除。

令 u=t(1−x)，条件 δlog d≤v 对应 0<u≤v。对 0<v<11t/16，c>N^(5/16) 自动满足。定义模型的小余因子块 K_g^cof(v,t)，则

```math
\boxed{
\begin{aligned}
K_g^{\rm cof}(v,t)
&=\frac1t\int_0^v
(1-e^{-t+u})[\kappa+(\kappa-g)e^{-u}]\,du\\
&=\frac1t\left[
\kappa v+(\kappa-g)(1-e^{-v})
-\kappa e^{-t}(e^v-1)-(\kappa-g)ve^{-t}
\right].
\end{aligned}
}
```

没有额外的 1−x 或 t 因子：对数标记消去标记因子核中的 1/x，余因子密度的 t 与总归一化的 1/t 相消。将连续积分扩到 v=t，再加回终止原子，精确恢复 W_g(t)，可作为归一化核对。

```math
\begin{aligned}
\lim_{t\to\infty}tK_g^{\rm cof}(v,t)
&=\kappa v+(\kappa-g)(1-e^{-v})
\quad(v>0\ {\rm fixed}),\\
\frac{\lim_{t\to\infty}tK_0^{\rm cof}(v,t)}{\kappa v}
&=1+\frac{1-e^{-v}}v\in(1,2).
\end{aligned}
```

参考系数质量为 κv，而 g=0 模型多出 κ(1−e⁻ᵛ)。因此这一观察量在固定 v 上保留 1/t 级奇偶信号；§22 的固定比例小标记对 g 的信号则只有 O(L⁻¹¹/log L)。粗筛上界本身仍容纳 g=0，不能据此认定实际剖面已被评价。

```math
\begin{aligned}
K_g^{\rm cof}(v,t)-K_\kappa^{\rm cof}(v,t)
&=\frac{\kappa-g}{t}(1-e^{-v}-ve^{-t}),\\
\left|\int_V^{v_{\max}}
\frac{\kappa-g}{t}(e^{-u}-e^{-t})\,du\right|
&\le\frac{|\kappa-g|}{t}e^{-V}
\quad(0\le V\le v_{\max}\le t).
\end{aligned}
```

精确含义是模型的差异密度与尚未累计的尾部集中在 u=δlog d=O(1)。已累计的差异趋向 (κ−g)/t，并不会随 v 指数消失。该模型定位还不是实际 K_N 的定位定理；要将其用于证明，仍须控制共同 N 的双素数相关。

## 23.11 外部分布定理的可用边界

[Lichtman 2023，Theorem 1.7](https://arxiv.org/pdf/2309.08522) 的大模数素数分布已允许 |a|<x^(1+ε)，因此不能把 a=N 本身当成普遍障碍；但该定理要求 triply well-factorable 权。原始 λ_q=μ(q)1_{q≤Q} 明确不具备这种性质：选择 Q₁=Q₂=Q₃=Q^(1/3)，任何三个分别支撑于 [1,Q^(1/3)] 的序列的卷积，在素数 Q^(1/3)<q≤Q 处都为零，而 λ_q=−1。仅仅出现三重卷积，不等于满足对每一种尺度分解都成立的因子分解条件。

[Huang–Li 原论文 Theorem 1 与公式 (22)](https://arxiv.org/pdf/2005.03811) 则直接展示了另一条有符号输入：在 EH(N^θL^(2A+8)) 与其 Möbius 扭曲假设 EH_μ(N^(1−θ)) 同时成立时，

```math
\sum_{n<N}\Lambda(n)\Lambda(N-n)
=
S\left[N-\sum_{n<N}\Lambda(n)\mu(N-n)\right]
+O_A(NL^{-A}).
```

EH_μ 控制 Λ(n)μ(N−n) 在等差数列中的分布误差，并不是普通 BV 的结论。此公式只在原文的分布假设下引用；本轮没有得到这些假设，也不把单独 e=1 的相关估计宣称为与 Goldbach 无条件等价。

## 23.12 本轮成果与下一项估计

| 对象 | 已完成 | 仍需输入 |
| --- | --- | --- |
| 小余因子正块 | 保留两个 Λ 权，K_N(d≤exp(L/t³))≪N·S/t³ | 余下正块的充分上界 |
| 余因子局部因子 | σ_{N,d}=S·C(d)，对 d 的例外素数完整 | 不是双素数渐近 |
| 正系数谐和质量 | Q(D)=h_N(δ)(1+δlog D)/S 加显式一致误差 | 不能代替 K_N(D) 的评价 |
| 固定负半区的短短项 | 主项及 BV 余项均有任意对数节省 | 双长 μ(a)β_V(r) 相关 |
| 中央收缩薄层 | 已明确未控宽度与适用边界 | 仍需质量或方向控制 |
| 模型自然余因子剖面 | u=δlog d 上保留 1/t 级奇偶信号 | 实际共同 N 剖面未证 |
| Ratios 充分单边界与强哥猜 | 尚未证明 | 不能由粗筛常数或模型响应替代 |

```math
\boxed{
\frac{\mathcal K_N^\sharp}{NS}
\le\frac{11}{16}r_N+\frac{r_N-1/12}{t}
\quad\Longrightarrow\quad
g_N^{\rm prime}\ge\frac1{12}-O(t^{-2}).
}
```

下一步应针对真实 K_N^♯ 的方向性上界，尤其检验 d=exp(v/δ) 这一能保留奇偶信号的余因子窗口；另一路则直接处理 §23.9 的双长相关及中央薄层。小余因子的粗筛预算、正系数 Euler 校准和短短 Möbius 项已完成，后续不能再用这些已闭合部分代替仍缺的单边相关估计。
