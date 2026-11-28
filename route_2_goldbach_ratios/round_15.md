# 第十五轮 非单位删除与固定正位移夹逼

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


研究日期：2026 年 11 月 27 日。本轮证明完整原始核的非单位层在每个固定自然位移下为 o(N·S(N))，并把全部固定阶纯卷积相关归到真正的单位反射和。单位层的统一 eᵗ 增长界进一步给出固定正位移网格上的任意精度有限差分夹逼。实际低阶相关的恒等式表明，即使若干广义 von Mangoldt 矩具有预期主项，Goldbach 计数仍可作为一个独立参数保留。所需尖锐 Ratios 单边估计仍未取得。

## 15.1 单位反射层与待删的非单位层

沿用 L=log N、B_z、K_N、f=f_k 与 S(N)。本轮以 Vᵘ 表示真正的单位反射聚合，Vⁿᵘ=V−Vᵘ 表示其余非负层。两参数的两个聚合都具有非负 Taylor 系数。

```math
V^{\rm u}(\eta,\xi)
=\sum_{\substack{n+m=N\\(n,N)=1}}
f(n/N)f(m/N)B_\eta(n)B_\xi(m),\qquad
V^{\rm nu}(\eta,\xi)=V(\eta,\xi)-V^{\rm u}(\eta,\xi)\ge0.
```

D_N(nm)=1 时，K_N 的同余条件在既定支撑上恰好等于 n+m=N；因此上述差额精确覆盖全部 D>1 的层，不涉及改变模型。新增实际估计为：

```math
\boxed{
V^{\rm nu}(t/L,t/L)
\ll t e^{5t}N\mathfrak S(N)\frac{\log L}{L}
\qquad(t\ge1).
}
```

隐含常数及充分大 N 的门槛均与 t 和 N 的素因子分解无关。固定 A>0 时，混合位移由单调性得到统一推论：

```math
\boxed{
0\le V(\eta,\xi)-V^{\rm u}(\eta,\xi)
\ll_A N\mathfrak S(N)\frac{\log L}{L},
\qquad 0\le\eta L,\xi L\le A.
}
```

这个估计使用第十四轮的全原始导子层分解，并新增一个标记素数换元。它不是引用文献中的现成结论；外部输入仍仅为 [Henriot 2014 勘误的 New Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)。以下给出完整局部处理。

## 15.2 小素数标记恢复强制整除的密度

令 η=t/L、r_p=1−p⁻η，按酉因子 D∥N 分层，置 M=N/D、R=rad(D)。在精确 D 层中，(nm,M)=1、R∣nm、n+m=h=jM，且 16D/27≤j≤3D/2。选择 P=L⁴。若 D 的素因子都不超过 P 且 D>1，则至少有一个 p∣D 满足 p∣n 或 p∣m；对这两个方向及被标记的 p 作非负并集上界。

以 p∣n 为例，令 n=pa。为避免 p∣a 时重复计算 r_p，先定义删除 p 局部因子的 r^(p)，再分 h 是否被 p 整除。

```math
r_\eta^{(p)}(a)=\prod_{\substack{q\mid a\\q\ne p}}r_q,\qquad
r_\eta(pa)=r_p\,r_\eta^{(p)}(a).
```

```math
\begin{array}{c|c|c}
\text{条件}&(Q_1(a),Q_2(a))&
r_\eta(pa)r_\eta(h-pa)\\ \hline
p\nmid h&(a,h-pa)&
r_p\,r_\eta^{(p)}(a)r_\eta^{(p)}(h-pa)\\
p\mid h&(a,h/p-a)&
r_p^2\,r_\eta^{(p)}(a)r_\eta^{(p)}(h/p-a)
\end{array}
```

两种情形中的线性多项式均 primitive。第一行使用 gcd(p,h)=1；第二行已除去共同的 p。除标记 p 外，其他素数 q 的联合赋值分布与原来 (n,h−n) 的局部分布相同。

抽出 rη(R) 后，采用联合乘法上包络 F_{D,p}：标记 p 的所有局部值取 1；q∣M 时任一坐标含 q 就取 0；q∣D 且 q≠p 时，两坐标都含 q 取 r_q，其余情况取 1；q∤N 时，每个含 q 的坐标贡献一个 r_q。两个坐标均不含 q 时局部值总为 1。故 F_{D,p}(1,1)=1、0≤F_{D,p}≤1，并满足固定参数的 M₂ 条件。

```math
r_\eta(n)r_\eta(m)\,
\mathbf1_{D_N(nm)=D,\ p\mid n}
\le
r_\eta(R)\,F_{D,p}(Q_1(a),Q_2(a))
\quad(n=pa,\ m=h-pa).
```

当 p∣h 时，可保留额外 r_p，也可用 r_p≤1 舍去。这里没有把“其他 q∣D 必须出现”的零指标放进乘性函数；这些条件已被放松。直接令 F(1,1)=0 将不符合所用函数类。

