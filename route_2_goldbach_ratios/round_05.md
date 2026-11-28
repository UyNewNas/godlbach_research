# 第五轮：无条件有限零点公式与 GRH 下的短谱窗口

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮补完此前尚未完成的全移线与字符二次误差控制。新增结果有三项：无条件的正规化有限零点公式；GRH 下高度 O(log log N)、导子超过 N^{1−o(1)} 的谱归约；以及无符号零点能量的 N log N 下界。最后一项说明，用总平方和作绝对值上界会丢失目标所需的消去。带奇偶权的单边下界仍未证明。以下 N 为充分大偶数，log 为自然对数，所有零点按重数计。

## 5.1 先对真实 Λ 完成字符投影

沿用固定权重，令：

```math
w_0(u)=(1+u)^{-8},\qquad
w_1(u)=u(1+u)^{-8},\qquad
S_{j,\chi}(N)=\sum_{n\ge1}\Lambda(n)\chi(n)w_j(n/N).
```

本节 S 的系数是真实 Λ。第四轮长尾 R_D 的谱和仍记为 A，不能把二者直接等同。定义：

```math
\mathcal P_N(v_0,v_1)
=\frac1{\varphi(N)}\sum_{\chi\bmod N}\chi(-1)
\left(2|v_{0,\chi}|^2
-2\Re(v_{1,\chi}\overline{v_{0,\chi}})\right).
```

完整字符正交性给出单位部分的精确公式；与原始 H_N 的差已由素数幂预算控制：

```math
B_N^u(\Lambda,\Lambda)=\mathcal P_N(S_0,S_1),\qquad
H_N=\mathcal P_N(S_0,S_1)+O(\omega(N)\log^2N).
```

每个 χ mod N 唯一由一个导子 q|N 的原始字符 ψ 诱导，且 χ(−1)=ψ(−1)。主字符对应 q=1，此时原始 L 函数是 ζ。

## 5.2 在原点消去 Mellin 核的极点

两个 Mellin 核为：

```math
\Phi_0(s)=\frac{\Gamma(s)\Gamma(8-s)}{\Gamma(8)},\qquad
\Phi_1(s)=\frac{\Gamma(s+1)\Gamma(7-s)}{\Gamma(8)}
=\frac{s}{7-s}\Phi_0(s).
```

```math
\Phi_0(1)=\frac17,\qquad \Phi_1(1)=\frac1{42},
\qquad
\Phi_0(s)=\frac1s-H_7+O(s),\qquad
\Phi_1(0)=\frac17.
```

第零核改用尺度 2 的差分，第一核保持原状。令 ρ 遍历原始 L(s,ψ) 的不同非平凡零点，mρ 为其重数：

```math
\widetilde Z_{0,\psi}(N)
=\sum_\rho m_\rho(N^\rho-2^\rho)\Phi_0(\rho),\qquad
\widetilde Z_{1,\psi}(N)
=\sum_\rho m_\rho N^\rho\Phi_1(\rho).
```

每个固定 L 函数的零点和均绝对收敛。正规化解决的是跨导子时 ρ 接近 0 所造成的 1/ρ 放大；原来的固定 L 零点级数本身并不因此发散。关键恒等式是：

```math
(N^s-2^s)\Phi_0(s)=\log(N/2)+O(s)\quad(s\to0).
```

先把非本原 Euler 因子完整剥离。定义：

```math
E^{\mathrm{Euler}}_{j,\chi}(N)
=\sum_{\substack{p\mid N\\p\nmid q}}\log p
\sum_{k\ge1}\psi(p)^k w_j(p^k/N),\qquad
S_{j,\chi}=S_{j,\psi}-E^{\mathrm{Euler}}_{j,\chi}.
```

按 p^k≤N 和 p^k>N 分段求几何级数，得到对所有 χ 的统一估计：

```math
E^{\mathrm{Euler}}_{0,\chi}\ll(\omega(N)+1)\log N,
\qquad
E^{\mathrm{Euler}}_{1,\chi}\ll\sum_{p\mid N}\log p\ll\log N.
```

