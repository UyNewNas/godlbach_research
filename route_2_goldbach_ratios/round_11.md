# 第十一轮 有限 Ratios 模型的完整校准

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


研究日期：2026 年 11 月 27 日。本轮补齐第十轮尚未证明的连接：对同一个有限正实位移、同一个有限高度矩形及同一个高导子高阶字符族，显式 2/2 Ratios 模型等于 Nκₖ·S(N)−P_N，误差为 O(N/log²N)。证明发现，有限位移会在非 N 倍数处产生额外系数，但这些系数全部非负，且总量可以统一控制。该模型计算不需要 Ratios 猜想；真实平均与模型的差仍是未证的有符号相关输入。

## 11.1 同一个有限积分及其显式模型

```math
L=\log N,\qquad c=\log(9/8),\qquad
k=2\lceil24\log L\rceil,\qquad T=2k/c,\qquad
\sigma=\frac12+\frac1L,\qquad \delta=L^{-6}.

```

沿用第九轮 f=fₖ 及 Mellin 变换 Φ。令 g=f*f 为加性卷积。已有 0≤f≤1、∫f=1/3、TV(f)≤2，且 supp(g)⊂[16/27,3/2]、0≤g≤1/3、g(1)=κₖ∈[5/27,1/3]。记 Γ_N 为从 σ−iT 向上到 σ+iT 的线段，并令 ℓ=log(k+2)。

```math
P_N=\frac{N^2}{9\varphi(N)},\qquad
Q_0(N)=\left\lfloor\frac{\varphi(N)}{\tau(N)L^{14}}\right\rfloor,\qquad
\mathcal F_N=\{\psi\ {\rm primitive}:\ q_\psi\mid N,\ 
q_\psi>Q_0(N),\ {\rm ord}(\psi)>L\}.

```

对 e=0,1，mₑ(q) 表示 F_N 中导子为 q、满足 ψ(−1)=(−1)ᵉ 的字符数。这里使用实际保留族的精确奇偶计数。以下 Z_q 是文献 §2.1 的显式 Euler 模型；把它定义为模型并不声称它已逼近真实 L 函数平均。

```math
X_{q,e}(s)=
\left(\frac q\pi\right)^{1/2-s}
\frac{\Gamma((1-s+e)/2)}{\Gamma((s+e)/2)},\qquad
z=s+t-1,

```

```math
U_{q,\delta}(z)=Z_q(s,t;s+\delta,t+\delta)
=\prod_{p\nmid q}\left(1+
\frac{(1-p^{-\delta})^2}{p^{1+z}-1}\right),
\qquad
C_{q,\delta}(z)=\delta^{-2}
Z_q(1-t,1-s;s+\delta,t+\delta).

```

```math
\mathscr M_{N,\delta}^{-}(s,t)
=\frac1{\varphi(N)}
\sum_{q\mid N}
\left[
(m_0(q)-m_1(q))U_{q,\delta}(z)
+\delta^2
\bigl(m_0(q)X_{q,0}(s)X_{q,0}(t)
-m_1(q)X_{q,1}(s)X_{q,1}(t)\bigr)
C_{q,\delta}(z)
\right].

```

```math
\mathcal M_N^{\rm fin}
=\frac1{\delta^2(2\pi i)^2}
\int_{\Gamma_N}\int_{\Gamma_N}
N^{s+t}\Phi(s)\Phi(t)
\mathscr M_{N,\delta}^{-}(s,t)\,ds\,dt.

```

本轮模型结论为下式，N 遍历充分大偶数，隐含常数不依赖 N、k 或 N 的素因子分解。它与第十轮真实积分使用完全相同的位移、截断和字符族。

```math
\boxed{\displaystyle
\mathcal M_N^{\rm fin}
=N\kappa_k\mathfrak S(N)-P_N
+O\!\left(\frac N{L^2}\right).
}
```

## 11.2 有限位移反射核及主极点