Henriot 定理可统一取总次数 g=2、区间参数 α₀=δ₀=1/2、A=B=2、ε=1/1000。换元后，用固定个区间覆盖实际支撑，并保持两个多项式为正，各区间均满足 x≈y≈N/p、y≤x。由于 p≤L⁴ 且 ∥Q₁Q₂∥≪N，x≥C₀∥Q₁Q₂∥^{1/2} 与 x^{1/2}<y 一致成立。New Theorem 5 的筛积从 g<p 开始；它允许这里可能出现的固定素因子 2。

修正后的精确联合赋值计数给出以下 Euler 和因子。q∣M 的情况优先，且该行不适用于标记 p。

| 素数位置 | 局部 Euler 和因子 |
| --- | --- |
| q∣M | 1 |
| q∣D，q≠p，q∤h | 1+2/q |
| q∣D，q≠p，q∣h | 1+r_q/q |
| q∤N，q∤h | 1+2r_q/q |
| q∤N，q∣h | 1+r_q²/q |
| 标记 p | 1+ρ_Q(p)/p |

在标记 p>2 处，乘定理外面的筛因子后不超过 1。相对于 N 的基准因子 1−1/p，代价至多 p/(p−1)，已经计入 D/φ(D)。p=2 的外筛因子不存在，局部和至多为 2，仅需一个绝对常数。

```math
\left(1-\frac{\rho_Q(p)}p\right)
\left(1+\frac{\rho_Q(p)}p\right)\le1
\quad(p>2),\qquad
\frac1{1-1/p}=\frac p{p-1}.
```

其余局部比较与第十四轮相同。记 ϱ(D)=D/φ(D)，γ_N(j)=∏_{q∣j,q∤N}(q−1)/(q−2)，Ση(N)=Σ_{q≤N}r_q/q。这样恢复了一个真实的 1/p 密度：

```math
\sum_{\substack{n+m=h\\n,m\ {\rm in\ support}\\
D_N(nm)=D,\ p\mid n}}
r_\eta(n)r_\eta(m)
\ll
\frac{N\mathfrak S(N)}{pL^2}
r_\eta(R)\,\varrho(D)\,
\gamma_N(j)e^{2\Sigma_\eta(N)}.
```

利用 Σ_{j≤X}γ_N(j)≤X/C₂，乘核权 1/φ(D)，并恢复 B 权的 eᵗη⁻²。第十四轮的 Mertens 估计给 e^{2Ση(N)}≪t²（t≥1）。再对 D 和标记 p 求和：

```math
V^{\rm nu}_{\rm small}
\ll
N\mathfrak S(N)e^t
\prod_{q\mid N}\left(1+r_q\varrho(q)^2\right)
\sum_{\substack{p\mid N\\p\le P}}
\frac{r_p\varrho(p)^2}{p}.
```

```math
\prod_{q\mid N}\left(1+r_q\varrho(q)^2\right)
\le e^{4t},\qquad
\sum_{p\mid N}\frac{r_p\varrho(p)^2}{p}
\ll \frac tL\sum_{p\mid N}\frac{\log p}{p}
\ll t\frac{\log L}{L}.
```

最后一个素数和可在 p=L 处分段：小素数部分为 O(log L)，大素数部分至多 L⁻¹Σ_{p∣N}log p≤1。于是小素数标记的总贡献满足所需 t e^{5t}·log L/L 上界。

## 15.3 大素数层的直接计数

若 D 含 p>P，不再应用乘法函数定理。对固定 h=jM，条件 R∣n(h−n) 在模 R 下至多有 2^{ω(R)} 个剩余类。由于 R≤N，CRT 计数的加一误差可直接吸收：

```math
\#\{1\le n\le N:R\mid n(h-n)\}
\le\left(\frac NR+1\right)2^{\omega(R)}
\le\frac{2N}{R}2^{\omega(R)}.
```

对 j≤3D/2 求和并乘 1/φ(D)，再利用 rη(n)rη(m)≤rη(R)，得到第 D 层上界。

```math
V_D(t/L,t/L)
\le
3Ne^t\frac{L^2}{t^2}
\prod_{q\mid D}\frac{2r_q}{q-1}.
```

令 a_q=2r_q/(q−1)。对至少含一个 p>P 的层作 Euler 乘积并集上界，并分别估计总乘积与大素数尾。

```math
V^{\rm nu}_{\rm large}
\le
3Ne^t\frac{L^2}{t^2}
\prod_{q\mid N}(1+a_q)
\sum_{\substack{p\mid N\\p>P}}a_p,
```

```math
\prod_{q\mid N}(1+a_q)\le e^{2t},\qquad
\sum_{\substack{p\mid N\\p>P}}a_p
\le\frac{4L}{P\log P}.
```

```math
V^{\rm nu}_{\rm large}
\ll
\frac{Ne^{3t}L^3}{t^2P\log P}
\ll
\frac{Ne^{3t}}{t^2L\log L}
\qquad(P=L^4).
```

