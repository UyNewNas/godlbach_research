# 第二轮：无条件短除子主项与有限长除子目标

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


续推日期：2026 年 11 月 26 日。本节沿用前文同一个固定权重 W 和同一个模型主项 𝔪_N。完成的是短除子部分的无条件估计，以及长除子部分的有限范围化。关键的长项单边下界仍未证明。这里应用的是标准素数定理和 Bombieri–Vinogradov 定理，不主张短除子方法或所得归约在文献上的首创性。

## 1. 固定截断与无条件命题

```math
D=\lfloor N^{1/3}\rfloor,\qquad
\Lambda_{\le D}(m)=\sum_{\substack{d\mid m\\d\le D}}\mu(d)\log\frac md,\qquad
\Lambda_{>D}(m)=\sum_{\substack{d\mid m\\d>D}}\mu(d)\log\frac md.
```

由 Λ=μ∗log，两个截断之和精确等于 Λ。注意，这里的短截断使用 log(m/d)，不能不经修正就换成文献中常用的 log(D/d) 截断。

```math
\begin{aligned}
T_N(D)&=\sum_{\substack{n,m\ge1\\N\mid n+m}}
\Lambda(n)\Lambda_{\le D}(m)W(n/N,m/N),\\
\mathcal L_N(D)&=\sum_{\substack{n,m\ge1\\N\mid n+m}}
\Lambda(n)\Lambda_{>D}(m)W(n/N,m/N),\\
H_N&=T_N(D)+\mathcal L_N(D).
\end{aligned}
```

命题：对每个固定 A>0，同一个 D=⌊N^(1/3)⌋ 满足下式，对充分大的所有偶数 N 一致成立。常数和渐近阈值可以依赖 A，截断本身不依赖 A。

```math
\boxed{\displaystyle
T_N(D)=N\mathfrak m_N+
O_A\!\left(\frac{N}{(\log N)^A}\right).
}
```

这条命题不假设 GRH，也不假设 Ratios。它与前文依赖 GRH 的小导子估计是两种不同的分解，不能把“短除子”与“小导子”混为一谈。

## 2. 短项证明：等差数列误差、算术系数和无限层求和

把 n+m=hN 分层，记 M=hN、x=n/M。层权为：

```math
V_h(x)=\frac{2-h}{(1+hx)^8(1+h(1-x))^8},\qquad 0\le x\le1.
```

分母中的两个一次因子之积是 1+h+h²x(1−x)。因此绝对值在端点最大，左右半区间各自单调；包括 h=2 的零权层在内，有：

```math
\|V_h\|_\infty=\frac{|2-h|}{(1+h)^8},\qquad
\operatorname{TV}(V_h)\le2\|V_h\|_\infty,\qquad
\|V_h\|_\infty+\operatorname{TV}(V_h)\ll h^{-7}.
```

对固定 d≤D，短项的内和为：

```math
\sum_{\substack{n\le M-d\\n\equiv M\pmod d}}
\Lambda(n)V_h(n/M)\log\frac{M-n}{d}.
```

当 (d,M)=1，应用带最大部分和端点的 Bombieri–Vinogradov 形式。所需输入可直接取 Vaughan 的《The Bombieri–A. I. Vinogradov Theorem》第 3 页：

```math
\sum_{d\le D}\max_{(a,d)=1}\sup_{y\le M}
\left|\psi(y;d,a)-\frac{y}{\varphi(d)}\right|
\ll_B \frac{M}{(\log M)^B}
+\sqrt M\,D\,(\log(MD))^6.
```

