# 第八轮：中心零点消去、负层积分界与例外集之外的正余量

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮沿用第七轮的固定 α=2⁻¹⁷、解析平滑 Fα、原固定权重 W 和归一化 1/φ(N)。新增结果有三项：构造在中心零点精确为零的新谱核；把负层界强化到 N·S(N)/3000；由经典 Goldbach 均方输入推出当前谱充分下界在稀疏例外集之外成立。下文的谱结论假设导子整除 N 的 Dirichlet L 函数满足 GRH；算术负层界不需要 GRH。全体充分大偶数的逐点正余量仍未证明。

## 8.1 新的有限目标及结论

令 L=log N，B=L/2，定义 Fejér 型零点检验函数及两个常数：

```math
h_B(t)=\left(\frac{\sin(Bt/2)}{Bt/2}\right)^2,\quad h_B(0)=1,\qquad
a_j=\Phi_j(1/2)F_\alpha(1/2),\quad a_1=\frac{a_0}{13}.
```

采用以下依赖 N 的新核。减项在两个坐标上各用自己的常数 a_j；减去后一般不再有原来的坐标比 r(s)=s/(7−s)。

```math
b_{j,N}^{\circ}(t)
=e^{itL}\Phi_j(1/2+it)F_\alpha(1/2+it)-a_jh_B(t),
\qquad b_{0,N}^{\circ}(0)=b_{1,N}^{\circ}(0)=0.
```

字符范围和第七轮相同，高度也保留原来的两种截断的较小值。所有渐近式均令 N 沿偶数趋于无穷，α 固定。

```math
\mathcal F_N=
\left\{\psi\ {\rm primitive}:\ q_\psi\mid N,\quad
q_\psi>Q_0(N),\quad {\rm ord}(\psi)>L\right\},
\qquad Q_0(N)=\left\lfloor\frac{\varphi(N)}{\tau(N)L^{14}}\right\rfloor,
\qquad
U_\alpha(N)=
\min\left\{\frac{20}{\pi}\log\log N,\
\alpha^{-1}\log(100\log\log N)\right\}.
```

每个零点按重数编号；λ≠κ 表示不同编号，允许两个编号有相同的非零纵坐标。定义 Hermitian 双线性核及有限相关和：

```math
\mathcal K_N^\circ(t,u)
=2b_{0,N}^\circ(t)\overline{b_{0,N}^\circ(u)}
-b_{1,N}^\circ(t)\overline{b_{0,N}^\circ(u)}
-b_{0,N}^\circ(t)\overline{b_{1,N}^\circ(u)},
\qquad
\mathcal R_{N,\alpha}^{\circ}
=\frac{N}{\varphi(N)}
\sum_{\psi\in\mathcal F_N}\psi(-1)
\sum_{\substack{\lambda\ne\kappa\\
0<|\gamma_\lambda|,|\gamma_\kappa|\le U_\alpha}}
\mathcal K_N^\circ(\gamma_\lambda,\gamma_\kappa).
```

本轮得到的新公式为：

```math
\boxed{
H_N=\frac{5N^2}{147\varphi(N)}
-c_{\Gamma,\alpha}N+\mathcal R_{N,\alpha}^{\circ}+E_N^\circ,
\qquad |E_N^\circ|\le\frac{N\mathfrak S(N)}{16384}.
}
```

这里 cΓ,α 仍是第七轮已计算的正的 Gamma 积分常数。新公式对充分大的 N 成立，没有简单零点假设，也没有中心不消失假设。新增减项带来的解析误差是 o(N)，不能继续写成第七轮的 O(N/log¹⁰N)；固定总预算仍能容纳它。

## 8.2 两个平滑相关估计与中心消去的完整二次式