该项被 §15.1 的目标界吸收。小素数层与大素数层覆盖全部 D>1；也可允许其重叠，因为所有项非负。该证明对 N 的任意高次素因子均一致，不要求 N 平方自由。

## 15.4 单位层的增长界及固定阶相关迁移

对 D=1 单独应用第十四轮的 Henriot 上界，不再支付非单位层的 e^{4t}，得到更强的统一增长界：

```math
\boxed{
V^{\rm u}(t/L,t/L)
\le C_{\rm u}e^tN\mathfrak S(N)
\qquad(t\ge1).
}
```

具体地，单位层仅有 h=N，筛积给 S(N)/L²，而 B 的归一化产生 eᵗL²/t²；e^{2Ση(N)}≪t² 将余下因子消去。Cᵤ 与 N₀ 均不依赖 t。完整核相应满足：

```math
V(t/L,t/L)
\ll
N\mathfrak S(N)\left(
e^t+t e^{5t}\frac{\log L}{L}
\right)
\qquad(t\ge1).
```

这不是一个对所有 t 都只有 eᵗ 的完整核上界。对固定 t，第二项趋于零；若 t 随 N 增长，必须保留其 e^{5t}。

非单位部分同样有非负 Taylor 系数。在 t=1 处保留指定系数，并用 [z^{a−1}]B_z≥Λ^{*a}/a!，得到全部固定阶纯卷积配对的迁移。

```math
\boxed{
0\le
\langle\Lambda^{*a},\Lambda^{*b}\rangle_N
-\langle\Lambda^{*a},\Lambda^{*b}\rangle_N^{\rm u}
\ll_{a,b}
N\mathfrak S(N)L^{a+b-2}\frac{\log L}{L}.
}
```

因此后面的低阶曲率可以只研究 n+m=N、(n,N)=1 的真实反射和。此处的删除已在实际算术层证明，无须假设 Ratios。

## 15.5 固定正网格上的有限差分夹逼

先给一个可直接重复积分证明的引理。设 F(t)=Σ_{m≥0}a_mt^m 为整函数、a_m≥0，且 F(t)≤Ce^{αt} 对所有 t≥1 成立。定义有限正点组合 H_{k,c}，其误差就是前向差分。

```math
H_{k,c}(F)=\sum_{j=1}^k(-1)^{j-1}\binom kjF(jc),\qquad
D_{k,c}(F)=\Delta_c^kF(0)\ge0,
```

```math
H_{k,c}(F)=F(0)-(-1)^kD_{k,c}(F).
```

因此偶阶为下界、奇阶为上界。对 k≥max(1,⌈α⌉)，非负系数给 F(x+r)≥rᵏF^{(k)}(x)/k!。取 r=k/α≥1，并重复使用微积分基本定理：

```math
F^{(k)}(x)\le Ck!\left(\frac{\alpha e}{k}\right)^k e^{\alpha x},\qquad
\Delta_c^kF(0)
=\int_{[0,c]^k}F^{(k)}(s_1+\cdots+s_k)\,ds_1\cdots ds_k.
```

```math
\boxed{
0\le D_{k,c}(F)
\le C\frac{k!e^k}{k^k}(e^{\alpha c}-1)^k
\le C\sqrt{2\pi k}\,e^{1/(12k)}(e^{\alpha c}-1)^k.
}
```

对固定 0<c<log 2/α，这给出 O_c(√k·ρᵏ)、ρ<1 的统一误差。纯指数 F=Ce^{αt} 已达到指数速率 ρᵏ；这里不声称 √k 前因子最优。

完整核上一轮的 e^{5t} 界只能直接支持 c<log 2/5。单位核的新 eᵗ 界则允许 c<log 2，特别是原来 c=log(3/2)，此时 ρ=1/2。记归一化函数 F_Nᵘ(t)=Vᵘ(t/L,t/L)/(N·S(N))，得到：

```math
\boxed{
D_{k,c}(F_N^{\rm u})
\le
C_{\rm u}\frac{k!e^k}{k^k}2^{-k}
\ll\sqrt{k}\,2^{-k},
\qquad c=\log(3/2),\ k\ge1.
}
```

必须区分逐个函数的指数型与对整族一致的增长常数。例 F_M(t)=eᵗΣ_{j=0}^M(4t)^j/j!：每个 F_M 的指数型为 1，系数非负且统一≤e^{5t}，但固定 k,c 时 Δ_c^kF_M(0)趋于(e^{5c}−1)^k。因此不能仅凭逐个 N 的指数型为 1，把完整核的统一指数 5 换成 1。

偶阶下界本身也不随 k 单调。例如 F(t)=1+t⁴ 时 H₄−H₂=−10c⁴。若需要嵌套区间，可取已有偶阶下界的最大值及已有奇阶上界的最小值；不声称 H₄ 逐项支配 H₂ 或上一轮交叉式。

## 15.6 由有限正位移值夹逼真实素数对量

