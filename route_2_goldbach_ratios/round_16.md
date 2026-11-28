# 第十六轮 平方因子删除、真实 Liouville 分块与负移位零谱

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮沿第十五轮留下的奇偶残余方向继续。新增内容包括：单位反射卷积的平方因子预算；负移位与真实 Liouville 权的复参数比较；奇数—奇数分块对 Goldbach 量的二次提取预算；真实 Liouville Euler 商及其带偏单均值；GRH_N 下负移位的重零留数公式与完整中心线积分的小量化。原交叉目标 2E₁₂−3E₁₁≤N·S(N)/12 尚未达到，负移位谱尾和逐 N 的正余量也仍未证明。

## 16.1 记号、范围与结论层级

沿用 L=log N、原紧支撑权重 f=f_{k_N}、w_N(n)=f(n/N)f(1−n/N)、κ=∫f(u)f(1−u)du 及 Goldbach 奇异级数 S(N)。以下 NS 简记 N·S(N)。单位求和号 Σᵘ 表示 n+m=N、(n,N)=1；因而 (n,m)=1，且 n,m 在 [N/4,3N/4] 内。B_z(1)=0，B_0(n)=Λ(n)。本轮算术部分不使用 GRH；负移位非平凡零点全部位于指定直线、中心线左移与零谱分组公式使用 GRH_N。

```math
B_z(n)=\frac{n^{z/2}}{z}\prod_{p\mid n}(1-p^{-z}),\qquad
V_N^u(\eta,\xi)=\sum\nolimits^u w_N(n)B_\eta(n)B_\xi(m),\qquad
G_N^u=V_N^u(0,0).
```

## 16.2 新的平方因子预算

```math
W_{\mathrm{sq}}^u(t/L):=
\sum\nolimits^u w_N(n)\,
\mathbf 1_{\{\exists p:\ p^2\mid nm\}}\,
B_{t/L}(n)B_{t/L}(m)
\ll \frac{t e^t}{L}\,NS
\qquad(t\ge1).
```

隐常数和起始 N 阈值均与 t 无关。结合前轮单位上界，也可写 W_sqᵘ(t/L)≪eᵗNS·min(t/L,1)。固定 t 时它是 o(NS)；不将这一小量结论误写成对任意无界 t 一致。

