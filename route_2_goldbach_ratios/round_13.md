# 第十三轮：完成权的二点下界与 1/log N 尺度的原始 Ratios

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


研究日期：2026 年 11 月 27 日。本轮构造一个对每个整数对成立的 Goldbach 下界，直接适配原始字符族，并将位移从第十至十二轮的 log⁻⁶N 提升到常数/log N。算术下界及模型主项无条件成立；真实 Ratios 到有限临界线积分的归约使用 GRH_N。实际有符号误差仍未证明。本轮保留此前分支，不把模型计算写成真实误差估计。

## 13.1 参数、完成权与非负 Taylor 系数

沿用第九轮正紧支撑权 f=f_k。为避免与平滑参数混淆，旧常数改记 c₀，新位移常数记 c。下文 N 为充分大偶数，所有素数对均按有序对计数。

```math
L=\log N,\quad c_0=\log(9/8),\quad
k=2\lceil24\log L\rceil,\quad T=\frac{2k}{c_0},\quad
\ell=\log(k+2),\qquad
c=\log(3/2),\quad \delta=\frac cL.

```

```math
0\le f\le1,\quad
\operatorname{supp}(f)\subset[8/27,3/4],\quad
\operatorname{TV}(f)\le2,\quad \int f=\frac13,\qquad
w(u)=f(u)f(1-u),\quad
\kappa=\int w\in[5/27,1/3].

```

```math
G_N=\sum_{n+m=N}\Lambda(n)\Lambda(m)f(n/N)f(m/N),\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),\quad
\mathfrak S(N)=2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}.

```

对 n≥2，将第十二轮正除子权乘以 n^{z/2}。在 z=0 处按解析延拓定义，另置 B_z(1)=0。这里 rad(n) 为不同素因子的乘积，ω(n) 为不同素因子个数，sinhc(x)=sinh(x)/x，且 sinhc(0)=1。

```math
r_z(n)=\prod_{p\mid n}(1-p^{-z}),\qquad
B_z(n)=n^{z/2}\frac{r_z(n)}z
=z^{\omega(n)-1}\!
\left(\prod_{p\mid n}\log p\right)
e^{\frac z2\log(n/\operatorname{rad}n)}
\prod_{p\mid n}\operatorname{sinhc}\!\left(\frac{z\log p}{2}\right).

```

这个分解中的每个因子都有非负实 Taylor 系数，故 B_z(n) 是整函数，所有 Taylor 系数非负，常数项恰为 Λ(n)。因此 B_z(n)B_z(m) 的常数项为 Λ(n)Λ(m)，其余系数也非负。

```math
B_z(n)B_z(m)=\sum_{j\ge0}b_j(n,m)z^j,\qquad
b_j(n,m)\ge0,\quad b_0(n,m)=\Lambda(n)\Lambda(m).

```

定义二点组合。一次项被精确消去，二次及以上项全部以负系数出现，从而得到无条件点态下界核。

```math
\boxed{
Q_\delta(n,m):=
2B_\delta(n)B_\delta(m)-B_{2\delta}(n)B_{2\delta}(m)
=\Lambda(n)\Lambda(m)-\sum_{j\ge2}(2^j-2)b_j(n,m)\delta^j
\le\Lambda(n)\Lambda(m).
}

```

特别地，只要至少一边含两个不同素因子，就有 Λ(n)Λ(m)=0，故 Qδ(n,m)≤0。这里保留负的合数贡献，不将它误写成合数权重全部为零。对实际素数 p,q<N，完成权只含偶次项；二点核随 log p、log q 增大而减小，因此可在 p=q=N 的边界取统一下界。

```math
\frac{Q_\delta(p,q)}{\log p\log q}
=\operatorname{sinhc}(a)\operatorname{sinhc}(b)
\bigl(2-\cosh a\cosh b\bigr),\quad
a=\frac{\delta\log p}{2},\quad b=\frac{\delta\log q}{2},

```

```math
\boxed{
\frac{19}{20}\log p\log q
<
\frac{23}{144c^2}\log p\log q
\le Q_\delta(p,q)\le\log p\log q.
}

```

所用边界值是 sinh²(c/2)=1/24、cosh²(c/2)=25/24；c<41/100 即足以证明 23/(144c²)>19/20。这个常数只用于确认保留固定比例的素数质量，无须进一步优化。

还可从 Dirichlet 卷积看出一次泄漏为何消失。令 C_z(n)=Λ(n)sinhc(z log n/2)，则在绝对收敛半平面，log(L(s−z/2,ψ)/L(s+z/2,ψ))=zΣ C_z(n)ψ(n)n⁻ˢ。因此：