```math
a_{q,\delta}=[\delta\zeta_q(1+\delta)]^{-2},
\qquad
F_{p,\delta}(z)=
\frac{1-2p^{-1-\delta}+p^{-1-z-2\delta}}
{(1-p^{-1-\delta})^2},

```

```math
D_{q,\delta}(z)=
a_{q,\delta}\zeta(z)
\prod_{p\nmid q}F_{p,\delta}(z)
\prod_{p\mid q}(1-p^{z-1}),
\qquad
C_{q,\delta}(z)=\Xi(z)D_{q,\delta}(z).

```

这是将分子参数 (1−t,1−s)、分母参数 (s+δ,t+δ) 直接代入 Z_q 后得到的精确恒等式，不涉及对 δ 求导。四个组合分别为 1+δ、1+δ、1+z+2δ 和 1−z。下面两式同时说明 Euler 乘积在 Re z>0 的局部一致收敛，以及移线时唯一需要单独处理的主极点。

```math
F_{p,\delta}(z)-1
=\frac{p^{-1-2\delta}(p^{-z}-p^{-1})}
{(1-p^{-1-\delta})^2},
\qquad F_{p,\delta}(1)=1,

```

```math
\operatorname*{Res}_{z=1}D_{1,\delta}(z)=a_{1,\delta},
\qquad
D_{q,\delta}\text{ 在 }z=1\text{ 解析}\quad(q>1).

```

不能将有限位移的主极点留数直接写成 1。其准确值为 a₁,δ；不过积分比较最终有足够余量吸收两者之差。

```math
1\le\delta\zeta(1+\delta)\le1+\delta,\qquad
e^{-2\delta}\le a_{1,\delta}\le1,\qquad
0\le1-a_{1,\delta}\le2\delta.

```

## 11.3 完整导子投影的每一个系数都非负

```math
H_{N,\delta}(z)
=\frac1{\varphi(N)}
\sum_{q\mid N}\varphi^*(q)q^{-z}D_{q,\delta}(z)
=\sum_{h\ge1}\frac{\mathfrak S_{N,\delta}(h)}{h^z},
\qquad \Re z>1.

```

先提取全局因子 a₁,δ。对固定素数 p，临时记 a=1/p、u=p⁻δ、x=p⁻ᶻ。若 p 不整除 N，局部因子及其系数如下；常数项和所有正次数项都非负。

```math
A_{p,\delta}(x)
=\frac{1-2au+au^2x}{(1-au)^2(1-x)},
\qquad
[x^0]A_{p,\delta}=\frac{1-2au}{(1-au)^2},
\qquad
[x^j]A_{p,\delta}=\frac{1-2au+au^2}{(1-au)^2}\quad(j\ge1).

```

若 pᵉ 恰好整除 N，需把该素数所有可能的原始导子指数一并求和。用 φ*(p)=p−2 及 φ*(pʲ)=pʲ⁻²(p−1)²（j≥2），得到有限望远镜恒等式。

```math
1-2a+ax+
(1-a/x)\sum_{j=1}^{e}\varphi^*(p^j)x^j
=\varphi(p^e)(1-a)x^e.

```

```math
B_{p,e,\delta}(x)=
\frac{(1-a)x^e+
\dfrac{a(1-u)}{\varphi(p^e)}\bigl(2-(1+u)x\bigr)}
{(1-au)^2(1-x)}.

```

```math
[x^0]B_{p,e,\delta}
=\frac{2a(1-u)}{\varphi(p^e)(1-au)^2},
\qquad
[x^j]B_{p,e,\delta}
=\frac{a(1-u)^2}{\varphi(p^e)(1-au)^2}
+\frac{(1-a)\mathbf1_{j\ge e}}{(1-au)^2}\quad(j\ge1).

```

这些系数公式包括 p=2、e=1 和 φ*(2)=0 的情形；没有删除素数 2 的局部条件。因此完整投影的每个系数都非负。按连续极限定义 δ=0 时，恢复严格的 N 整除支撑，δ>0 时则确有额外支撑。

