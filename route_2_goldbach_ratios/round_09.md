# 第九轮：正紧支撑标量核、精确自对角与短区间正余量

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮保留第八轮的全部结论，另构造一条正紧支撑权重分支。新权重精确只检测 n+m=N，谱核为标量的秩一半正定核；代价是有限高度回到 O(log log N)。在 GRH 下继续删除低导子、低阶字符和中心零点，得到总误差 O(NloglogN/logN) 的有限谱公式。还由已有中央 Goldbach 均方定理得到几乎处处的线性正余量，并由 RH 下 Selberg 积分证明每个 Clog²N 长度区间内都有一个达到线性余量的偶数。指定偶数的逐点余量仍未证明；以下不把改换权重后的常数与第八轮直接相减。

## 9.1 用正的 Mellin 卷积精确选取第一层

```math
L=\log N,\quad
a=\frac13,\quad b=\frac23,\quad c=\log\frac98,\qquad
k=k_N=2\left\lceil24\log L\right\rceil,\qquad
T_N=\frac{2k_N}{c}=O(\log\log N).
```

取 V_k 为 k 个独立均匀分布于 [−c/k,c/k] 的变量之和。这里的概率只是定义一个显式确定权重的积分记号，不是对素数或零点作随机模型假设。令：

```math
Z_k^{\rm norm}=\mathbb E e^{V_k/2}
=\mathbb E e^{-V_k/2},\qquad
f_k(u)=\frac{\mathbb E\!\left[e^{-V_k/2}
\mathbf1_{[a,b]}(ue^{-V_k})\right]}{Z_k^{\rm norm}}.
```

由于倾斜后的测度 e⁻ᵛᐟ²dP(v)/Z_k^{norm} 仍为概率测度，权重是区间指示函数的正平均。支撑、平台和两个矩都可精确计算：

```math
0\le f_k\le1,\qquad
\operatorname{supp}f_k=\left[\frac8{27},\frac34\right],\qquad
f_k(u)=1\quad\left(\frac38\le u\le\frac{16}{27}\right),
\qquad
\int_0^\infty f_k(u)\,du=\frac13,\quad
\int_0^\infty f_k(u)\frac{du}{u}=\log2.
```

f_k 先单调上升、再恒为 1、最后单调下降，因此 TV(f_k)=TV(f_k²)=2，独立于 k。有限 k 时它为 C^{k−1}，不声称是 C∞。它依赖 N 的部分全部由 k_N 明确给定。定义新的算术量：

```math
\mathcal G_N
=\sum_{n+m=N}\Lambda(n)\Lambda(m)
f_{k_N}(n/N)f_{k_N}(m/N).
\qquad
0\le\mathcal G_N\le R_\Lambda(N).
```

若两个权重非零，则 16N/27≤n+m≤3N/2。这个区间内唯一的正 N 倍数就是 N，故下式是精确恒等式，没有负层预算，也没有权重近似误差：

```math
\boxed{
\mathcal G_N
=\sum_{N\mid n+m}\Lambda(n)\Lambda(m)
f_{k_N}(n/N)f_{k_N}(m/N).
}
\qquad
f_k(u)f_k(1-u)=1
\quad\left(\frac{11}{27}\le u\le\frac{16}{27}\right).
```

## 9.2 整函数 Mellin 核与 O(log log N) 截断

```math
\Phi_k(s)=\int_0^\infty f_k(u)u^{s-1}\,du
=\frac{b^s-a^s}{s}M_k(s),\qquad
M_k(s)=
\frac{\left[\dfrac{\sinh(c(s-\frac12)/k)}
{c(s-\frac12)/k}\right]^k}
{\left[\dfrac{\sinh(c/(2k))}{c/(2k)}\right]^k},
\qquad
M_k(0)=M_k(1)=1,\quad M_k(1-s)=M_k(s).
```

s=0 的表面奇点可去，所以 Φ_k 整函数。这比原有理核少了一个需要正规化的 Mellin 极点。对任意固定竖条带，以下估计的隐含常数独立于 k：

```math
|\Phi_k(\sigma+it)|
\ll_{\sigma_0,\sigma_1}
\frac1{1+|t|}
\min\left\{1,\frac{k}{c|t|}\right\}^{k},
\qquad \sigma_0\le\sigma\le\sigma_1.
```