```math
B_z(n)
=\Lambda(n)+\frac z2(\Lambda*\Lambda)(n)
+z^2\left(\frac16(\Lambda*\Lambda*\Lambda)(n)
+\frac1{24}\Lambda(n)\log^2n\right)+O_n(z^3).

```

## 13.2 完整原始导子求和给出逐项非负的核

本轮不先将原始字符改成模 N 的诱导字符。把所有 q∣N 的原始字符（包括 q=1）直接求和，得到一个精确的非负核。它是矩阵每个条目非负；不声称该矩阵正半定。

```math
K_N(n,m)=\frac1{\varphi(N)}
\sum_{q\mid N}\ \sum_{\psi\bmod q}^{*}
\psi(-1)\psi(n)\overline{\psi(m)},\qquad
D_N(nm)=\prod_{\substack{p\mid N\\p\mid nm}}p^{v_p(N)}.

```

```math
\boxed{
K_N(n,m)=
\frac{\mathbf1_{\,N/D_N(nm)\mid n+m}}{\varphi(D_N(nm))}
\ge0.
}

```

证明逐素数进行。若 p∤nm，pᵉ 局部所有原始导子之和等于全部模 pᵉ 字符之和，给出 φ(pᵉ)·1_{pᵉ∣n+m}。若 p∣nm，每个含 p 的正导子字符都取零，仅局部导子 1 保留，贡献为 1。将局部式相乘并除以 φ(N) 即得上式，包括 p=2。

若 (nm,N)=1，核退化为 1_{N∣n+m}。f 的支撑保证 16N/27≤n+m≤3N/2，所以这一部分精确选出 n+m=N。非单位部分会出现其他和层，下面保留并估计这些条目。

```math
J_\eta(\psi)=\sum_{n>1}B_\eta(n)\psi(n)f(n/N),\qquad
V_\eta^{\mathrm{prim}}=
\frac1{\varphi(N)}
\sum_{q\mid N}\sum_{\psi\bmod q}^{*}
\psi(-1)|J_\eta(\psi)|^2,

```

```math
\mathcal H_\delta
:=2V_\delta^{\mathrm{prim}}-V_{2\delta}^{\mathrm{prim}}
=\sum_{n,m}f(n/N)f(m/N)K_N(n,m)Q_\delta(n,m).

```

由 Qδ≤ΛΛ 与 K_N≥0，只有两边都是素数幂时可能产生正贡献。设 I=[8N/27,3N/4]，记 R_N 为基底整除 N 的素数幂在 I 中的 Λ 总质量。区间端点比为 81/32<3：每个 p≥3 至多出现一次幂，p=2 至多出现两次幂。

```math
R_N:=\sum_{p\mid N}\log p\ \#\{a\ge1:p^a\in I\}
\le L+\log2.

```

若 n=pᵃ 且 p∣N，而 m 的素数基底不整除 N，则 D_N(nm)=pᵉ，其中 pᵉ∥N。允许的 m 处在一个模 N/pᵉ 的剩余类。I 长度为 49N/108，故该类在 I 中至多有 floor(49pᵉ/108)+1≤φ(pᵉ) 个整数。核中的 1/φ(pᵉ) 将这一计数抵消。对两种方向合计，贡献至多 2LR_N；两边基底都整除 N 的贡献至多 R_N²。

```math
\boxed{
\mathcal H_\delta\le G_N+2LR_N+R_N^2\le G_N+8L^2.
}

```

这条不等式对所有 δ>0 无条件成立。它直接把完整原始字符聚合变成 Goldbach 下界，只需 O(log²N) 的非单位预算，因此新位移处不需要删除任何 p∣N 的 Euler 因子。Vη^prim 不是第十二轮单位部分的 U_{N,η}，也不能将两者互换。

## 13.3 临界线上的有限实际 Ratios

以下 η 依次取 δ 和 2δ。对原始字符 ψ 定义对称比值。初始 Dirichlet 级数必须带 −1；因 f(1/N)=0，其完整逆 Mellin 积分恰好为零。

```math
\mathcal Q_{\eta,\psi}(s)=
\frac{L(s-\eta/2,\psi)}{L(s+\eta/2,\psi)},\qquad
\sum_{n>1}\frac{B_\eta(n)\psi(n)}{n^s}
=\frac{\mathcal Q_{\eta,\psi}(s)-1}{\eta}
\quad(\Re s>1+\eta/2).

```