```math
\boxed{\mathfrak S_{N,\delta}(h)\ge0\quad(h\ge1),}
\qquad
\mathfrak S_{N,0}(h)=\mathfrak S(h)\mathbf1_{N\mid h}.

```

## 11.4 目标系数下界与额外系数的总量

把 B 局部因子拆成两个系数非负的级数，前者要求局部指数至少为 e，后者记录有限位移造成的额外质量。

```math
B_{p,e,\delta}=M_{p,e,\delta}+R_{p,e,\delta},
\qquad
M_{p,e,\delta}(x)=
\frac{(1-a)x^e}{(1-au)^2(1-x)},

```

```math
R_{p,e,\delta}(x)=
\frac{a(1-u)\bigl(2-(1+u)x\bigr)}
{\varphi(p^e)(1-au)^2(1-x)}.

```

```math
\mathcal A_{N,\delta}(z)
=a_{1,\delta}
\prod_{p\nmid N}A_{p,\delta}(p^{-z})
\prod_{p^e\parallel N}M_{p,e,\delta}(p^{-z})
=\sum_{h\ge1}\frac{m_{N,\delta}(h)}{h^z},

```

```math
m_{N,\delta}(h)=0\quad(N\nmid h),\qquad
r_{N,\delta}(h):=\mathfrak S_{N,\delta}(h)-m_{N,\delta}(h)\ge0.

```

令 B_N=Σ_{p∣N} log p/(p−1)。对目标 h=N，N 外的素数常数项随 δ 增大而增加；N 内素数的支撑项相对 δ=0 至多损失 exp(−2δ log p/(p−1))。连同 a₁,δ 得到明确下界。

```math
e^{-2\delta(1+B_N)}\mathfrak S(N)
\le m_{N,\delta}(N)
\le\mathfrak S_{N,\delta}(N).

```

还需要上界才能控制全部额外质量。N 为偶数，故 N 外素数至少为 3。它们的常数项 α_p(δ) 满足 0≤d log α_p/dδ≤9 log p/p²；正次数项则随 δ 增大而减小。由于 9Σ_{p≥3}log p/p²<8，逐系数比较给出：

```math
0\le m_{N,\delta}(h)
\le e^{8\delta}\mathfrak S(h)\mathbf1_{N\mid h},
\qquad
m_{N,\delta}(N)
=\mathfrak S(N)+O\!\left(\delta(1+B_N)\mathfrak S(N)\right).

```

在实数线 s₀=1+1/L 上，pᵉ≤N 保证 p^{e/L}≤e。局部额外部分与支撑部分之比因此可直接求和，而不需要任何符号抵消。

```math
0\le
\frac{R_{p,e,\delta}(p^{-s_0})}
{M_{p,e,\delta}(p^{-s_0})}
=
\frac{a(1-u)p^{e/L}}{(1-a)^2}
\bigl(2-(1+u)p^{-s_0}\bigr)
\le 8e\,\delta\,\frac{\log p}{p}.

```

利用 S(jN)≤S(N)τ(j)，有 A_N,δ(s₀)≤e^{8δ}N⁻ˢ⁰S(N)ζ(s₀)²。将所有局部比值相乘，再用非负系数的部分和估计，得到适用于任意 X>0 的上界。

```math
\sum_{h\le X}r_{N,\delta}(h)
\le e^{8\delta}\left(\frac XN\right)^{s_0}
\mathfrak S(N)\zeta(s_0)^2
\bigl(e^{8e\delta B_N}-1\bigr).

```

```math
\boxed{\displaystyle
\sum_{h\le3N/2}r_{N,\delta}(h)
\ll \delta B_N\,\mathfrak S(N)(1+L)^2.
}

```

由于 g 的支撑中只有一个正整数倍 h/N=1，主支撑部分精确选出 h=N。额外部分用上式及 g≤1/3 控制，因而得到完整的算术主项，而不仅是下界。

```math
N\sum_{h\ge1}\mathfrak S_{N,\delta}(h)g(h/N)
=N\kappa_k\mathfrak S(N)
+O\!\left(N\delta(1+B_N)\mathfrak S(N)(1+L)^2\right).

```