证明只需 |sinh(x+iy)/(x+iy)|≤e^{|x|}min(1,1/|y|)，以及区间 Mellin 核 (b^s−a^s)/s 的 1/(1+|t|) 衰减。偶数 k 使 M_k 在临界线上非负，但 Φ_k 本身一般仍为复数，不能把这一点误作零点项逐项非负。

按重数的零点计数 Nχ(U)≪Ulog(q(U+2)) 与分部求和给出，对于 q≤N、GRH 零点及 T≥max(1,k/c)：

```math
\sum_{|\gamma|>T}|N^\rho\Phi_k(\rho)|
\ll\sqrt N\left(\frac{k}{cT}\right)^k
\left(\log(q(T+2))+\frac1k\right).
\qquad
k=k_N,\ T=T_N
\Longrightarrow
\sum_{|\gamma|>T_N}|N^\rho\Phi_{k_N}(\rho)|
\ll\sqrt N\,L^{-32}.
```

所选 k_N 满足 2⁻ᵏ≤L^{−48log2}，其中 48log2>33。先证明绝对收敛的完整零点公式，再截断其级数，因此 T_N 不必避开零点；恰在端点的零点按重数保留即可。

## 9.3 从真实素数和到标量平方

以下先在完整模 N 字符族上工作。χ* 表示 χ 诱导的原始字符，qχ 为其导子。定义：

```math
S_\chi=\sum_n\Lambda(n)\chi(n)f_{k_N}(n/N),
\qquad
Z_\chi=\sum_{\rho_{\chi^*}}N^\rho\Phi_{k_N}(\rho),
\qquad
\mathbb E_{\rm par}X_\chi=
\frac1{\varphi(N)}\sum_{\chi\bmod N}\chi(-1)X_\chi.
```

对原始字符，显式公式精确为主极点 N/3、非平凡零点和以及平凡零点和。偶的非主原始字符在 0 点的平凡零点贡献 −Φ_k(0)=−log2；奇字符的平凡零点总贡献为 O(N⁻¹)，ζ 的为 O(N⁻²)。支撑远离 0 使所有这些界对 k 一致。

从原始字符改成模 N 诱导字符时，必须减去 p|N 处的 Euler 项。支撑之比 81/32<3，故每个 p≥3 至多出现一个幂次，p=2 至多出现两个；该修正的绝对值不超过 log(2N)。于是：

```math
S_\chi
=\mathbf1_{\chi=\chi_0}\frac N3-Z_\chi+\mathcal E_\chi,
\qquad
|\mathcal E_\chi|\ll L.
\qquad
\mathbb E_N|Z_\chi|^2\ll NL.
```

单位部分由字符正交得到 Epar|Sχ|²。非单位整数对只能是同一素数的两个幂；当前支撑允许同幂，或底数为 2 的相邻幂，故全部非单位贡献为 O(L²)。主极点交叉项及显式公式误差由平均平方控制，得到：

```math
\boxed{
\mathcal G_N=
P_N^{\rm box}+\mathbb E_{\rm par}|Z_\chi|^2
+O\!\left(\sqrt N\,L^{3/2}+L^2\right),
\qquad
P_N^{\rm box}=\frac{N^2}{9\varphi(N)}.
}
```

这里每个字符内部都是一个绝对值平方。原二维 Hermitian 型内部的不定性已经移除；字符外部的 χ(−1) 符号仍然保留，不能据此推出整个奇偶差为正。

## 9.4 自对角的精确算式与显式常数

```math
\mathfrak c_k=
\frac14\int_{\mathbb R}
|\Phi_k(\tfrac12+it)|^2\operatorname{sech}(\pi t)\,dt
=
\frac12\int_0^\infty\!\!\int_0^\infty
\frac{f_k(u)f_k(v)}{u+v}\,du\,dv>0.
\qquad
I_k=\int_0^\infty f_k(u)^2\,du,\quad
J_k=\int_0^\infty f_k(u)f_k(2u)\,du.
```

两个表示的等价来自 sech 的 Fourier 变换；也可写成 ½∫₀∞(∫₀∞f_k(u)e⁻ˣᵘdu)²dx。令 N=2^νm、m 为奇数，按编号计的完整自对角有以下精确公式：

