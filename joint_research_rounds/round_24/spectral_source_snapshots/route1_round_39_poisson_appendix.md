# Poisson 恢复引理：明确的 Type II 基本块、单位群中心化与纤维变差

本稿由历史审计子任务独立推导，供新研究轮次使用。所有本稿引理都是明确给定函数后的恒等式或分析估计，不需要 GRH。它们恢复的是一个可以从 Round 15 的自由变量 `k` 和 Round 16 的同余核直接构造的基本块；不能把此基本块未经比较地命名为历史上未完整存档的 `W_alpha`，也不能据此宣告旧的高谱能量预算已经恢复。

历史固定版本：`UyNewNas/godlbach_research@64c7cca1269290bbaaf85ddaa6a3ddeda4a31952`。Round 15 保存 Vaughan/Type II 代数，Round 16 保存单位群中心化核与双 Poisson 匹配；全树未保存原始 dyadic 分割、Poisson 归一化和完整掩码的定义。

## 1. 未中心化的双 Poisson 恒等式

定义

\[
e(u)=\exp(2\pi i u),\qquad
\widehat F(\xi)=\int_{\mathbb R}F(u)e(-\xi u)\,du.
\]

令 `p` 为素数，`N,D_1,D_2` 为整数，且 `p` 不整除 `D_1 D_2`。设 `F_1,F_2` 为 Schwartz 函数，记

\[
S_p(N)=\sum_{k_1,k_2\in\mathbb Z}
 F_1(k_1)F_2(k_2)
 \mathbf1_{D_1k_1+D_2k_2\equiv N\ (p)}.
\]

则有绝对收敛的精确恒等式

\[
\boxed{
S_p(N)=\frac1p
\sum_{\substack{h_1,h_2\in\mathbb Z\\h_1D_2\equiv h_2D_1\ (p)}}
\widehat F_1(h_1/p)\widehat F_2(h_2/p)
e\!\left(\frac{N h_1\overline D_1}{p}\right).}
\tag{P1}
\]

这里逆元只用于模 `p` 的相位。若令

\[
r\equiv h_1\overline D_1\equiv h_2\overline D_2\pmod p,
\qquad
\mathcal A_i(r)=\sum_{h\equiv rD_i\ (p)}\widehat F_i(h/p),
\]

则等价地

\[
S_p(N)=\frac1p\sum_{r\bmod p}e(Nr/p)\mathcal A_1(r)\mathcal A_2(r).
\tag{P2}
\]

**证明。** 用同余的加性特征展开，

\[
S_p(N)=\frac1p\sum_{a\bmod p}e(-aN/p)
\prod_{i=1}^2\sum_{k\in\mathbb Z}F_i(k)e(aD_i k/p).
\]

Poisson 给出

\[
\sum_kF_i(k)e(aD_i k/p)
=\sum_{m\in\mathbb Z}\widehat F_i(m-aD_i/p).
\]

设 `h_i=pm_i-aD_i`，则 `h_i D_i^{-1}=-a=r (mod p)`，外相位为 `e(+Nr/p)`。对每对匹配的 `h_1,h_2`，`a` 唯一，故没有额外重数。Schwartz 衰减保证上述交换求和合法。这也核对了 (P1) 的正号和唯一的 `1/p` 因子。

## 2. 单位群限制与完整中心化：不能隐含删除零类

一般 Schwartz 函数可能在 `p` 的倍数处非零，所以这里显式处理零类。令

\[
T_i=\sum_{k\in\mathbb Z}F_i(k),\qquad
U_i=\sum_{\ell\in\mathbb Z}F_i(p\ell),\qquad
P_i=T_i-U_i.
\]

对 `s` 模 `p` 定义

\[
A_i(s)=\begin{cases}
\sum_{D_i k\equiv s\ (p)}F_i(k),&s\ne0,\\
0,&s=0,
\end{cases}
\qquad
B_i(s)=A_i(s)-\frac{P_i}{p-1}\mathbf1_{s\ne0}.
\]