这里不需要精细的最大阶估计。B_N≤L；若 N 有 r 个不同素因子，则 N/φ(N)≤r+1≤1+L/log2，又 S(N)≤N/φ(N)。代入 δ=L⁻⁶，上一误差即为 O(N/L²)。

```math
\boxed{\displaystyle
N\sum_{h\ge1}\mathfrak S_{N,\delta}(h)g(h/N)
=N\kappa_k\mathfrak S(N)+O(N/L^2).
}

```

## 11.5 完整反射积分的留数与正主项

先使用每个 q>1 的完整原始字符族。把两个奇偶计数写成 φ*(q)/2 加减 Δ(q)/2；其中 |Δ(q)|≤2。平衡部分的 gamma 恒等式与 δ 无关，故可以在有限位移下直接进行 Mellin–Barnes 合并。

```math
\frac{X_{q,0}(s)X_{q,0}(t)-X_{q,1}(s)X_{q,1}(t)}2\Xi(z)
=q^{-z}\frac{\Gamma(1-s)\Gamma(1-t)}{\Gamma(1-z)},

```

```math
\frac1{2\pi i}\int_{(\sigma)}
\Phi(s)\Phi(1+z-s)
\frac{\Gamma(1-s)\Gamma(s-z)}{\Gamma(1-z)}\,ds
=\widetilde g(z),\qquad \Re z=2/L.

```

实际 Φ 的 k 阶衰减保证完整双积分绝对收敛；此处不把仅有 BV 的一般函数误当成具有任意阶 Mellin 衰减。平衡反射项因此精确成为：

```math
\mathcal B_{N,\delta}^{\rm full}
=\frac N{\varphi(N)}
\sum_{\substack{q\mid N\\q>1}}\varphi^*(q)
\frac1{2\pi i}\int_{(2/L)}
(N/q)^zD_{q,\delta}(z)\widetilde g(z)\,dz.

```

q>1 的线移到 Re z=3/2 不穿过极点。在该线加回再减去 q=1，使用上一节完整导子级数；然后把减去的 q=1 积分移到 Re z=1/4。由于 ĝ(1)=(∫f)²=1/9，得到包括留数的精确公式。

```math
\mathcal B_{N,\delta}^{\rm full}
=N\sum_{h\ge1}\mathfrak S_{N,\delta}(h)g(h/N)
-a_{1,\delta}P_N-J_{N,\delta},

```

```math
J_{N,\delta}
=\frac N{\varphi(N)}
\frac1{2\pi i}\int_{(1/4)}
N^zD_{1,\delta}(z)\widetilde g(z)\,dz.

```

J 的估计不损失随 k 增大的导数常数。将 f 延拓为零，在分布意义下 g″=Df*Df，且总变差至多 4。固定支撑离开零点，两次分部积分给 ĝ(a+it)≪(1+t²)⁻¹，统一适用于 0≤a≤3/2。Re z=1/4 上的 Euler 乘积一致有界，ζ(1/4+it)≪(1+|t|)³⁄⁴ 已足够保证绝对可积。

```math
J_{N,\delta}\ll N^{1/4}\frac N{\varphi(N)}
\ll N^{1/4}L,
\qquad
|(1-a_{1,\delta})P_N|\le2\delta P_N\ll N/L^5.

```

```math
\boxed{\displaystyle
\mathcal B_{N,\delta}^{\rm full}
=N\kappa_k\mathfrak S(N)-P_N+O(N/L^2).
}

```

这一步直接计算有限 δ 的模型，不需要先求混合导数，再把导数模型反过来视作有限位移模型。

## 11.6 有限高度 常数漏项与模型删区

在移动线 Re z=2/L 上，以下所有常数都与 N 无关。普通核减去常数后，可直接由绝对收敛 Euler 乘积估计。