```math
D_N
:=N\mathbb E_{\rm par}\sum_\lambda
|\Phi_{k_N}(\tfrac12+i\gamma_\lambda)|^2
=-\mathfrak c_{k_N}N
-\frac{N[\Lambda(N)+\Lambda(N/2)]}{\varphi(N)}I_{k_N}
+\frac{2N\log2}{3\varphi(N)}
-\frac{2N\log2}{\varphi(2^\nu)}
\mathbf1_{m\mid3}\,J_{k_N}.
```

这次一层算式的素数端特别短。Φ_k(s)Φ_k(1−s) 的逆 Mellin 核是 ∫f_k(u)f_k(xu)du，支撑在 [32/81,81/32]；整数 prime power 只剩 n=2。其原始诱导字符奇偶平均为 1_{m|3}/φ(2^ν)，所以大 N 时仍可能在 2 的幂和 3 倍的 2 的幂上出现，不能直接删成零，但其总贡献为 O(1)。

导子项只在 N=2^a 或 N=2p^a 时可能非零，且此时 N/φ(N)≤3。主字符极点项保留 Φ_k(0)=log2 和 Φ_k(1)=1/3。因此精确公式也给：

```math
D_N=-\mathfrak c_{k_N}N+O(\log N).
```

相应区间指示函数的极限常数可以闭式算出，并且卷积误差有一个不依赖数值积分的上界：

```math
\mathfrak c_{\rm box}
=\frac12\int_{1/3}^{2/3}\int_{1/3}^{2/3}
\frac{du\,dv}{u+v}
=\frac13\log\frac{32}{27}
=0.056633012265132426\ldots,
\qquad
0<\mathfrak c_{\rm box}-\mathfrak c_k
\le\frac{c^2}{108k}.
```

证明最后一个界：sinc²x≥1−x²/3，以及 (y/sinh y)²≥1−y²/3，给出 1−|M_k(1/2+it)|²≤c²(t²+1/4)/(3k)。又区间 Mellin 核 G(s)=(b^s−a^s)/s 满足下列精确积分，代入即得。

```math
\left(t^2+\frac14\right)|G(\tfrac12+it)|^2
=1-\frac{2\sqrt2}{3}\cos(t\log2),
\qquad
\int_{\mathbb R}
\left(t^2+\frac14\right)|G(\tfrac12+it)|^2
\operatorname{sech}(\pi t)\,dt
=\frac19.
```

有限公式中保留精确的 c_k，不把它换成极限常数；否则会额外引入 O(N/k) 的误差。这两个常数均与前八轮的 cΓ,α 不同。

## 9.5 同时平滑中心减项，保留精确消去与快速尾部

```math
B=\frac L2,\quad
h_B(t)=\left(\frac{\sin(Bt/2)}{Bt/2}\right)^2,\quad
S_k(t)=\left(\frac{\sin(ct/k)}{ct/k}\right)^k,\quad
\eta_N(t)=h_B(t)S_{k_N}(t),\quad
Y_\chi^\eta=\sum_\lambda\eta_N(\gamma_\lambda),
\qquad a_N=\Phi_{k_N}(1/2).
```

本轮把中心减项也乘上同一个正平滑因子。偶数 k 保证 0≤η_N≤h_B，且 η_N(0)=1。由于 S_k(t)=Z_k^{norm}M_k(1/2+it)，新核有精确因式分解：

```math
\beta_N^\circ(t)
=e^{itL}\Phi_{k_N}(\tfrac12+it)-a_N\eta_N(t)
=M_{k_N}(\tfrac12+it)
\left[e^{itL}G(\tfrac12+it)-G(\tfrac12)h_B(t)\right],
\qquad \beta_N^\circ(0)=0.
```

这一改动需要重新检查第八轮的有符号矩，不能直接沿用未平滑的中心结论。η 的 Fourier 变换是三角核与 V_k 的分布卷积。对应短多项式 Pη 的系数为下式；n≥2 时 log n>c≥|V_k|，所以没有遗漏绝对值的分支。

```math
P_\chi^\eta
=\sum_{\substack{n\le e^{B+c}\\(n,N)=1}}
\frac{\Lambda(n)}{\sqrt n}\,
w_\eta(\log n)\chi(n),
\qquad
w_\eta(y)=\mathbb E\left(1-\frac{|y-V_k|}{B}\right)_+,
\qquad e^{B+c}=\frac98\sqrt N.
```