因此 `P_i` 是实际单位群质量，`B_i` 的全模和恰为零。定义中心化加性卷积

\[
S_p^{\rm cen}(N)=\sum_{s\bmod p}B_1(s)B_2(N-s).
\]

对于 `r\ne0`，它的离散 Fourier 因子是

\[
\begin{aligned}
\widehat B_i(r)
&=\sum_{p\nmid k}F_i(k)e(-rD_i k/p)+\frac{P_i}{p-1}\\
&=\mathcal A_i(r)-U_i+\frac{T_i-U_i}{p-1}\\
&=\mathcal A_i(r)+\frac{T_i-pU_i}{p-1}.
\end{aligned}
\tag{P3}
\]

由通常的 Poisson 公式，

\[
T_i=\sum_{m\in\mathbb Z}\widehat F_i(m),\qquad
pU_i=\sum_{h\in\mathbb Z}\widehat F_i(h/p),
\]

故

\[
T_i-pU_i=-\sum_{h:p\nmid h}\widehat F_i(h/p)
=-\sum_{s\ne0}\mathcal A_i(s).
\]

记

\[
\overline{\mathcal A}_i=\frac1{p-1}\sum_{s\ne0}\mathcal A_i(s),
\]

得到精确中心化式

\[
\boxed{
S_p^{\rm cen}(N)=\frac1p\sum_{r\ne0}e(Nr/p)
[\mathcal A_1(r)-\overline{\mathcal A}_1]
[\mathcal A_2(r)-\overline{\mathcal A}_2].}
\tag{P4}
\]

该式对一般 Schwartz 函数成立，因为定义已显式剔除 `p|k`。如果额外要求 `F_i` 支撑于 `(0,p)`，则 `U_i=0`，可简化 (P3)，但这不是一般情形的默认假设。中心化分母一直是 `p-1`，不能改成活跃行数。

将 `S_p^{cen}` 展开，恰得 Round 16 的单位群核：设

\[
v_p(N)=\#\{s\bmod p:s\ne0,\ N-s\ne0\},
\]

则

\[
\begin{aligned}
S_p^{\rm cen}(N)=
\sum_{x,y\ne0}A_1(x)A_2(y)
\bigg[&\mathbf1_{x+y\equiv N\ (p)}
-\frac{\mathbf1_{N-x\ne0}+\mathbf1_{N-y\ne0}}{p-1}\\
&+\frac{v_p(N)}{(p-1)^2}\bigg].
\end{aligned}
\tag{P5}
\]

这里有四项，主匹配项以外的三项必须保留或另给误差证明。此单位群中心化与后续由行质量构造的高谱投影 `Q_p` 是不同操作，不能未经计算混为同一个投影。

## 3. 一个明确的自由 `k` 基本块及全部算术标签

在固定 dyadic 盒中取正尺度 `T_i,M_i,B_i,H_i`，其中 `B_i=T_i M_i`，`H_i` 与 `X/B_i` 可比。令 `t=N/X` 在 `[1,2]`。固定实或复光滑紧支撑函数 `chi_i,f_i,rho_i,eta_i`，其支持位于正实轴上的固定紧区间，定义

\[
D_i=d_i n_i,\qquad
c_{d,n}=\prod_{i=1}^2\rho_i(d_i/T_i)\eta_i(n_i/M_i),
\]

\[
F_i(k;D_i,t)=\chi_i(k/H_i)f_i(D_i k/(Xt)).
\tag{P6}
\]

真实算术因子保持为

\[
\Lambda(d_1)\Lambda(d_2)\mu(n_1)\mu(n_2),
\tag{P7}
\]

并显式限制 `p` 不整除 `D_1D_2`。若该块的 `d_i` 标签选为素数，则保留 `d_i∈P` 且 `Lambda(d_i)=log d_i`；若从完整 Vaughan 恒等式恢复，`Lambda` 还支持素数幂，排除此部分需要另外的删项依据，不能仅因后轮称“素数标签”就默认为零。