```math
\delta^{-2}|U_{q,\delta}(z)-1|\ll L^3,\qquad
|X_{q,e}(\sigma+ix)X_{q,e}(\sigma+iy)|\ll1.

```

反射核也只有多项式增长。为避免隐含的固定半平面常数，先把 Euler 乘积抽出 ζ(1+z+2δ)。令 E_q,δ 为下式中的绝对一致有界乘积。

```math
E_{q,\delta}(z)=
\prod_{p\nmid q}
\left[
1-\left(
\frac{p^{-1-\delta}-p^{-1-z-2\delta}}
{1-p^{-1-\delta}}
\right)^2
\right],\qquad
|E_{q,\delta}(z)|\ll1,

```

```math
C_{q,\delta}(z)=
a_{1,\delta}\zeta(1-z)\zeta(1+z+2\delta)E_{q,\delta}(z)
\prod_{p\mid q}
\frac{(1-p^{z-1})(1-p^{-1-z-2\delta})}
{(1-p^{-1-\delta})^2}.

```

有限乘积的模至多为常数乘 (q/φ(q))⁴。因 (2/L)log q≤2，因子 p^{2/L} 的累计代价有统一常数上界。Euler 求和给 ζ(1−z)≪L+|Im z|，绝对收敛给 ζ(1+z+2δ)≪L。仅用 q/φ(q)≤N/φ(N)≪L，就得到足够的粗界：

```math
|C_{q,\delta}(2/L+iv)|
\ll L^2\left(\frac N{\varphi(N)}\right)^4(1+|v|)
\ll L^6(1+|v|).

```

这与奇偶反演系数的指数增长是两件事：化简后的显式模型本身没有该指数增长；从两个无符号误差恢复有符号误差时才会出现它。

```math
\int_{\mathbb R}|\Phi(\sigma+it)|\,dt\ll\ell,\qquad
\int_{\mathbb R}(1+|t|)|\Phi(\sigma+it)|\,dt\ll k,

```

```math
\int_{|t|>T}|\Phi(\sigma+it)|\,dt\ll 2^{-k}/k,\qquad
\int_{|t|>T}(1+|t|)|\Phi(\sigma+it)|\,dt\ll2^{-k}.

```

普通核中的 δ⁻² 常数项单独处理。完整 Mellin 反演为 f(1/N)=0，所以有限线段只留下可量化的漏项。该估计对任意不超过 φ(N) 个字符的模型子族都有效，不要求删区后奇偶数目仍相等。

```math
\mathcal J_T=\frac1{2\pi i}\int_{\Gamma_N}N^s\Phi(s)\,ds,
\qquad
|\mathcal J_T|\ll\sqrt N\,2^{-k}/k,
\qquad
\delta^{-2}|\mathcal J_T|^2
\ll N\delta^{-2}4^{-k}/k^2.

```

设 K_N=L³ℓ²+L⁶kℓ≪L⁷。完整原始族中，两项带 Δ(q) 的不平衡部分为 O((N/φ(N))τ(N)K_N)。即便只用 τ(N)≤2√N，这也是 o(N/L²)。移回有限矩形的剩余尾项则为 O(NL⁶ℓ2⁻ᵏ)。

```math
2^{-k}\le L^{-48\log2},\qquad48\log2>33,
\qquad
NL^6\ell\,2^{-k}\ll N/L^{20},
\qquad
N\delta^{-2}4^{-k}/k^2\ll N/L^{50}.

```

最后独立估计被删除的模型，而不借用真实积分的删区结论。低导子字符总数至多 τ(N)Q₀≤φ(N)/L¹⁴；此前已证明低阶字符总数为 N¹⁄²⁺ᵒ⁽¹⁾。对每个被删除的模型项先分离常数，剩余积分的绝对值至多 NK_N/φ(N)。

```math
D_{\rm del}\le\frac{\varphi(N)}{L^{14}}+N^{1/2+o(1)},
\qquad
|\mathcal M_{\rm del}^{\rm fin}|
\ll \frac{NK_N D_{\rm del}}{\varphi(N)}
+N\delta^{-2}4^{-k}/k^2
=o(N/L^2).

```