```math
\mathbb E_N F_\chi=\frac1{\varphi(N)}\sum_{\chi\bmod N}F_\chi,\qquad
\mathbb E_{\rm par}F_\chi=\mathbb E_N[\chi(-1)F_\chi],
\qquad
Y_\chi=\sum_\lambda h_B(\gamma_\lambda),
\qquad
Z_{j,\chi}^{\alpha}
=\sqrt N\sum_\lambda e^{i\gamma_\lambda L}
\Phi_j(1/2+i\gamma_\lambda)F_\alpha(1/2+i\gamma_\lambda).
```

这里的零点属于 χ 所诱导的原始 L 函数。先在包含主字符的完整模 N 字符族上证明下面两条界；它们不是对实际中心重数 mχ(0) 的替换。

```math
\boxed{
\left|\mathbb E_{\rm par}Y_\chi^2\right|
\ll\frac{1+\log\log N}{L}=o(1),\qquad
\left|\mathbb E_{\rm par}
Y_\chi Z_{j,\chi}^{\alpha}/\sqrt N\right|
\ll_\alpha\frac{1+\log\log N}{\sqrt L}=o(1).
}
```

证明从一层显式公式开始。记 Dχ=log(N/qχ)，χ* 为原始诱导字符，并把坏素数 Euler 修正完整保留。取 Fourier 约定 exp(−2πitξ)。

```math
P_\chi=\sum_{\substack{n\le\sqrt N\\(n,N)=1}}
\frac{\Lambda(n)}{\sqrt n}
\left(1-\frac{\log n}{B}\right)\chi(n),
\qquad
Y_\chi=2-\frac2B\Re P_\chi+r_\chi,
\qquad
\|r\|_{L^2(\mathbb E_N)}
\ll\frac{1+\log\log N}{L}
+\frac{N^{1/4}}{B^2\sqrt{\varphi(N)}}.
```

余项的四个来源分别是导子缺额、Gamma 项、坏素数 Euler 项和主字符极点。CRT 下各素数的局部导子缺额独立，给出下式；将素数和在 p=log N 附近分开并用 Chebyshev 上界，即得 Dχ 的 L² 范数为 O(1+log log N)。

```math
D_\chi=
\sum_{p^\nu\parallel N}\log p
\sum_{r=1}^{\nu}
\mathbf1_{\{\chi\ {\rm factors\ modulo}\ N/p^r\}},
\qquad
\mathbb E_N D_\chi=\sum_{p\mid N}\frac{\log p}{p-1},
\qquad
\operatorname{Var}(D_\chi)
=\sum_{p^\nu\parallel N}(\log p)^2
\frac{p-2p^{1-\nu}}{(p-1)^2}.
```

坏素数项在 p 不整除 qχ 时才可能出现，其绝对值在除以 B 之前不超过 Σ_{p|N}1_{p∤qχ}log p/(√p−1)。这些事件的概率是 1/φ(p^ν)，且跨素数独立；一阶、二阶矩分别由收敛的素数级数控制，因此该项的 L² 范数为 O(1/B)。Gamma 项也是 O(1/B)。主字符极点为 K_B1_{χ=χ0}，其中 K_B=32sinh²(B/4)/B²；其归一化 L² 范数正是 K_B/√φ(N)，不能遗漏这个因子。

```math
\mathbb E_N|P_\chi|^2
=\sum_{\substack{n\le\sqrt N\\(n,N)=1}}
\frac{\Lambda(n)^2}{n}
\left(1-\frac{\log n}{B}\right)^2\ll B^2,
\qquad
\sum_{\substack{n\le\sqrt N\\(n,N)=1}}
\frac{\Lambda(n)}{\sqrt n}
\left(1-\frac{\log n}{B}\right)
\ll\frac{N^{1/4}}B.
```

有符号正交使常数、Pχ 和 |Pχ|² 的平均均为零，但 Pχ² 有一个必须保留的端点例外：N−1=k² 且 n=m=k。它的系数极小，不能把它误写成恒等于零。

```math
\mathbb E_{\rm par}P_\chi^2
=\mathbf1_{\{N-1=k^2\}}\,
\frac{\Lambda(k)^2}{k}
\left(\frac{\log(N/(N-1))}{L}\right)^2
=O(N^{-5/2}).
```