设明确选定的模数权为 `nu(p)`，考虑 `N^{-1} sum_p nu(p) S_p(N)` 中未中心化主匹配项，或 (P4) 的第一项。一个方便且时间无关的归一化是

\[
w_p=\frac{\nu(p)}{Xp},\qquad
W_{\alpha}^{\rm base}(t)=t^{-1}c_{d,n}
\widehat F_1(h_1/p;D_1,t)\widehat F_2(h_2/p;D_2,t),
\tag{P8}
\]

其中原子标签为 `(d_1,n_1,d_2,n_2,h_1,h_2)`，满足 (P1) 的匹配同余。于是逐项有

\[
w_p\Lambda(d_1)\Lambda(d_2)\mu(n_1)\mu(n_2)
W_\alpha^{\rm base}(t)e(Nr/p)
=\frac{\nu(p)}{Np}\Lambda(d_1)\Lambda(d_2)\mu(n_1)\mu(n_2)
c_{d,n}\widehat F_1\widehat F_2 e(Nr/p).
\]

所有尺度和相位在此完全确定；`e(Nr/p)` 留在外部，不作为 `C_t^1` 振幅的一部分。其他 `w_p/W_alpha` 归并也可成立，但必须同时调整正行质量与谱能量定义。本稿的归并没有被证明等于旧轮次未存档的归并。

特别地，如不加额外 `chi_i` 截断，直接令 `F_i(k)=f_i(D_i k/N)`，则有更短的闭式

\[
\widehat F_i(h/p)=\frac{N}{D_i}\widehat f_i\!\left(\frac{Nh}{pD_i}\right),
\tag{P9}
\]

从而带 `N^{-1}nu(p)` 的主匹配原子振幅为

\[
\frac{\nu(p)N}{pD_1D_2}
\widehat f_1\!\left(\frac{Nh_1}{pD_1}\right)
\widehat f_2\!\left(\frac{Nh_2}{pD_2}\right).
\]

这是一个真实确定的 Poisson 振幅，不是任意满足 Schwartz 包络的系数。但要把它接到历史剩余能量，仍须逐项补回实际分块函数、算术和几何删项掩码、中心化的三项及高谱投影。

## 4. `D` 与 `t` 导数的统一频率衰减

设 `delta_i=D_i H_i/X` 位于固定紧子区间 `[c,C]`，且 `t∈[1,2]`。由换元 `k=H_i v`，

\[
\widehat F_i(h/p;D_i,t)
=H_i\int_{\mathbb R}\chi_i(v)f_i(\delta_i v/t)
e(-\omega_i v)\,dv,\qquad
\omega_i=hH_i/p.
\tag{P10}
\]

对任意固定非负整数 `a,b,c_1,M`，有

\[
\boxed{
\left|(D_i\partial_{D_i})^a\partial_t^b\partial_h^{c_1}
\widehat F_i(h/p;D_i,t)\right|
\le C_{a,b,c_1,M}\,
H_i(H_i/p)^{c_1}(1+|h|H_i/p)^{-M}.}
\tag{P11}
\]

常数仅依赖固定光滑函数、导数阶数及紧区间，不依赖 `X,p,D_i,H_i,h,t`。证明是先对积分求导：`D_i∂D_i` 和 `∂t` 仅对 `f_i(delta_i v/t)` 产生固定阶导数，`∂h` 产生 `(H_i/p)v`；再在 `v` 上分部积分 `M` 次。紧支撑消去边界项。光滑 `eta_i(D_i/(d_i M_i))` 也满足相应 Euler 导数预算，前提是沿纤维固定 `d_i`。

临界盒 `H_i≈X/B=X^(13/40)=A`、`p≈Q=X^(13/20)` 中，频率衰减尺度为 `p/H_i≈A`，与档案中的 `|h_i|≲ZA` 一致。光滑振幅的导数可控不意味着包含 Möbius 或素数标签的整个系数可微。