至此，有限 δ、有限 T、主极点、奇偶不平衡、低导子及低阶字符删区均在同一归一化下闭合，证明 11.1 的有限模型公式。整个模型计算不使用 GRH；GRH_N 用在第十轮的真实 L 函数积分表示。

## 11.7 将未证部分准确定位为一项有符号误差

```math
\mathcal E_N
:=\mathcal R_N^{\rm fin}-\mathcal M_N^{\rm fin}.

```

两项有限积分都为实数：权重、实位移及字符族在复共轭下保持不变。将本轮模型公式与第十轮真实公式相减，在 GRH_N 下得到：

```math
\boxed{\displaystyle
\mathcal G_N
=N\kappa_k\mathfrak S(N)+\mathcal E_N
+O(N/L^2).
}

```

现在可以把模型主项和未知相关误差分开陈述。一个带固定余量的充分条件为下式；它比要求 E_N=o(N) 更弱，但本轮并未证明它。

```math
\boxed{\displaystyle
\mathcal E_N\ge-\frac1{12}N\mathfrak S(N).
}
\quad\Longrightarrow\quad
\mathcal G_N\ge\frac1{12}N\mathfrak S(N)
\qquad(N\text{ 充分大}).

```

常数核查：κₖ≥5/27，而 5/27−1/12−1/12=1/54>0，可吸收 O(N/L²)。含高次素数幂的配对总权重为 O(√N L²)，所以该条件还会给中央真素数配对权重至少 N·S(N)/24，并给相应有序素数对数至少 N·S(N)/(24L²)。这是充分大范围的条件性结论；得到所有偶数仍须处理有限初始区间。

当前由 G_N≥0 只能推出 E_N≥−Nκₖ·S(N)−O(N/L²)，尚不能达到上面的严格余量。模型的非负系数不能用于替代真实平均的误差估计。

## 11.8 有符号输入与无符号输入的精度不能混用

如果直接对已归一化的有符号平均减模型给出盒内一致界 ε_N，两个 Mellin L¹ 范数及 δ⁻² 只产生下列代价。因此，一个直接的有符号 O(L⁻¹⁴) 输入足够给 E_N=o(N)。这仍是假设，不是已获得的估计。

```math
|\mathcal E_N|
\ll N L^{12}\ell^2\varepsilon_N,
\qquad
\varepsilon_N=o(L^{-12}\ell^{-2})
\quad\Longrightarrow\quad \mathcal E_N=o(N).

```

若使用 q∣N、q>Q₀ 的每个完整原始导子族的两个无符号 Ratios 平均，必须保留精确奇偶反演。令 E_q 和 E_q^∨ 分别是分子 (s,t) 与 (1−t,1−s)、共同分母 (s+δ,t+δ) 处的模型误差；则有符号误差为 C_R E_q+C_V E_q^∨。

```math
C_R(s,t)=
\frac{\cos(\pi(s-t)/2)}
{\sin(\pi(s+t-1)/2)},\qquad
C_V(q;s,t)=
-\frac{(2\pi)^{s+t}}
{2q^{s+t-1}\Gamma(s)\Gamma(t)
\sin(\pi(s+t-1)/2)}.

```

分母在本轮矩形内不为零。相关退化位置是 s+t=1，而非 s=t。在 s=σ+ix、t=σ−ix 上，|C_R|=cosh(πx)/sin(π/L)，仍有指数放大。有限高度只把它转化为一个固定但很大的对数幂。

```math
W_{q,N}=
\int_{-T}^{T}\int_{-T}^{T}
|\Phi(\sigma+ix)\Phi(\sigma+iy)|
\bigl(|C_R|+|C_V|\bigr)\,dx\,dy.

```

本轮权重在盒内还有匹配下界：|Φ(σ+ix)| 与 (1+|x|)⁻¹·sinc(c|x|/k)ᵏ 相比只差统一常数。原因是箱形 Mellin 分子的两个基数模不相同，且 0≤c|x|/k≤2<π。令 a₀=sin2/2，可得到该绝对传递范数的双向估计。