设 δψ=1 当 ψ 是 q=1 的主字符，否则为 0；设 νψ=1 当 ψ 为非主偶原始字符，否则为 0。原始非主偶 L 在 s=0 有一阶零点，其余本次情形在 s=0 没有零点。

对 S0,ψ(N)−S0,ψ(2) 的 Mellin 积分，以及 S1,ψ(N) 的 Mellin 积分，从 1<c<7 移至 Re s=−1/2。非平凡零点留数为 −mρ；s=1 给主极点项；s=0 分别给 −νψ log(N/2) 和 −νψ/7。负的平凡零点都在新线左侧。

把两条左线积分分别记为：

```math
J_{0,\psi}=\frac1{2\pi i}\int_{(-1/2)}
(N^s-2^s)\Phi_0(s)\left(-\frac{L'}L(s,\psi)\right)\,ds,
\qquad
J_{1,\psi}=\frac1{2\pi i}\int_{(-1/2)}
N^s\Phi_1(s)\left(-\frac{L'}L(s,\psi)\right)\,ds.
```

函数方程把左线上的对数导数转到实部 3/2，并留下离极点有固定距离的 Gamma 对数导数，因而无条件有：

```math
\frac{L'}L(-1/2+it,\psi)\ll\log(2q(|t|+2)),
\qquad
|\Phi_j(-1/2+it)|\ll(1+|t|)^7e^{-\pi|t|}.
```

由此 J0≪log(2q)，J1≪N^{-1/2}log(2q)。水平边用局部零计数选取避零高度，再由 Gamma 指数衰减令其趋于零。精确公式为：

```math
\begin{aligned}
S_{0,\chi}(N)
={}&\delta_\psi\frac{N-2}{7}
-\widetilde Z_{0,\psi}(N)
-\nu_\psi\log(N/2)+S_{0,\psi}(2)
-E^{\mathrm{Euler}}_{0,\chi}+J_{0,\psi},\\
S_{1,\chi}(N)
={}&\delta_\psi\frac N{42}
-\widetilde Z_{1,\psi}(N)
-\frac{\nu_\psi}{7}
-E^{\mathrm{Euler}}_{1,\chi}+J_{1,\psi}.
\end{aligned}
```

由于 S0,ψ(2)=O(1) 对 ψ 一致成立，可整理为本轮第一个无条件结论：

```math
\boxed{\;
S_{j,\chi}=\delta_{\chi_0}M_j-\widetilde Z_{j,\psi}+\mathcal E_{j,\chi},
\qquad
M_0=\frac N7,\quad M_1=\frac N{42}.
\;}
```

```math
\mathcal E_{0,\chi}\ll(\omega(N)+1)\log N\ll\log^2N,
\qquad
\mathcal E_{1,\chi}\ll\log N.
```

这里没有使用 GRH、简单零点假设、Siegel 零点下界或 1/L′(ρ) 型权重。

## 5.3 用字符平均平方控制二次误差

关键是先利用真实 Λ 的平均平方，避免要求每个零点和无条件地具有平方根大小。设：

```math
b_{j,r}=\sum_{\substack{n\ge1\\n\equiv r\pmod N}}
\Lambda(n)w_j(n/N),\qquad 1\le r\le N,\quad(r,N)=1.
```

写 n=r+kN；两种权重都至多按 (1+k)^{-7} 衰减，且 Λ(n)≤log n。因此：

```math
|b_{j,r}|
\ll\sum_{k\ge0}\frac{\log N+\log(k+1)}{(1+k)^7}
\ll\log N.
```

正交性中的归一化需保持准确：

```math
\frac1{\varphi(N)}\sum_{\chi\bmod N}|S_{j,\chi}|^2
=\sum_{\substack{r\bmod N\\(r,N)=1}}|b_{j,r}|^2
\ll\varphi(N)\log^2N\le N\log^2N.
```

右侧是对剩余类求和，不再除以 φ(N)。以归一化字符平方均值为范数，误差向量的范数为 O(log²N)，不额外乘 √φ(N)。二次型的 2×2 矩阵及算子范数为：

```math
\begin{pmatrix}2&-1\\-1&0\end{pmatrix},
\qquad \|\cdot\|_{\mathrm{op}}=1+\sqrt2.
```