令 Vχ=2−2Re Pχ/B。由 ||V||₂=O(1) 和上述端点界，Epar(V²)=o(1)；再用 Cauchy–Schwarz 控制 2Vr+r²，即证 Y² 的有符号 o(1)。

混合项使用第七轮的逆 Mellin 权 f_j,α。它满足 |f_j,α(u)|≪α(1+u)⁻⁶。令 S_jχ=Σ_{(n,N)=1}Λ(n)χ(n)f_j,α(n/N)，保守的显式公式与每个剩余类的绝对界为：

```math
Z_{j,\chi}^{\alpha}
=\mathbf1_{\chi=\chi_0}N\Phi_j(1)-S_{j,\chi}+O_\alpha(L^2),
\qquad
\sup_{a\bmod N}
\sum_{\substack{n\ge1\\n\equiv a\ (N)}}
\Lambda(n)|f_{j,\alpha}(n/N)|\ll_\alpha L,
\qquad
\mathbb E_N|Z_{j,\chi}^{\alpha}/\sqrt N|^2\ll_\alpha L.
```

Epar(PχS_jχ) 和 Epar(bar Pχ S_jχ) 分别要求 mn≡−1 mod N 与 m+n≡0 mod N。每个短变量只选定一个模 N 剩余类，因此前述绝对界和带端点渐消的系数和足够控制这两项。代入 Y 的展开，残余项由 ||r||₂·||Z/√N||₂ 控制。一个保留全部小项的界是：

```math
\left|\mathbb E_{\rm par}Y_\chi Z_{j,\chi}^{\alpha}/\sqrt N\right|
\ll_\alpha
\frac{1+\log L}{\sqrt L}
+\frac{L^2}{\sqrt N}
+\frac{\sqrt N}{\varphi(N)}
+\frac{N^{-1/4}}L
+\frac{N^{3/4}}{\varphi(N)L^2}
+\frac{N^{1/4}}{L^{3/2}\sqrt{\varphi(N)}}=o(1).
```

定义 Z°_jχ=Zα_jχ−√N a_jYχ。由于 Q(z)=2|z0|²−2Re(z1 bar z0)，精确的二次式改变量为：

```math
Q(Z_\chi^\circ)-Q(Z_\chi^\alpha)
=-2a_0\sqrt N\,Y_\chi
\Re\left(\frac{25}{13}Z_{0,\chi}^\alpha-Z_{1,\chi}^\alpha\right)
+\frac{24a_0^2}{13}NY_\chi^2,
\qquad
\boxed{\mathbb E_{\rm par}Q(Z_\chi^\circ)
=\mathbb E_{\rm par}Q(Z_\chi^\alpha)+o_\alpha(N).}
```

这证明的是改核后整个有符号二次式的比较。原核中实际中心零点与非中心零点的混合块并未单独证明为 o(N)，也没有用 mχ(0)≤Yχ 把二者当成相等。新核在 γ=0 的两个坐标都精确为零，因此所有中心编号在新二次式中的贡献都为零。

## 8.3 自配对常数保持不变：正规化的一层计算

自对角必须指同一零点编号与自身配对，按重数线性计数；不同编号即使纵坐标相同，也归入异标签相关。完整新旧自对角的差除以 N 后，由以下三个一层统计控制：

```math
\mathcal L_2=\mathbb E_{\rm par}\sum_\lambda h_B(\gamma_\lambda)^2,
\qquad
\mathcal L_j=\mathbb E_{\rm par}\sum_\lambda
h_B(\gamma_\lambda)\Re\!\left[
e^{i\gamma_\lambda L}\Phi_j(1/2+i\gamma_\lambda)F_\alpha(1/2+i\gamma_\lambda)\right],
\qquad
\frac{D^\circ-D^\alpha}{N}
=-2a_0\left(\frac{25}{13}\mathcal L_0-\mathcal L_1\right)
+\frac{24a_0^2}{13}\mathcal L_2.
```