正交性仍给 EparPη=Epar|Pη|²=0。对于 Epar(Pη)²，乘积上界为 81N/64<2N，所以只可能 nm=N−1。两个端点距离 B+c−log n 与 B+c−log m 的和为 2c+log(N/(N−1))，由此系数乘积不超过 CΛ(n)Λ(m)/(√N B²)。再用 Σ_{d|N−1}Λ(d)Λ((N−1)/d)≤log²(N−1)，得到 |Epar(Pη)²|≪N⁻¹ᐟ²；不把这一端点项误写成精确为零。

导子系数变为 B⁻¹(1−E|V_k|/B)，主常数为 2+O(1/(B√k))。主字符极点只多一个有界因子 Z_k^{norm}；Gamma 项仍仅依赖奇偶，短 Euler 修正与导子缺额的均方界不变。因此完整零点和满足：

```math
\mathbb E_N(Y_\chi^\eta)^2\ll1,\qquad
\left|\mathbb E_{\rm par}(Y_\chi^\eta)^2\right|
\ll\frac{1+\log L}{L}.
```

混合项利用紧支撑直接展开。EparSχ=E_NSχ=0，因为支撑内没有模 N 的 ±1 剩余类。对导子缺额 Dχ=log(N/qχ)，分解 Dχ=Σ_{p^ν||N}log p Σ_{r=1}^ν1_{χ可降到模N/pʳ}；每个投影的字符比例 φ(d)/φ(N) 抵消相应剩余类 O(N/d+1) 的点数，给 Epar(DχSχ)=O(L²)。短 Euler 修正通过局部主字符投影也给 O(L²)。Pη 与 S 的乘积只剩乘法反射 mn≡−1 mod N；加法反射 m+n=N 因 3N/4+(9/8)√N<N 而不可能。由此：

```math
\left|\mathbb E_{\rm par}Y_\chi^\eta Z_\chi/\sqrt N\right|
\ll
\frac{\sqrt N}{\varphi(N)}
+\frac L{\sqrt N}
+\frac{N^{-1/4}}L
+\frac{N^{3/4}}{\varphi(N)L^2},
\qquad
\boxed{
\mathbb E_{\rm par}|Z_\chi-\sqrt N a_NY_\chi^\eta|^2
=\mathbb E_{\rm par}|Z_\chi|^2
+O\!\left(\frac{N(1+\log L)}L\right).
}
```

按编号自对角只改变 O(N/L)。交叉一层检验的逆 Mellin 支撑在 [(64/243)√N,(27/32)N^{3/2}]，故导子项为零；奇偶 Gamma 项为 O(1/L)，单位素数、非本原 Euler 项和 q=1 极点均更小。η_N² 的 Fourier 支撑为 [−L−2c,L+2c]：奇偶投影后的单位素数端仍只可能 n=N−1。此时三角卷积的三次端点界为 O_c(B⁻⁴)，不能沿用未平滑时额外的 N⁻³；对应素数项 O(L/(√N B⁴)) 仍足够小。两个一层检验因此给：

```math
N\mathbb E_{\rm par}\sum_\lambda
|\beta_N^\circ(\gamma_\lambda)|^2
=-\mathfrak c_{k_N}N+O(N/L).
```

取与第七、八轮相同的 Q0=floor(φ(N)/(τ(N)L¹⁴))，保留 q>Q0 和 ord(ψ)>L。新的逐字符绝对界含 log(k+2)：|Zχ|≪√N Llog(k+2)。低导子删区的安全界为 O(Nlog²(k+2)/L¹²)，或较粗的 O(N/L¹⁰)；不沿用一个未证明对 k 一致的 O(N/L¹²)。低阶整族误差仍为 N^{1/2+o(1)}。以上中心比较均先在完整字符族证明，再进行删区。

```math
\sum_{|\gamma|>T_N}|\beta_N^\circ(\gamma)|
\ll 2^{-k_N}\log(q(T_N+2)),\qquad
\sum_{|\gamma|>T_N}|\beta_N^\circ(\gamma)|^2
\ll \frac{4^{-k_N}}{T_N}\log(q(T_N+2)).
```

由于中心减项也带有 S_k，有限高度尾部恢复了 2⁻ᵏ 的快速衰减，没有额外的 h_B 慢尾。总误差现在可以统一写成 O(N(1+log L)/L)，对增长的 k_N 一致；相较只写 o(N)，这给出了明确的消失速率。

## 9.6 非中心标量有限公式与当前充分目标

令 F_N 为 q|N、q>Q0、ord(ψ)>L 的原始字符族；每个零点按重数编号，异标签允许同一非零纵坐标重复。定义：