来源：[Vaughan 作者讲义](https://personal.science.psu.edu/rcv4/Bombieri.pdf)。取 D=N^(1/3)≤M^(1/3)，第二项有固定幂次节省。权函数 g_d(t)=V_h(t/M)log((M−t)/d) 在上端点 M−d 处为零，而且其总变差至多是层权总变差乘上 O(log M)。部分求和只损失一个对数；把 B 取大即可。

```math
\left|g_d(0)\right|+\operatorname{TV}(g_d)
\ll\bigl(\|V_h\|_\infty+\operatorname{TV}(V_h)\bigr)\log(2M/d).
```

将主项积分从 [0,M−d] 补到 [0,M]，每个 d 的绝对代价不超过 ‖V_h‖∞d/φ(d)。总和至多为 O(‖V_h‖∞D log(2D))。当 (d,M)>1 时，Λ(n)≠0 强制 n=p^a 且 p∣M；用除子界处理所有可能的 d，得到 Oε(‖V_h‖∞M^ε log³(2M))，也可吸收。

剩下的主项由两个系数决定：

```math
\begin{aligned}
A_D(M)&=\sum_{\substack{d\le D\\(d,M)=1}}\frac{\mu(d)}{\varphi(d)},\\
B_D(M)&=\sum_{\substack{d\le D\\(d,M)=1}}\frac{\mu(d)\log d}{\varphi(d)},\\
I_h&=\int_0^1V_h(x)\,dx,\qquad
J_h=\int_0^1V_h(x)\log(1-x)\,dx.
\end{aligned}
```

```math
M\left[A_D(M)\bigl(\log M\,I_h+J_h\bigr)-B_D(M)I_h\right].
```

为了保证对 M=hN 的一致性，不能只用某个固定 M 的系数极限。这里用明确的 Euler 分解：

```math
\sum_{\substack{d\ge1\\(d,M)=1}}\frac{\mu(d)}{\varphi(d)d^s}
=\frac{G_M(s)}{\zeta(1+s)},\qquad
G_M(s)=\sum_{b\ge1}g_M(b)b^{-s},
```

```math
g_M(p^a)=
\begin{cases}
p^{-a},&p\mid M,\\[1mm]
-\dfrac1{p^a(p-1)},&p\nmid M,
\end{cases}
\quad a\ge1,\qquad G_M(0)=\mathfrak S(M).
```

```math
\sum_b|g_M(b)|\ll\frac{M}{\varphi(M)},\qquad
\sum_b|g_M(b)|\sqrt b\ll_\varepsilon M^\varepsilon.
```

普通 Möbius 求和界经部分求和给出以下两个输入；可参见 [Lee–Leong 的明确 Möbius 求和界，arXiv:2208.06141v4](https://arxiv.org/html/2208.06141v4)。这里只需要经典零点自由区量级，不使用该文的数值常数。

```math
\sum_{a\le x}\frac{\mu(a)}a\ll_L(\log x)^{-L},\qquad
\sum_{a\le x}\frac{\mu(a)\log a}a
=-1+O_L((\log x)^{-L}).
```

在系数卷积中按 b≤√D 与 b>√D 分开，得到对任意固定 L>0 的一致界：

```math
|A_D(M)|+|B_D(M)+\mathfrak S(M)|
\ll_{L,\varepsilon}
\frac{M/\varphi(M)}{(\log D)^L}
+M^\varepsilon D^{-1/4}(1+\log D).
```

第一项中的 M/φ(M) 要保留为对数级，不能粗化成 M^ε。一个足够的初等界是 M/φ(M)≤ω(M)+1≪log(2M)：把不同素因子递增排列并使用 p_i≥i+1 即得。第二项有固定幂次节省。

将这些估计代回主项，再对 h 求和。层权的 h^(−7) 衰减保证所有误差可求和。具体地，BV 的第二项总计为 O(N^(5/6)log⁷N)，系数尾部总计为 Oε(N^(11/12+ε)log²N)，端点和非互素项更小；它们均可吸收入任意固定 N/log^A N。主项则正好恢复原来的 𝔪_N：

```math
\begin{aligned}
\sum_{h\ge1}M\mathfrak S(M)I_h
&=N\sum_{h\ge1}\mathfrak S(hN)(2-h)
  \int_0^h\frac{du}{(1+u)^8(1+h-u)^8}\\
&=N\mathfrak m_N.
\end{aligned}
```

这完成短项命题。证明中没有把未知的两素数相关替换为独立模型；只对一个 Λ 使用小模数的等差数列平均估计，另一个因子仍是截断除子和。

## 3. 长项的精确展开及有限范围化

令 m=ℓd、n=hN−ℓd。ℓ=1 的项因 log1=0 消失。长项有以下无条件恒等式：

```math
\boxed{\displaystyle
\mathcal L_N(D)=
\sum_{h\ge1}(2-h)
\sum_{\substack{\ell\ge2\\\ell<hN/D}}\log\ell
\sum_{D<d<hN/\ell}
\frac{\mu(d)\Lambda(hN-\ell d)}
{(1+h-\ell d/N)^8(1+\ell d/N)^8}.
}
```

所有指标都是整数，严格上限保证 n≥1。用 |Λ_{>D}(m)|≤τ(m)log m 和层权衰减即可证明绝对收敛，因此换序合法。此式给出了具体系数、模数几何关系和正负权，未解问题不再只是一个未展开的 Ratios 余项。

```math
\boxed{\displaystyle
H_N=N\mathfrak m_N+\mathcal L_N(D)
+O_A\!\left(\frac{N}{(\log N)^A}\right).
}
```

进一步，记 ℒ_{N,h} 为第 h 层。使用 Λ(n)≤log(hN) 和 ∑_{m<M}τ(m)≪Mlog M，有：

```math
|\mathcal L_{N,h}|\ll Nh^{-6}\log^3(hN),\qquad
\sum_{h>K}|\mathcal L_{N,h}|
\ll NK^{-5}\log^3(NK).
```

取 K=⌈(log N)²⌉，尾部就是 O(N/log⁷N)。同时可以强制 (dℓ,hN)=1：不互素时，Λ(hN−dℓ)≠0 强制 hN−dℓ 是 hN 某个素因子的幂，除子界给出的总改变量只有 Oε(N^ε log³(2N))。因为 hN 为偶数，互素条件还强制 d、ℓ 都为奇数；完整互素条件仍须保留。

```math
\begin{gathered}
D=\lfloor N^{1/3}\rfloor,\qquad K=\lceil(\log N)^2\rceil,\\
\mathcal L_N^{\mathrm{core}}=
\sum_{h=1}^{K}(2-h)
\sum_{\substack{\ell\ge3,\ \ell\ {\rm odd}\\
d>D,\ \ell d<hN\\(d\ell,hN)=1}}
\frac{\mu(d)\Lambda(hN-\ell d)\log\ell}
{(1+h-\ell d/N)^8(1+\ell d/N)^8}.
\end{gathered}
```

```math
\boxed{\displaystyle
H_N=N\mathfrak m_N+\mathcal L_N^{\mathrm{core}}
+O\!\left(\frac{N}{(\log N)^7}\right).
}
```

这是本轮最紧凑的已证结论，完全无条件。核心和是有限的；有效范围满足 h≤⌈log²N⌉、d>N^(1/3)、ℓ≪N^(2/3)log²N。μ(d)=0 自动删掉非平方自由 d。范围缩小没有提供核心和内部所需的消去。

## 4. 当前真正待证的单边下界

```math
\boxed{\displaystyle
\mathcal L_N^{\mathrm{core}}
\ge-\frac{N\mathfrak S(N)}{8192}
\quad\text{对所有充分大的偶数 }N.
}
```

这条不等式尚未证明。它若成立，与此前已证的 𝔪_N>𝔖(N)/2048 及本节 o(N) 误差合并，可得到下列完整的充分性推导。因 𝔖(N)≥1，全部小误差最终可以限制在 N𝔖(N)/8192 内。

```math
H_N\ge\frac{N\mathfrak S(N)}{4096},\qquad
R_\Lambda(N)\ge256H_N\ge\frac{N\mathfrak S(N)}{16}.
```

```math
\sum_{\substack{a+b=N\\a,b\ {\rm prime}}}\log a\log b
\ge\frac{N\mathfrak S(N)}{32},\qquad
\#\{(a,b):a+b=N,\ a,b\ {\rm prime}\}
\ge\frac{N\mathfrak S(N)}{32\log^2N}

```

最后两式对充分大的 N 成立，按有序素数对计数，并使用前文素数幂剔除界。由长项下界到这些结论的推导不需要 GRH；但当前没有长项下界，因此没有得到这些素数对下界。完整全体偶数结论还需要有效阈值及其以下范围的覆盖。

与前文解析记号比较：在 GRH 下，原来大导子的固定权重余项和本节长项只差一个 o(N)；因而本节也识别出了所需 Ratios 投影的算术内容。

```math
\mathcal J_N^{\mathrm{large}}
=\mathcal L_N(D)+O_A\!\left(\frac{N}{(\log N)^A}\right)
=\mathcal L_N^{\mathrm{core}}
+O\!\left(\frac{N}{(\log N)^7}\right)
\qquad(\mathrm{GRH}).
```

## 5. 负半素数项说明为什么不能丢掉长块

对任意两个不同素数 q,r>D，若 m=qr，则短截断只有 d=1：Λ_{≤D}(m)=log m，而 Λ(m)=0。所以长修正恰好是 −log m。对 m=q²、q>D，长修正为 −log q。

```math
\Lambda_{>D}(m)=
\begin{cases}
0,&m\text{ 为素数且 }m>D,\\
-\log m,&m=qr,\ q\ne r,\ q,r>D,\\
-\log q,&m=q^2,\ q>D.
\end{cases}
```

具体例子：N=106、D=4、m=77=7·11、n=29。此时 n 是素数、n+m=N、(77,106)=1，原权 W 为正；长项中出现负贡献 −log29·log77·W(29/106,77/106)。因此不能由短项的正主项推出长项非负。

在 h=1、m<N 且 m 的最小素因子大于 D 的区域，m 至多含两个素因子。短截断把这些素数和半素数都计入，长块承担把合数贡献扣回的任务。这说明剩余困难确实涉及筛法的奇偶性信息；仅凭短除子的平均分布无法完成这一扣除后的下界。

## 6. N=2p 的检验范围与 primitive 块的符号

N=2p 本来就有 p+p 这个 Goldbach 表示。这个族的作用是检查量级为 N 的加权表示数、非平凡反向相关以及是否错误依赖导子之间的平均；它不检验该族的表示存在性。p+p 属于字符方法剔除的非互素项，权重只有 O(log²p)。

设 p 为奇素数、N=2p；对非零剩余类 r 定义：

```math
F_j(r)=\sum_{\substack{n\ge1,\ n\ {\rm odd}\\n\equiv r\pmod p}}
\Lambda(n)f_j(n/N),\qquad
P_j=\sum_{r\ne0}F_j(r),\qquad
C_{jk}=\sum_{r\ne0}F_j(r)F_k(-r)-\frac{P_jP_k}{p-1}.
```

字符正交把归一化非主 primitive 块精确写成 4C₈₈−2C₇₈。反射 r↦−r 的中心化相关不具有平方范数那样的正性。对互素部分 H_N^u，有以下精确恒等式；全体 H_N 只比它多 O(log²N)。

```math
H_N^{\rm u}
=\frac{4P_8^2-2P_7P_8}{p-1}+4C_{88}-2C_{78},\qquad
H_N-H_N^{\rm u}=O(\log^2N).
```

RH 下，P_j=N/(j−1)+O(√Nlog²N)，所以主字符贡献为：

```math
\frac{4P_8^2-2P_7P_8}{p-1}
=\frac{5N^2}{147(p-1)}+O(\sqrt N\log^2N).
```

因此原始非主 primitive 块的模型主项不是零，而是下面这个严格为负的量。这里陈述的是模型的符号；在实际 Ratios 误差未受控前，不能宣称实际块已有同样的渐近式或符号。

```math
N\left(\mathfrak m_N-\frac{10p}{147(p-1)}\right),\qquad
\mathfrak m_N\le\frac{\mathfrak S(2p)}{256}<\frac1{64},\qquad
\mathfrak m_N-\frac{10p}{147(p-1)}<-\frac{493}{9408}.
```

所以应估计减去该模型之后的余项，不能把原始 primitive 带符号矩设为非负或 o(N)。上述归一化分母是 p−1，与模 N 的完整字符平均一致；若改用 primitive 字符数 p−2 归一化，必须相应乘上 (p−1)/(p−2)。

## 7. 有限 mollifier 直接替换的误差预算

一个已核对的有限多项式结果是 Bui–Pratt–Robles–Zaharescu 的扭曲二阶矩定理：素数模数 q、满足其系数大小条件的 Dirichlet 多项式长度 q^κ，κ<51/101；实部位移为 O(1/log q)，虚部位移为 O(log q)。来源：[作者接受稿，Theorem 1.1](https://pure.manchester.ac.uk/ws/portalfiles/portal/162405762/BuiPrattRoblesZaharescu_submission_post_referee.pdf)。这是一条有限 Dirichlet 多项式矩公式，不直接给出全部倒数 L 函数的 Ratios 估计。

在 GRH 下，单字符 Möbius 求和界可经部分求和用于倒数截断。Wang–Xu 的 [Harper’s beyond square-root conjecture，Lemma 2.5 证明、式 (2.9) 后](https://arxiv.org/html/2405.04094v2) 明确将该单字符界归于 GRH；其另需 Ratios 的平均结论不能一起视为 GRH 结果。

```math
\sum_{n\le x}\mu(n)\chi(n)\ll_\varepsilon q^\varepsilon x^{1/2+\varepsilon},
\qquad
\frac1{L(s,\chi)}-\sum_{n\le X}\frac{\mu(n)\chi(n)}{n^s}
\ll_{\eta,\varepsilon}q^\varepsilon(1+|s|)X^{-\eta+\varepsilon},
\quad\Re s=\frac12+\eta.
```

取 X=q^κ、对数高度，并吸收任意小的 q^ε 因子。两个倒数同时截断时，有线性交叉项；不能只留下二次尾项：

```math
(P_s+T_s)(P_t+T_t)-P_sP_t
=P_sT_t+T_sP_t+T_sT_t.
```

即使额外授予所需的分子位移范围及有限多项式主项，若逐项对这些尾项取绝对值，归一化误差只得到 q^(−κη+ε)。对 q≈N，乘上固定 Mellin 线的 N^(1+2η) 后，得到的预算是：

```math
O_{\eta,\varepsilon}\!\left(N^{1+(2-\kappa)\eta+\varepsilon}\right).
```

要由这个直接预算推出 o(N)，必须 κ>2。即便另有证明消掉线性交叉项，只保留二次尾项的同类绝对值预算仍要求 κ>1。κ<51/101 的已核对定理本身不能填补这个差距。这只排除了“逐项截断、对尾项直接取绝对值”的这套推导，并不排除能保留交叉项消去的 mollifier 方法，也不声称穷尽了全部现有矩定理。

## 8. 本轮收束

已完成：同一 W 下的无条件短除子主项、显式长 Möbius–素数相关和、有限 h 范围及互素条件的缩减、N=2p 的符号与范围核查、直接 mollifier 替换的误差预算。未完成：有限核心和的 N𝔖(N) 级单边下界。下一项有意义的数学进展应对核心和内部的消去给出新的可证明估计；单纯再改名或重排恒等式不能完成它。