GRH_N 仍只指所有原始导子 q∣N 的 GRH，包括 q=1 的 ζ；不额外调用其他模数的 GRH。在该假设下，分母非平凡零点位于 Re s=1/2−η/2。移线至 Re s=1/2 时仅跨过 q=1 的分子极点 s=1+η/2；s=1−η/2 的分母极点在比值中是零点。

```math
J_\eta(\psi)=\mathbf1_{q=1}M_\eta+I_\eta(\psi),\qquad
M_\eta=\frac{N^{1+\eta/2}\Phi(1+\eta/2)}
{\eta\zeta(1+\eta)},

```

```math
I_\eta(\psi)=\frac1\eta
\int_{(1/2)}N^s\Phi(s)\mathcal Q_{\eta,\psi}(s)\frac{ds}{2\pi i},
\qquad
P_\eta=\frac{M_\eta^2}{\varphi(N)}
=\frac{N^{2+\eta}\Phi(1+\eta/2)^2}
{\varphi(N)[\eta\zeta(1+\eta)]^2}.

```

函数方程在这条中心线上直接给出比值模长。若 ψ(−1)=(−1)ᵉ，采用第十一轮 X_{q,e} 记号，则共轭关系使分子、分母的 L 函数模长精确约去。

```math
\left|\mathcal Q_{\eta,\psi}(1/2+it)\right|
=\left|X_{q,e}(1/2-\eta/2+it)\right|
\ll[q(1+|t|)]^{\eta/2}.

```