因此由 Cauchy–Schwarz：

```math
\mathcal P_N(S_0,S_1)
=\mathcal P_N(M_0\delta_{\chi_0}-\widetilde Z_0,
M_1\delta_{\chi_0}-\widetilde Z_1)
+O(\sqrt N\log^3N).
```

完整展开主极点项和主字符交叉项，得到：

```math
\begin{aligned}
\mathcal P_N(M\delta_{\chi_0}-\widetilde Z)
={}&\frac{5N^2}{147\varphi(N)}
+\mathcal P_N(\widetilde Z_0,\widetilde Z_1)\\
&+\frac{N}{21\varphi(N)}
\Re\left(6\widetilde Z_{1,1}-11\widetilde Z_{0,1}\right).
\end{aligned}
```

```math
2\left(\frac17\right)^2
-2\frac1{42}\frac17=\frac5{147}.
```

经典 ζ 素数定理误差经分部积分给出主字符的平滑估计：

```math
\widetilde Z_{j,1}
=O\!\left(Ne^{-c\sqrt{\log N}}+\log^2N\right).
```

这里只需初等界 N/φ(N)≪log N，故主字符交叉项可吸收进任意固定 A>0 的 O_A(N/log^A N)。同样，√N log³N 与单位限制修正也可吸收。于是：

```math
\boxed{\;
H_N=\frac{5N^2}{147\varphi(N)}
+\mathcal P_N(\widetilde Z_0,\widetilde Z_1)
+O_A\!\left(\frac N{\log^A N}\right).
\;}
```

这是无条件公式。主极点常数不会因删除主字符的零点块而消失。

## 5.4 无条件把零点高度截到 log N

在上述定义中只保留 |Im ρ|≤T，记为 Ztilde_j,ψ(N;T)。两侧零点、中央零点及其重数均保留。由局部零计数及 Gamma 核衰减，对 T≥1 有统一尾界：

```math
|\widetilde Z_{j,\psi}(N)-\widetilde Z_{j,\psi}(N;T)|
\ll N\log(N(T+2))(1+T)^7e^{-\pi T}.
```

取 T=log N，每字符尾至多 O(N^{1−π}log⁸N)。另外，从平均平方与主向量范数得到：

```math
\|\widetilde Z\|_2\ll\sqrt N\log N,\qquad
\|M\delta_{\chi_0}\|_2\asymp\frac N{\sqrt{\varphi(N)}}\ll\sqrt{N\log N}.
```

故二次型中的尾误差为：

```math
O\!\left(N^{3/2-\pi}\log^9N
+N^{2-2\pi}\log^{16}N\right).
```

定义有限谱量：

```math
\widetilde{\mathcal Z}_N
=\frac1{\varphi(N)}
\sum_{q\mid N}\ \sum_{\psi\bmod q}^{*}\psi(-1)
\left[
2|\widetilde Z_{0,\psi}(N;\log N)|^2
-2\Re\!\left(
\widetilde Z_{1,\psi}(N;\log N)
\overline{\widetilde Z_{0,\psi}(N;\log N)}
\right)\right].
```

星号表示原始字符，q=1 的字符也包含在内。得到无条件有限谱定理：

```math
\boxed{\;
H_N=\frac{5N^2}{147\varphi(N)}
+\widetilde{\mathcal Z}_N
+O_A\!\left(\frac N{\log^A N}\right)
\quad(A>0\ \text{固定}).
\;}
```

截断高度本身无须避开零点；避零要求只用于证明中的临时矩形。无条件版本仍保留全部 q|N 和全部临界带内零点，不能擅自换成临界线上的零点。

## 5.5 GRH 进一步缩小高度和导子范围

现在额外假设所有导子 q|N 的原始 Dirichlet L 函数满足 GRH。令：

```math
Z_{j,\psi}(N;T)
=\sum_{\substack{\rho=1/2+i\gamma\\|\gamma|\le T}}
m_\rho N^\rho\Phi_j(\rho),\qquad
T_N=\frac{20}{\pi}\log\log N.
```

此时 Z0 与 Ztilde0 的差只是尺度 2 的零点和，统一为 O(log(2q))，可在二次均值中去掉正规化。同时：