对 h_B² 的 Fourier 变换使用三角函数的卷积。其支撑为 |2πξ|≤2B=L，边缘按三次方消失。奇偶 Gamma 差给出主项，单位素数项只可能来自 n=N−1。其余项包括坏素数与主字符极点，都保留后再估计。

```math
\int_{\mathbb R}h_B(t)^2\,dt=\frac{4\pi}{3B},\qquad
\int_{\mathbb R}t^2h_B(t)^2\,dt=\frac{4\pi}{B^3},
\qquad
\boxed{\mathcal L_2=-\frac{\pi}{3B}+O(B^{-3})
=-\frac{2\pi}{3L}+O(L^{-3}).}
```

混合一层检验不能直接套用未经正规化的 Φ0：它在 s=0 有极点，直接展开会产生不合法的调和素数尾。使用第六、七轮同样的消极点办法：

```math
A_0(s)=(N^s-2^s)\Phi_0(s)F_\alpha(s),\qquad
A_1(s)=N^s\Phi_1(s)F_\alpha(s),
\qquad
H_B(s)=\frac1B\int_{-B}^{B}
\left(1-\frac{|v|}{B}\right)e^{(s-1/2)v}\,dv,
\qquad
T_j(s)=\frac{H_B(s)}{2\sqrt N}\,[A_j(s)+A_j(1-s)].
```

T_j 在 −1<Re s<2 上全纯，在临界线上是实偶检验；Fα 的衰减保证所需条带内可用 Weil 公式。与目标检验的差在零点和中为 Oα(L/√N)。为避免与常数 a_j 混淆，将 A_j 的逆 Mellin 函数记为 v_j：

```math
v_0(x)=f_{0,\alpha}(x/N)-f_{0,\alpha}(x/2),\qquad
v_1(x)=f_{1,\alpha}(x/N),
\qquad
\mathcal M^{-1}T_j(x)=\frac1{2B\sqrt N}
\int_{-B}^{B}\left(1-\frac{|v|}{B}\right)e^{-v/2}
\left[v_j(xe^{-v})+(xe^{-v})^{-1}v_j((xe^{-v})^{-1})\right]\,dv.
```

Mellin 反射 A(1−s) 对应 x⁻¹v(1/x)，上式的 e⁻ᵛᐟ² 因子不可遗漏。正规化保证 v0(x)=Oα(x) 当 x→0；v1 也满足该界，二者均有前述衰减包络。完整诱导字符族的素数幂平均精确为：

```math
\mathbb E_{\rm par}\chi^*(p^k)=
\begin{cases}
\mathbf1_{p^k\equiv-1\ (N)},&p\nmid N,\\[2mm]
\varphi(p^\nu)^{-1}\mathbf1_{p^k\equiv-1\ (M)},
&N=p^\nu M,\ (p,M)=1.
\end{cases}
\qquad
\mathbb E_{\rm par}\log q_\chi
=-\frac{\Lambda(N)+\Lambda(N/2)}{\varphi(N)}.
```

对单位部分，直接项的剩余类和在尺度 Neᵛ 上为 Oα(L(1+eᵛ))；反射项由 v_j(x)=Oα(x) 控制。对 p|N，即使把同余条件去掉，直接 prime-power 和乘 log p 后每个 p 也仅为 Oα(L)，反射和为 Oα(eᵛ log p/(p−1))。把这些界代入上面的有限 v 积分，全部 Euler 项为 Oα(N⁻¹ᐟ⁴L²)。Gamma 的有符号贡献为 −¼∫T_j(1/2+it)sech(πt)dt=Oα(1/B)。主字符极点与导子项也分别列入：

```math
\mathcal L_j
=O_\alpha\left(
\frac1B+N^{-1/4}L^2+\frac L{\sqrt N}
+\frac{N^{3/4}}{\varphi(N)B^2}
+\frac{L}{\varphi(N)B}
\right)
=O_\alpha(1/L).
\qquad
\boxed{D^\circ-D^\alpha=O_\alpha(N/L),\quad
D^\circ=-c_{\Gamma,\alpha}N+o_\alpha(N).}
```