在原始未归一化量上，定义 H_kᵘ 与 H_k，分别把 Vᵘ 和 V 代入相同的有限组合；所有采样点为 jc/L，j=1,…,k，没有零位移采样点。以下固定 c=log(3/2)。

```math
\mathcal H_k^{\rm u}
=\sum_{j=1}^k(-1)^{j-1}\binom kj
V^{\rm u}(jc/L,jc/L),\qquad
\mathcal H_k
=\sum_{j=1}^k(-1)^{j-1}\binom kjV(jc/L,jc/L).
```

先按所需精度选定 k，再令 N 足够大。§15.1 给出完整核与单位核有限组合的迁移，并明确暴露其 ℓ¹ 放大：

```math
\sum_{j=1}^k\binom kj=2^k-1,\qquad
|\mathcal H_k-\mathcal H_k^{\rm u}|
\ll_k N\mathfrak S(N)\frac{\log L}{L}.
```

记 G_Nᵘ=Vᵘ(0,0)。非单位反射 Λ 项至多 2L²：若 n+m=N、Λ(n)Λ(m)>0 且 (n,N)>1，则必为同一个 p 的两幂 pᵃ、pᵇ；每个 p 至多两个有序解。移除任一真素数幂的总预算则仍为 O(√N L²)，两种误差不能混淆。令 G_N^prime 为相同 f 权下的真正素数对对数和。

```math
0\le G_N-G_N^{\rm u}\le2L^2,\qquad
G_N-G_N^{\rm prime}=O(\sqrt N\,L^2).
```

完整核的系数正性直接给每阶上下界，而新非单位删除与单位核差分界给它们距真实量的统一精度。

```math
\mathcal H_{2r}-O(\sqrt N\,L^2)
\le G_N^{\rm prime}
\le\mathcal H_{2r+1}+O(\sqrt N\,L^2),
```

```math
\boxed{
|G_N^{\rm prime}-\mathcal H_k|
\le
C_{\rm u}\frac{k!e^k}{k^k}2^{-k}N\mathfrak S(N)
+O_k\!\left(N\mathfrak S(N)\frac{\log L}{L}\right)
+O(\sqrt N\,L^2).
}
```

所以固定最小正位移 c/L 时，仍能以与 N 无关的有限个正采样点达到任意固定相对精度。其机制与上一轮高阶 Taylor 尾相同；新增的是只用正点值的明确线性组合和误差符号。若允许 c→0，原先正系数预算本已给 F(c)−F(0)≤cF(1)，不能把正点恢复本身称为首次得到。

有限 Ratios 校准可从 {c,2c} 扩展到任意预先固定的正点集合 {c,…,kc}：同一局部因子公式、有限矩形移线及删族预算仍成立，常数允许依赖 k。该延伸不意味着可以不另检查误差就令 k随N增长。定义 E_N(t)=R_{t/L,t/L}^fin−M_{t/L,t/L}^fin，则 GRH_N 下：

```math
V(t/L,t/L)
=\kappa N\mathfrak S(N)e^t+\mathcal E_N(t)
+O_t\!\left(N\mathfrak S(N)\frac{\log L}{L}\right)
\quad(t>0\text{ 固定}).
```

```math
\mathcal S_k(N)
:=\sum_{j=1}^k(-1)^j\binom kj\mathcal E_N(jc),\qquad
\mathcal H_k
=\kappa N\mathfrak S(N)\bigl[1-(1-e^c)^k\bigr]
-\mathcal S_k(N)
+O_k\!\left(N\mathfrak S(N)\frac{\log L}{L}\right).
```

对偶数 k，模型系数为 1−2⁻ᵏ；k=2 恰好回到第十三轮的 E₂₂−2E₁₁。每个更高阶对应不同的实际有符号误差。

```math
\boxed{
\mathcal S_{2r}(N)\le \frac1{12}N\mathfrak S(N)
\ \Longrightarrow\
G_N^{\rm prime}\ge
\left[\kappa(1-2^{-2r})-\frac1{12}-o(1)\right]
N\mathfrak S(N)
\quad(\mathrm{GRH}_N).
}
```

这仍是一项未证充分输入。有限差分没有给出 S₂ᵣ 的上界；若只有逐点绝对误差，最坏会被 2^{2r}−1 放大。提高阶数不能直接消除原 Ratios 缺口。

## 15.7 原始与模 N 诱导比值的积分迁移

非单位删除还给出实际 Euler 因子的积分后控制。令 χ_N 为原始 ψ 模 q∣N 诱导到模 N 的字符。本节始终使用未减常数的比值 Qη,ψ=L(s−η/2,ψ)/L(s+η/2,ψ)，Mellin 积分外另有 1/η。若改用 (Q−1)/η，必须先恢复未减常数形式；只消去 n=1 的常数项，不可丢弃整个 Euler 修正。