```math
W_{q,N}\asymp
\frac{e^{\pi T}a_0^{2k}}{T^2}\log L
\asymp\frac{L^{A}}{\log L},
\qquad
A=96\left(\frac{\pi}{c}+\log\frac{\sin2}{2}\right)>0,
\qquad 1<q\le N.

```

下界来自两个反向角点附近。写 x=T−u、y=−T+v，0≤u,v≤1；剩下的积分为 ∬(L⁻²+(u−v)²)⁻¹⁄² du dv，与 log L 同阶。不能把角点处的 L 放大直接乘到固定面积上：其最强部分仅宽 1/L。上界由 sinc 的对数导数及端点指数衰减控制，使用 π/2−1−c(1/2−cot2)>0。

若两个无符号误差分别满足 |E_q|、|E_q^∨|≤φ*(q)ε_N，则求和权重不超过 1，绝对传递给出下式。它说明同样的弱对数误差预算不能直接在有符号与无符号输入之间互换。

```math
|\mathcal E_N|
\ll N\,\varepsilon_N\,\frac{L^{12+A}}{\log L}
+o(N/L^2).

```

该范数结论只描述逐点取绝对值的误差传递方法。它不声称真实的两个解析误差相互独立、达到最坏范数，或不可能进一步抵消。若能直接控制组合 2E_q^∨−(h₀+h₁)E_q，仍可能绕过这一大范数；这种相关误差估计正是尚需新增的内容。

## 11.9 文献假设的移动参数边界与当前状态

Gou–Wang–Xu 的 Dirichlet Hypothesis 1.1 对每个固定 η 给出估计，并允许常数依赖 η。不能仅凭这一表述把 η 替换为本轮的 1/L+δ；§3.6 的分子插值也不能自动补齐该一致性。Appendix A 的移动线结果用于 ζ 与 Hecke 家族，开头明确保留字符论证的正幂次节省，不能作为本轮移动 Dirichlet 输入的现成依据。

若另行证明在本轮两个准确分子点集、共同移动分母上，有对 N 一致的导子幂次误差 O(q^{1−ω+ε}(1+T)^B)，ω>0 固定，则它能吸收上节所有对数损失。因为 Q₀=N^{1−o(1)}，而 T=O(loglogN)=o(logQ₀)。这是一项充分的额外一致性输入，不是从固定 η 的引文中直接推出的结果。

| 对象 | 本轮状态 | 条件 |
| --- | --- | --- |
| 有限位移完整导子系数全部非负 | 已推导并独立复核 | 无条件的模型代数 |
| 非 N 倍数系数的总量 | 已控制，给 O(N/log²N) 算术误差 | 无条件 |
| 同一有限矩形与删区后的模型主项 | 已闭合为 Nκₖ·S(N)−P_N+O(N/log²N) | 无条件的模型计算 |
| 真实计数与有限 Ratios 积分的联系 | 沿用第十轮 | GRH_N |
| 真实误差 E_N≥−N·S(N)/12 | 尚未证明 | 仍需有符号相关估计 |
| 固定 η 的无符号 Ratios 输入改为移动参数 | 不能自动替换 | 需额外统一性或新的传递论证 |
| 强二元 Goldbach | 尚未证明 | 逐点余量仍未闭合 |

来源与推导边界：[Gou–Wang–Xu, Landau’s problems through ratios of L-functions, arXiv 2611.18825v1](https://arxiv.org/html/2611.18825v1)，§2.1 提供 Z_q 的 Euler 模型，§§3.1–3.3 提供奇偶反演及 gamma/Mellin–Barnes 恒等式，Hypothesis 1.1 与 Appendix A 用于核对条件范围。本轮给出了有限 δ 的完整局部导子求和、非负分解及总量估计，并针对随 N 变化的 fₖ、σ、δ、T 重新建立一致界。上述模型证明与真实 Ratios 误差估计严格分开。