这里的 Gamma、主极点、导子项与坏素数项均在平均后处理，没有把非本原字符在 p|N 的零值冒充原始字符值。自对角常数保持第七轮的 cΓ,α。

## 8.4 低阶删除和有限高度的重新预算

原有低导子、低阶字符删除使用了字符数与逐字符绝对界。新核满足 |Z°_jχ|≪α√N L，因此同一删除论证继续有效：q≤Q0 的误差为 Oα(N/L¹²)，ord(χ)≤L 的误差为 N^{1/2+o(1)}。主极点始终另行保留。

```math
\sum_{|\gamma|>U}h_B(\gamma)
\ll\frac{\log(q_\chi(U+2))}{L^2U},
\qquad
\sum_{|\gamma|>U}h_B(\gamma)^2
\ll\frac{\log(q_\chi(U+2))}{L^4U^3},
\qquad U\ge1.
```

在所用 U=Uα(N) 上，log(U+2)=O(L)。又 E_N|Z°_jχ/√N|²≪αL，因此新增尾部对完整二次式的误差可用平均范数控制，比逐字符最大值更合适：

```math
\text{新增二次尾误差}
\ll_\alpha\frac{N}{\sqrt L\,U}+\frac{N}{L^2U^2}=o_\alpha(N),
\qquad
\text{新增自对角尾误差}
\ll_\alpha\frac{N}{L\,U^{3/2}}+\frac{N}{L^3U^3}=o_\alpha(N).
```

Φ_jFα 原来的快速尾仍用第七轮的估计。新加的 h_B 只有幂次尾，故全体新增解析误差只记 o(N)。由于 S(N)≥1，可在 N 足够大时将其控制在 N·S(N)/32768 内，再加原权重比较小于同一数值，得到第 8.1 节的固定总预算。

## 8.5 无条件负层积分界与 Goldbach 计数的显式桥梁

```math
A_h(N)=\sum_{n+m=hN}\Lambda(n)\Lambda(m)
(1+n/N)^{-8}(1+m/N)^{-8},
\qquad
T_N^-=\sum_{h\ge3}(h-2)A_h(N),
\qquad H_N=A_1(N)-T_N^-,
\qquad
F_8(h)=\int_0^h\frac{du}{(1+u)^8(1+h-u)^8}.
```

固定 h 后，将 u=n/N 分成有限个小区间，应用第六轮的均匀 Selberg 反射上界，再细化分割。真素数幂总贡献为 o_h(N)。结合 S(hN)≤hS(N)，得到下式的逐 h 上界。无限 h 的交换使用较粗但一致的全局 Goldbach 上界和 (1+u)(1+h−u)≥h+1；支配级数为 O(h⁻⁵)。

```math
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{(h-2)A_h(N)}{N\mathfrak S(N)}
\le8h(h-2)F_8(h),
\qquad
\frac{(h-2)A_h(N)}{N\mathfrak S(N)}
\le C\,\frac{h^2(h-2)}{(h+1)^8},
\qquad
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{T_N^-}{N\mathfrak S(N)}
\le8J,\quad
J=\sum_{h\ge3}h(h-2)F_8(h).
```

J 的上界采用纯有理证书。被积函数在 [0,h/2] 递减，取网格 1/64、h≤32；每个取值向上舍入到分母 2⁸⁰。记 Q=64、D=2⁸⁰，则下列有限整数和可以直接复算：

```math
I=
\sum_{h=3}^{32}h(h-2)
\sum_{k=0}^{hQ/2-1}
\left\lceil
\frac{DQ^{16}}{[(Q+k)(Q(h+1)-k)]^8}
\right\rceil
=1447299244370189547390.
```

其余尾部由 F8(h)≤512/[7(h+2)⁸] 和积分比较控制。所有关键比较都是整数交叉相乘：