```math
\mathcal Q_{\eta,\chi_N}(s)
=\mathcal Q_{\eta,\psi}(s)\,
\mathcal A_{\eta,\psi,N}(s),\qquad
\mathcal A_{\eta,\psi,N}(s)
=
\prod_{\substack{p\mid N\\p\nmid q}}
\frac{1-\psi(p)p^{-s+\eta/2}}
{1-\psi(p)p^{-s-\eta/2}}.
```

完整模 N 字符正交给出 Vᵘ，完整原始导子正交给出 V。固定两个常数 0<a₀≤A，并限制 a₀≤ηL,ξL≤A 时，Euler 因子及其逆在 Re s≥1/2 上一致有界。事实上，N 足够大时 η≤1/2，按 p≤L 与 p>L 分段可得：

```math
\sum_{p\mid N}\frac{\log p}{\sqrt p}\ll\sqrt L,\qquad
|\log\mathcal A_{\eta,\psi,N}(s)|
\ll_A\eta\sqrt L\ll_A L^{-1/2}.
```

这个逐点界足以保留原移线尾项和小导子、低阶字符删除中的绝对预算，因为它们只需一个统一乘法常数。它不够直接在 L² 归一化后删除 A−1。更小的积分差要由算术非单位估计推出。

主字符在 s=1+η/2 的残数乘以下列实因子。记 B_N=Σ_{p∣N}log p/(p−1)≪log L，则：

```math
\alpha_{\eta,N}
=
\prod_{p\mid N}\frac{1-p^{-1}}{1-p^{-1-\eta}}
=
1+O_A(\eta B_N)
=
1+O_A\!\left(\frac{\log L}{L}\right),\qquad
0<\alpha_{\eta,N}\le1.
```

```math
P_{\eta,\xi}^{\rm ind}
=\alpha_{\eta,N}\alpha_{\xi,N}P_{\eta,\xi},\qquad
|P_{\eta,\xi}^{\rm ind}-P_{\eta,\xi}|
\ll_A N\mathfrak S(N)\frac{\log L}{L}.
```

在 GRH_N 下，对相同有限矩形和相同高导子高阶保留族，设 R^ind 为加入上述精确 Euler 因子后的实际积分。原 Mellin 论证及绝对删区预算给 Vᵘ=P^ind+R^ind+O_{a₀,A}(N/L⁴)。与 V 的公式相减，得到：

```math
\boxed{
\mathcal R_{\eta,\xi}^{\rm ind,fin}
-\mathcal R_{\eta,\xi}^{\rm fin}
=
-V^{\rm nu}(\eta,\xi)
-\bigl(P_{\eta,\xi}^{\rm ind}-P_{\eta,\xi}\bigr)
+O_{a_0,A}(N/L^4)
=
O_{a_0,A}\!\left(N\mathfrak S(N)\frac{\log L}{L}\right).
}
```

这是实际有符号族积分完成之后的迁移，不是逐字符误差估计。此处没有另外宣称已经独立推导了诱导比值的 Ratios 模型；主极点修正已明确保留。

## 15.8 低阶纯卷积中保留的 Goldbach 标量

以下全部在单位反射核中定义。为避免混淆，以 Γ_k=μ*logᵏ 表示广义 von Mangoldt 函数，以 Λ^{*k} 表示纯 Dirichlet 卷积。置 M_N=κN·S(N)、G_Nᵘ=C₁₁，定义 C_ab 与 T_kl。

```math
C_{ab}=\langle\Lambda^{*a},\Lambda^{*b}\rangle_N^{\rm u},\qquad
T_{kl}=\langle\Gamma_k,\Gamma_l\rangle_N^{\rm u},\qquad
\Gamma_k=\mu*(\log)^k.
```

精确卷积恒等式为：

```math
\Gamma_2=\Lambda^{*2}+\Lambda\log,\qquad
\Gamma_3=\Lambda^{*3}+\frac32(\log)\Lambda^{*2}+\Lambda\log^2.
```

定义三个广义相关残差；这里没有假定它们很小。

```math
\varepsilon_2=T_{21}-2M_NL,\qquad
\varepsilon_3=T_{31}-3M_NL^2,\qquad
\varepsilon_{22}=T_{22}-4M_NL^2.
```

由于支撑上 log n=L+O(1)、log m=L+O(1)，结合已证的固定阶实际上界，可无条件推导：

```math
\boxed{
C_{21}
=2M_NL-LG_N^{\rm u}+\varepsilon_2
+O(N\mathfrak S(N)).
}
```

```math
\boxed{
C_{31}
=\frac12L^2G_N^{\rm u}
+\varepsilon_3-\frac32L\varepsilon_2
+O(N\mathfrak S(N)L).
}
```

```math
\boxed{
C_{22}
=L^2G_N^{\rm u}
+\varepsilon_{22}-2L\varepsilon_2
+O(N\mathfrak S(N)L).
}
```

第三式可由 T₂₂ 展开为 C₂₂、两条混合 log 项与 Λlog 的配对直接验证。另一个不替换 log n 的精确身份为：

