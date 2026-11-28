# 第六轮：奇偶公共项消去、零点自配对常数与异标签相关下界

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮完成三个相互衔接的推进。首先，用对位移一致的上界筛证明奇偶两部分的公共 N log N 主项严格相消，剩余量为 O(N·S(N))。其次，在 GRH 下显式算出按重数逐个编号后的零点自配对项：−cΓN，cΓ≈0.126048073846。最后，从原权重的负层得到一条已证明的异标签零点相关单边下界，并与足以推出 Goldbach 的目标作明确比较。强哥猜仍未证明。

## 6.1 新的有限谱分解

沿用第五轮的 T_N=(20/π)log log N、Q0(N)=floor(φ(N)/(τ(N)log¹⁴N))、Mellin 核 Φ0、Φ1，以及原始字符族 q|N、q>Q0(N)。本节假设所有导子 q|N 的原始 Dirichlet L 函数满足 GRH（包括 q=1 的 ζ）；对角项先对完整 q|N 族进行计算，再删除小导子。

把每个重数为 mρ 的零点列为 mρ 个独立编号。对给定 ψ，将 |Im ρ|≤T_N 的这些编号记为 a，置：

```math
\rho_{\psi,a}=\frac12+i\gamma_{\psi,a},\qquad
z_{j,\psi,a}=N^{\rho_{\psi,a}}\Phi_j(\rho_{\psi,a}),\qquad
r(s)=\frac{s}{7-s}.
```

定义自配对项和其余有序配对项：

```math
\mathcal D_N^{\mathrm{self}}
=\frac1{\varphi(N)}
\sum_{\substack{q\mid N\\q>Q_0(N)}}\sum_{\psi\bmod q}^{*}\psi(-1)
\sum_a\left[
2|z_{0,\psi,a}|^2
-2\Re(z_{1,\psi,a}\overline{z_{0,\psi,a}})
\right],
```

```math
\mathcal R_N^{\mathrm{off}}
=\frac1{\varphi(N)}
\sum_{\substack{q\mid N\\q>Q_0(N)}}\sum_{\psi\bmod q}^{*}\psi(-1)
\sum_{a\ne b}
\left[2-r(\rho_{\psi,a})-\overline{r(\rho_{\psi,b})}\right]
z_{0,\psi,a}\overline{z_{0,\psi,b}}.
```

后一有序和为实数，因为交换 a,b 后两项互为共轭。同一重零点的不同编号仍出现在 a≠b 中；没有假设零点简单。第五轮的有限谱量精确分解为 Zhi_N=Dself_N+Roff_N。

本轮算出的常数为：

```math
c_\Gamma
=\frac{429\pi^2}{8192}-\frac{34469}{88200}
=0.12604807384608806659964660998\ldots>0.
```

自配对定理与新的主公式为：

```math
\boxed{\;
\mathcal D_N^{\mathrm{self}}
=-c_\Gamma N+O\!\left(\frac N{\log^{10}N}\right).
\;}
```

```math
\boxed{\;
H_N=
\frac{5N^2}{147\varphi(N)}
-c_\Gamma N
+\mathcal R_N^{\mathrm{off}}
+O\!\left(\frac N{\log^{10}N}\right)
\quad\text{在 GRH 下}.
\;}
```

这里的 Roff 是一个明确定义的零点配对和，不是 O 记号。若按零点位置相同来定义对角，重数系数会是 mρ²；本轮计算的自配对系数为 mρ，余下 mρ(mρ−1) 个同位置异编号配对全部保留。

## 6.2 自配对常数的证明

对单个零点，在 GRH 下其自配对值是 N·g(γ)，其中：

```math
g(t)=
\left(2-2\Re\frac{\frac12+it}{\frac{13}2-it}\right)
\left|\Phi_0\!\left(\frac12+it\right)\right|^2
=
\frac{\pi^2(4t^2+78)}{(7!)^2}
\prod_{k=1}^{6}\left(t^2+(k-\tfrac12)^2\right)
\operatorname{sech}^2(\pi t).
```

因此 g>0 且按 exp(−2π|t|) 衰减。不过 g 的复延拓在条带边界 t=±i/2 有极点，不能直接套要求更宽解析条带的 Weil 公式。采用第五轮同类正规化，定义：