```math
J\le\frac{2I}{QD}+\frac{512}{35\cdot32^5}
=\frac{25622884681657669905181}{676998458984192337835458560}
<\frac{37848}{10^9}<\frac1{25000},
\qquad
\frac8{25000}<\frac1{3000}.
```

因此充分大的偶数 N 无条件满足 T_N^-≤N·S(N)/3000。正层上 (1+u)(2−u)≤9/4，故得到本轮的算术桥梁：

```math
\boxed{
H_N\ge
\left(\frac49\right)^8R_\Lambda(N)
-\frac{N\mathfrak S(N)}{3000}.
}
```

特别地，H_N≥−N·S(N)/3000。若一个 N 满足半主项下界，则本轮桥梁提供足够覆盖谱误差的严格正余量：

```math
R_\Lambda(N)\ge\frac12N\mathfrak S(N)
\quad\Longrightarrow\quad
H_N\ge
\left[\frac12\left(\frac49\right)^8-\frac1{3000}\right]
N\mathfrak S(N)
>\frac7{16384}N\mathfrak S(N),
\qquad
\frac12\left(\frac49\right)^8-\frac1{3000}-\frac7{16384}
=\frac{56421589}{88159684608000}>0.
```

## 8.6 新核的已证下界、充分下界与经典例外集

将无条件负层界代入新谱公式，得以下在 GRH 下对每个充分大偶数成立的下界。它强化了第七轮统一写成 −N·S(N)/512 的预算。

```math
\boxed{
\mathcal R_{N,\alpha}^{\circ}
\ge c_{\Gamma,\alpha}N-\frac{5N^2}{147\varphi(N)}
-\frac{N\mathfrak S(N)}{2500}.
}
\qquad
\frac1{3000}+\frac1{16384}
=\frac{2423}{6144000}<\frac1{2500}.
```

足以沿原固定权重判据推出 Goldbach 计数下界的正余量目标仍可采用：

```math
\boxed{
\mathcal R_{N,\alpha}^{\circ}
\ge c_{\Gamma,\alpha}N-\frac{5N^2}{147\varphi(N)}
+\frac{3N\mathfrak S(N)}{8192}.
}
\qquad\text{尚未对全体充分大偶数证明}
```

这个目标成立时，H_N≥5N·S(N)/16384≥N·S(N)/4096，继而 RΛ(N)≥N·S(N)/16，扣除真素数幂后得到既有的有序素数对下界。另一方面，只要 RΛ(N)≥N·S(N)/2，本轮桥梁就给 H_N>7N·S(N)/16384；扣除谱公式的最大误差后，恰好得到上面所需的 6/16384=3/8192 正余量。

定义的是半主项例外集，而不只是没有素数表示的集合。经典均方估计可直接控制这个较大的集合：

```math
\mathcal B(X)=
\left\{N\in(X,2X]:2\mid N,\
R_\Lambda(N)<\tfrac12N\mathfrak S(N)\right\},
\qquad
X^2|\mathcal B(X)|
\ll\sum_{n\le2X}
|R_\Lambda(n)-n\mathfrak S(n)|^2.
```

这里对奇数取 S(n)=0。使用经典的无条件均方界，或在全局 Dirichlet GRH 下的 Hardy–Littlewood 均方界，可得：若来源先使用只计素数的对数权表示数，改成 Λ 权的逐点差为 O(√n log²n)，相应均方增量 O(X²log⁴X) 可吸收。

```math
\sum_{n\le2X}|R_\Lambda(n)-n\mathfrak S(n)|^2
\ll_A\frac{X^3}{(\log X)^A}
\quad\Longrightarrow\quad
|\mathcal B(X)|\ll_A\frac{X}{(\log X)^A},
\qquad
\text{全局 Dirichlet GRH 下：}\quad
\sum_{n\le2X}|R_\Lambda(n)-n\mathfrak S(n)|^2
\ll_\varepsilon X^{5/2+\varepsilon}
\quad\Longrightarrow\quad
|\mathcal B(X)|\ll_\varepsilon X^{1/2+\varepsilon}.
```