证明使用 [Henriot 2014 勘误的 New Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)，包括更正后的局部密度 ρ̆。[原论文](https://arxiv.org/pdf/1102.1643) 给出函数类 M_k 与多项式范数的定义。以下局部计算和平方因子节省是该定理在本轮权重下的推导。

置 η=t/L、r_p=1−p^{−η}、R_η(v)=∏_{p∣v}r_p，取 P=L⁴。先标记 p≤P、p²∣n；单位条件保证 p∤N，特别地 p≥3。令 n=p²a，必须精确使用下式，避免在 p∣a 时重复计入 r_p。

```math
R_\eta(p^2a)=r_pR_\eta^{(p)}(a),\qquad
R_\eta^{(p)}(a)=\prod_{\substack{q\mid a\\q\ne p}}r_q.
```

```math
Q_1(X)=X,\qquad Q_2(X)=N-p^2X,\qquad
F_p(u,v)=R_\eta^{(p)}(u)R_\eta(v)\mathbf1_{(uv,N)=1}.
```

两条线性式均本原。F_p 非负、≤1，且对互素向量乘法，因此属于 M₂(1,1,ε)，常数对 N、p、η 一致。用两个区间 (N/(4p²),N/(2p²)] 与 (N/(2p²),3N/(4p²)] 覆盖支持；各区间 x≈y≈N/p²，y≤x，且 ∥X(N−p²X)∥=N+p²≤2N。取 α=δ=1/2、ε=1/1600<1/800，由 p≤L⁴ 得 x≥N/(4L⁸)≫∥Q∥^{1/2}，满足统一性阈值。

| 局部素数 q | ρ_Q(q) | 算术 Euler 因子 | q>2 时乘筛因子后的完整因子 |
| --- | --- | --- | --- |
| q∤Np | 2 | 1+2r_q/q | (1−2/q)(1+2r_q/q) |
| q∣N | 1 | 1 | 1−1/q |
| q=p | 1 | 1+1/p | 1−1/p² |

非退化根的正赋值 ν≥1 在更正密度中的质量为 (q−1)/q^{ν+1}，其和为 1/q。标记 p 的 Q₂ 无根，Q₁ 的局部权已移除，所以该行是 1+1/p。q=2 不在 g<q 的筛乘积内，由 2∣N 单独吸收入绝对常数。标记素数相对于原单位局部因子的代价一致有界：

```math
\frac{1-p^{-2}}{(1-2/p)(1+2r_p/p)}\le\frac83\qquad(p\ge3).
```

```math
\prod_{2<q\le x}(1-2/q)
\prod_{\substack{2<q\le x\\q\mid N}}\frac{1-1/q}{1-2/q}
\ll\frac{\mathfrak S(N)}{\log^2x},
\qquad
\prod_{q\le x}(1+2r_q/q)\ll(1+\eta\log x)^2.
```

第二个乘积界由在 q=e^{1/η} 处分段、1−q^{−η}≤ηlog q 和素数倒数和的 Mertens 估计得到；对 η>0 一致。故固定标记素数的贡献满足：

```math
\begin{aligned}
T_p&\le e^t\eta^{-2}r_p\sum_{a\in I_p}F_p(a,N-p^2a)\\
&\ll e^t\eta^{-2}r_p\,\frac{N}{p^2}\frac{\mathfrak S(N)}{L^2}(1+t)^2
\ll e^tNS\,\frac{r_p}{p^2}.
\end{aligned}
```

```math
\sum_p\frac{r_p}{p^2}
\le \eta\sum_p\frac{\log p}{p^2}\ll\eta.
```

对 p>P，仅用 B_η(n)B_η(m)≤eᵗL²/t² 和平方倍数计数即可。标记在 m 上的贡献相同。

```math
\#\{n\le N:\exists p>P,\ p^2\mid n\}\ll N/P,\qquad
W_{\mathrm{large}}\ll \frac{e^tNL^2}{t^2P}
=\frac{e^tN}{t^2L^2}.
```

这补齐了平方因子定理；大素数尾无需额外的素数定理精度。

## 16.3 负移位与真实 Liouville 权：包括复参数的比较

写 λ(n)=(-1)^{Ω(n)}，ω(n) 计不同素因子个数，rad(n)=∏_{p∣n}p。对 n≥2、任意复数 z，以下身份先在 z≠0 由有限乘积得到，再由解析延拓包含 z=0：

```math
B_{-z}(n)=(-1)^{\omega(n)-1}
\left(\frac{\operatorname{rad}(n)}n\right)^zB_z(n).
```

```math
n\ \text{平方自由}\quad\Longrightarrow\quad B_{-z}(n)=-\lambda(n)B_z(n).
```

前面的负号不可遗漏。实 z≥0 时 |B_{−z}(n)|≤B_z(n)。更一般地，B_z 的非负 Taylor 系数给出复参数包络：

```math
|B_{\pm z}(n)|\le B_{|z|}(n)\le B_{\beta}(n),
\qquad |z|L\le A,\quad \beta=\max(1,A)/L.
```

平方自由 nm 上逐项相等；其余项的差模至多 2B_β(n)B_β(m)。因此对 a,b∈{0,1}，统一于整个复双圆盘 |η|L,|ξ|L≤A，有：

```math
V_N^u((-1)^a\eta,(-1)^b\xi)
=(-1)^{a+b}\sum\nolimits^u
w_N(n)\lambda(n)^a\lambda(m)^bB_\eta(n)B_\xi(m)
+O_A(NS/L).
```

a=b=0 时是精确等式。结合第十五轮全部非单位层预算，完整原始核 V_N 的同一比较误差为 O_A(NS·log L/L)。这一步对有符号或复参数仍成立，因为逐项绝对值由相应正参数包络控制；没有使用核的半正定性。

## 16.4 非负奇偶分块与二次 Goldbach 提取

```math
O_z(n)=\frac{B_z(n)+B_{-z}(n)}2,\qquad
E_z(n)=\frac{B_z(n)-B_{-z}(n)}2.
```

实 z≥0 时 O_z、E_z 均非负，O_z 提取 B_z 的偶次 Taylor 系数，E_z 提取奇次系数。在平方自由整数上，O 对应 Ω 奇数即 λ=−1，E 对应 Ω 偶数即 λ=+1；名称的 Ω 奇偶与 Taylor 幂次奇偶相反。

```math
\mathcal P_N^u(\eta,\xi)
=\sum\nolimits^u w_N(n)
\begin{pmatrix}
O_\eta(n)O_\xi(m)&O_\eta(n)E_\xi(m)\\
E_\eta(n)O_\xi(m)&E_\eta(n)E_\xi(m)
\end{pmatrix}.
```

定义 V_{εδ}=V_Nᵘ(εη,δξ)，ε,δ∈{+1,−1}。精确换基为：

```math
\mathcal P_N^u=\frac14
\begin{pmatrix}
V_{++}+V_{+-}+V_{-+}+V_{--}&
V_{++}-V_{+-}+V_{-+}-V_{--}\\
V_{++}+V_{+-}-V_{-+}-V_{--}&
V_{++}-V_{+-}-V_{-+}+V_{--}
\end{pmatrix}.
```

令真实 Liouville 分块 L_Nᵘ 按行列顺序 (−1,+1) 排列，每格插入对应的 λ 指示函数并保留 B_ηB_ξ 权。则逐格 P_Nᵘ=L_Nᵘ+O_A(NS/L)。实非负参数时两矩阵逐元素非负；这不等于矩阵半正定。复双圆盘内比较仍成立，逐元素非负性不再适用。端点 O_0=Λ、E_0=0 精确保留。

本轮进一步定义真正的奇数—奇数算术块：

```math
P_{\lambda,N}(t)=
\sum\nolimits^u w_N(n)\,
\mathbf1_{\lambda(n)=-1}\mathbf1_{\lambda(m)=-1}\,
B_{t/L}(n)B_{t/L}(m).
```

解析对应块 P_{OO,N}(t)=Σᵘw O_{t/L}(n)O_{t/L}(m) 只有非负偶次 Taylor 系数。由第十五轮 V_Nᵘ(1/L,1/L)≪NS，得到一致于 0≤t≤1 的二次误差预算：

```math
\begin{aligned}
P_{OO,N}(t)&=G_N^u+\sum_{j\ge1}b_jt^{2j},\qquad b_j\ge0,\\
0\le P_{OO,N}(t)-G_N^u
&\le t^2\bigl(P_{OO,N}(1)-G_N^u\bigr)
\ll t^2NS,\\
P_{\lambda,N}(t)&=P_{OO,N}(t)+O(NS/L).
\end{aligned}
```

```math
\boxed{\ |P_{\lambda,N}(t)-G_N^{\mathrm{prime}}|
\le C_{\mathrm{ext}}t^2NS+C_{\mathrm{sq}}\frac{NS}{L}
+O(\sqrt N\,L^2)\ },\qquad 0\le t\le1.
```

两个常数为固定绝对常数，尚未数值提取。严格非负增量属于 P_OO−Gᵘ；替换成真实 Liouville 块后保留平方因子误差。这里尚未证明 P_λ 的正下界；但若在某个固定 t 上取得 P_λ≥(C_ext t²+ε)NS、ε>0，便可推出充分大偶数上的正素数对余量。

## 16.5 保留真实 Euler 因子的 Liouville 商

下式对任意 Dirichlet 字符 ψ 成立；ψ² 表示原模数下逐点平方，须保留原来被删去的 ramified Euler 因子，不能无修正地换成诱导它的原始字符。

```math
1+z\sum_{n\ge2}\lambda(n)\psi(n)B_z(n)n^{-s}
=
\frac{L(s+z/2,\psi)}{L(s-z/2,\psi)}
\frac{L(2s-z,\psi^2)}{L(2s+z,\psi^2)},
\qquad \Re s>1+\frac{|\Re z|}{2}.
```

逐素数核查：令 x=ψ(p)p^{−s+z/2}、c=p^{−z}，局部因子为 1+(1−c)Σ_{j≥1}(−x)^j=(1+cx)/(1+x)。利用 1+x=(1−x²)/(1−x)，即得上述两个 L 商。第二个商保留了平方素数层的真实修正。

```math
\lambda(n)B_z(n)
=\frac{n^{z/2}}z\sum_{d\mid n}\mu^2(d)d^{-z}\lambda(n/d)
-\frac{\mathbf1_{n=1}}z.
```

这条除子身份在 z≠0 时全局成立，z=0 取可去极限。若只写 n≥2，可省最后的 n=1 校正；在整个 Dirichlet 级数中不可丢掉它。

## 16.6 无条件单均值：自然权下的 Liouville 偏置

置 z=t/L、0≤t≤A，并在 z=0 取下列函数的可去值 1：

```math
r_+(z)=\frac1{z\zeta(1+z)},\qquad
r_-(z)=-\frac1{z\zeta(1-z)},\qquad
D(z)=\frac{\zeta(2-2z)}{\zeta(2)}.
```

```math
\begin{aligned}
\sum_n f(n/N)B_z(n)
&=r_+(z)N^{1+z/2}\Phi(1+z/2)+O_A(NL^{-30}),\\
\sum_n f(n/N)B_{-z}(n)
&=r_-(z)N^{1-z/2}\Phi(1-z/2)+O_A(NL^{-30}),\\
\sum_n f(n/N)\lambda(n)B_z(n)
&=-D(z)r_-(z)N^{1-z/2}\Phi(1-z/2)+O_A(NL^{-30}).
\end{aligned}
```

这些是无条件公式。三个主极点分别为 1+z/2、1−z/2、1−z/2；第三式中 ζ(2−2z)/ζ(2) 必须保留。仅使用有限高度 T=2k_N/c₀≈log L 上的经典 ζ 零点自由区，将初始线 c=1+z/2+1/L 移至 σ₀=1−d/(4log(T+3))，d>0 固定且充分小。两个倍频 ζ 因子在该矩形内仍处于绝对收敛区；其额外极点在矩形左侧。

外部输入可核对 [Mossinghoff–Trudgian–Yang 的经典零点自由区](https://link.springer.com/article/10.1007/s40993-023-00498-y) 和 [Leong 的对数导数、倒数界](https://arxiv.org/html/2405.04869v5)。此处仅需比文献显式常数弱得多的 T 的固定幂界；没有使用 RH，也没有把任意非平凡零点放到临界线上。

余项审计：初始线三个绝对 Dirichlet 级数均由 ΣB_z(n)n^{−c}=O_A(L) 控制。令 h(v)=vζ(1+v)，则正商为 (1+t)h(1/L)/h((1+t)/L)，与 1 的差为 O_A(t)，故 t→0 时除以 z 仍一致。边界上的 (Q(s,z)−1)/z 用 ∫₀¹∂_zQ(s,uz)du 表示，避免制造 1/t 发散。

```math
E_N\ll_A N\left[
L\frac{2^{-k_N}}{k_N}
+(T+3)^C2^{-k_N}
+(T+3)^C\exp\!\left(-\frac{dL}{4\log(T+3)}\right)
\right]\ll_A NL^{-30},\qquad
2^{-k_N}\le L^{-48\log2}.
```

由 Φ(1)=1/3、Φ(1±z/2)=1/3+O_A(1/L)、r_±=1+O_A(1/L)、D=1+O_A(1/L)，得到：

```math
\begin{aligned}
\sum_n f(n/N)B_{t/L}(n)&=\frac N3e^{t/2}+O_A(N/L),\\
\sum_n f(n/N)B_{-t/L}(n)&=\frac N3e^{-t/2}+O_A(N/L),\\
\sum_n f(n/N)\lambda(n)B_{t/L}(n)&=-\frac N3e^{-t/2}+O_A(N/L).
\end{aligned}
```

```math
\frac{\sum_n f(n/N)\lambda(n)B_{t/L}(n)}
{\sum_n f(n/N)B_{t/L}(n)}
=-e^{-t}+O_A(L^{-1}).
```

因此自然 B 权下的 Liouville 单均值并非零。解析 O/E 权及真实指示权 ((1−λ)/2)B、((1+λ)/2)B 的单均值分别为 (N/3)cosh(t/2)+O_A(N/L) 与 (N/3)sinh(t/2)+O_A(N/L)。单变量均值没有评价额外乘上 B_{t/L}(N−n) 后的边际，更不能据此把二点期望因子化。

## 16.7 现有 Chowla 输入与条件奇偶模型的正确边界

[Tao 的对数平均二点 Chowla 定理，Theorem 1.2](https://arxiv.org/pdf/1509.05422) 针对固定正斜率仿射式，窗口的乘法宽度须趋于无穷。本题是移动截距的反射 N−n、固定比例中央窗口，以及随 N 变化、在素数处大小约为 L 的 B 权。即使把底层乘法因子正规化为有界函数，恢复二点 B 权也会带回 L² 的精度成本。该定理不能直接给出本题每个指定 N 上所需的单边界；这不是对所有未来 Liouville 方法的不可能性断言。

第十五轮曾明确列出一个尚未证明的联合输入：除 (k,l)=(1,1) 外，所有固定广义 Γ_k–Γ_l 联合相关具有指定主项。只有在这整套输入下，令 g_N=G_Nᵘ/(NS)，才有以下生成式。复参数正系数包络使此前固定正参数式延伸到固定复双圆盘，而不是用形式代入冒充解析延拓。

```math
\frac{V_N^u(t/L,s/L)}{NS}
=\kappa e^{(t+s)/2}+(g_N-\kappa)e^{-(t+s)/2}+o_A(1).
```

在同一额外联合输入下，真实 Liouville 分块因此具有下列具体含义；这里 C_t=cosh(t/2)、S_t=sinh(t/2)，不是奇异级数：

```math
\frac{\mathcal L_N^u(t/L,s/L)}{NS}
=
\begin{pmatrix}
g_N C_tC_s&(2\kappa-g_N)C_tS_s\\
(2\kappa-g_N)S_tC_s&g_N S_tS_s
\end{pmatrix}
+o(1).
```

于是之前的自由标量 g_N 确实控制同奇偶块。逐元素非负仅给 g_N≥−o(1)、g_N≤2κ+o(1)，没有强制 g_N 远离零。g_N=0 的形式模型仍可把全部质量放在异奇偶块；本轮没有将这套条件模型误标为真实相关已证渐近。

## 16.8 负移位移线：非平凡零点成为右侧极点

本节及后续谱部分假定 GRH_N。取 η=t/L>0、a=η/2≤1/8，ψ 为导子 q∣N 的原始字符，q=1 时 L=ζ。定义线性和与未正规化比值：

```math
A_{-\eta,\psi}=\sum_{n\ge2}\psi(n)B_{-\eta}(n)f(n/N),\qquad
Q_{-\eta,\psi}(s)=\frac{L(s+a,\psi)}{L(s-a,\psi)}.
```

```math
A_{-\eta,\psi}
=-\frac1{2\pi i\eta}\int_{(c)}Q_{-\eta,\psi}(s)N^s\Phi(s)\,ds,
\qquad c=1+a+1/L.
```

常数项在完整 Mellin 积分中为 f(1/N)=0；有限边和有限中心段上的常数不能分别擅自删除。负移位分母的非平凡零点产生 s=ρ+a=1/2+a+iγ 处的极点，全部位于中央线右侧。因此正移位的“主极点加中央积分”公式不能直接照搬。

设 ρ 是 m_ρ 重零，h_ρ(w)=L(ρ+w,ψ)/w^{m_ρ}，h_ρ(0)≠0。每个不同零点位置仅求和一次，其重数进入以下高阶留数：

```math
R_\rho(\eta)=\frac1{(m_\rho-1)!}
\left[
\frac{d^{m_\rho-1}}{dw^{m_\rho-1}}
\left(
\frac{L(\rho+\eta+w,\psi)
N^{\rho+a+w}\Phi(\rho+a+w)}{h_\rho(w)}
\right)\right]_{w=0}.
```

GRH_N 与 0<η<1/2 保证 L(ρ+η,ψ)≠0，因此极点阶数确为 m_ρ。只有简单零点时，才可写 R_ρ=L(ρ+η,ψ)N^{ρ+a}Φ(ρ+a)/L′(ρ,ψ)。不能在一般公式中假定简单零点，也没有取得 1/L′(ρ) 的一致界。

```math
\mathcal Z_{\psi,H}=-\frac1\eta
\sum_{\substack{\rho\ {\rm distinct}\\|\Im\rho|<H}}R_\rho(\eta),\qquad
\mathcal C_{\psi,H}=-\frac1{2\pi i\eta}
\int_{1/2-iH}^{1/2+iH}Q_{-\eta,\psi}(s)N^s\Phi(s)\,ds.
```

为明确横边符号，写 F_ψ(s)=Q_{−η,ψ}(s)N^sΦ(s)，并定义：

```math
\begin{aligned}
\mathcal H_\psi(H)&=\frac1{2\pi i}
\left(\int_{1/2+iH}^{c+iH}F_\psi(s)\,ds
-\int_{1/2-iH}^{c-iH}F_\psi(s)\,ds\right),\\
\mathcal T_{c,\psi}(H)&=\frac1{2\pi i}
\left(\int_{c-i\infty}^{c-iH}
+\int_{c+iH}^{c+i\infty}\right)F_\psi(s)\,ds.
\end{aligned}
```

任意避开零点纵坐标的 H 都给出精确有限矩形身份：

```math
\boxed{\ A_{-\eta,\psi}
=P_{\eta,\psi}+\mathcal Z_{\psi,H}+\mathcal C_{\psi,H}
-\frac{\mathcal H_\psi(H)+\mathcal T_{c,\psi}(H)}{\eta}\ },
\qquad
P_{\eta,\psi}=-\mathbf1_{q=1}
\frac{N^{1-a}\Phi(1-a)}{\eta\zeta(1-\eta)}.
```

q=1 的主项来自分子在 s=1−a 的极点，为正。分母在 s=1+a 的极点产生零点，不产生留数。固定 N 和固定零点让 η→0 时，R_ρ(η)=ηm_ρN^ρΦ(ρ)+O_{N,ρ}(η²)，因此 −R_ρ/η 回到前轮的 −m_ρN^ρΦ(ρ)；这个检查不提供整个零点族的一致线性化。

## 16.9 双 Beta 展开使完整中央积分降至 O_A(1)

定义 C_{ψ,∞} 为上一节中央积分在整条 Re s=1/2 上的绝对收敛积分。写 ψ(−1)=(-1)^e，e∈{0,1}。函数方程中的 root number 在商中完全相消，得到：

```math
Q_{-\eta,\psi}(s)
=\left(\frac q\pi\right)^{-\eta}R_e(s)
Q_{+\eta,\bar\psi}(1-s),\qquad
R_e(s)=
\frac{\Gamma((1-s-a+e)/2)\Gamma((s-a+e)/2)}
{\Gamma((s+a+e)/2)\Gamma((1-s+a+e)/2)}.
```

这里函数方程前因子为 (q/π)^{−η}，不是 (q/π)^{−a}。与之相区别，中央线上的精确模长是：

```math
|Q_{-\eta,\psi}(1/2+iv)|
=\left(\frac q\pi\right)^{-a}
\left|\frac{\Gamma((1/2-a+e+iv)/2)}
{\Gamma((1/2+a+e+iv)/2)}\right|
\ll q^{-a}(1+|v|)^{-a}.
```

绝对值积分只给较大的 √N 量级界。更强估计来自先计算 Gamma 商的 Mellin 核：

```math
K_e(X)=\frac1{2\pi i}\int_{(1/2)}R_e(s)X^s\Phi(s)\,ds.
```

在 a−e<Re s<1−a+e 内，对两个 Gamma 比分别使用 Beta 积分，再作 Mellin 反演，得到：

```math
\begin{aligned}
K_e(X)=\frac1{\Gamma(a)^2}\int_0^1\!\!\int_0^1&
r^{(1-a+e)/2-1}v^{(e-a)/2-1}
(1-r)^{a-1}(1-v)^{a-1}\\
&\times f\!\left(\frac{\sqrt{r/v}}{X}\right)\,dr\,dv.
\end{aligned}
```

√(r/v) 无上界，因此核并非紧支撑，不能将它判为零。令 v=r/(X²u²)，当 X>27/8 时可绝对展开为：

```math
\begin{aligned}
K_e(X)&=c_e(a)X^{a-e}
\sum_{j\ge0}d_{e,j}(a)X^{-2j}\Phi(a-e-2j),\\
c_e(a)&=\frac{2\Gamma(e+1/2-a)}{\Gamma(a)\Gamma(e+1/2)},\\
d_{e,j}(a)&=\frac{(1-a)_j(e+1/2-a)_j}{(e+1/2)_j\,j!}.
\end{aligned}
```

此处 (x)_j 为升阶乘。对 0<a≤1/8，0<d_{e,j}≤1、c_e(a)≈a；支持下界保证级数按 (8X/27)^{−2j} 几何衰减。第 j 项也正是 R_e 在 s=a−e−2j 的留数贡献。因此：

```math
K_1(X)\ll aX^{a-1},\qquad
K_0(X)-c_0(a)X^a\Phi(a)\ll aX^{a-2}.
```

将中央线左移至 Re s=−1/2。奇字符不跨平凡极点；偶非主字符跨 s=a；ζ 在 s=0 非零，所以其原商在 s=a 解析。此差别可核对 [DLMF 的 Dirichlet L 函数零点](https://dlmf.nist.gov/25.15) 和 [ζ 平凡零点](https://dlmf.nist.gov/25.10)。在左线上正商具有绝对收敛展开，n=1 项必须保留：

```math
Q_{+\eta,\bar\psi}(1-s)
=1+\eta\sum_{n\ge2}\bar\psi(n)B_\eta(n)n^{s-1}.
```

奇字符用 K₁；偶字符用扣除 j=0 后的核，再补回真正存在的 s=a 留数。由此得到全部平凡零点的绝对收敛展开：

```math
\mathcal C_{\psi,\infty}
=-\left(\frac q\pi\right)^{-\eta}\frac{c_e(a)}{\eta}
\sum_{j\ge0}d_{e,j}(a)
N^{a-e-2j}\Phi(a-e-2j)
Q_{+\eta,\bar\psi}(1+e-a+2j).
```

偶字符 j=0 项按解析延拓理解。q=1 时 Q_{+η,1}(1−a)=ζ(1−η)/ζ(1)=0，这里的 0 指 1/ζ 在 1 的零点，恰好消除虚假的 s=a 留数。奇字符全部项与偶字符 j≥1 项都处于固定绝对收敛半平面。

```math
\mathcal C_{\psi,\infty}=
\begin{cases}
O_A(q^{-\eta}N^{a-1}),&e=1,\\[1mm]
-\dfrac{N^a\Phi(a)L(\eta,\psi)}{\eta L'(0,\psi)}
+O_A(q^{-\eta}N^{a-2}),&e=0,\ q>1,\\[3mm]
O_A(N^{a-2}),&q=1.
\end{cases}
```

偶非主首项也可统一控制，无需非平凡零点导数信息。函数方程给出精确身份：

```math
\frac{L(\eta,\psi)}{L'(0,\psi)}
=\left(\frac q\pi\right)^{-\eta}c_0(a)
\frac{L(1-\eta,\bar\psi)}{L(1,\bar\psi)}.
```

对非主字符，完成函数 Ξ_ψ(s)=(q/π)^{(s+e)/2}Γ((s+e)/2)L(s,ψ) 的规范 Hadamard 乘积指数因子实部为零。GRH_N 下，由逐零点距离比较，其模沿实轴 σ>1/2 非减。该乘积结构见 [Lagarias §5](https://arxiv.org/html/math/0601653v2)；本轮只用模比较，不使用其变形函数零点简单性结论。于是：

```math
\left|\frac{L(1-\eta,\bar\psi)}{L(1,\bar\psi)}\right|
\le\left(\frac q\pi\right)^a
\frac{\Gamma(1/2)}{\Gamma(1/2-a)},\qquad
\left|\frac{N^a\Phi(a)L(\eta,\psi)}{\eta L'(0,\psi)}\right|
\le\frac{N^a|\Phi(a)|(q/\pi)^{-a}}{\Gamma(1+a)}.
```

由 Φ(a)≤(27/8)∫f=9/8、N^a=e^{t/2}，最终得到本轮新的统一中央界：

```math
\boxed{\ \sup_{\substack{q\mid N,\ \psi\ \mathrm{primitive}\\0<t\le A}}
|\mathcal C_{\psi,\infty}|\ll_A1\ }\qquad(\mathrm{GRH}_N).
```

左移横边的合法性同样来自完成函数模比较：Re s≤1/2 时 |Ξ_ψ(s+a)/Ξ_ψ(s−a)|≤1，因此固定左条带上的高横边满足 |Q_{−η,ψ}(s)|≪(q|Im s|)^{−a}；ζ 改用 ξ 仅多一个有界有理因子。已有 k_N 阶 Mellin 衰减足以令横边消失，不另假设 f_N 具有未证明的任意阶光滑性。

## 16.10 良好高度与非平凡留数的分组极限

仍用上述规范乘积，写 s=1/2+b+iv。非主字符有精确模比公式；ζ 使用 ξ 后再保留显式有理因子：

```math
\log\left|\frac{\Xi_\psi(s+a)}{\Xi_\psi(s-a)}\right|
=\frac12\sum_\rho m_\rho
\log\frac{(b+a)^2+(v-\gamma)^2}{(b-a)^2+(v-\gamma)^2}.
```

在右横段 b≥0，近零项由 log(1+2a/|v−γ|) 控制，远零项由 O(a/(v−γ)²) 控制。按重数的单位窗零点数为 O(log(q(U+3)))；可由 [Bennett–Martin–O’Bryant–Rechnitzer 的零点计数](https://arxiv.org/pdf/2005.02989) 直接推出。将上下两条边同时在 H∈[U,U+1] 平均，并用 ∫₀^{O(1)}log(1+2a/u)du≪a log(e/a)，可选到避开全部相关零点纵坐标的 H_ψ，使：

```math
\sup_{\substack{1/2\le\sigma\le c\\\epsilon=\pm1}}
|Q_{-\eta,\psi}(\sigma+i\epsilon H_\psi)|
\ll \bigl(q(U+3)\bigr)^{C a\log(e/a)},
\qquad H_\psi\in[U,U+1].
```

固定 N,q,η，取 U_j→∞ 并逐次选择这些高度。因为 k_N+1>C a log(e/a) 对有界 t 和充分大 N 自动满足，Mellin 衰减使右线尾与横边趋零，中央段趋向完整中央积分。因此以下极限严格存在：

```math
\mathcal Z_{\psi,\infty}
=\lim_{j\to\infty}\mathcal Z_{\psi,H_{\psi,j}},\qquad
\boxed{\ A_{-\eta,\psi}
=P_{\eta,\psi}+\mathcal Z_{\psi,\infty}+\mathcal C_{\psi,\infty}\ }.
```

这是一种良好高度分组极限；没有声称非平凡留数逐项绝对收敛。任何使横边趋零的良好高度序列给出同一个极限。固定 N 的字符族有限，可以逐字符取极限后进行有限聚合，不需要把不同高度冒充共同矩形。

完整中央界不等于有限中央段也为 O_A(1)。令 K₀=k_N/c₀、T=2K₀，H≥T 时仍须保留：

```math
|\mathcal C_{\psi,H}-\mathcal C_{\psi,\infty}|
\ll \frac{\sqrt N}{\eta}q^{-a}H^{-a}\frac{(K_0/H)^{k_N}}{k_N}.
```

右线 Euler 因子还给 |Q_{−η,ψ}(c+iv)|≤ζ(1+1/L)/ζ(1+(1+t)/L)≪_t1，故右线尾除以 η 至多 O_t(NL(K₀/H)^{k_N}/k_N)。适当放大短高度常数 B_A、令 H_ψ∈[B_AT,B_AT+1]，可得到逐字符 O_t(N/L^K) 的有限边界，K 任意固定。但该逐字符结论不足以删除族二次聚合的边界；下面单独核算二范数。

## 16.11 可合法删除中央项的族二范数预算

本节保留所有 q∣N 的原始字符，不自动继承此前正移位的大导子、高阶删族。去掉 ψ(−1) 后的完整核为：

```math
K_N^+(n,m)=\frac1{\varphi(N)}
\sum_{q\mid N}\sum_{\psi\bmod q}^{*}\psi(n)\overline{\psi(m)}
=\frac{\mathbf1_{N/D\mid n-m}}{\varphi(D)},\qquad
D=\prod_{\substack{p\mid N\\p\mid nm}}p^{v_p(N)}.
```

它是逐元素非负的 Gram 核，对 1≤n,m≤N 的每行和均为 N/φ(N)。由 Schur 界、|B_{−η}|≤B_η、max_{n≤N}B_η(n)≤e^{t/2}L，以及本轮已证 ΣfB_η≪_AN，得到无条件均方界：

```math
\frac1{\varphi(N)}
\sum_{q\mid N}\sum_\psi^*|A_{\pm\eta,\psi}|^2
\le\frac N{\varphi(N)}
\sum_{n\le N}f(n/N)^2B_\eta(n)^2
\ll_A NSL.
```

令 D_{η,ψ}=P_{η,ψ}+Z_{ψ,∞}=A_{−η,ψ}−C_{ψ,∞}。原始字符归一化计数为 1，完整中央项的平均平方为 O_A(1)。所以带 ψ(−1) 的二次聚合也可用无符号 Cauchy–Schwarz 控制替换代价：

```math
\left|
\frac1{\varphi(N)}\sum_{q\mid N}\sum_\psi^*
\psi(-1)\left(
|A_{-\eta,\psi}|^2-|D_{\eta,\psi}|^2
\right)\right|
\ll_A \sqrt{NSL}+1=o(NS).
```

这是合法的中央项删除，使用了完整中央项 O_A(1)。反之，若只知道某个短窗余项逐字符为 O(N/L^K)，与上述二范数交叉只能得到 O(N√(NSL)/L^K)，对固定 K 不能保证 o(NS)。因此本轮没有把按字符的短窗误差当成足够的族误差。

结合平方因子、非单位预算，真实 Liouville 二点相关得到下面的完整谱表达：

```math
\sum\nolimits^u w_N(n)\lambda(n)\lambda(m)
B_\eta(n)B_\eta(m)
=
\frac1{\varphi(N)}
\sum_{q\mid N}\sum_\psi^*\psi(-1)|D_{\eta,\psi}|^2
+O_A\!\left(NS\frac{\log L}{L}+\sqrt{NSL}+1\right).
```

同理，真实奇数—奇数块可写成：

```math
P_{\lambda,N}(t)
=
\frac1{4\varphi(N)}
\sum_{q\mid N}\sum_\psi^*\psi(-1)
\left|A_{+\eta,\psi}+P_{\eta,\psi}+\mathcal Z_{\psi,\infty}\right|^2
+O_A\!\left(NS\frac{\log L}{L}+\sqrt{NSL}+1\right),
\qquad \eta=t/L.
```

右边仍是偶字符能量减奇字符能量。各个平方非负没有给出整个差的正下界。这里的非平凡零谱按无限良好高度分组，不能标记为已完成的共同 O(log log N) 窗口 Ratios 归约。

## 16.12 本轮已完成项与下一项实质门槛

| 本轮节点 | 状态 |
| --- | --- |
| 单位反射的平方因子删除 | 无条件 W_sqᵘ(t/L)≪t eᵗNS/L，t≥1 一致 |
| 负移位与真实 Liouville 权比较 | 无条件，固定复双圆盘误差 O_A(NS/L)；完整核误差 O_A(NS·log L/L) |
| O/E 与真实 Liouville 四分块 | 实参数逐元素非负；逐格比较已证，不宣称半正定 |
| 奇数—奇数块提取 Goldbach | 无条件误差 O((t²+L⁻¹)NS)+O(√N L²)，0≤t≤1 |
| Liouville Euler 商及平方素数修正 | 精确身份，保留 ψ² 的 ramified 因子和 n=1 校正 |
| 三个单均值与 −e^{−t} 偏置 | 无条件；精确留数余项 O_A(NL⁻³⁰)，展开余项 O_A(N/L) |
| 真实奇偶分块的 g_N 模型 | 仍只在第十五轮额外联合输入下成立 |
| 负移位的重零留数与有限矩形 | GRH_N 下精确；横边与右线尾保留 |
| 完整负移位中央积分 | GRH_N 下逐字符统一 O_A(1)，平凡零点级数绝对收敛 |
| 非平凡零谱分组极限 | GRH_N 下存在；不声称逐零点绝对收敛 |
| 中央项在族二次式中的删除 | GRH_N 下代价 O_A(√(NSL)+1) |
| 负移位共同短窗口的族尾界 | 尚未证明；逐字符对数节省不能自动代替 |
| P_λ 的逐 N 正余量、原交叉 Ratios 门槛 | 尚未证明 |
| 强 Goldbach | 尚未证明；有限初始范围未处理 |

下一步的实质选择已经具体化：算术侧需要对 P_{λ,N}(t) 取得超过二次复合项预算的逐 N 下界；谱侧需要控制保留重数和真实比值振幅的 Z_{ψ,∞}，先取得足够的族均方截断，再研究带 ψ(−1) 的单边相关。平方因子、单均值、平凡零点与完整中央项已经有明确预算；本轮没有把这些结构性推进写成缺失正余量已经得到。