```math
\mathscr A_N(s)=(N^s-2^s)\Phi_0(s),\qquad
\mathscr B_N(s)=N^s\Phi_1(s),
```

```math
\mathscr H_N(s)=
2\mathscr A_N(s)\mathscr A_N(1-s)
-\mathscr B_N(s)\mathscr A_N(1-s)
-\mathscr A_N(s)\mathscr B_N(1-s),
\qquad
h_N(t)=\mathscr H_N(\tfrac12+it).
```

这个解析核与原算术量 H_N 不同，特用花体区分。核在 −1<Re s<2 内解析，满足 Hscr_N(s)=Hscr_N(1−s)；h_N 在实轴上为偶实函数并指数衰减。因此它满足 Guinand–Weil 公式的解析条带条件。

### Mellin 逆核及素数侧

令：

```math
a_N(u)=w_0(u/N)-w_0(u/2),\qquad
b_N(u)=\frac uNw_0(u/N).
```

花体 Hscr 的 Mellin 逆是：

```math
\mathscr F_N(x)
=\int_0^\infty
\left[
2a_N(xt)a_N(t)
-b_N(xt)a_N(t)
-a_N(xt)b_N(t)
\right]\,dt.
```

积分测度为 dt。采用 Fourier 约定 exp(−2πitξ) 时：

```math
\widehat h_N\!\left(\frac{\log n}{2\pi}\right)
=2\pi\sqrt n\,\mathscr F_N(n).
```

由 0≤a_N(t)≤min(w0(t/N),4t)，以及 b_N(t)≤t/N，逐项积分得到两条统一界：

```math
|\mathscr F_N(x)|
\le
\min\left\{\frac N{3x},\frac{101N^2}{420x^2}\right\}
\qquad(x\ge1).
```

所用三个积分为 ∫w0=1/7、∫u w0=1/42、∫u²w0=1/105。两个界的系数分别是 2/7+1/42+1/42=1/3，以及 8/42+4/105+1/84=101/420。

端点和零频值为：

```math
\mathscr H_N(0)=\mathscr H_N(1)
=\frac{11N-24}{42}\log(N/2)-\frac{N-2}{49},
\qquad
\mathscr F_N(1)=\frac{13N}{105}+O(1).
```

### 导子和 Gamma 奇偶差

原始字符的奇偶数差有精确公式：

```math
P(q):=\sum_{\psi\bmod q}^{*}\psi(-1)
=\mu(q)+\mathbf1_{2\mid q}\mu(q/2).
```

因此对偶数 N≥4：

```math
\sum_{q\mid N}P(q)=0,\qquad
\mathcal K_N:=\sum_{q\mid N}P(q)\log q
=-\Lambda(N)-\Lambda(N/2).
```

所以导子项没有约数个数损失。Gamma 项则利用 digamma 反射公式：

```math
\Re\frac{\Gamma'}{\Gamma}\!\left(\frac14+\frac{it}{2}\right)
-\Re\frac{\Gamma'}{\Gamma}\!\left(\frac34+\frac{it}{2}\right)
=-\pi\operatorname{sech}(\pi t).
```

完整字符族的奇偶两类各有 φ(N)/2 个，而显式公式中的 Gamma 系数为 1/(2π)。因此带奇偶权平均恰给：

```math
-\frac14\int_{\mathbb R}h_N(t)\operatorname{sech}(\pi t)\,dt.
```

### 非本原 Euler 修正也必须保留

定义 Xi_N(p^k)=Σ_{q|N}Σψ* ψ(−1)ψ(p^k)。完整诱导分解给出：

```math
\frac{\Xi_N(p^k)}{\varphi(N)}
=
\begin{cases}
\mathbf1_{p^k\equiv-1\pmod N},&p\nmid N,\\[2mm]
\displaystyle\frac1{\varphi(p^e)}
\mathbf1_{p^k\equiv-1\pmod M},
&N=p^eM,\ (p,M)=1.
\end{cases}
```

第二行包含 M=1、2 的边界情况。于是令 Dtilde_N 为使用 h_N 的完整字符平均，Weil 公式逐项变为：