因此，对 B(X) 之外的 N，算术正余量无条件成立；若该 N 的整除导子族满足 GRH，新谱的充分下界随之成立。在全局 Dirichlet GRH 下，可以统一使用 Oε(X^{1/2+ε}) 的例外集。后一条件比只对某个固定 N 的整除导子族假设 GRH 更强，不能混写。

这里引用的是已有的经典均方输入；新增内容是它与本研究固定核充分余量之间的显式常数比较。没有得到新的 Goldbach 例外集指数，也没有证明 B(X) 为空。仅引用无表示例外集的界，不足以替代本节所需的半主项均方输入。

## 8.7 固定 Ratios 投影审查：实差分、坐标轴与可计算对角

为减少假设所需的参数范围，可把混合导数换成随 N 缩小的实差分矩形。令 σ=1/2+1/L，δ=L⁻¹⁶；在保留的高度上，GRH 的局部零点界和 Taylor 公式给出：

```math
D_{\chi,\delta}(s)
=\frac{L(s+\delta,\chi)/L(s,\chi)-1}{\delta}
=\frac{L'}L(s,\chi)+O(\delta L^4),
\qquad
D_{\chi,\delta}(s)D_{\bar\chi,\delta}(t)
=\frac{L'}L(s,\chi)\frac{L'}L(t,\bar\chi)+O(\delta L^6).
```

原 W 的 Mellin 投影中 N^{2σ}=e²N，Gamma 尾可积，因此此替换的归一化总误差为 O(NδL⁶)=O(N/L¹⁰)。所需 Ratios 数据是 (δ,δ)、(δ,0)、(0,δ)、(0,0) 四个实参数点的混合差商；分别估计四点误差会付出 δ⁻²=L³² 的放大。这缩小了参数集合，没有证明未知的混合平均。

原论文的反射 Euler 核含有下列因子，它在任一 1/1 坐标轴上都恒等于零。产生奇异级数的恰是混合 uv 系数，因此仅给两条轴上的值不能恢复这一项。

```math
\zeta_q(1-u)^{-1}\zeta_q(1-v)^{-1}
=\left(\frac q{\varphi(q)}\right)^2uv
+O(|uv|(|u|+|v|)).
```

实差分步长必须缩小。固定非零 δ 的单比值具有系数 aδ(n)=n⁻δ∏_{p|n}(1−p^δ)，会保留合数，不能当成 von Mangoldt 导数的精确替身。又在 t=bar s 上，奇偶差分矩是偶字符的 |D|² 和减去奇字符的 |D|² 和；分别对两项用正性或 Cauchy–Schwarz，并不能给出这个差的所需下界。

对可计算的未反射对角，本轮完成了精确导子消去。令 Δ(q)=μ(q)+1_{2|q}μ(q/2)，并定义 r_N；按素数局部分解即得：以下只计算 Ratios 主项表达式中这一项的代数投影，不把实际 L 比值平均当作已经求出。

```math
r_N=
\begin{cases}
\operatorname{rad}(N/2),&v_2(N)=1,\\
\operatorname{rad}(N),&v_2(N)\ge2,
\end{cases}
\qquad
\sum_{\substack{q\mid N\\(q,n)=1}}\Delta(q)
=\mathbf1_{r_N\mid n},
\qquad
P_q(z)=\sum_{(n,q)=1}\frac{\Lambda(n)^2}{n^{1+z}}.
```

```math
\sum_{q\mid N}\Delta(q)P_q(s+t-1)
=
\begin{cases}
(\log2)^2/(2^{s+t}-1),&N=2^a,\ a\ge2,\\
(\log p)^2/(p^{s+t}-1),&N=2p^a,\ p\ {\rm odd},\\
0,&\text{其余偶数 }N>2.
\end{cases}
```