```math
\mathcal C_N^\circ
=
\frac N{\varphi(N)}
\sum_{\psi\in\mathcal F_N}\psi(-1)
\sum_{\substack{\lambda\ne\kappa\\
0<|\gamma_\lambda|,|\gamma_\kappa|\le T_N}}
\beta_N^\circ(\gamma_\lambda)
\overline{\beta_N^\circ(\gamma_\kappa)}.
\qquad
\boxed{
\mathcal G_N
=\frac{N^2}{9\varphi(N)}
-\mathfrak c_{k_N}N+\mathcal C_N^\circ
+O\!\left(\frac{N(1+\log\log N)}{\log N}\right).
}
```

每个字符的核 β(t)barβ(u) 为秩一半正定核。完整字符总和仍有 ψ(−1)；异标签块本身也不能直接套用完整平方的非负性。由算术端 G_N≥0，当前对每个充分大偶数的已证下界是：

```math
\mathcal C_N^\circ
\ge
\mathfrak c_{k_N}N-\frac{N^2}{9\varphi(N)}-o(N).
```

这条界来自算术非负性，没有产生严格正余量。一个明确的充分目标可取：

```math
\boxed{
\mathcal C_N^\circ
\ge
\mathfrak c_{k_N}N-\frac{N^2}{9\varphi(N)}+\frac N{48}.
}
\qquad\text{尚未对全体充分大偶数证明}
```

在相应 GRH 与该目标成立的条件下，总误差最终小于 N/96，因而 G_N≥N/96。扣除 O(√Nlog²N) 的真素数幂后，有序素数对数至少为 N/(192log²N)。这将给出所有充分大偶数的两素数表示；完整强哥猜还需要与明确的有限核验区间衔接。本轮尚未证明该逐点目标。

## 9.7 标量正性仍差什么：精确的奇偶能量恒等式

这个权重的支撑长度小于 N，同一模 N 剩余类不可能容纳两个不同的支撑整数。令 D_N^arith 为单位部分的算术对角，G_N^× 为单位部分的 G_N，则下面两式无条件且精确：

```math
D_N^{\rm arith}
=\sum_{(n,N)=1}\Lambda(n)^2f_{k_N}(n/N)^2,
\qquad
\frac1{\varphi(N)}\sum_{\chi(-1)=+1}|S_\chi|^2
=\frac12(D_N^{\rm arith}+\mathcal G_N^\times),
\qquad
\frac1{\varphi(N)}\sum_{\chi(-1)=-1}|S_\chi|^2
=\frac12(D_N^{\rm arith}-\mathcal G_N^\times).
```

在 GRH 下，将主极点与显式公式误差分开。这里暂用未做中心减项的完整 Zχ，并记 A±=φ(N)⁻¹Σ_{χ(−1)=±1}|Zχ|²，得：

```math
A_+
=\frac12D_N^{\rm arith}+\frac12\mathcal G_N-P_N^{\rm box}+o(N),
\qquad
A_-=\frac12D_N^{\rm arith}-\frac12\mathcal G_N+o(N),
\qquad
D_N^{\rm arith}
=NL I_{k_N}
+N\int f_{k_N}(u)^2\log u\,du
+O(\sqrt N\,L^3).
```

I_k≥47/216 且 I_k→1/3，故两类能量有共同的 NlogN 对角，而所需差额为 N 量级。A±≥0 只给 G_N≥2P_N^box−D_N^arith+o(N)，右侧最终为负；它不提供所需的严格正余量。真正待证的是奇偶能量差的单侧控制。此处使用的是真实素数和的精确恒等式，没有另造不保留 Euler 结构的模型反例。

## 9.8 中央素数区间的几乎处处正余量

换成紧支撑权重以后，不能直接从全区间 RΛ(N)≥N·S(N)/2 推出 G_N 有正下界；表示可能落在新支撑之外。本轮改用 Coppola–Laporta 1995 年的原始定理，其对象本来就是随 N/2 移动的中央区间。

```math
R_U(N)
=\sum_{\substack{n+m=N\\|n-N/2|<U\\|m-N/2|<U}}
\Lambda(n)\Lambda(m),
\qquad
\sum_{\substack{X<N<2X\\2\mid N}}
|R_U(N)-2U\mathfrak S(N)|^2
\ll_{\varepsilon,A} XU^2(\log X)^{-A},
\quad X^{5/8+\varepsilon}<U<X.
```