```math
\begin{aligned}
\widetilde{\mathcal D}_N
={}&
\frac{2\mathscr H_N(0)}{\varphi(N)}
+\frac{\mathscr F_N(1)\mathcal K_N}{\varphi(N)}
-\frac14\int_{\mathbb R}h_N(t)\operatorname{sech}(\pi t)\,dt\\
&-2\sum_{p,k\ge1}(\log p)\mathscr F_N(p^k)
\frac{\Xi_N(p^k)}{\varphi(N)}.
\end{aligned}
```

素数项没有额外的 n^{-1/2}；它已在 Fourier–Mellin 换算中消去。p∤N 部分用 n=kN−1 和 Fscr_N(n)≪N²/n²，直接对全部整数 k 求和即为 O(log N)。p|N 部分用 Fscr_N(x)≪N/x：合格的 p^k≥M−1，而 N/φ(p^e)=Mp/(p−1)，几何级数给每个 p 的贡献 O(log p)。M=1、2 可直接检验。因此整个素数侧为 O(log N)，没有调用算术级数素数分布猜想。

### 回到原来的自配对项

在临界线上，|r(1/2+it)|≤1。直接展开可得：

```math
|h_N(t)-Ng(t)|
\le(4+6\sqrt{2N})\left|\Phi_0(\tfrac12+it)\right|^2.
```

它在 Gamma 积分中的代价是 O(√N)，在按重数零点和中的代价由局部零计数控制为 O(√N log N)。端点和导子项为 O(N log N/φ(N))，用 N/φ(N)≪log N 可吸收。因此完整字符族的未截断自配对项为：

```math
\mathcal D_N^{\mathrm{full}}
=-c_\Gamma N+O(\sqrt N\log N),
\qquad
c_\Gamma=\frac14\int_{\mathbb R}g(t)\operatorname{sech}(\pi t)\,dt.
```

为计算常数，使用 sech³ 的 Fourier 变换：

```math
\int_{\mathbb R}e^{ixt}\operatorname{sech}^3(\pi t)\,dt
=\frac{1+x^2/\pi^2}{2\cosh(x/2)}.
```

对 x 求至十四阶的偶数导数，再代入 g 的多项式表达式，精确得到：

```math
\frac14\int_{\mathbb R}g(t)\operatorname{sech}(\pi t)\,dt
=\frac{429\pi^2}{8192}-\frac{34469}{88200}.
```

每字符自配对零点和为 O(N log(2q))。删除 q≤Q0 的代价为 O(N/log¹³N)；高度尾为 O(N(T+1)¹⁴ exp(−2πT)log(N(T+2)))。代入 T_N 后，全部误差可吸收进 O(N/log¹⁰N)，证明 6.1 的有限窗口公式。

本定理的 GRH 条件不能省略：没有 GRH 时，解析核中的 1−ρ 与二次型中的共轭零点 bar(ρ) 不必相同，不能把本段解释为无条件的自配对公式。

## 6.3 奇偶两部分的 N log N 公共项可以完整消去

这一节的算术矩估计无条件成立。令 Sχ=(S0,χ,S1,χ)^t，定义两个 2×2 矩阵，均以 1/φ(N) 归一化：

```math
U_{ij}=\frac1{\varphi(N)}\sum_\chi
S_{i,\chi}\overline{S_{j,\chi}},
\qquad
V_{ij}=\frac1{\varphi(N)}\sum_\chi\chi(-1)
S_{i,\chi}\overline{S_{j,\chi}}.
```

字符正交性将 U 变成 n≡m mod N 的配对和，将 V 变成 n≡−m mod N 的配对和。两者都限于 (nm,N)=1。定义整数对角：

```math
D_{ij}
=\sum_{\substack{n\ge1\\(n,N)=1}}
\Lambda(n)^2w_i(n/N)w_j(n/N).
```

本轮证明了对任意偶数 N 一致的估计：

```math
\boxed{\;
0\le U_{ij}-D_{ij}\ll N\mathfrak S(N),\qquad
0\le V_{ij}\ll N\mathfrak S(N)
\quad(i,j=0,1).
\;}
```

这是逐矩阵元的非负性；不意味着 V 为半正定矩阵。V 中不存在 n=m 的单位对角，因为 N|2n 且 (n,N)=1 会迫使 N|2。

### 一致上界筛与固定长度分块

所需筛引理是：任意长度为 Y≥4 的区间 I、任意非零偶数 q，以及 ε=±1，均有：

