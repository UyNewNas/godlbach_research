# 第十四轮 交叉下界与实际相关的统一量级

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


研究日期：2026 年 11 月 27 日。本轮沿第十三轮的自然位移继续推进。新增交叉下界严格支配原二点下界，并以粗数下筛证明其真实增量至少为固定正数乘 N·S(N)。利用经勘误的 Henriot 定理，完整原始聚合在自然尺度上取得无条件 O(N·S(N)) 上界，高阶 Taylor 尾可在与 N 无关的有限阶后统一压小。混合位移模型及相位三次差分也已算清。实际 Ratios 误差的充分单边常数仍未达到。

## 14.1 两参数聚合及更强的交叉下界

沿用第十三轮的 f=f_k、w(u)=f(u)f(1−u)、κ∈[5/27,1/3]、非负条目核 K_N，以及完成权 B_z。仍取 L=log N、c=log(3/2)、δ=c/L。引入对称双线性聚合；K_N 是对称实核，所以 V(η,ξ)=V(ξ,η)。

```math
V(\eta,\xi)
=\sum_{n,m}K_N(n,m)f(n/N)f(m/N)B_\eta(n)B_\xi(m)
=\sum_{i,j\ge0}a_{ij}\eta^i\xi^j,\qquad a_{ij}\ge0.

```

```math
U=V(\delta,\delta),\quad C=V(\delta,2\delta),\quad
W=V(2\delta,2\delta),\qquad
\mathcal H_{\rm old}=2U-W,\quad
\mathcal H_{\rm cross}=3U-2C.

```

对应的点态核把原二点式中一个额外负乘积补回。其 Taylor 系数在常数项为 1、总一次项为 0、总次数至少 2 时严格为负。

```math
Q_{\rm cross}(n,m)
=3B_\delta(n)B_\delta(m)
-B_\delta(n)B_{2\delta}(m)-B_{2\delta}(n)B_\delta(m)
\le\Lambda(n)\Lambda(m),

```

```math
[\,\eta^i\xi^j\,]\ \text{在交叉组合中的倍数}
=3-2^i-2^j.

```

因 K_N≥0，且 §13.2 的非单位 Λ 权预算仍为 8L²，得到无条件下界。这里没有使用 K_N 正半定，也不使用其不成立的 Cauchy–Schwarz 形式。

```math
\boxed{\mathcal H_{\rm cross}\le V(0,0)\le G_N+8L^2.}

```

```math
\boxed{
\mathscr D_\delta:=\mathcal H_{\rm cross}-\mathcal H_{\rm old}
=W-2C+U
=\sum_{n,m}K_N(n,m)f(n/N)f(m/N)\Delta_\delta(n)\Delta_\delta(m)
\ge0,
\quad
\Delta_\delta(n)=B_{2\delta}(n)-B_\delta(n)\ge0.
}

```

更一般地，V 的矩形差分非负：两个坐标分别增大时，混合增量是两个逐项非负向量的 K_N 配对。这来自条目正性和 B 的逐点单调性；它不是对任意带符号向量成立的正定核结论。素数对的交叉核至少与原二点核一样大，故保留第十三轮至少 19/20 的素数对对数权。

## 14.2 交叉增量有无条件的 N 量级正下界

取固定且充分小的 α>0，令 y=N^α、筛级 D₀=N^{1/2}，故 s=log D₀/log y=1/(2α) 是可选得足够大的固定常数。筛去 n(N−n) 的小素因子，局部禁类数为 ρ_N(p)=1（p∣N）或 2（p∤N）。

```math
\sum_{\substack{n\\d\mid n(N-n)}}w(n/N)
=\kappa N\frac{\rho_N(d)}d+r_d,\qquad
|r_d|\ll\rho_N(d),\qquad
\sum_{d\le D_0}|r_d|\ll D_0\log D_0=o(N/L^2).

```

这些余项统一于 N，因为 TV(w)≤4。二维筛条件也统一于 N：奇素数处 ρ_N(p)≤2，素数 2 单独处理。基本引理可取固定 s 使相对误差小于 1/2，故保留正的固定比例。所用输入见 [Tao，Some sieve theory，Lemma 17 与 Corollary 19](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)。

```math
\prod_{p<y}\left(1-\frac{\rho_N(p)}p\right)
=\left(e^{-2\gamma}+o_\alpha(1)\right)
\frac{\mathfrak S(N)}{\alpha^2L^2}.

```

上式对偶数 N 一致：p≥y 且 p∣N 至多有 Oα(1) 个，遗漏的局部因子总误差为 Oα(1/y)。还需删除这些大素因子整除 n 的项，以确保 (n,N)=1；其总质量 Oα(N^{1−α}+1)=o(N/L²)。因此定义下列粗数单位集合后，得到真正逐个偶数的下界。