取固定 ε=1/16、U=ceil(X/12)。对充分大的 X，U<5X/54≤5N/54；中央区间全部位于新权重乘积为 1 的平台中，因此 G_N≥R_U(N)。又 U≥N/24，Chebyshev 不等式给：

```math
\boxed{
\#\left\{N\in(X,2X]:2\mid N,\
\mathcal G_N<\frac{N\mathfrak S(N)}{24}\right\}
\ll_A\frac{X}{(\log X)^A}.
}
```

这条算术结论无条件，适用于本轮随 N 变化的 f_k，因为只用了共同平台，没有要求对变化的平滑复杂度另证圆法一致性。对每个另满足 GRH_N 的好 N，谱公式给 C_N°≥c_kN−P_N^box+N·S(N)/24−o(N)，从而跨过第 9.6 节的 N/48 目标。没有把第八轮全区间的 GRH 例外集指数 X^{1/2+ε} 无证明地搬到这个中央权重上。

## 9.9 RH 下每个 Clog²N 区间都含有一个线性余量点

这一节的算术结论只需要 ζ 的 RH。输入是 Selberg 短区间均方估计；Languasco–Perelli 1994 年论文第 307 页式 (1) 明确记载该估计，其 Corollary 1 给出经典的 Clog²N Goldbach 数间隔结论。这里另给适配本轮中央平台和线性计数余量的推导。

```math
\int_1^X
|\psi(t+h)-\psi(t)-h|^2\,dt
\ll Xh(\log X)^2.
\qquad
I=[5X/12,7X/12],\quad
h=\lceil K\log^2X\rceil,\quad
A_h(t)=\vartheta(t+h)-\vartheta(t).
```

取 K 为充分大的固定常数。将 ψ 换成只计素数的 θ 是合法的：真素数幂差 D(t) 满足 D≤(h+1)log(2X)，且 ∫_I D≪h√X，所以 ∫_I D²≪h²√XlogX=o(Xhlog²X)。故有某个绝对常数 C_S 使：

```math
Q=\int_I|A_h(t)-h|^2\,dt
\le C_SXh\log^2X.
\qquad
\int_I A_h(t)A_h(X-t)\,dt
\ge |I|h^2-2h\sqrt{|I|Q}-Q.
```

I 在 t→X−t 下不变。选 K 使 Q/(|I|h²)≤1/100，右侧至少为 Xh²/12。乘积中的每个素数对满足 X<p+q≤X+2h，且 p、q 均在 [5X/12,7X/12+h]。当 h≤X/108 时，对 M=p+q 有 p/M、q/M∈[11/27,16/27]，新权重恰为 1。每个有序素数对被 t 积分计入的长度至多 h，因此：

```math
\sum_{\substack{X<M\le X+2h\\2\mid M}}
\mathcal G_M^{\rm prime}
\ge\frac{Xh}{12}.
```

对整数 X 和整数 h，区间中恰有 h 个偶数。于是至少有一个 M 满足 G_M^prime≥X/12≥M/24。由此得到：

```math
\boxed{
\text{RH}\ \Longrightarrow\
\exists C>0,\ \forall\text{充分大整数 }X,\
\exists\text{偶数 }M\in(X,X+C\log^2X]:
\quad \mathcal G_M^{\rm prime}\ge\frac M{24}.
}
```

这是每个短区间中存在一个好点，不是对区间内每个偶数的结论。好点上的有序素数对数直接至少为 M/(24log²M)，因为这里从头使用 θ、只计实际素数。若再对该 M 的整除导子族假设 GRH，就得到 C_M°≥c_kM−P_M^box+M/24−o(M)，也跨过 N/48 的谱充分目标。起点 X 的整除导子族 GRH 不能自动替代好点 M 的相应假设。

## 9.10 为什么把窗口缩到单个偶数时，Cauchy 控制失效

上节损失由 Q/(|I|h²) 决定。要让求和区间只含一个指定偶数，可以考虑固定 0<h<1；但这时真实素数本身的对角项已经给出一个精确障碍。不同素数对应的 [p−h,p) 互不相交，故：

```math
\int_I A_h(t)^2\,dt
=h\sum_{p\in I}(\log p)^2+O(h\log^2X),
\qquad
\int_I A_h(t)\,dt
=h\sum_{p\in I}\log p+O(h\log X),
\qquad
Q\sim |I|h\log X,
\quad
\frac{Q}{|I|h^2}\sim\frac{\log X}{h}\to\infty.
```