```math
|Z_{j,\psi}(N;T)|\ll\sqrt N\log(2q),\qquad
|Z_{j,\psi}(N)-Z_{j,\psi}(N;T)|
\ll\sqrt N\log(N(T+2))(1+T)^7e^{-\pi T}.
```

高度截断产生的二次误差至多：

```math
O\!\left(
\frac{N(\log\log N)^7}{\log^{18}N}
\right)
=O\!\left(\frac N{\log^{10}N}\right).
```

再设 τ(N) 为约数个数，选导子阈值：

```math
Q_0(N)=\left\lfloor
\frac{\varphi(N)}{\tau(N)(\log N)^{14}}
\right\rfloor=N^{1-o(1)}.
```

按唯一原始导子分组，小导子字符数不超过 τ(N)Q0：

```math
\sum_{\substack{q\mid N\\q\le Q_0}}\varphi^*(q)
\le\tau(N)Q_0,\qquad
\frac1{\varphi(N)}
\sum_{\substack{q\mid N\\q\le Q_0}}\sum_{\psi\bmod q}^{*}
\bigl(3|Z_{0,\psi}|^2+|Z_{1,\psi}|^2\bigr)
\ll\frac N{\log^{12}N}.
```

约定 φ*(1)=1、φ*(2)=0。N 充分大时 Q0≥1。定义：

```math
\mathcal Z_N^{\mathrm{hi}}
=\frac1{\varphi(N)}
\sum_{\substack{q\mid N\\q>Q_0(N)}}\ \sum_{\psi\bmod q}^{*}\psi(-1)
\left[
2|Z_{0,\psi}(N;T_N)|^2
-2\Re\!\left(
Z_{1,\psi}(N;T_N)\overline{Z_{0,\psi}(N;T_N)}
\right)\right].
```

于是 GRH 下得到：

```math
\boxed{\;
H_N=\frac{5N^2}{147\varphi(N)}
+\mathcal Z_N^{\mathrm{hi}}
+O\!\left(\frac N{\log^{10}N}\right).
\;}
```

这把上一轮仅能删除固定幂次小导子的结果加强为删除 q≤N^{1−o(1)} 的部分。主极点常数始终保留；删除的是小导子的零点二次块。

## 5.6 一个定量障碍：无符号零点能量确为 N log N

这个结果不提供所需的带符号下界，但排除了一个看似可行的过强估计。由素数定理和分部积分：

```math
\sum_{n\ge1}\Lambda(n)^2(1+n/N)^{-16}
=\left(\frac1{15}+o(1)\right)N\log N,
\qquad
\int_0^\infty(1+u)^{-16}\,du=\frac1{15}.
```

剔除 p|N 的素数幂只损失 O(log²N)。事实上，对每个 p|N，p^k≤N 的贡献至多 log N·log p，尾部贡献 O((log p)²)；再用 Σ_{p|N}log p≤log N。

因为正交后每个剩余类内的项均非负，保留对角项可得：

```math
\frac1{\varphi(N)}\sum_{\chi\bmod N}|S_{0,\chi}|^2
\ge
\sum_{\substack{n\ge1\\(n,N)=1}}
\Lambda(n)^2(1+n/N)^{-16}
=\left(\frac1{15}+o(1)\right)N\log N.
```

主字符能量至多 O(N²/φ(N))，是 o(N log N)。这里不用更强的 Mertens 极值界，以下初等分割已足够：取 y=log N/log log N，小素数因子的乘积不超过 ∏_{2≤m≤y}m/(m−1)≤y；大素数因子个数至多 log N/log y，其乘积的对数不超过 log N/((y−1)log y)=O(1)。因此：

```math
\frac N{\varphi(N)}
\ll\frac{\log N}{\log\log N}
=o(\log N).
```

非主字符满足 S0=−Ztilde0+误差，误差的归一化范数为 O(log²N)。由已证平均平方界，能量转移误差为 O(√N log³N+log⁴N)=o(N log N)。于是无条件地：