```math
\mathcal R_N(y)=
\{n:P^-(n(N-n))\ge y,\ (n,N)=1\},\qquad
\sum_{n\in\mathcal R_N(y)}w(n/N)
\gg_\alpha \frac{\kappa N\mathfrak S(N)}{L^2}.

```

对该集合中的 n，所有素因子都有 log p≥αL，且 1≤ω(n)≤floor(1/α)。利用完成权的非负系数，若 r=ω(n)≥2，则最低次数项已经给出以下增量下界。若 r=1，则即使 n=pᵃ 为真幂，z² 系数也至少为 (log p)³/24。

```math
\Delta_\delta(n)\ge
(2^{r-1}-1)c^{r-1}\alpha^rL\quad(r\ge2),
\qquad
\Delta_\delta(p^a)\ge\frac{c^2\alpha^3}{8}L.

```

```math
b_{\alpha,c}:=
\min\left\{
\frac{c^2\alpha^3}{8},
\min_{2\le r\le\lfloor1/\alpha\rfloor}
(2^{r-1}-1)c^{r-1}\alpha^r
\right\}>0.

```

在交叉增量中只保留 m=N−n、n∈R_N(y) 的项。此时 K_N(n,N−n)=1，而两侧增量都至少为 bα,cL。因此存在与 N 无关的 c_*>0，使所有充分大偶数满足：

```math
\boxed{
\mathscr D_\delta\ge c_*N\mathfrak S(N).
}

```

这个正增量是实际算术结论，不依赖 GRH、Ratios 或素数对存在性。c_* 尚未数值提取；本轮不将其写成已计算的常数证书。结合旧归约，可直接增强原单边充分式，而无需先使用混合模型。

```math
G_N\ge
N\mathfrak S(N)\left(\frac34\kappa+c_*\right)
-\bigl(\mathcal E_{22}-2\mathcal E_{11}\bigr)
-O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right)
\quad(\mathrm{GRH}_N).

```

这里 E₁₁、E₂₂ 就是第十三轮的 E₁、E₂。新增固定正余量没有给出这两个实际误差的单边界，也不能把原充分目标标为完成。

## 14.3 完整原始聚合的无条件统一上界

首先有一个精确行和，记 ϱ_N=N/φ(N)。在 pᵉ 局部，p∣n 时所有 m 的总贡献为 p/(p−1)；p∤n 时，唯一单位反射类贡献 1，p∣m 的类总贡献 1/(p−1)。由中国剩余定理：

```math
\boxed{\sum_{m=1}^N K_N(n,m)=\varrho_N=\frac N{\varphi(N)}.}

```

这只给出 Schur 型算子上界，不给正半定性。例如 N=10、n,m∈{3,7} 的核矩阵为 [[0,1],[1,0]]，有负特征值。更强的实际量级上界需要利用 n、m 的乘法结构，不能只用行和。