例外项的原 W 投影为下式。必须注意，这里形式和包含 q=1，而论文的 Ratios 公式用于 q>1，主字符另算。该 q>1 主项表达式还需减去 P1 的投影；该项也只有 o(N)，不是新的 N·S(N) 正余量。

```math
\frac{(\log p)^2}{\varphi(N)}
\sum_{k\ge1}\frac{2(1-p^k/N)}{(1+p^k/N)^{16}}
\ll\frac{\log^2N}{\varphi(N)},
\qquad
\left|\text{Ratios 主项中 }q>1\text{ 未反射对角投影}\right|
\ll\frac{N\log^2N}{\varphi(N)}=o(N).
```

## 8.8 本轮结论、来源及下一步的准确对象

| 项目 | 本轮结果 | 条件与边界 |
| --- | --- | --- |
| 中心零点及其混合项 | 新核在 γ=0 精确为零，完整二次式改变量 o(N) | GRH；原混合块并未单独证明为 o(N) |
| 按编号的自对角项 | −cΓ,αN+o(N)，原常数保持 | 不假设简单零点 |
| 字符与高度 | q>Q0、ord>log N、0<∣γ∣≤Uα | 高度仍为 O(log log log N)；新增尾为 o(N) |
| 原权重总误差 | ≤N·S(N)/16384 | 对充分大的 N |
| 负层 | ≤N·S(N)/3000 | 无条件；有理证书 |
| 全体偶数的已证谱余量 | ≥−N·S(N)/2500，加回 cΓ,αN−主极点 | GRH |
| Goldbach 充分正余量 | +3N·S(N)/8192 | 对半主项例外集之外已由经典输入推出 |
| 全体充分大偶数的正余量 | 仍待证明 | 例外集内的逐点相关是剩余对象 |
| 单比值轴值与未反射对角 | 不提供本投影所缺的混合正余量 | 只排除本节具体恢复步骤，非不可能性定理 |

显式公式、Fourier 规范与解析条带继续依据 Chirre–Hagen–Simonič, [Conditional estimates for the logarithmic derivative of Dirichlet L-functions](https://arxiv.org/pdf/2206.00819), Lemma 8；按重数的零点计数依据 Bennett–Martin–O’Bryant–Rechnitzer, [Counting zeros of Dirichlet L-functions](https://personal.math.ubc.ca/~bennett/BeMaObRe-MathComp-2021.pdf)。本轮的二次式消去、正规化一层检验及预算推导见上文，不声称这些新写出的核已由引用论文直接证明。

均方输入核对了 Zaccagnini, [Additive problems with prime variables](https://people.dmi.unipr.it/alessandro.zaccagnini/psfiles/didattica/circle.pdf), Theorem 4.1 的无条件估计与证明，以及 Bhowmik–Grimmelt, [The exceptional set of the Goldbach problem](https://arxiv.org/pdf/2607.27282), §3、式 (3.8) 的条件均方估计及半主项推论。Bhowmik–Halupczok, [Asymptotics of Goldbach representations](https://arxiv.org/pdf/1809.06920), §2.2 也明确列出两类经典均方输入。均方理论的原始来源属于 Hardy–Littlewood、van der Corput、Čudakov、Estermann 等的经典工作；本轮没有将其算作新的例外集成果。

Ratios 反射核及未反射项的定义核对自 Gou–Wang–Xu, [Landau’s problems through ratios of L-functions](https://arxiv.org/html/2611.18825v1), §2.1、§3.1–3.3。论文的整数结论保留 GRH 与 Ratios 假设；这里没有把后者当作已证输入。

下一步的精确对象是：在半主项例外集内，对高导子、高阶复字符和非中心有限零点的新核，证明超过现有负层预算的逐点正相关下界。中心重数、强制共轭配对、未反射对角和单比值坐标轴已经得到明确处理，仍缺的混合算术信息不能由这些已完成步骤自动补出。本轮完成分析推导、独立审查和有理算术复核；没有运行 Lean，也没有完成强哥猜证明，不主张标准方法应用或归约的文献首创性。