## 5. 沿仿射物理纤维的有界变差

设一个实区间 `I` 上

\[
h_i(s)=h_{i,0}+a_i s,\qquad
D_i(s)=D_{i,0}+b_i s,\qquad
B_i\le D_i(s)\le2B_i,
\]

固定 `p,d_i,H_i,X,t`。在 (P8) 中将 `n_i=D_i/d_i` 仅代入光滑 `eta_i`，并把 Möbius、整除、素数、互素及后续筛选全部留作离散系数。记得到的光滑函数为 `W_base(s,t)`。则对 `b=0,1`，

\[
\boxed{
\sup_{s\in I}|\partial_t^b W_{\rm base}(s,t)|
+\int_I\left|\partial_s\partial_t^b W_{\rm base}(s,t)\right|ds
\le C\,H_1H_2.}
\tag{P12}
\]

常数可依赖固定 dyadic 比例和光滑函数，但不依赖仿射斜率或区间长度。证明中，链式法则的分母方向项通过

\[
\int_I |D_i'(s)|/D_i(s)\,ds\le\log2
\]

控制；频率方向项通过 `omega_i(s)=h_i(s)H_i/p` 的单调性及

\[
\int_I|\omega_i'(s)|(1+|\omega_i(s)|)^{-2}ds
\le\int_{\mathbb R}(1+|u|)^{-2}du=2
\]

控制，常值坐标的对应项为零。乘积中其他因子用 (P11) 的零阶界即可。这提供了一个可独立验收的逐纤维变差预算，而不仅是 `C_t^1` 上界。

对任意整数区间中的离散系数 `a_j`，Abel 求和因此给出

\[
\left|\sum_{j\in I\cap\mathbb Z}a_jW_{\rm base}(j,t)\right|
\le C H_1H_2
\sup_{J\text{ 为 }I\cap\mathbb Z\text{ 的前缀}}
\left|\sum_{j\in J}a_j\right|.
\tag{P13}
\]

在标签整除条件给出的单一算术级数 `j=j_0+R ell` 上重参数化不会增大光滑总变差。若其余限制切出复杂子集，应把指标函数纳入 `a_j`；不能只对无掩码的 Möbius 和使用 (P13)。若纤维只有零点或单点，(P13) 不产生任何 Möbius 抵消。

## 6. 可以恢复与仍然缺失的边界

| 项目 | 本稿可以给出的严格输入 | 不能自动得到的内容 |
|---|---|---|
| 相位和尺度 | (P1)–(P2) 的正相位、`1/p` 与唯一匹配重数 | 旧轮次全部尺度约定一致 |
| 单位群与中心化 | 显式扣除 `p|k`，(P3)–(P5)，分母 `p-1` | 用活跃行均值替换，或丢弃另外三项 |
| 算术标签 | `D_i=d_i n_i`、`mu(n_i)`、`Lambda(d_i)`、素数标签指标逐项保留 | 把真正 Möbius 系数当独立随机符号 |
| 光滑振幅 | 明确选定分块函数后的 (P8) 或 (P9) | 声称已恢复历史未存档的完整 `W_alpha` |
| 逐变量预算 | (P11) 及仿射纤维 (P12) | 任意后续掩码自动有同一变差 |
| 多纤维平均 | 提供可供求和分部使用的真实 base amplitude | 短纤维间的独立性、统一 Möbius 相消、旧的谱目标 |

特别需要比较的是：Round 16 的不可直接分离比例限制、Round 29 以后的删项及完整行质量、Round 35 的 `Q_p`、Round 38 的 `x,y` 薄支撑。它们即便都可作为指标乘入精确有限和，也不会因此变成独立变量上的光滑乘积。新轮次应将 (P1)–(P13) 列为“可重建的基本块引理”，将“该基本块和全部记录内掩码精确等于历史 `V`”列为独立待核接口。