采用 Henriot 关于判别式一致的 Nair–Tenenbaum 上界，必须使用 [2014 年勘误中的 New Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)，以及其修正的局部精确赋值计数 ρ̌。原文 [arXiv 1102.1643](https://arxiv.org/pdf/1102.1643) 给出函数类与记号。只调用上界，不调用勘误指出原先有问题的下界。

下面给出适用于全 K_N、包括非单位项的应用。令 η=t/L、t≥1，暂记 r_p=1−p⁻η。按酉因子 D=D_N(nm)∣∣N 分类，置 M=N/D；则 n+m=jM，且支撑要求 16D/27≤j≤3D/2。每层核权为 1/φ(D)。

在放松 p∣D 强制出现于 nm 的条件前，先抽出 r(rad D)=∏_{p∣D}r_p。剩余二变量函数 F_D 定义为联合乘法函数，局部值只看素数是否出现于两个坐标：p∣M 时任一坐标含 p 就取 0；p∣D 时只出现于一边取 1、两边都出现取 r_p；p∤N 时每个含 p 的坐标各贡献 r_p；两个坐标都不含 p 时取 1。于是 0≤F_D≤1，F_D(1,1)=1，并有：

```math
r_\eta(n)r_\eta(m)\,
\mathbf1_{D_N(nm)=D}
\le
r_\eta(\operatorname{rad}D)\,F_D(n,m).

```

F_D 满足 New Theorem 5 的 M₂(A,B,ε) 条件，统一取 A=B=1。对每层 h=jM≈N，使用多项式 X 与 h−X；总次数为 2，系数范数 O(N)，判别式为 h²。用固定个区间覆盖原中央求和区间，允许扩大非负求和区间，并保持两多项式为正；各区间的起点 x≈N、长度 y≈N 且 y≤x。可固定定理参数 α₀=δ₀=1/2 及足够小的 ε（例如 1/1600），使 y≥x^{α₀} 和 x≥C₀∥Q∥^{δ₀} 一致成立。这里 δ₀ 仅为引用定理的系数门槛参数，不是前轮微位移。

修正的局部计数要求：一旦某一坐标选了 p 的正赋值，其他未选 p 的坐标必须不被 p 整除。把精确赋值全部求和后，所用 Euler 上界因子如下。

| 素数位置 | 局部 Euler 因子 |
| --- | --- |
| p∣M | 1 |
| p∣D，p∤h | 1+2/p |
| p∣D，p∣h | 1+r_p/p |
| p∤N，p∤h | 1+2r_p/p |
| p∤N，p∣h | 1+r_p²/p |

对 p>2，再乘定理的筛因子 1−ρ_h(p)/p，与 N 的基准局部密度比较。p∣D 的代价至多为 p/(p−1)；p∤N 且 p∣h 时至多多出 (p−1)/(p−2)，这只能来自 p∣j。p=2 被定理筛积排除，其贡献以一个绝对常数单独控制，不能把奇素数的逐点式原样用于 p=2。

```math
\gamma_N(j)=\prod_{\substack{p\mid j\\p\nmid N}}\frac{p-1}{p-2},
\qquad
\sum_{j\le X}\gamma_N(j)\le\frac X{C_2},
\qquad
\Sigma_\eta(N)=\sum_{p\le N}\frac{1-p^{-\eta}}p.

```

```math
\sum_{\substack{n+m=h\\n,m\ \mathrm{in\ support}}}
r_\eta(n)r_\eta(m)\mathbf1_{D_N(nm)=D}
\ll
\frac{N\mathfrak S(N)}{L^2}\,
r_\eta(\operatorname{rad}D)\frac D{\varphi(D)}
\gamma_N(j)e^{2\Sigma_\eta(N)}.

```

先对 j≤3D/2 求和并乘 1/φ(D)，再对所有酉因子 D 求和。完整非单位区域的代价成为一个有控制的正 Euler 乘积，而不是被删掉的未知项。

```math
\sum_{D\parallel N}
r_\eta(\operatorname{rad}D)\left(\frac D{\varphi(D)}\right)^2
=
\prod_{p\mid N}\left(1+r_p\left(\frac p{p-1}\right)^2\right)
\le e^{4\eta\sum_{p\mid N}\log p}\le e^{4t}.

```

由 (nm)^{η/2}≤Nη=eᵗ，恢复两个 B 权的 η⁻² 因子；Mertens 型素数和估计给 Σ_{t/L}(N)≤log(1+t)+O(1)，且对所有 t≥1 一致。该界可在 p=N^{1/t} 处分段证明；阈值小于 2 时直接用素数倒数和上界。

```math
V(t/L,t/L)
\ll
N\mathfrak S(N)\,
\frac{e^{5t}}{t^2}e^{2\Sigma_{t/L}(N)}
\ll N\mathfrak S(N)e^{5t}
\qquad(t\ge1).

```

```math
\boxed{
\exists C,N_0:\quad
0\le V(t/L,t/L)\le C e^{5t}N\mathfrak S(N)
\quad(N\ge N_0\text{ 偶},\ t\ge1).
}

```

C 与 N₀ 均与 t、N 的素因子分解无关，但本轮未数值提取。定理的判别式一致性、移动乘法函数的统一函数类参数、全部 p∣N 的局部项及非单位层均已纳入证明。固定 ηL 范围内，单调性也给 V(η,ξ)=O(N·S(N))。

## 14.4 固定阶 Taylor 尾与低阶实际卷积相关

令 v(z)=V(z,z)=Σ_{m≥0}C_mz^m，C_m=Σ_{i+j=m}a_ij≥0。对任意整数 K≥5、辅助参数 t≥max(1,2c)，由非负系数和上一节统一上界：

```math
\sum_{m\ge K}(2^m-2)C_m\delta^m
\le \left(\frac{2c}{t}\right)^K v(t/L)
\ll N\mathfrak S(N)e^{5t}\left(\frac{2c}{t}\right)^K.

```

取 t=K/5 即得超几何衰减。交叉下界的总 K 次以上损失也服从同一估计，因为 0≤2^i+2^j−3≤2^{i+j}（i+j≥2）。

```math
\boxed{
\operatorname{Tail}_{\ge K}^{\rm old},\
\operatorname{Tail}_{\ge K}^{\rm cross}
\ll N\mathfrak S(N)\left(\frac{10ec}{K}\right)^K.
}

```

```math
\boxed{
\forall\varepsilon>0\ \exists K(\varepsilon)\ge5\
\forall N\ge N_0:\quad
\operatorname{Tail}_{\ge K}^{\rm old},
\operatorname{Tail}_{\ge K}^{\rm cross}
\le\varepsilon N\mathfrak S(N).
}

```

K(ε) 不随 N 增长。这比仅用行和得到的 L² 前因子更强，后者必须让截断阶数缓慢增长。这里没有数值提取 Henriot 的隐含常数，故不能声称已经给出一个达到 1/12 预算的具体 K 和 N₀。

每个保留系数都是明确的正 Dirichlet 卷积相关。以卷积单位 1_{n=1} 记 ε₁，exp_* 表示 Dirichlet 卷积指数，则有形式幂级数恒等式；对每个 n，其系数均是有限可定义的卷积和。

```math
\varepsilon_1+zB_z
=
\exp_*\!\left(
\sum_{j\ge0}
\frac{z^{2j+1}}{2^{2j}(2j+1)!}
\,\Lambda(n)(\log n)^{2j}
\right).

```

```math
B'_0=\frac12\Lambda^{*2},\qquad
B''_0=\frac13\Lambda^{*3}+\frac1{12}\Lambda(n)\log^2n.

```

用 ⟨a,b⟩_N=ΣK_N(n,m)f(n/N)f(m/N)a(n)b(m) 表示对称双线性配对，得到首个未被二点式消去的曲率。

```math
v''(0)=
\frac23\langle\Lambda^{*3},\Lambda\rangle_N
+\frac12\langle\Lambda^{*2},\Lambda^{*2}\rangle_N
+\frac16\langle\Lambda(\log n)^2,\Lambda\rangle_N.

```

```math
\boxed{
\langle\Lambda^{*a},\Lambda^{*b}\rangle_N
\ll_{a,b}N\mathfrak S(N)L^{a+b-2}
\quad(a,b\ge1\text{ 固定}).
}

```

证明只需注意 [z^{a−1}]B_z≥Λ^{*a}/a!，并在 v(t/L) 中保留一个非负系数。特别地，三因子与素数、双因子与双因子的相关均已有正确量级的无条件上界；尖锐常数和需要的单边余量仍未得到。有限清单包含 C₀=V(0,0)，其中仍有 Goldbach 相关本身，不能把这个有限化说成已独立解决素数对计数。

还须区分纯卷积 Λ^{*k} 与广义 von Mangoldt 函数 Λ_k=μ*log^k。例如：

```math
\Lambda_3(n)
=\Lambda(n)\log^2n
+\frac32(\log n)\Lambda^{*2}(n)
+\Lambda^{*3}(n).

```

因此，关于 Λ_k 的渐近筛结论不能直接替代本节各纯卷积相关的尖锐估计。这里的上界及尾部估计均直接针对实际 B_z 系数。

## 14.5 混合位移有限 Ratios 的模型校准

令 η、ξ∈{δ,2δ}。实际混合积分和模型使用相同有限矩形 Γ₀、相同高导子高阶原始族 F_N。定义 E_ij=R_{iδ,jδ}^fin−M_{iδ,jδ}^fin，i,j∈{1,2}；对称性给 E₁₂=E₂₁∈ℝ。

```math
\mathcal R_{\eta,\xi}^{\rm fin}
=\frac1{\varphi(N)\eta\xi(2\pi i)^2}
\int_{\Gamma_0}\!\int_{\Gamma_0}N^{s+t}\Phi(s)\Phi(t)
\sum_{(q,\psi)\in\mathcal F_N}
\psi(-1)\mathcal Q_{\eta,\psi}(s)
\mathcal Q_{\xi,\bar\psi}(t)\,ds\,dt.

```

```math
V(\eta,\xi)=P_{\eta,\xi}+\mathcal R_{\eta,\xi}^{\rm fin}
+O(N/L^4)\quad(\mathrm{GRH}_N),\qquad
P_{\eta,\xi}=\frac{M_\eta M_\xi}{\varphi(N)}.

```

在模型中置 a=s−η/2、b=t−ξ/2、v=a+b，保留奇偶精确计数，将每个比值乘积替为 Z_q^u+X_{q,e}(a)X_{q,e}(b)Z_q^d。两个 Euler 因子为：

```math
Z_q^{\rm u}
=\zeta_q(v)\prod_{p\nmid q}
(1-p^{-v-\eta}-p^{-v-\xi}+p^{-v-\eta-\xi}),

```

```math
Z_q^{\rm d}
=\zeta_q(2-v)\prod_{p\nmid q}
(1-p^{-1-\eta}-p^{-1-\xi}+p^{-v-\eta-\xi}).

```

以下逐素数代数扩展第十三轮的同位移模型。记 z=a+b−1、A=1/p、u=p⁻η、v_p=p⁻ξ、x=p⁻ᶻ、d_p=(1−Au)(1−Av_p)。对 p∤N 及 pᵉ∥N，完整导子求和的局部因子分别为：

```math
\mathcal A_p(x)
=\frac{1-A(u+v_p)+Auv_px}{d_p(1-x)},

```

```math
\mathcal B_{p,e}(x)
=\frac{(1-A)x^e+\dfrac A{\varphi(p^e)}
\bigl((2-u-v_p)+(uv_p-1)x\bigr)}
{d_p(1-x)}.

```

拆成主支撑部分 M_p=(1−A)xᵉ/[d_p(1−x)] 与余项 R_p，余项常数和正次系数如下，全部非负。

```math
[x^0]R_p=\frac{A(2-u-v_p)}{\varphi(p^e)d_p},
\qquad
[x^j]R_p=\frac{A(1-u)(1-v_p)}{\varphi(p^e)d_p}\quad(j\ge1).

```

```math
m_{N;\eta,\xi}(N)
=\frac1{\eta\xi}\frac{\varphi(N)}N
\prod_{p\nmid N}(1-p^{-1-\eta}-p^{-1-\xi})
=\mathfrak S(N)\bigl(1+O((\eta+\xi)(1+B_N))\bigr),

```

```math
\sum_{h\le3N/2}r_{N;\eta,\xi}(h)
\le
\frac{3m_{N;\eta,\xi}(N)}{2C_2}
\bigl(e^{2(\eta+\xi)B_N}-1\bigr).

```

该平均证明仍用 γ_N 的部分和界；局部比较参数满足 pᵉt_p≤2(η+ξ)log p/(p−1)。故自然尺度的额外系数总量仍是 O(S(N)log L/L)。

混合位移有一个必须处理的新解析细节。中心线上，未反射项分解后的两个 ζ 分母实部分别为 1+(η−ξ)/2 与 1+(ξ−η)/2，其中一个低于 1。因此不能无条件把这一中心线模型延伸到所有高度并忽略可能的 ζ 零点。

正确顺序是：先在 Re(a+b−1)>0 的绝对收敛线计算完整模型并截断，再只在高度不超过 T=O(log L) 的有限矩形内移至中心线。经典 ζ 零点自由区的宽度为固定倍数的 1/log T，远大于本轮 O(1/L) 的横向移动。v=1 处两模型残数相反，且 X(a)X(1−a)=1，所以合并后可去奇。可用的原始零点自由区来源见 [Mossinghoff–Trudgian–Yang，2024](https://link.springer.com/article/10.1007/s40993-023-00498-y)。

水平边也不是免费项：既有 |Φ(σ+it)|≪(1+∣t∣)⁻¹min(1,k/(c₀∣t∣))ᵏ，T=2k/c₀，给边上 2⁻ᵏ≤L⁻⁴⁸log2，足以吸收 L⁵poly(k) 的模型预算。各实部只移动 O(1/L)，N 的幂只改变常数。

完成权使 fη=u^{η/2}f、fξ=u^{ξ/2}f 的卷积整体乘 N^{(η+ξ)/2}。主极点精确为 −Pη,ξ，余项仍为 O(N^{1/4+(η+ξ)/2}N/φ(N))。由 TV(fη)、TV(fξ) 一致有界，Mellin–Barnes 余项估计在新参数下成立。最终得到无条件模型结论：

```math
\boxed{
P_{\eta,\xi}+\mathcal M_{\eta,\xi}^{\rm fin}
=N\kappa\mathfrak S(N)e^{(\eta+\xi)L/2}
+O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right).
}

```

实际移线仍使用 GRH_N；这个显式模型的校准不使用 GRH，也没有调用 Ratios 猜想。两者条件不得合并。

## 14.6 实际误差已到正确量级但单边门槛仍未证明

§14.3 的实际上界与 §14.5 的模型校准合并，在 GRH_N 下给出自然尺度上每个积分误差的正确量级。此处不需要假设 Ratios 误差估计，但隐含常数没有达到所需数值门槛。

```math
\boxed{
\mathcal E_{ij}=O(N\mathfrak S(N))
\qquad(i,j\in\{1,2\},\ \mathrm{GRH}_N).
}

```

交叉下界使用的模型系数为 A_c=3eᶜ−2e^{3c/2}，且 c=log(3/2) 时 A_c=9/2−3√(3/2)>33/40。得到新的明确归约：

```math
\boxed{
G_N\ge
A_cN\kappa\mathfrak S(N)
-\bigl(2\mathcal E_{12}-3\mathcal E_{11}\bigr)
-O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right).
}

```

```math
2\mathcal E_{12}-3\mathcal E_{11}\le\frac1{12}N\mathfrak S(N)
\quad\Longrightarrow\quad
G_N^{\rm prime}\ge
\left(\frac5{72}-o(1)\right)N\mathfrak S(N)
\ge\frac1{16}N\mathfrak S(N)

```

最后一行仍是条件推论，另保留 GRH_N，且只处理充分大偶数。前述 O(N·S(N)) 上界没有证明左侧的 1/12 界；原 E₂₂−2E₁₁ 的目标也未证明。二者是不同的充分输入，不能因为交叉下界更强就宣称新误差命题必然更容易。

交叉正增量也有自己的非零模型主项。它的实际正下界不能被误读为模型误差差分不可能是 o(N·S(N))。

```math
\mathscr D_\delta
=N\kappa\mathfrak S(N)(e^c-e^{c/2})^2
+\bigl(\mathcal E_{22}-2\mathcal E_{12}+\mathcal E_{11}\bigr)
+O\!\left(N\mathfrak S(N)\frac{\log L}{L}\right).

```

直接的有符号有限族输入仍只付出 η⁻¹ξ⁻¹=O(L²) 的归一化，故 ε_N=o(L⁻²ℓ⁻²)，例如 L⁻³，依然是一项充分精度。新取得的是积分后实际误差的 O(N·S(N)) 量级及算术正增量，尚无该逐点族误差精度。

## 14.7 完成比值的零点相位及三次正核

本节只在 q>1 的原始字符上操作；这些已经包含整个保留族。令 e 为奇偶，εψ 为根数，取其平方根，并定义完成函数。选择平方根的整体负号不影响后续比值。

```math
\Lambda_\psi(s)=
(q/\pi)^{(s+e)/2}\Gamma((s+e)/2)L(s,\psi),\qquad
H_\psi(z)=\varepsilon_\psi^{-1/2}\Lambda_\psi(1/2+iz).

```

函数方程使 Hψ 为实整函数；GRH_N 使其零点全为实数 γ。对复字符，同一个 Hψ 的零点不必成 ±γ 对称；正确关系是 Γbarψ=−Γψ。以 μψ=Σγ mγ δγ 记录所有零点及重数。

```math
C_{a,\psi}(t)=\frac{H_\psi(t+ia)}{H_\psi(t-ia)},\quad
a=\eta/2,\quad b_e=(2e+1)/4,

```

```math
\mathcal Q_{\eta,\psi}(1/2+it)
=G_{\eta,q,e}(t)C_{a,\psi}(t),\qquad
G_{\eta,q,e}(t)=
(q/\pi)^a
\frac{\Gamma(b_e+a/2+it/2)}{\Gamma(b_e-a/2+it/2)}.

```

上半平面内函数的方向是 Θ_a(z)=H(z−ia)/H(z+ia)，而 C_a 是其边界倒数。C_a 本身在 γ+ia 处有极点。对应的 Hermite–Biehler 结构见 [Lagarias，Zero Spacing Distributions for Differenced L-Functions，§5–§6](https://arxiv.org/html/math/0601653v2)。这里仅使用结构性质，不搬用固定移位、大高度的间距渐近式。

```math
P_a(x)=\frac{a}{\pi(x^2+a^2)},\qquad
\frac d{dt}\arg C_{a,\psi}(t)
=-2\pi(P_a*\mu_\psi)(t).

```

该式由 Hadamard 乘积求导，和绝对收敛并保留中央零点。它给出 t 方向的单调展开相位；a 方向导数是正则化的 Hilbert 和，没有固定符号。现在考察二倍位移相对于原位移平方的非线性部分。

```math
J_{a,\psi}(t):=\frac{C_{2a,\psi}(t)}{C_{a,\psi}(t)^2}
=
\prod_\gamma
\left[
\frac{(t-\gamma)^3+3a^2(t-\gamma)-2ia^3}
{(t-\gamma)^3+3a^2(t-\gamma)+2ia^3}
\right]^{m_\gamma}.

```

在这个三次乘积中，Hadamard 的线性指数及 genus-1 正规化全部精确消去；远零点项为 O(a³/∣γ∣³)。更重要的是，其展开相位导数严格有一个非负核。

```math
\boxed{
\frac d{dt}\arg J_{a,\psi}(t)
=
12a^3\sum_\gamma
\frac{m_\gamma}
{((t-\gamma)^2+a^2)((t-\gamma)^2+4a^2)}
\ge0.
}

```

```math
\mathcal K_a(x):=2P_a(x)-P_{2a}(x)
=\frac{6a^3}{\pi(x^2+a^2)(x^2+4a^2)}
\ge0,\qquad \int_{\mathbb R}\mathcal K_a=1.

```

正确的复字符乘积为 D_a(t,u)=C_a,ψ(t) overline{C_a,ψ(−u)}，因此相对位移具有以下精确正核表达。此处的方向符号只属于连续展开相位，不能直接当作复数实部的符号。

```math
\boxed{
\frac{D_{2a,\psi}(t,u)}{D_{a,\psi}(t,u)^2}
=
\exp\!\left(
2\pi i\int_{-u}^t(\mathcal K_a*\mu_\psi)(v)\,dv
\right).
}

```

## 14.8 有限零点替换及混合位移的整体相位

令 ωη,q,e(t)=e^{itL}Φ(1/2+it)Gη,q,e(t)，并记 M_Φ=∫_{−T}^T∣Φ(1/2+it)∣dt≪ℓ。对同位移实际积分，真实表达是带奇偶号的平方和：

```math
\mathcal R_{\eta,\eta}^{\rm fin}
=\frac{N}{\varphi(N)\eta^2(2\pi)^2}
\sum_{(q,\psi)\in\mathcal F_N}(-1)^e
\left|\int_{-T}^T\omega_{\eta,q,e}(t)C_{a,\psi}(t)\,dt\right|^2.

```

统一零点计数给每单位高度 O(log(q(∣v∣+2))) 个零点，按重数计入。可由 [Bennett–Martin–O’Bryant–Rechnitzer，Counting zeros of Dirichlet L-functions，Theorem 1.1](https://arxiv.org/pdf/2005.02989) 作差得到。记 H=T+R，以下取 1≤R≤N，这覆盖后面两种截断选择，并保证 log(q(T+R+2))=O(L)。截断有限零点乘积：

```math
Z_{a,\psi,H}(t)=
\prod_{|\gamma|\le H}
\left(\frac{t-\gamma+ia}{t-\gamma-ia}\right)^{m_\gamma}.

```

同位移平方中，截断省去的整体单位相位可消掉。由配对相位积分的尾界，代入完整 η⁻² 归一化后得到：

```math
\left|\mathcal R_{\eta,\eta}^{\rm fin}
-\mathcal R_{\eta,\eta}^{[H]}\right|
\ll\frac{NL^2TM_\Phi^2}{R}.

```

取 R=L³ 即为 o(N)，其中积分高度 T 仍为 O(log L)，零点截止 H 较大。这不是把原有限积分高度扩大，也不是引入新的相关假设。

混合位移 η≠ξ 时，两个整体相位不再自动抵消。须显式保留 Θψ(a,b)=C_a,ψ(0) overline{C_b,ψ(0)}，以锚定后的有限乘积替换两个相位函数。不能将同位移平方公式直接照搬到交叉项。

```math
C_{a,\psi}(t)\overline{C_{b,\psi}(v)}
=
\Theta_\psi(a,b)\,
\frac{Z_{a,\psi,H}(t)}{Z_{a,\psi,H}(0)}
\overline{\frac{Z_{b,\psi,H}(v)}{Z_{b,\psi,H}(0)}}
+O\!\left(\frac{(a+b)T\log(q(T+R+2))}{R}\right).

```

```math
\Theta_\psi(a,b)
=\frac{\overline{L(1/2+a,\psi)}\,L(1/2+b,\psi)}
{L(1/2+a,\psi)\,\overline{L(1/2+b,\psi)}}.
```

这里根数已相消，实参数下的 gamma 与导子因子均为正数；留下的是两个实部处的实际 L 值相位。共轭字符配对只把相关项变成实部，不会令 Θψ 自动等于 1。

因此保留 Θψ 后，混合积分也有 O(NL²TM_Φ²/R) 的替换误差。它是一个真实相对位移相位，不得从复字符的零点集合中未经正规化地丢掉。

三次缺陷的尾更短。若只截断 J_a 并保留基础 C_a 精确，则单个 J 的尾相位为 O(a³log(q(T+R+2))/R²)，配对 J(t)/J(−u) 的尾相位还有一次差分增益。

```math
\left|\arg\frac{J_a(t)/J_a(-u)}
{J_a^{[H]}(t)/J_a^{[H]}(-u)}\right|
\ll\frac{a^3|t+u|\log(q(T+R+2))}{R^3}.

```

对同位移二倍积分的相对替换，完整误差为 O(NTM_Φ²/R³)；混合项若只截断一个 J，安全误差为 O(NM_Φ²/R²)。两者取 R=log L 都是 o(N)，因此相对位移缺陷只需 O(loglog N) 高度的零点。基础 C_a 仍被精确保留；若也将它截到该高度，其线性相位尾会重新出现，不能宣称整个实际误差已降成仅依赖这些低零点的量。

q=1 的完成 ζ 函数有 0、1 极点，不能直接放入上述整函数框架。令 ξ(s)=s(s−1)Λζ(s)/2、H₁(z)=ξ(1/2+iz)、P(z)=z²+1/4，则原完成比值额外乘 P(t−ia)/P(t+ia)。保留族已排除 q=1，主极点另外精确保留，所以本节有限族不需承担这个补偿。

## 14.9 正相位不能替代能量序

同位移和混合位移的有限实际核都可写成偶字符 Gram 核减奇字符 Gram 核。若 Aψ(η) 为原有限 Mellin 积分，则：

```math
\mathcal R_{\eta,\xi}^{\rm fin}
=\frac1{\varphi(N)}
\sum_{(q,\psi)\in\mathcal F_N}
\psi(-1)A_\psi(\eta)\overline{A_\psi(\xi)},

```

```math
\mathcal R_{2\delta,2\delta}^{\rm fin}
-2\mathcal R_{\delta,2\delta}^{\rm fin}
+\mathcal R_{\delta,\delta}^{\rm fin}
=
\frac1{\varphi(N)}
\sum_{\mathcal F_N}\psi(-1)
|A_\psi(2\delta)-A_\psi(\delta)|^2.

```

平方没有消除奇偶号。算术增量 Dδ 的正性来自原整数权的逐项非负性，并不能直接转成上式或相应误差差分的正性。

即使去掉字符符号，仅保留实零点、内函数、正的展开相位导数及正测试权，也没有一般的跨位移能量序。一个针对交叉组合的明确例子是 H(z)=z²−5a²/16，在 t=±a/2 各取权 1/2。H 有两个简单实零点且为偶函数；记 I_a 为 C_a 在这两点的平均，则直接有：

```math
I_a=\frac{33}{545},\qquad
I_{2a}=\frac{3201}{5249},\qquad
3|I_a|^2-\operatorname{Re}(I_a\overline{I_{2a}})
=\frac{33}{545}
\left(\frac{99}{545}-\frac{3201}{5249}\right)<0.

```

这里交叉式已计入第二个位移的 1/(2η) 相对归一化。此例只反驳从上述正核公理直接推出交叉能量正性的步骤；它没有真实 Euler 产品、字符族或本题 Mellin 权，不是实际 Ratios 目标的反例。三次缺陷的展开相位虽单调，绕圈后仍不能控制积分实部。

比值乘法恒等式也须整体使用，不能分别估计两个具有相消零极点的因子：

```math
\mathcal Q_{2\delta,\psi}(s)
=\mathcal Q_{\delta,\psi}(s-\delta/2)
\mathcal Q_{\delta,\psi}(s+\delta/2)
=\frac{L(s-\delta,\psi)}{L(s,\psi)}
\frac{L(s,\psi)}{L(s+\delta,\psi)}.

```

中心线零点使左因子有极点、右因子有零点，只有乘积保持正则。保持乘积整体移线虽可合法进行，仍留下两条相隔 δ 的评价线，没有自动回到已有同中心线的二比值平均。

## 14.10 新文献输入与未证边界

关于低阶卷积相关，核对了 [Baluyot–Conrey–Irfan–Snaith，Almost primes in short intervals and averages of long Dirichlet polynomial approximations to (ζ′/ζ)^k，arXiv 2611.05000v1](https://arxiv.org/html/2611.05000v1)。该文研究 Λ^{*k} 的短区间方差、算术级数方差及长 Dirichlet 多项式均方；整数方差主项仍使用移位矩猜想与 RH，其 Theorem 2.4 的算术级数部分要求 k≥4，低阶需更强误差。它没有提供本轮固定 N 的反射相关或带奇偶号的单边界。

关于渐近筛，核对了 [Ford，On Bombieri’s asymptotic sieve，Theorem 1](https://arxiv.org/pdf/math/0401215)。该定理对任意固定分布指数 ν<1 构造满足相应强平均分布条件、却不满足各阶广义 Λ_k 预期主项的非负序列。它划定仅凭这些一般分布公理可推出的范围；不能把它扩大为真实 Euler 结构下本轮目标不可能。

本轮需要实际新增的输入仍是低阶反射相关或实际字符相位相关的尖锐单边控制。Henriot 上界、筛下界及正相位恒等式各自承担已明确的部分；它们不能互相替代成一个尚未证明的 1/12 界。

| 项目 | 本轮结论 |
| --- | --- |
| 交叉 Goldbach 下界 | 无条件 3V₁₁−2V₁₂≤G_N+8log²N |
| 相对原二点式的真实增量 | 无条件 Dδ≥c_*N·S(N)，c_*>0 固定；未数值提取 |
| 完整原始聚合的实际量级 | 无条件 V(t/log N,t/log N)≪e^{5t}N·S(N)，t≥1 一致 |
| 高阶 Taylor 尾 | 任意固定 ε 预算可用与 N 无关的有限阶截断；具体 K 未数值提取 |
| 固定阶 Λ 纯卷积反射相关 | 无条件正确量级 O_{a,b}(N·S(N)log^{a+b−2}N) |
| 两参数有限模型 | 无条件校准，完成系数平均与有限矩形移线检查 |
| 自然尺度积分误差 | GRH_N 下 E_ij=O(N·S(N))；尖锐单边常数仍未得 |
| 相位三次差分 | GRH_N 下精确正 Poisson 核与零点尾界 |
| 混合有限零点替换 | 需保留两个位移之间的整体 L 值相位 |
| 新交叉充分目标 | 2E₁₂−3E₁₁≤N·S(N)/12，尚未证明 |
| 完整 Ratios、强 Goldbach | 尚未证明；有限初始范围未处理 |

后续工作的重点是利用实际 Euler 或字符族结构，改善有限低阶相关及交叉误差的方向和常数。高阶尾与自然尺度的量级损失已经有无条件控制，无须把它们继续作为未分析的余项；包含 Goldbach 的常数项及所需尖锐单边估计仍必须独立取得。