```math
\frac1{\varphi(N)}
\sum_{\chi\ne\chi_0}|\widetilde Z_{0,\psi}(N)|^2
\ge\left(\frac1{15}+o(1)\right)N\log N.
```

该结论在无条件高度截断 T=log N 后仍成立。另一方面，正交后的非负进程和满足 max_r b0,r≪log N 和 Σ_r b0,r=S0,χ0≪N，因此：

```math
\frac1{\varphi(N)}\sum_\chi|S_{0,\chi}|^2
=\sum_r b_{0,r}^2
\le(\max_r b_{0,r})\sum_r b_{0,r}
\ll N\log N.
```

这也把前面的粗上界 N log²N 加强到 N log N。相同的误差转移给出正规化非主零点能量的同阶上界。

GRH 下，去正规化、截到 T_N、删除 q≤Q0 的能量变化分别为 O(√N log²N)、O(N(log log N)^7/log¹⁸N)、O(N/log¹²N)，均可吸收进 O(N/log¹⁰N)。所以最终保留下来的无符号能量满足：

```math
\boxed{\;
\left(\frac1{15}+o(1)\right)N\log N
\le
\frac1{\varphi(N)}
\sum_{\substack{q\mid N\\q>Q_0(N)}}\sum_{\psi\bmod q}^{*}
|Z_{0,\psi}(N;T_N)|^2
\ll N\log N.
\;}
```

这是 Θ(N log N) 结论，不是精确渐近 N log N/15；非对角项的渐近未在这里证明。

因此，把目标二次型拆开并用 3|Z0|²+|Z1|² 作逐项绝对值上界，不能达到 O(N) 级控制。它保留了实际存在的 N log N 无符号能量。必须利用字符奇偶间的消去，或完整二次型内部更细的结构。此引理并不证明完整二次型的绝对值之和也为 Θ(N log N)，更不决定带奇偶权二次和的符号。

## 5.7 与完全互素远对角核心接合

第四轮已无条件得到 H_N=N·m_N+Q_N^{cp,far}+O(N/log¹⁰N)。与本轮无条件谱公式取 A=10 联立：

```math
\boxed{\;
\mathcal Q_N^{\mathrm{cp,far}}
=\frac{5N^2}{147\varphi(N)}
-N\mathfrak m_N
+\widetilde{\mathcal Z}_N
+O\!\left(\frac N{\log^{10}N}\right).
\;}
```

GRH 下可将 Ztilde 的完整导子有限谱量换成高导子短窗口谱量 Zhi_N。这是从真实 Λ 的谱公式，经已证短项主矩桥接到 R_D 核心；没有把 L′P_D 的解析部分假定为点态小量。

直接的充分下界现在可以写成：

```math
\widetilde{\mathcal Z}_N
\ge
-\frac{5N^2}{147\varphi(N)}
+\frac{3N\mathfrak S(N)}{8192}
\qquad\text{（无条件版本所需的待证估计）}.
```

在 GRH 版本中，将左侧换成 Zhi_N，右侧不变。若相应下界成立，并取 N 足够大使归约误差绝对值≤N·S(N)/8192，则：

```math
H_N\ge\frac{N\mathfrak S(N)}{4096},
\qquad
R_\Lambda(N)\ge256H_N
\ge\frac{N\mathfrak S(N)}{16}.
```

再扣除已证明的至多 2√N log²N 的真素数幂贡献，最终得到有序素数对数至少 N·S(N)/(32log²N)。这是条件蕴含。当前没有证明上述谱下界，因而没有完成整数强哥猜。

目标并不是零点二次和非负：主极点常数必须保留在右侧，零点和允许出现与它抵消的负主项。

## 5.8 为什么不直接丢掉 F_D 中的短项

令 κ_N=φ(N)/N、P=P_D(1,χ0)、P′=P_D′(1,χ0)。在主字符处：

```math
F_D(s,\chi_0)=-\frac{L'}L(s,\chi_0)+L'(s,\chi_0)P_D(s,\chi_0)
=-\frac{\kappa_NP}{(s-1)^2}
+\frac{1-\kappa_NP'}{s-1}+O(1).
```

因此主极点通常是二阶的，不能只取 −L′/L 的简单留数。精确贡献为：