因此，改进 Selberg 上界的常数不能让同一个 Cauchy 下界处理孤立系数；其误差由实际存在的素数对角主导。所缺的是保留反射结构的单侧协方差估计：

```math
\int_I
(A_h(t)-h)(A_h(X-t)-h)\,dt.
```

这与第 9.7 节的 NlogN 公共能量和 N 级奇偶差是同一尺度失配的两种表达。这里仅定位这条具体的均方加 Cauchy 推进方式的停止处，不宣称所有可能的放大方法都不可能。附近好点也不能直接移到指定 N；两点计数之差含 Λ(N+r−n)−Λ(N−n) 的反射相关，仍需新的单侧比较。

## 9.11 结果对照、条件边界与来源

| 项目 | 第八轮固定权重分支 | 第九轮紧支撑分支 |
| --- | --- | --- |
| 整数加法层 | h=1 正层，h≥3 负层有明确预算 | 精确仅 h=1，无负层 |
| 字符内部谱核 | 两坐标 Hermitian 型 | 标量秩一半正定核 |
| 权重 | 固定权重及固定解析平滑 | k_N≈log log N 的显式正 Mellin 卷积 |
| 有限高度 | O(log log log N) | O(log log N) |
| 中心零点 | 新核精确消去 | 同步平滑后精确消去，保留快速尾部 |
| 新分支总误差 | 原权重比较采用固定比例预算 | O(NloglogN/logN) |
| 自对角 | −cΓ,αN | −c_kN，有完整有限修正公式 |
| 当前逐点信息 | 已证负余量及经典例外集外正余量 | G_N≥0 对应基线 −o(N)，仍缺严格正余量 |
| 几乎处处正余量 | 全区间半主项输入 | 中央区间原始均方输入，G_N≥N·S(N)/24 |
| 短区间覆盖 | 未在该分支单列 | RH 下每个 Clog²N 区间有 G_M^prime≥M/24 的好点 |
| 全体充分大偶数 | 未证明 | 未证明 |

本轮真正减少的是核本身的符号复杂度，并把已证正余量覆盖从几乎处处推进到每个对数平方长度区间都有好点。它没有给出指定例外偶数的正余量。标量核半正定不等于奇偶字符差非负；本轮没有证明所需的 fixed-conductor 2/2 Ratios 估计。

一层公式及 Fourier 规范：[Chirre–Hagen–Simonič, Conditional estimates for the logarithmic derivative of Dirichlet L-functions](https://arxiv.org/pdf/2206.00819), Lemma 8。按重数零点计数：[Bennett–Martin–O’Bryant–Rechnitzer, Counting zeros of Dirichlet L-functions](https://personal.math.ubc.ca/~bennett/BeMaObRe-MathComp-2021.pdf)。本轮正卷积、统一 k 估计、精确自对角及中心减项的推导已列在正文，不把它们说成引用论文中已经陈述的结论。

中央均方输入：[Coppola–Laporta, On the representation of even integers as sum of two almost equal primes](https://www.giovannicoppola.name/files/articoli/8_giovanni_coppola_number_theory_seminar_politecnico_torino_245.pdf), Rend. Sem. Mat. Univ. Pol. Torino 53 (1995), 245–252，Theorem 1，第 246 页。短区间输入：[Languasco–Perelli, On Linnik’s theorem on Goldbach numbers in short intervals and related problems](https://www.numdam.org/item/10.5802/aif.1399.pdf), Ann. Inst. Fourier 44 (1994), 307–322，式 (1) 与 Corollary 1。二者都是既有结果；本轮给出其对当前中央权重与有限谱余量的具体推论，不主张新的 Goldbach 例外集或间隔纪录。

Ratios 条件范围继续核对 [Gou–Wang–Xu, Landau’s problems through ratios of L-functions](https://arxiv.org/html/2611.18825v1), §1.1、§3。其整数 Goldbach 推论仍使用额外 Ratios 假设。本轮新增结果分为无条件算术结论、仅 RH 的短区间结论、整除导子族 GRH 下的谱公式；不存在把这些条件合并成无条件强哥猜的步骤。本轮的显式公式、支撑边界、归一化、同步平滑中心项与误差已完成独立复核；这里记录分析证明，未进行 Lean 形式化验证。