```math
\#\{n\in I:n,\ \varepsilon n+q\ \text{均为正素数}\}
\le
\left(8+O\!\left(\frac{\log\log Y}{\log Y}\right)\right)
\frac{\mathfrak S(q)Y}{\log^2Y}.
```

误差常数与 q、区间位置及 ε 无关。其一致性可以直接从 Selberg 筛核验：局部根数 νq(p) 在 p|q 时为 1，否则为 2。设 gq(p)=νq(p)/(p−νq(p))，Gq(z)=Σ_{d≤z}μ²(d)gq(d)，局部单调性给出：

```math
G_q(z)\ge
G_2(z)\frac{\mathfrak S(2)}{\mathfrak S(q)},
\qquad
G_2(z)=\frac{(\log z)^2}{2\mathfrak S(2)}+O(\log z).
```

第一式可把截断和在某个 p 处写成 A+tB、A≥B，使用 (A+tB)/(1+t) 随 t 递减，逐个改变 p|q 的局部参数得到。第二式只涉及固定基底 q=2。Selberg 权重的绝对值≤1，筛误差至多 O(z²log²z)。取 z=√Y/log³Y，补上至多 2z 个小素数例外，即得上述统一常数 8；反射形式与固定差形式具有相同局部根数。

将正整数分成 I_k=(kN,(k+1)N)，k≥0。单位限制排除了区间端点。在 U 的 (k,l) 块，若 k=l 就只有 n=m；否则位移恰为 (l−k)N。在 V 的 (k,l) 块，和恰为 (k+l+1)N。每块的筛区间长度始终是 N。

令 b_k=(1+log(k+1))/(k+1)^7。素数在 I_k 内时，两种加权 Λ 值均≪log N·b_k。又有：

```math
\mathfrak S(hN)\le h\,\mathfrak S(N),\qquad
\sum_{k,l\ge0}(k+l+1)b_kb_l<\infty.
```

故全部素数非对角块与反射块求和均为 O(N·S(N))，没有固定 h 后再交换极限的漏洞。

真素数幂的总体加权 Λ 质量≪√N log N，每条剩余类中的加权 Λ 质量≪log N。因此至少一个变量为真素数幂的全部配对贡献≪√N log²N，可吸收进上述界。

### 精确的公共矩阵

定量素数定理及分部积分给出 D=N log N·C+O(N)，其中：

```math
C=
\begin{pmatrix}
1/15&1/210\\
1/210&1/1365
\end{pmatrix},
\qquad
C_{ij}=\int_0^\infty\frac{u^{i+j}}{(1+u)^{16}}\,du,
\qquad
\det C=\frac1{38220}.
```

排除 p|N 的素数幂只改变 O(log²N)。以 1/φ(N) 归一化的奇偶 Gram 矩阵满足精确恒等式：

```math
G_\pm^S=\frac12(U\pm V),\qquad
G_+^S-G_-^S=V.
```

公共 D/2 以及共同的同向非对角部分都精确消去。剩余矩阵通常不是迹为零。

使用第五轮正规化显式公式，主字符只出现在偶字符族。设 M=N(1/7,1/42)^t，其秩一修正为：

```math
\begin{aligned}
\widetilde G_+
&=\frac12(U+V)-\frac{MM^*}{\varphi(N)}
+O_A(N/\log^A N),\\
\widetilde G_-
&=\frac12(U-V)+O_A(N/\log^A N).
\end{aligned}
```

这里没有额外的 1/2。即使随后删掉 q=1 的零点块，这个从真实 Λ 的主字符矩转移而来的秩一项仍须保留。

奇异级数与 Euler 因子的比较为：

```math
C_2\frac N{\varphi(N)}
\le\mathfrak S(N)\le\frac N{\varphi(N)}
\ll\frac{\log N}{\log\log N}=o(\log N),
\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
```

因此，无条件正规化版本，以及 GRH 下的大导子短窗口版本，均有相应的共同主项：

```math
\boxed{\;
G_\pm=\frac{N\log N}{2}\,C
+O\!\left(N\mathfrak S(N)\right).
\;}
```

第五轮的高度与导子转换在每个矩阵元中同样有效，代价为 O(N/log¹⁰N)。这使公共 N log N 项的抵消与谱窗口截断兼容。

## 6.4 完整二次型逐字符取绝对值也会损失 log N