```math
\operatorname{Res}_{s=1}N^s\Phi_j(s)F_D(s,\chi_0)
=N\Phi_j(1)\left[
1-\kappa_NP'
-\kappa_NP\left(\log N+\frac{\Phi_j'(1)}{\Phi_j(1)}\right)
\right],
```

```math
\frac{\Phi_0'}{\Phi_0}(1)=-\frac{49}{20},\qquad
\frac{\Phi_1'}{\Phi_1}(1)=-\frac{77}{60}.
```

本轮采用先移真实 Λ、再利用已经完成的短项主矩的顺序，保留了这些项对算术主项的影响。在非平凡零点处，L′P_D 解析，留数仍是 −mρ，没有 1/L′(ρ)。

## 5.9 另两条路线的本轮检查

### 固定模数的尺度导数

固定模数 N 和截断 D，再让平滑尺度 X 独立变化。用 R_D 定义 A0,χ(X)、A1,χ(X)，令 Bχ=A0,χ+A1,χ。直接微分得到：

```math
\partial_{\log X}B_\chi=7A_{1,\chi},
```

```math
|A_{0,\chi}|^2-\Re(A_{1,\chi}\overline{A_{0,\chi}})
=
|A_{0,\chi}|^2+|A_{1,\chi}|^2
-\frac1{14}\partial_{\log X}|B_\chi|^2
=
\frac{|3A_{0,\chi}-A_{1,\chi}|^2-|B_\chi|^2}{8}.
```

这能将某些核关系转成正平方与尺度边界项，但尺度积分保留边界项，不能推出 X=N 的逐点下界。尤其不能沿 N 变化时把 D(N)、模数和字符族也一起变化的表达式当作固定族导数。

### 反射图的中心项

为避免与短除子 λ_D 混淆，把 Liouville 函数记为 λ_L。固定基础模数 N，对 N|M 定义：

```math
A_{N,w}(M)=\frac1M
\sum_{\substack{1\le v<M\\(v,N)=1}}
w(v/M)\lambda_L(v)\lambda_L(M-v).
```

对素数 p∤N，有没有端点误差的恒等式：

```math
\frac1N\sum_{\substack{1\le n<pN\\(n,N)=1}}
w(n/(pN))\left(\mathbf1_{p\mid n}-\frac1p\right)
\lambda_L(n)\lambda_L(pN-n)
=A_{N,w}(N)-A_{N,w}(pN).
```

右侧第二项仍以 (v,N)=1 为限制，不能改成 (v,pN)=1。因此即使控制了左侧中心化图和，仍须另行控制扩大尺度 pN 上的反射均值；固定形式相关定理不会自动给出这一统一控制。对 Möbius 的 μ(n)μ(pN−n) 可出现 O(1/p) 修正，但不能把它替换成 μ(n(pN−n))：p 同时整除两因子时后者恒为零。该路线本轮未产生新的核心单边下界。

## 5.10 经典输入、复核范围与下一项数学任务

经典输入核对自 Koukoulopoulos 的作者书稿 [The Distribution of Prime Numbers](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)：Theorem 11.1 的函数方程；Lemmas 8.2、11.4 的按重数局部零计数；Theorem 8.1 及其证明的经典素数定理误差。书中 Theorem 11.3 的证明也使用消去原点极点的正规化思想。本轮的具体权重、常数、字符归一化、截断预算与能量障碍均在上文推导，不主张标准显式公式方法的文献首创性。

复核覆盖了：原点与主极点留数、非本原 Euler 修正、每字符误差的统一性、字符正交后的 φ(N) 因子、主字符交叉项、两个高度截断、导子计数、能量对角常数，以及最终的单边余量。解析公式与平均平方转移分别完成独立复核；这属于数学推导审查，没有运行 Lean，也没有宣称获得形式化证书。

下一项真正需要的新估计是带 ψ(−1) 权、保留两种 Mellin 核相互作用的有限谱二次下界。GRH 已把其范围压到 q>Q0(N)、|γ|≤T_N，但 GRH 本身没有提供所需的字符奇偶消去。无条件版本也已给出完整有限目标，尚待新的乘法或零点相关输入。