```math
\left\langle
\Gamma_3-\frac32(\log)\Gamma_2,\Lambda
\right\rangle_N^{\rm u}
=
C_{31}
-\frac12\langle\Lambda\log^2,\Lambda\rangle_N^{\rm u}.
```

令 vᵘ(z)=Vᵘ(z,z)。代入第十四轮的曲率公式得到完整的低阶归约：

```math
\boxed{
(v^{\rm u})''(0)
=
L^2G_N^{\rm u}
+\frac23\varepsilon_3+\frac12\varepsilon_{22}
-2L\varepsilon_2
+O(N\mathfrak S(N)L).
}
```

因此，即使另外证明 ε₂=o(N·S·L)、ε₃=o(N·S·L²)、ε₂₂=o(N·S·L²)，也只得到曲率为 L²G_Nᵘ+o(N·S·L²)。它仍由未知 Goldbach 标量决定。把公式迁移到完整核，额外误差由 §15.4 控制为 O(N·S·L log L)，仍为低一阶。

## 15.9 广义联合矩的条件闭合与一维奇偶残差

下面是一项明列额外输入的条件推论。假设对所有固定 k,l≥1 且 (k,l)≠(1,1)，均有以下联合相关渐近；本轮没有证明这个联合假设，也没有将其归为普通 Elliott–Halberstam 猜想的现成后果。

```math
T_{kl}
=kl\,\kappa N\mathfrak S(N)L^{k+l-2}
+o\!\left(N\mathfrak S(N)L^{k+l-2}\right)
\qquad((k,l)\ne(1,1)).

```

广义权的精确生成函数是：

```math
\sum_{k\ge1}\Gamma_k(n)\frac{z^k}{k!}
=n^z\prod_{p\mid n}(1-p^{-z})
=z\,n^{z/2}B_z(n)\qquad(n>1).
```

求和时仍须控制尾部。相应二参数生成函数具有非负系数；在对角 t≥1 上，额外的 n^{t/(2L)}m^{t/(2L)}≤eᵗ 与单位核上界合起来给 Ce^{2t}，故可先固定截断阶数、令 N 足够大，再移去截断。固定 t,s≥0 时，中央支撑上的 n^{-t/(2L)}=e^{-t/2}(1+O_t(1/L))，从而唯一未指定的 (1,1) 项留下：

```math
\boxed{
\frac{V^{\rm u}(t/L,s/L)}{N\mathfrak S(N)}
=
\kappa e^{(t+s)/2}
+(g_N-\kappa)e^{-(t+s)/2}
+o(1),\qquad
g_N=\frac{G_N^{\rm u}}{N\mathfrak S(N)}.
}
```

这里没有要求 g_N 收敛。沿对角线，归一化函数的值、一阶导与二阶导依次对应 g_N、2κ−g_N、g_N。非负 Taylor 系数只把 g_N 限制在 [0,2κ+o(1)]，没有固定为 κ。结合已证的非单位删除与 GRH_N 下的模型校准，该联合假设还会给出条件误差形状：

```math
\frac{\mathcal E_{t,s}}{N\mathfrak S(N)}
=
(g_N-\kappa)e^{-t/2}e^{-s/2}+o(1)
\quad(t,s>0\text{ 固定；联合广义输入及 }\mathrm{GRH}_N).
```

残差在位移变量上为秩一，其系数正是 Goldbach 相对主项的差额。这是条件生成式的结论，不是已经证明真实 Ratios 误差只有秩一。

这个残余方向也解释高阶夹逼的能力边界。对固定 κ>0 及 0≤g≤2κ，函数族 F_g(t)=κeᵗ+(g−κ)e⁻ᵗ 都有非负 Taylor 系数。g=0 时 F₀=2κsinh t，满足单位层的同型指数预算，却在原 c=log(3/2) 上给：

```math
H_{2r,c}(F_0)
=\kappa\left(3^{-2r}-2^{-2r}\right)<0.
```

高阶下界趋近于 0，不会由这些公理自动变成正数。更一般地，若一个有限正点线性泛函 ℒ 对所有这类函数都满足 ℒF≤F(0)，并且 ℒ(e⁻ᵗ)=0，那么代入 F₀ 就强迫 ℒ(eᵗ)≤0。因此，仅靠这一函数类的普遍下界，不能同时消去残余方向并保留正模型主项。

这项限制仅针对上述正系数与广义矩信息。它没有真实 Euler 产品或全部字符相关结构，不能扩大为强 Goldbach 或 Ratios 路线不可能。需要的新信息必须进一步约束 g_N 所代表的奇偶方向。

## 15.10 BV 可评价的除子投影与仍缺的三因子相关