令 A=[[2,−1],[−1,0]]，Q(z)=z*Az。由于 tr(AC)=13/105，得到：

```math
\frac1{\varphi(N)}
\sum_{\substack{q\mid N,\ q>Q_0\\\psi\bmod q\ {\rm primitive}\\\psi(-1)=+1}}
Q(Z_\psi)
=
\frac{13}{210}N\log N+O(N\mathfrak S(N)),
```

```math
\frac1{\varphi(N)}
\sum_{\substack{q\mid N,\ q>Q_0\\\psi\bmod q\ {\rm primitive}\\\psi(-1)=-1}}
Q(Z_\psi)
=
\frac{13}{210}N\log N+O(N\mathfrak S(N)).
```

这里 Zψ=(Z0,ψ(N;T_N),Z1,ψ(N;T_N))，本显示版本假设 GRH；无条件版本使用正规化有限零点和并保留全部导子。

因为 Q(z)=2|z0−z1/2|²−|z1|²/2，所以 |Q(z)|≤Q(z)+|z1|²。于是完整二次型的绝对和有明确双边界：

```math
\boxed{\;
\frac{13}{105}N\log N-O(N\mathfrak S(N))
\le
\frac1{\varphi(N)}\sum_{\substack{q\mid N\\q>Q_0}}\sum_{\psi\bmod q}^{*}
|Q(Z_\psi)|
\le
\frac{34}{273}N\log N+O(N\mathfrak S(N)).
\;}
```

这加强了第五轮的障碍结论：即使先在每个字符内部保留完整 Q，再对字符逐项取绝对值，结果仍为 Θ(N log N)。这里没有声称绝对和的精确首项是 13/105。

另一方面，保留奇偶符号后的谱量已经满足：

```math
\widetilde{\mathcal Z}_N=O(N\mathfrak S(N))
\quad\text{无条件},\qquad
\mathcal Z_N^{\mathrm{hi}}=O(N\mathfrak S(N))
\quad\text{在 GRH 下}.
```

这是去掉对数损失的双边数量级控制，尚不足以决定主项尺度上的符号和余量。

## 6.5 原权重负层的明确上界

本节无条件成立。对 n+m=hN，权重为 (2−h)w0(n/N)w0(m/N)。h=1 层非负，h=2 层严格为零，h≥3 层非正。令 T_N^- 为全部负层绝对值，则 H_N≥−T_N^-。

细化固定长度分块：令 n∈I_{r−1}、m∈I_{s−1}，则 h=r+s−1。写 n/N=r−1+t，m/N=s−t，0<t<1，有：

```math
(1+n/N)(1+m/N)=(r+t)(s+1-t)
\ge rs+\min(r,s).
```

这是凹二次函数在区间端点取得最小值。因此对 h≥3 的负层，结合统一的 8+o(1) 上界筛和 S(hN)≤h·S(N)，得到：

```math
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{T_N^-}{N\mathfrak S(N)}
\le 8\mathcal C,\qquad
\mathcal C=
\sum_{h\ge3}h(h-2)
\sum_{r=1}^{h}
\frac1{\left[r(h+1-r)+\min(r,h+1-r)\right]^8}.
```

这里的极限交换已经核对：真实对数权增加的因子为 (1+log r/log N)(1+log s/log N)。当 r≤s 时，原项至多 4r^{-8}s^{-6}；乘上 (1+log r)(1+log s) 仍可求和，故支配收敛适用。至少一个变量为真素数幂时，负权绝对值≤w1w0+w0w1，全部贡献为 O(√N log²N)=o(N·S(N))。 非单位配对及区间端点也由已证的 O(ω(N)log²N) 修正和真素数幂预算覆盖，均在选取 1/640 的余量之前吸收。

常数不依赖数值积分，可以用有限有理和加解析尾界认证。取 H=32；利用对称性和 h+2−r≥(h+3)/2，得到：

```math
\sum_{r=1}^{h}
\left[r(h+1-r)+\min(r,h+1-r)\right]^{-8}
\le\frac{512\zeta(8)}{(h+3)^8}.
```

再用 ζ(8)≤8/7：

```math
\mathcal C-\mathcal C_{32}
\le\frac{4096}{35\cdot32^5},
\qquad
\mathcal C_{32}
=\sum_{h=3}^{32}h(h-2)
\sum_{r=1}^{h}
\left[r(h+1-r)+\min(r,h+1-r)\right]^{-8}.
```