这一步没有倒数 L 函数的大小损失。q≤N、η≤2c/L 给出一致有界的导子因子。函数方程来源为 [DLMF 25.15.5](https://dlmf.nist.gov/25.15)；这里的对称参数及有限窗口估计是本轮代入。移线先对固定 N 合法化，再用上式建立随 N 一致的尾界，不把固定半平面的常数误作移动参数常数。

```math
\Gamma_0=\{1/2+it:|t|\le T\},\qquad
Q_0=\left\lfloor\frac{\varphi(N)}{\tau(N)L^{14}}\right\rfloor,\qquad
\mathcal F_N=\{(q,\psi):q\mid N,\ q>Q_0,\ \psi\ {\rm primitive},\
\operatorname{ord}\psi>L\}.

```

沿用前轮低阶字符计数，删除数量满足 D_del≤φ(N)/L¹⁴+N^{1/2+o(1)}。取 Γ₀ 自下向上定向，并定义与本轮权完全匹配的有限实际积分。注意第二个比值使用共轭字符。

```math
\mathcal R_\eta^{\mathrm{fin}}
=\frac1{\varphi(N)\eta^2(2\pi i)^2}
\int_{\Gamma_0}\!\int_{\Gamma_0}
N^{s+t}\Phi(s)\Phi(t)
\sum_{(q,\psi)\in\mathcal F_N}
\psi(-1)\mathcal Q_{\eta,\psi}(s)
\mathcal Q_{\eta,\bar\psi}(t)\,ds\,dt.

```

```math
\boxed{
V_\eta^{\mathrm{prim}}=P_\eta+\mathcal R_\eta^{\mathrm{fin}}
+O(N/L^4)\qquad(\mathrm{GRH}_N).
}

```

具体预算如下。单字符截断积分为 O(√N·Lℓ)；实际删区为 O(NL⁻¹²ℓ²+N^{1/2+o(1)})。Mellin 尾部为 O(NL²·poly(k)·2⁻ᵏ)，而 2⁻ᵏ≤L⁻⁴⁸log2，足够小。主字符交叉项为 O(√N·L^C)，仍远小于 N/L⁴。Pη 单独精确保留，不能随低导子族一并丢掉。

## 13.4 额外正系数的平均：去掉旧的 log²N 损失

第十一轮的完整导子 Euler 系数在这里仍精确适用，但当 η≈1/L 时，原先用 ζ(1+1/L)² 得到的粗界不够。本轮直接求局部系数的平均。记 m_{N,η}(h) 为 N∣h 的支撑部分，r_{N,η}(h)=S_{N,η}(h)−m_{N,η}(h)≥0。

```math
m_{N,\eta}(N)=\eta^{-2}\frac{\varphi(N)}N
\prod_{p\nmid N}(1-2p^{-1-\eta}),\qquad
B_N=\sum_{p\mid N}\frac{\log p}{p-1}\ll\log L,

```

```math
m_{N,\eta}(N)
=\mathfrak S(N)\bigl(1+O(\eta(1+B_N))\bigr).

```

B_N 的界可由 p≤L 与 p>L 两段得到：前段使用 Chebyshev 估计，后段以 (p−1)⁻¹≤2/L 及 Σ_{p∣N}log p≤L 控制。局部比较记 a=1/p、u=p⁻η、x=p⁻ᶻ；对 pᵉ∥N，定义 C_p 及 t_p。

```math
C_p=\frac{1-a}{(1-au)^2},\qquad
M_p(x)=\frac{C_px^e}{1-x},\qquad
t_p=\frac{2a(1-u)}{\varphi(p^e)(1-a)},\qquad
R_p(x)\preceq \frac{C_pt_p}{1-x}.

```

符号 ≼ 表示逐系数不大于。该式来自 R_p 的常数项为 2a(1−u)/(φ(pᵉ)(1−au)²)，正次项为 a(1−u)²/(φ(pᵉ)(1−au)²)。对 p∤N，非零次系数相对常数项的比值如下；因 N 为偶数，这些 p 均至少为 3。

```math
\frac{[x^j]A_p}{[x^0]A_p}
=1+\frac{au^2}{1-2au}\le\frac{p-1}{p-2}\quad(j\ge1),\qquad
\gamma_N(h)=\prod_{\substack{p\mid h\\p\nmid N}}\frac{p-1}{p-2}.

```

把至少一个 R_p 的选择按整块素数幂组成的酉因子 d 分类，即 d∣N 且 (d,N/d)=1；令 t(d)=∏_{pᵉ∥d}t_p。每个展开项只要求 N/d∣h，得到：

```math
r_{N,\eta}(h)\le m_{N,\eta}(N)\gamma_N(h)
\sum_{\substack{d\mid N,\ (d,N/d)=1\\d>1,\ N/d\mid h}}t(d).

```

关键平均只有一个 X 因子。将 γ_N 展开为平方自由除数和并交换求和，即得以下式子；最后的 Euler 乘积精确等于 C₂⁻¹。

```math
\sum_{j\le X}\gamma_N(j)
\le X\prod_{p>2}\left(1+\frac1{p(p-2)}\right)
=\frac X{C_2}.

```

若 h=(N/d)j，则 γ_N(h)=γ_N(j)。又 pᵉt_p=2p(1−p⁻η)/(p−1)²≤4η log p/(p−1)。所以对 h≤3N/2 求和，得到取代第十一轮粗界的新估计：

```math
\boxed{
\sum_{h\le3N/2}r_{N,\eta}(h)
\le \frac{3m_{N,\eta}(N)}{2C_2}
\left(\prod_{p^e\parallel N}(1+p^et_p)-1\right)
\le\frac{3m_{N,\eta}(N)}{2C_2}
\bigl(e^{4\eta B_N}-1\bigr).
}

```

因此 η=c/L 或 2c/L 时，额外系数总量为 O(S(N)log L/L)。没有额外的 L²，也不需要任何 Möbius 符号抵消。这是本轮自然位移尺度能够成立的关键算术改善。

## 13.5 同一有限模型的精确归一化与主项

继续使用第十一轮的显式 2/2 Euler 模型 Z_q。令 a=s−η/2、b=t−η/2、v=a+b，未反射与反射两项分别如下；乘积以绝对收敛区的等式及解析延拓解释。

```math
Z_q^{\mathrm u}(a,b)
=Z_q(a,b;a+\eta,b+\eta)
=\zeta_q(v)\prod_{p\nmid q}
(1-2p^{-v-\eta}+p^{-v-2\eta}),

```

```math
Z_q^{\mathrm d}(a,b)
=Z_q(1-b,1-a;a+\eta,b+\eta)
=\zeta_q(2-v)\prod_{p\nmid q}
(1-2p^{-1-\eta}+p^{-v-2\eta}),\qquad
\zeta_q(s)=\zeta(s)\prod_{p\mid q}(1-p^{-s}).

```

m_e(q) 为保留族 F_N 中奇偶 e 的精确字符数量，不能擅自替成 φ*(q)/2。有限模型定义为：

```math
\mathcal M_\eta^{\mathrm{fin}}
=\frac1{\varphi(N)\eta^2(2\pi i)^2}
\int_{\Gamma_0}\!\int_{\Gamma_0}
N^{s+t}\Phi(s)\Phi(t)
\sum_{\substack{q\mid N\\e=0,1}}(-1)^e m_e(q)
\left[Z_q^{\mathrm u}(a,b)
+X_{q,e}(a)X_{q,e}(b)Z_q^{\mathrm d}(a,b)\right]ds\,dt.

```

在 v=1 上，两项的 ζ 留数相反，算术乘积相同，且 X_{q,e}(a)X_{q,e}(1−a)=1，故合并模型可去奇。若通过窄移线与旧公式比较，须先合并这两个极点；不能对两项各自移线而遗漏补偿留数。也可直接在 Re(a+b−1)=−η 上对平衡反射部分应用 Mellin–Barnes 恒等式，避开这一记账问题。

完成权与旧系数的关系是精确的。定义 fη(u)=u^{η/2}f(u)、gη=fη*fη，并令 κη=gη(1)。

```math
J_\eta(\psi)
=N^{\eta/2}\sum_{n>1}\frac{r_\eta(n)}{\eta}\psi(n)f_\eta(n/N),
\qquad
\Phi_\eta(s)=\Phi(s+\eta/2),\qquad
\kappa_\eta=\kappa+O(\eta).

```

先对 q>1 的完整原始族分离奇偶平衡部分，再使用第十一轮 gamma 恒等式和完整导子级数，最后估计奇偶差、删区与高度尾部。平衡部分满足以下精确式，主极点正好是本轮实际主字符给出的 Pη。

D_{q,η} 的局部因子满足 F_{p,η}(z)−1=p^{−1−2η}(p^{−z}−p⁻¹)/(1−p^{−1−η})²，因此其 Euler 乘积在 Re z>−2η 收敛，涵盖新线 Re z=−η。对 q>1，z=1 的 ζ 极点被 ∏_{p∣q}(1−p^{z−1}) 消去，可将线移至 3/2；加回再减去 q=1 后，将该项移至 1/4，拾取准确留数 a₁,η=[ηζ(1+η)]⁻²。

```math
\mathcal B_\eta^{\mathrm{full}}
=N^{1+\eta}\sum_{h\ge1}\mathfrak S_{N,\eta}(h)g_\eta(h/N)
-P_\eta-\mathcal J_\eta,

```

```math
\mathcal J_\eta
=\frac{N^{1+\eta}}{\varphi(N)}
\int_{(1/4)}N^zD_{1,\eta}(z)\widetilde g_\eta(z)\frac{dz}{2\pi i},
\qquad
|\mathcal J_\eta|\ll N^{1/4+\eta}\frac N{\varphi(N)}.

```

这里 D_{1,η} 沿用 §11.2，Re z=1/4 上的 Euler 乘积一致有界。新权 TV(fη)≤2+O(η)，而 gη 的分布二阶导数为 Dfη*Dfη，总变差≤4+O(η)。故 ĝη(1/4+it)≪(1+t²)⁻¹；结合 ζ(1/4+it)≪(1+∣t∣)^{3/4}，上述余项在随 N 变化的权与位移下一致成立。没有把旧微位移常数未经检查地搬到新尺度。

临界线 Re v=1−η 上，将未反射项再分解为下式。附加 Euler 乘积一致有界；反射项相应的主要 ζ 比值为 ∣ζ_q(1+η+iτ)∣²/ζ_q(1+η)²≤1，其中 τ=Im v。

```math
Z_q^{\mathrm u}
=\frac{\zeta_q(v)\zeta_q(v+2\eta)}{\zeta_q(v+\eta)^2}
\prod_{p\nmid q}\left[
1-\left(\frac{p^{-v-\eta}(1-p^{-\eta})}{1-p^{-v-\eta}}\right)^2
\right].

```

```math
\eta^{-2}
\left|Z_q^{\mathrm u}
+X_{q,e}(a)X_{q,e}(b)Z_q^{\mathrm d}\right|
\ll_c L^5(1+|\Im s|+|\Im t|)^2
\quad(s,t\in(1/2)).

```

标准 ζ 界及 q 的有限 Euler 因子已包含在这条粗界内。由 |m₀(full)−m₁(full)|≤2 得到奇偶不平衡项 o(N/L⁴)；模型删区为 O(NL⁻⁹poly(k)+N^{1/2+o(1)})，模型尾部为 O(NL⁵poly(k)2⁻ᵏ)。因为 k≈48log L、48log2>33，这些误差均为 o(N/L⁴)。这里的 poly(k) 只有固定次数，k=O(log L)。

gη 的支撑中只有 h/N=1 是正整数，且 0≤gη≤1/3。结合 §13.4 的新平均界及 Nη=e^{ηL}=O(1)，得到完全无条件的模型校准：

```math
\boxed{
P_\eta+\mathcal M_\eta^{\mathrm{fin}}
=N^{1+\eta}\kappa_\eta m_{N,\eta}(N)
+O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right)
=N\kappa\mathfrak S(N)e^{\eta L}
+O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right).
}

```

Z_q 与 gamma/Mellin–Barnes 框架参见 [Gou–Wang–Xu, §2.1、§§3.1–3.3](https://arxiv.org/html/2611.18825v1)。本轮重新计算的是完成权、1/L 移动位移、原始非单位核及一致尾界。以上是在计算一个显式模型，未使用或证明真实 Ratios 猜想。

## 13.6 新的单边误差目标与精度预算

为了不混淆旧微位移误差 E_N，本节以 E₁、E₂ 记本轮两个有限实际积分与相应模型之差。

```math
\mathcal E_1=\mathcal R_\delta^{\mathrm{fin}}-\mathcal M_\delta^{\mathrm{fin}},
\qquad
\mathcal E_2=\mathcal R_{2\delta}^{\mathrm{fin}}-\mathcal M_{2\delta}^{\mathrm{fin}}.

```

有限线段关于实轴对称，保留族对字符共轭封闭，模型满足相同的共轭对称性，因此 E₁、E₂ 均为实数，下面的单边比较有明确意义。

在 GRH_N 下，将实际归约、模型校准和原始非负核下界合并。c=log(3/2) 使 2eᶜ−e²ᶜ=3/4，因此：

```math
\mathcal H_\delta
=\frac34N\kappa\mathfrak S(N)
+2\mathcal E_1-\mathcal E_2
+O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right),

```

```math
\boxed{
G_N\ge
\frac34N\kappa\mathfrak S(N)
-\bigl(\mathcal E_2-2\mathcal E_1\bigr)
-O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right).
}

```

O(log²N) 的非单位预算已被最后误差吸收。由 κ≥5/27，模型正余量至少为 5N·S(N)/36。一个固定、便于核验的充分目标是：

```math
\boxed{
\mathcal E_2-2\mathcal E_1\le\frac1{12}N\mathfrak S(N).
}

```

如果对所有充分大偶数证明这条实际有符号不等式，并有相应 GRH_N，则剔除真素数幂的 O(√N log²N) 贡献后，得到以下结论。它们目前是条件推论，不是已经取得的素数对下界。

```math
G_N^{\mathrm{prime}}
\ge\left(\frac1{18}-o(1)\right)N\mathfrak S(N)
\ge\frac1{24}N\mathfrak S(N),
\qquad
\#\{(p,q):p+q=N\}
\ge\frac{N\mathfrak S(N)}{24\log^2N}.

```

这里仍未覆盖有限初始区间。本轮完成的是从指定有限 Ratios 误差到大偶数 Goldbach 的充分归约；实际误差命题以及完整强哥猜均未证明。

直接的有符号族输入现在只付出 L² 的位移归一化。若在两个位移、整个有限矩形上，每个 q 的保留奇偶加权平均与模型之差都至多 ε_N φ*(q)，则由 ∫_{Γ₀}|Φ|≪ℓ 得：

```math
|\mathcal E_j|\ll_c NL^2\ell^2\varepsilon_N,\qquad j=1,2.

```

```math
\varepsilon_N=o(L^{-2}\ell^{-2})\quad\Longrightarrow\quad
\mathcal E_2-2\mathcal E_1=o(N);
\qquad \varepsilon_N=L^{-3}\ \text{是一项充分精度}.

```

相较旧 δ₀=L⁻⁶ 的直接 δ₀⁻²=L¹² 预算，本轮位移因子降到 L²，两个外部系数始终为 2 和 −1。这只是所需输入精度的改善；没有据此声称 ε_N=L⁻³ 已知成立。分母到临界线的距离仍随 N 缩小到常数/L，固定参数 Ratios 结论不能自动提供这一一致输入。

## 13.7 相位结构与第十二轮大位移的适用边界

完成权把分母的绝对大小从实际有限积分估计中移除了，但没有移除字符相位。令 e 为奇偶，b_e=(2e+1)/4，εψ=τ(ψ)/(iᵉ√q)。在 GRH_N 下，对临界线上的比值有以下精确分解。

```math
\mathcal Q_{\eta,\psi}(1/2+it)
=\varepsilon_\psi A_{\eta,e,q}(t)U_{\eta,\psi}(t),
\qquad
U_{\eta,\psi}(t)=
\frac{\overline{L(1/2+\eta/2+it,\psi)}}
{L(1/2+\eta/2+it,\psi)},\quad |U_{\eta,\psi}(t)|=1,

```

```math
A_{\eta,e,q}(t)=
(q/\pi)^{\eta/2-it}
\frac{\Gamma(b_e+\eta/4-it/2)}
{\Gamma(b_e-\eta/4+it/2)}.

```

本轮实际乘积用 ψ 与其共轭字符，故 εψ εbarψ=1，根数精确相消，奇偶符号仍保留。不能把这里误改成同一字符的根数平方，进而引入不属于本问题的 Gauss 平方或 Kloosterman 项。

```math
\psi(-1)\mathcal Q_{\eta,\psi}(1/2+it)
\mathcal Q_{\eta,\bar\psi}(1/2+iu)
=\psi(-1)A_{\eta,e,q}(t)A_{\eta,e,q}(u)
U_{\eta,\psi}(t)U_{\eta,\bar\psi}(u).

```

在 u=−t 上，相位乘积等于 1；离开这条反对角线，仍是需要估计的真实相位相关。单位模长本身不产生所需 N·S(N) 量级的单边余量。上述相位分解与模长界均来自同一函数方程，不构成新的 Ratios 算术输入。

第十二轮 δ*=128log L/L 处的真实正卷积渐近式也不能直接给出本轮二点正余量。对于 f(n/N)f(m/N)≠0 的 n,m，有 nm≥64N²/729；且对任意 η>0：

```math
\frac{B_{2\eta}(n)B_{2\eta}(m)}
{B_\eta(n)B_\eta(m)}
=\frac{(nm)^{\eta/2}}4
\prod_{p\mid n}(1+p^{-\eta})
\prod_{p\mid m}(1+p^{-\eta})
\ge\frac{(nm)^{\eta/2}}4.

```

η≥δ* 且 N 充分大时，右端已大于 2，所以 Qη(n,m)<0 在整个乘积支撑上成立。这里 64/729 使用完整原始核的乘积支撑；不能误用只在 n+m=N 上成立的更大常数。故这一具体二点下界必须在较小的 1/L 尺度使用，不能把大位移可证主项直接搬过来。

## 13.8 文献输入核对：带反射参数的相关仍是缺口

本轮额外核对了 Drappeau–Topacogullari 的 [Combinatorial identities and Titchmarsh’s divisor problem for multiplicative functions](https://msp.org/ant/2019/13-10/ant-v13-n10-p05-p.pdf)。其 Theorem 1.2 控制 f(n)τ(an−h) 的一类正斜率、小参数移位，要求 a 与 |h| 在 x 的小幂范围内。作者紧接着明确说明，该方法不能处理 Σ_{n<N}f(n)τ(N−n) 这一反射型问题。

这项核对只划定所引用定理的适用范围：即使换成更简单的除数函数反射权，该定理也没有提供本轮随 N 变化的反射相关。不能把正斜率或固定小移位的相关定理直接引用为 E₂−2E₁ 的界；这不等于断言所有可能的新方法都被排除。

## 13.9 多项式筛轮的标准边际估计仍不足

作为另一条路线的边界检查，令 0<α<1/2 固定、z=N^α。定义同时包含小素数与 N 全部素因子的筛轮。这里各矩都是未平均的加权和，T₂ 是单边平方矩。

```math
W_z=\operatorname{lcm}\!\left(\operatorname{rad}N,\prod_{p\le z}p\right),\quad
A_z=\{1\le n<N:(n(N-n),W_z)=1\},

```

```math
\lambda=\frac{W_z}{\varphi(W_z)}
=\prod_{\substack{p\le z\ {\rm or}\ p\mid N}}\frac p{p-1},
\qquad
a=\prod_{\substack{p\le z\\p\nmid N}}\frac{p-2}{p-1},
\qquad
\frac a\lambda=
\prod_{\substack{p\le z\\p\nmid N}}\left(1-\frac2p\right)
\prod_{p\mid N}\left(1-\frac1p\right).

```

```math
T_0=\sum_{n\in A_z}w(n/N),\quad
T_1=\sum_{n\in A_z}w(n/N)\Lambda(n),\quad
T_2=\sum_{n\in A_z}w(n/N)\Lambda(n)^2,\quad
G_{A_z}=\sum_{n\in A_z}w(n/N)\Lambda(n)\Lambda(N-n).

```

所有 p∣N 的局部因子都在定义中保留。p>z 且 p∣N 的个数为 Oα(1)，故其 λ 修正为 1+Oα(N⁻α)，对 T₀ 删除的质量为 Oα(N^{1−α}+1)。因此 λ=e^γαL(1+o(1))，且主项的全局局部乘积没有被省略。

标准维数 2 上筛，以及素数分布水平 θ 下的维数 1 下筛，分别给出以下界。BV 对应 θ=1/2；假设 EH 则可取任意固定 θ<1。实际筛参数分别为 log(N/log^B N)/log z 和 log(N^θ/log^B N)/log z；下面写的是它们的极限参数。

```math
T_0\le \frac{N\kappa a}{\lambda}
\bigl(F_2(1/\alpha)+o(1)\bigr),\qquad
T_1\ge N\kappa a\bigl(f_1(\theta/\alpha)+o(1)\bigr),

```

```math
T_2=LT_1+O(T_1)+O(\sqrt N\,L^2),\qquad
G_{A_z}\ge\frac{2T_1^2}{T_0}-T_2.

```

定 N 的反射筛在这里可以使用普通 BV/EH：对 d 只取 p∤N 的小素数因子，条件 d∣N−n 即 n≡N mod d，是既约剩余类。BV/EH 对既约剩余类取最大值，故无需对 N 平均。p∣N 的例外在 Λ 支撑上仅为对应素数幂；误差可单独控制。没有对巨大模数 W_z 使用 Siegel–Walfisz。

要通过这些标准边际界直接认证 Gram 正余量，需要认证 2T₁/(LT₀)>1+o(1)。它们提供的下界比值为 Hθ(α)。F₂(s)≥1；线性筛函数满足 f₁=0（s≤2）、f₁(s)=2e^γ log(s−1)/s（2≤s≤4），且 f₁≤1。

```math
H_\theta(\alpha)
:=2e^\gamma\alpha\,\frac{f_1(\theta/\alpha)}{F_2(1/\alpha)}
<\frac{195}{196}\theta\le\frac{195}{196}<1.

```

一组不依赖小数优化的证书如下：e^γ<25/14；在 2≤s≤4，log(s−1)/s²<39/500，于是 Hθ<4(25/14)²(39/500)θ=195θ/196。在 s≥4，Hθ≤25θ/28；s≤2 时为零。中间区间的不等式可令 t=s−1，并检查严格凸函数 39(t+1)²/500−log t：其最小点在 (52/25,209/100)，且 log(209/100)<369/500，故最小值大于 303/156250。

线性筛公式见 [Tao, The linear sieve and Chen’s theorem, Theorem 2](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)；F₂ 单调下降到 1 的性质见 [Booker–Browning, Theorem 3.1](https://research-information.bris.ac.uk/ws/portalfiles/portal/77303651/1511.00601v2.pdf)。上述 Hθ 的组合及有理常数比较为本轮推导。

该结论只否定这套标准边际界能够认证正余量，既不证明实际 Gram 量为负，也不排除利用新相关信息的其他 EH 方法。将这些筛轮作非负线性混合时，同一比值证书只是各 Hθ 的加权平均，仍小于 1。若 α≥1/2，中央支撑的两侧筛余数已经都是素数，轮内 T₁>0 本身就包含所需素数对存在性。该分支与全 Goldbach 计数的安全比较误差为 O(√N log²N)，不能沿用旧对数小轮的 O(log²N) 预算。

## 13.10 本轮状态与下一项真正需要证明的命题

| 项目 | 已完成内容及条件 |
| --- | --- |
| 完成权 B_z 的系数正性 | 无条件；整函数展开及二点点态下界已证明 |
| 素数质量 | 新位移 δ=log(3/2)/log N 上，素数对保留至少 19/20 的对数权 |
| 完整原始字符核 | 无条件精确非负条目公式；非单位正贡献至多 8log²N |
| 自然尺度模型系数 | 无条件去掉旧 log²N 损失；额外质量相对 O(loglog N/log N) |
| 有限实际 Ratios | GRH_N 下移至中心线；主字符留数精确保留，尾部及删区已控制 |
| 同一有限模型主项 | 无条件完成；两个位移合成 3κN·S(N)/4 |
| 新单边误差命题 | E₂−2E₁≤N·S(N)/12，尚未证明 |
| 直接输入精度 | 若真实有符号族误差达到 log⁻³N，即足够；未声称该估计已知 |
| 扩大筛轮的标准证书 | 即使加入 EH，同一边际界组合仍达不到正余量门槛 |
| 完整 Ratios、强 Goldbach | 均未证明；有限初始区间也未处理 |

本轮后续的算术目标应集中在两个对称位移、同一有限高导子高阶原始族上的 E₂−2E₁。无符号大小界、单位模相位、模型 Euler 正性及较大位移卷积渐近式都没有自动提供它的单边改善。若推进这条路线，需为这个实际线性组合取得新增相关信息，而不是再次计算已经明确的模型主项。