以 w_N(u)=f(u)f(1−u) 记反射权，其总变差≤4。BV 的最大前缀形式可直接与该权作部分求和；所用标准版本见 [Vaughan，The Bombieri–Vinogradov Theorem，第 3 页](https://personal.science.psu.edu/rcv4/Bombieri.pdf)。固定 r,A，取 D=N^{1/2}L^{-B}、B=B(A,r) 足够大，先考虑仅保留一个素数权的内层：

```math
H_d(N;w)=\sum_c\Lambda(N-dc)w_N(dc/N),\qquad (d,N)=1.
```

```math
\sum_{\substack{d\le D\\(d,N)=1}}
\Lambda^{*r}(d)
\left[
H_d(N;w)-\frac{\kappa N}{\varphi(d)}
\right]
\ll_{A,r}NL^{-A}.
```

这里 Λ^{*r}(d)≤(log d)^r，故可用 BV 多取固定个对数节省吸收。单位条件造成的异常素数幂可单独估计。外层 Mertens 和可无条件评价为：

```math
\sum_{\substack{d\le D\\(d,N)=1}}
\frac{\Lambda^{*r}(d)}{\varphi(d)}
=
\frac{(\log D)^r}{r!}
+O_r(L^{r-1}\log L).
```

证明可先处理分母 d 下的 r 重素数幂卷积，再估计 d/φ(d)−1；固定 r 时素数碰撞和该局部修正只贡献 O_r(L^{r−1})。删除 p∣N 的额外代价由 B_N≪log L 控制。因此得到真正逐个偶数 N 的无条件投影公式：

```math
\boxed{
\sum_{\substack{n+m=N\\(nm,N)=1}}
w_N(n/N)\Lambda(m)
\sum_{\substack{d\mid n\\d\le D}}\Lambda^{*r}(d)
=
\frac{\kappa N(\log D)^r}{r!}
+O_r(NL^{r-1}\log L)+O_{A,r}(NL^{-A}).
}
```

r=2 时主项为 κNL²/8 加低阶项。这个量允许 n/d 为任意整数，其主项也没有 Goldbach 奇异级数 S(N)。要处理 C₃₁，内层必须重新带上 Λ(c)：

```math
\mathcal G_d(N;w)
=
\sum_{\substack{c\\(c,N)=1}}
\Lambda(c)\Lambda(N-dc)w_N(dc/N),\qquad
C_{31}=\sum_{\substack{d\\(d,N)=1}}
\Lambda^{*2}(d)\mathcal G_d(N;w).
```

对奇数 d 且 (d,N)=1，两条线性式 c 与 N−dc 的候选奇异因子可逐素数算出。把所需误差完整定义为 Δ₃₁，而不把它默认为 BV 的余项：

```math
\mathfrak S_d(N)
=
\mathfrak S(N)\prod_{p\mid d}\frac{p-1}{p-2},\qquad
\Delta_{31}(D)
=
\sum_{\substack{d\le D\\(d,N)=1}}
\Lambda^{*2}(d)
\left[
\mathcal G_d(N;w)
-\frac{\kappa N}{d}\mathfrak S_d(N)
\right].
```

外层加权素数和仍可评价；这给出严格的分解，其中 Δ₃₁ 的大小尚未控制：

```math
\sum_{\substack{d\le D\\(d,N)=1}}
\Lambda^{*2}(d)\mathcal G_d(N;w)
=
\frac12M_N(\log D)^2
+\Delta_{31}(D)
+O(N\mathfrak S(N)L\log L).
```

若 abc≈N 且 D=N^{1/2}L^{-B}，三个配对乘积 ab、ac、bc 至多一个≤D：两个都小会使 a·abc≤D²=o(N)，与 a≥2 和 abc≈N 矛盾。因此三因子外部角区的精确归约为：

```math
C_{31}^{\rm outer}(D)
=
\frac32M_N(\log D)^2
+3\Delta_{31}(D)
+O(N\mathfrak S(N)L\log L).
```

对数因子单纯形 t₁+t₂+t₃=1 的总面积为 1/2，三个 max tᵢ>1/2 角区总面积为 3/8，中央区为 1/8。3/8 是准确的候选几何常数；把它升级为实际主项需要证明 Δ₃₁(D)=o(N·S·L²)。普通 BV 只评价上面的 H_d，不评价含 Λ(c) 的 G_d。

## 15.11 双因子对双因子的实际剩余相关

对 C₂₂ 的非对角项，将两侧较小因子记作 a、b，可写成 aq+bs=N，a≤q、b≤s。四种标签排列给乘数 4；因子相等的对角可用平方数量与 Λ^{*2}≤log² 估为 O(√N L^C)。固定 a、b 后，真正的内层为：

```math
\mathcal G_{a,b}(N;w)
=
\sum_{aq+bs=N}\Lambda(q)\Lambda(s)w_N(aq/N),\qquad
(a,b)=1,\quad(ab,N)=1.
```

选取一个整数解，余下解满足 q=q₀+bt、s=s₀−at。因此该项仍是两条线性式同时取素数幂的相关，不能用单一 AP 中的素数计数替代。其候选主项为 κN·S_{a,b}(N)/(ab)，其中 S_{a,b}=S(N)∏_{p∣ab}(p−1)/(p−2)。

令 α=log a/L、β=log b/L。排序后自然区域是 0<α,β<1/2。对固定多边形 R 紧含于这个开正方形，定义实际误差 Δ₂₂(R)，保留两素数内层：

```math
\Delta_{22}(\mathcal R)
=
\sum_{\substack{(\log a/L,\log b/L)\in\mathcal R\\
(a,b)=1,\ (ab,N)=1}}
\Lambda(a)\Lambda(b)
\left[
\mathcal G_{a,b}(N;w)
-\frac{\kappa N}{ab}\mathfrak S_{a,b}(N)
\right].
```

```math
C_{22}(\mathcal R)
=
4M_NL^2\operatorname{area}(\mathcal R)
+4\Delta_{22}(\mathcal R)
+O_{\mathcal R}(N\mathfrak S(N)L\log L)
+O(\sqrt N\,L^C).
```

这里外层主项来自加权素数倒数和；Δ₂₂(R) 的逐 N 小量估计仍是新增输入。若移去 Λ(s)，在模 b 的单素数 AP 中可用 BV 的半水平条件 b≤(N/a)^{1/2}L^{-B}；反向移去 Λ(q) 则得对称条件。

```math
\alpha+2\beta<1,\qquad
2\alpha+\beta<1.
```

| 排序正方形中的几何区域 | 面积 | 占整个正方形比例 |
| --- | --- | --- |
| α+2β≤1 | 3/16 | 3/4 |
| 两个边际条件同时成立 | 1/6 | 2/3 |
| 至少一个边际条件成立 | 5/24 | 5/6 |
| 两个边际条件均不成立 | 1/24 | 1/6 |

这些比例只描述移去一个素数权后的边际范围，不能说 C₂₂ 的 5/6 已取得纯相关渐近。GRH 逐模平方根误差若直接绝对求和，也给同样的半平面，例如第一方向的量级为 N^{1/2+α/2+β}L^C；这同样没有恢复被移去的素数权。

## 15.12 文献边界与当前未证节点

[Friedlander–Iwaniec，On Bombieri’s asymptotic sieve，1978，第 722 页 Theorem 1](https://www.numdam.org/item/ASNSP_1978_4_5_4_719_0.pdf) 使用广义权 Γ_{k₁}*⋯*Γ_{kᵣ}，其条件 max kᵢ≥2 排除了纯卷积对应的全 1 向量。该文对 N 随 X 变化的讨论可作为一致性审计入口，但不能直接提供本轮全部 T_kl 联合输入。

[Ramaré，On Bombieri’s asymptotic sieve，§8.3、Corollary 32](https://ramare-olivier.github.io/Maths/V12BombieriSieve.pdf) 给出逐个偶数的条件公式，其 H10 为明确的接近水平 1 的分布输入。其 Λ^(t)=Λ(log)^{t−1}/(t−1)! 与 Γ_t、Λ^{*t} 都须区分；ν=1 的组合恰为 Γ₂，不能直接取作纯 Λ^{*2} 或 T₂₂ 的渐近。

[Natalie Evans，Correlations of almost primes，Theorems 1.1、1.3、1.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/08F8E4E4C36F68ED6DDA373CCAF7A221/S0305004122000251a.pdf/correlations_of_almost_primes.pdf) 的 E₂–E₂ 与 prime–E₂ 结论具有几乎所有 shifts 的量词，小弧消去使用 shift 平均。不能将其替换为当前每个指定反射 N 的估计。

| 本轮节点 | 状态 |
| --- | --- |
| 全部非单位层删除 | 无条件 Vⁿᵘ(t/L,t/L)≪t e^{5t}N·S·log L/L，t≥1 一致 |
| 单位层统一增长 | 无条件 Vᵘ(t/L,t/L)≪eᵗN·S，t≥1 一致 |
| 固定阶纯卷积非单位迁移 | 无条件节省 log L/L |
| 固定正网格有限差分 | 无条件误差 O(√k·2⁻ᵏ)N·S，加固定 k 的迁移与素数幂预算 |
| 实际原始到诱导 Euler 投影 | GRH_N 下固定正位移范围内积分差 O(N·S·log L/L)，主极点另行修正 |
| ε₂、ε₃、ε₂₂ 低阶曲率身份 | 无条件；没有假定三项残差很小 |
| 秩一奇偶残差生成式 | 仅在明确列出的全部广义联合输入下成立 |
| BV 短除子投影 | 无条件逐 N 公式；保留任意剩余因子 |
| Δ₃₁(D)、Δ₂₂(R) 的纯相关小量估计 | 尚未证明；内层仍是两素数线性式相关 |
| 交叉或高阶 Ratios 的充分单边门槛 | 尚未证明 |
| 强 Goldbach | 尚未证明；有限初始范围未处理 |

下一步应对真实双素数线性式或等价的奇偶残余方向取得新的有符号信息。非单位层、高阶尾和固定正点夹逼已经有明确预算；继续提高差分阶数或只增加广义矩，不能替代尚缺的实际单边相关控制。