525 项有限有理计算及尾界满足：

```math
\mathcal C_{32}<\frac{171851}{10^9},\qquad
\frac{4096}{35\cdot32^5}<\frac{3488}{10^9},\qquad
\mathcal C<\frac{175339}{10^9}<\frac1{5600}.
```

因此 limsup≤8C<1/700。选取保留余量的 1/640，就得到对所有充分大偶数 N 的无条件单边界：

```math
\boxed{\;
H_N\ge-\frac{N\mathfrak S(N)}{640}.
\;}
```

这一步只使用正层非负和负层的上界筛，不含任何 Goldbach 正下界假设。

## 6.6 已证的异标签相关下界，以及仍缺的正余量

把 6.5 的无条件下界接入 6.1 的 GRH 有限谱公式。取 N 足够大，使谱误差绝对值≤N·S(N)/2560，利用 1/640+1/2560=1/512，得到：

```math
\boxed{\;
\mathcal R_N^{\mathrm{off}}
\ge
c_\Gamma N
-\frac{5N^2}{147\varphi(N)}
-\frac{N\mathfrak S(N)}{512}
\quad\text{在 GRH 下}.
\;}
```

这是一条已经证明的相关和单边界。它并非对所有偶数都为正，因为 N/φ(N) 会变化。例如 N=2^k 时，N/φ(N)=2 且 S(N)=2C2<2，所以对充分大的 k：

```math
\mathcal R_N^{\mathrm{off}}
\ge
\left(c_\Gamma-\frac{10}{147}-\frac1{256}\right)N
>\frac N{20}
\qquad(N=2^k,\ \text{GRH}).
```

因此在这个子序列上，将异标签相关假设为 o(N) 已与当前已证估计矛盾；不需要先假设 Goldbach 下界。

但第五轮选定的充分判据要求更强的估计：

```math
\boxed{\;
\mathcal R_N^{\mathrm{off}}
\ge
c_\Gamma N
-\frac{5N^2}{147\varphi(N)}
+\frac{3N\mathfrak S(N)}{8192}.
\;}\qquad\text{仍待证明}
```

若该下界成立，扣除 O(N/log¹⁰N) 后，仍得 H_N≥N·S(N)/4096，继而得到此前的加权 Goldbach 下界及素数对计数结论。已证下界与这个充分判据之间的预算差是：

```math
\left(\frac1{512}+\frac3{8192}\right)N\mathfrak S(N)
=\frac{19}{8192}N\mathfrak S(N).
```

这个差是两条界之间的差，不是对真实相关和距离目标的估计，也不能靠数值常数调整自动补齐。现有负层上界没有提供 h=1 层所需的正质量。下一项需要的新输入，是能把异标签零点相关推过上述阈值的正相关估计。

## 6.7 来源与复核

统一双素数上界核对自 Montgomery–Vaughan, [Multiplicative Number Theory I: Classical Theory](https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf)，§3.4：式 (3.36)、Theorem 3.13、Corollary 3.14。后者明确一致于位移 r；反射形式在本轮用相同局部根数与 Selberg 权重单独推导。基础筛不等式也可见 Vaughan 的[作者讲义 Chapter 4](https://personal.science.psu.edu/rcv4/571s25/Class571-04.pdf)。

Guinand–Weil 公式及其 Fourier 归一化核对自 Chirre–Hagen–Simonič, [Conditional estimates for the logarithmic derivative of Dirichlet L-functions](https://arxiv.org/pdf/2206.00819)，Lemma 8。该版本明确假设 GRH；本轮没有将它当作无条件的临界线零点公式。局部零计数与定量素数定理继续使用第五轮已核对的作者书稿。

复核包括：统一筛的参数范围与常数 8、所有无限块的支配收敛、真素数幂误差、奇偶矩阵归一化和主字符秩一项、Weil 核解析条带、Gamma 奇偶差的符号与 1/4 系数、导子项精确抵消、非本原坏素数边界、零点重数约定、有限窗口转换，以及负层有理常数证书。cΓ 已由精确符号计算与独立数值积分交叉核对；关键推导另经独立审查。本轮未获得最终 Goldbach 下界，也不主张这些标准方法应用的文献首创性。
