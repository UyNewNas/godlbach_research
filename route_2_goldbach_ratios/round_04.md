# 第四轮：完全互素归约、近对角消去与谱核检查

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮继续研究第三轮得到的有限双长二次和。新增结论均不调用普通二点 Chowla、Ratios 或 GRH：整个非互素整数对区域可通过已知短矩的主项相消删除；长除子的近对角带可通过计数删除。谱侧另完成初始 Mellin 公式、零点留数和有限零点核不定性的计算。真正的单边二次下界仍未证明。

## 1. 参数和新的有限核心

沿用以下截断，所有参数只依赖 N，不随层数 h 改变：

```math
\rho_N=2^{\omega(N)},\qquad
D=\left\lfloor\frac{\sqrt N}{\sqrt{\rho_N}\log^{20}N}\right\rfloor,\qquad
K=\lceil\log^3N\rceil,\qquad
Y=\left\lfloor\frac D{\log^{13}N}\right\rfloor.
```

对充分大的偶数 N，有 D=N^{1/2-o(1)}、D>K 和 Y≥1。短项与余项为：

```math
\lambda_D(n)=\sum_{\substack{d\mid n\\d\le D}}\mu(d)\log(n/d),
\qquad
R_D(n)=\Lambda(n)-\lambda_D(n)
=\sum_{\substack{d\mid n\\d>D}}\mu(d)\log(n/d).
```

定义：

```math
\mathcal Q_N^{\mathrm{cp,far}}
=
\sum_{1\le h\le K}(2-h)
\sum_{\substack{
a,b\ge2,\ d,e>D\\
ad+be=hN\\
(ad,be)=1\\
|d-e|>Y}}
\frac{\mu(de)\log a\log b}
{(1+ad/N)^8(1+be/N)^8}.
```

本轮得到的加强归约为：

```math
H_N=N\mathfrak m_N+\mathcal Q_N^{\mathrm{cp,far}}
+O\!\left(\frac N{\log^{10}N}\right).
```

这里完全互素条件自动蕴含原单位条件，因为 gcd(ad,be)=gcd(ad,hN)=1，故两侧都与 N 互素。它还蕴含：

```math
(a,b)=(a,e)=(d,b)=(d,e)=1,
\qquad
\mu(d)\mu(e)=\mu(de).
```

N 为偶数使两侧以及 a、b、d、e 都是奇数。a=b≥2、d=e>D 均不再出现。这些只是新核心的结构条件；没有由此得到新核心非负的结论。

## 2. 完整整数两侧不互素的区域可通过消去删除

记 M=hN。由 n+m=M，

```math
(n,m)=1\quad\Longleftrightarrow\quad(nm,M)=1.
```

定义完全互素双线性型：

```math
B_N^\dagger(f,g)
=
\sum_{h\ge1}
\sum_{\substack{n+m=hN\\(n,m)=1}}
f(n)g(m)W(n/N,m/N).
```

### 2.1 CRT 密度与同一奇异级数

固定 d、e 后，n 为 d 的倍数、M−n 为 e 的倍数，同时要求 n 与 M 互素。相对于整数 n 的 CRT 密度为：

```math
\frac{\varphi(M)}M\,
\frac{(d,e)}{de}\,
\mathbf1_{(d,e)\mid M}\,
\mathbf1_{(de,M)=1}.
```

若最后一个条件成立，CRT 兼容性进一步强制 gcd(d,e)=1。令 x=p^{-1-s}、y=p^{-1-t}，从双 Dirichlet 级数抽出 1/(ζ(1+s)ζ(1+t)) 后，剩余局部因子为：

```math
G^\dagger_{M,p}(s,t)=
\begin{cases}
\dfrac{1-x-y}{(1-x)(1-y)},&p\nmid M,\\[2mm]
\dfrac{1-1/p}{(1-x)(1-y)},&p\mid M.
\end{cases}
```

因此：

```math
G^\dagger_M(0,0)
=
\prod_{p\nmid M}\frac{p(p-2)}{(p-1)^2}
\prod_{p\mid M}\frac p{p-1}
=\mathfrak S(M).
```

因 M 为偶数，p=2 属于第二个乘积。φ(M)/M 已包含在局部因子中，不能再在外面乘一次。

令 g^\dagger_M(A,B) 为 G^\dagger_M 的双 Dirichlet 系数。未加权的局部绝对系数和分别为 1+1/(p−1)² 和 p/(p−1)；在 p|M 时，乘 √A 后的局部绝对系数和为 (1−p^{-1/2})^{-1}。于是：

```math
\sum_{A,B}|g^\dagger_M(A,B)|
\ll \frac M{\varphi(M)},\qquad
\sum_{A,B}|g^\dagger_M(A,B)|(\sqrt A+\sqrt B)
\ll_\varepsilon M^\varepsilon.
```

第三轮双短计算所需的两个系数范数保持成立。特别地，第一范数仍为对数量级，不把它粗化为 M^ε 后乘上整个主项。用相同的 Möbius 调和和估计，四个对数系数中只有双对数项产生主项，数值仍为 S(M)。

### 2.2 同一个 D 足以支付所有层的容斥

对 M 的单位条件产生至多 ρ_M=2^{ω(M)} 个格点误差。使用：

```math
\rho_{hN}\le\rho_N\rho_h\le\rho_N h,
\qquad
\|V_h\|_\infty+\operatorname{TV}(V_h)\ll h^{-7},
```

可得：

```math
\begin{aligned}
\sum_{h\ge1}\rho_{hN}D^2h^{-7}\log^2(hN)
&\ll
\rho_ND^2\sum_{h\ge1}h^{-6}\log^2(hN)\\
&\ll \rho_ND^2\log^2N\\
&\le \frac N{\log^{38}N}.
\end{aligned}
```

系数截断误差沿用第三轮的界：

```math
O_{A,\varepsilon}\!\left(
\frac N{\log^A N}
+N^{1+\varepsilon}D^{-1/4}\log^4N
\right).
```

代入固定 D 后，第二项至多为：

```math
N^{7/8+\varepsilon}\rho_N^{1/8}\log^9N,
```

选择固定小 ε 即可吸收进 N/log^{38}N。故：

```math
B_N^\dagger(\lambda_D,\lambda_D)
=N\mathfrak m_N+O(N/\log^{38}N).
```

对任何有限层窗口 1≤h≤K，必须保留共同的截断主项：

```math
\mathcal M_N(K)
=N\sum_{h\le K}\mathfrak S(hN)(2-h)F_8(h).
```

同一逐层证明给出：

```math
B_{N,\le K}^u(\lambda_D,\lambda_D)
=\mathcal M_N(K)+O(N/\log^{38}N),
\qquad
B_{N,\le K}^\dagger(\lambda_D,\lambda_D)
=\mathcal M_N(K)+O(N/\log^{38}N).
```

下面先将这两个有限和相减，使主项精确抵消；不把每个截断主项擅自换成完整的 N m_N，也不借用粗尾部估计。

### 2.3 在新增删区使用真实 Λ 的稀疏性

设 E 为原单位条件下 gcd(n,m)>1 的区域。若 Λ(n)≠0，则 n=p^j，且公因子条件强制 p|M。每层因此有：

```math
\sum_{\substack{n+m=M\\(n,m)>1}}
|\Lambda(n)\lambda_D(m)|
\ll_\varepsilon M^\varepsilon\log^3M.
```

这是由 |λ_D(m)|≤τ(m)log M、τ(m)≪εM^ε，以及每个 p|M 的素数幂之 Λ 权和至多 log M 得到的。

若两边都是 Λ，非互素强制它们是同一底数的素数幂，所以相应每层绝对和为 O(log³M)。乘上 h^{-7} 后求和：

```math
B_{N,E}(\Lambda,\Lambda)=O(\log^3N),
\qquad
B_{N,E}(\Lambda,\lambda_D)
=O_\varepsilon(N^\varepsilon\log^3N).
```

原单位双短和与完全互素双短和逐层主项相同。相减即得：

```math
B_{N,E}(\lambda_D,\lambda_D)
=O(N/\log^{38}N).
```

最后使用精确代数：

```math
B_{N,E}(R_D,R_D)
=
B_{N,E}(\Lambda,\Lambda)
-2B_{N,E}(\Lambda,\lambda_D)
+B_{N,E}(\lambda_D,\lambda_D).
```

于是对于完整和以及有限窗口 h≤K，都有：

```math
B_{N,E}(R_D,R_D)=O(N/\log^{38}N).
```

这证明原有限二次和中 gcd(ad,be)>1 的整个区域可通过有符号消去删除。它不是该区域逐项取绝对值后的估计。a=b 的块与其余非互素块一起退出核心；不能据此单独声称 a=b 块本身为 o(N)。

## 3. 长除子的近对角带可由计数删除

先删除上一节的非互素区域，再考虑剩余和中的 |d−e|≤Y，因此两类删区不重复记账。

d=e 已被完全互素条件排除。事实上，即使只用原单位条件，也有 d=e⇒d|hN 且 gcd(d,N)=1⇒d|h；这与 d>D>K≥h 矛盾。

由对称性，只需考虑 e=d+k、1≤k≤Y。令 c=a+b，方程变为：

```math
cd+bk=M,\qquad c<M/D,\qquad bk\equiv M\pmod c.
```

固定 c、k 后，b 在长度小于 c 的区间内，故最多有 gcd(c,k) 个可行 b，每个 b 唯一决定 d。用初等恒等式：

```math
\sum_{c\le X}(c,k)
=
\sum_{c\le X}\sum_{r\mid(c,k)}\varphi(r)
\le X\sum_{r\mid k}\frac{\varphi(r)}r
\le X\tau(k),
\qquad
\sum_{k\le Y}\tau(k)\ll Y\log(2Y),
```

每层四元组数至多为 O((M/D)Ylog(2Y))。乘 |μ|≤1、log a log b≤log²M、|W|≪h^{-7} 后：

```math
|Q_{\mathrm{near}}|
\ll
\frac ND\,Y\log(2Y)\log^2N
\ll \frac N{\log^{10}N}.
```

这一步没有使用任何 Möbius 两点消去。结合第三轮尾部误差和上一节非互素区消去，得到第 1 节的加强归约。

## 4. 一个明确保留下来的反射块

完全互素条件下，最小可能的两个不同奇数余因子为 3 与 5。取：

```math
N=30r+2,\qquad h=1,\qquad a=3,\qquad b=5.
```

方程 3d+5e=N 可以精确写成：

```math
e=6t+1,\qquad d=10(r-t)-1,
\qquad
\frac{D-1}{6}<t<r-\frac{D+1}{10}.
```

区间的实长度为 N/30−4D/15，整数端点只造成 O(1) 差别。由于 N 不被 3、5 整除，完全互素条件等价于 gcd(6t+1,N)=1。该块因此是：

```math
(\log3)(\log5)
\sum_{\substack{
(D-1)/6<t<r-(D+1)/10\\
(6t+1,N)=1\\
|(N-8)/3-16t|>Y}}
\frac{
\mu(6t+1)\mu(10(r-t)-1)
}{
(1+3[10(r-t)-1]/N)^8
(1+5(6t+1)/N)^8
}.
```

即使把 t 限制在 N/120≤t≤N/60，区间长度仍为常数倍 N，两侧长除子都为 N 的常数倍，且：

```math
d-e\ge N/15-8/3.
```

因此这一反射结构远离刚删除的近对角带。这里仍保留 gcd 筛选，不声称筛后的项数对所有 N 都具有统一正密度。

两个仿射式的斜率一正一负，截距和行列式随 N 改变：

```math
6\cdot(10r-1)-(-10)\cdot1=2N.
```

这是两条 Möbius 等差序列在指定反射目标 r 上的带权卷积系数。控制某一个这样的块并非全局下界的逻辑必要条件，因为块与块之间也可能消去；它的用途是明确展示现成固定形式相关定理不能直接代入的参数。

## 5. Ratios 侧：精确混合矩与初始 Mellin 线

下面的精确字符公式属于原来的完整单位和 B_N^u(R_D,R_D)。加强互素和近对角删除后的新核心，只与该完整单位和相差已证明的小量，不直接拥有同一个无误差字符恒等式。

设：

```math
w_0(u)=(1+u)^{-8},\qquad
w_1(u)=u(1+u)^{-8},
\qquad
A_{j,\chi}=\sum_{n\ge1}R_D(n)\chi(n)w_j(n/N).
```

由 |R_D(n)|≤τ(n)log n，以上级数绝对收敛。权函数分解为：

```math
W(u,v)
=2w_0(u)w_0(v)-w_1(u)w_0(v)-w_0(u)w_1(v).
```

对模 N 的所有字符应用正交性，包括非本原字符：

```math
Q_{N,u}^{\infty}
=
\frac{2}{\varphi(N)}
\sum_{\chi\bmod N}\chi(-1)
\left(
|A_{0,\chi}|^2
-\operatorname{Re}(A_{1,\chi}\overline{A_{0,\chi}})
\right).
```

这也是前文 A_7、A_8 表达式的等价写法；这里 A_0 对应旧 A_8，A_1 对应旧 A_7−A_8。有限 h 窗口与此式之间须加上第三轮已估计的尾部。

令：

```math
P_D(s,\chi)=\sum_{d\le D}\mu(d)\chi(d)d^{-s},
\qquad
F_D(s,\chi)=-\frac{L'(s,\chi)}{L(s,\chi)}
+L'(s,\chi)P_D(s,\chi).
```

使用与字符本身匹配的 L 函数，包括其非本原 Euler 因子。在 Re s>1：

```math
F_D(s,\chi)
=\sum_{n\ge1}R_D(n)\chi(n)n^{-s}
=-L'(s,\chi)\left(\frac1{L(s,\chi)}-P_D(s,\chi)\right).
```

两个 Mellin 变换为：

```math
\Phi_0(s)=\frac{\Gamma(s)\Gamma(8-s)}{\Gamma(8)},
\qquad
\Phi_1(s)=\frac{\Gamma(s+1)\Gamma(7-s)}{\Gamma(8)}
=\frac{s}{7-s}\Phi_0(s).
```

所以对任意固定 1<c<7：

```math
A_{j,\chi}
=
\frac1{2\pi i}\int_{\operatorname{Re}s=c}
N^s\Phi_j(s)F_D(s,\chi)\,ds.
```

这是无条件、绝对收敛的初始线公式；尚未将它移到零点线。

## 6. 零点留数与不定核

### 6.1 cofactor 的对数权消掉倒数导数留数

若 ρ 是 L(s,χ) 的非平凡零点，重数为 m_ρ，写 L(s,χ)=(s−ρ)^{m_ρ}g(s)，g(ρ)≠0。L'P_D 在 ρ 解析，而 −L'/L 的留数为 −m_ρ。因此：

```math
\operatorname*{Res}_{s=\rho}F_D(s,\chi)=-m_\rho.
```

不需要简单零点假设。简单零点时留数为 −1。裸 1/L 的 1/L'(ρ) 留数不能直接作为整个 R_D 谱表达式的必需权；余因子 log 求和引入的 L' 在这里精确消去了它。

这不等于已完成全谱展开。主字符的 s=1 极点、平凡零点、非本原 Euler 因子、移线积分及其交叉项，仍须单独估计。

### 6.2 有限零点核的二阶主子式严格为负

取任意有限非平凡零点集合，只定义它的候选留数贡献：

```math
Z_{j,\chi}
=-\sum_{\rho}m_\rho N^\rho\Phi_j(\rho),
\qquad
r(s)=\frac{s}{7-s}.
```

在移线和误差证明完成前，不把 Z_j 等同于 A_j。其混合二阶式的核是：

```math
K(\rho,\rho')
=2-r(\rho)-\overline{r(\rho')}.
```

对任意两个不同零点，直接展开得到：

```math
\begin{aligned}
\det K[\rho_1,\rho_2]
&=(2-r_1-\bar r_1)(2-r_2-\bar r_2)
-|2-r_1-\bar r_2|^2\\
&=-|r_1-r_2|^2<0.
\end{aligned}
```

最后一步利用 r 在非平凡零点区域的单射性。乘回非零的 Mellin 对角因子，不改变这个符号。因此，即使假设 RH，核也不是半正定核；外层 χ(−1) 又保留字符奇偶差。

这个计算没有证明实际零点贡献为负，也不排除更强的相关定理控制它。它排除的是直接以正定性或普通非负二阶矩替代本题下界的步骤。

## 7. 当前文献核查：固定形式、反射目标与谱平均的范围

以下是外部文献的适用范围，不作为上述无条件归约的输入。

| 文献 | 原文提供的结论 | 对当前核心尚缺的条件 |
| --- | --- | --- |
| OpenAI，Ordinary two-point correlations of multiplicative functions，2026-09-24，Theorem 1.1 与 §18.3 | 证明稿声明固定非比例正斜率形式的 Liouville 普通平均有对数节省；Möbius 推论是固定形式的定性消去 | 未声称形式系数随尺度增长时一致；当前为逐个 N 的反射卷积 |
| Mangerel，On a Goldbach-type problem for the Liouville function，Theorem 1.2 | 对所有充分大 N，有绝对值严格小于 N−1 | 只是排除极端全同号；没有 o(N) 或统一比例节省，也没有直接覆盖 R_D |
| Cantarini–Gambini–Zaccagnini，On the discrete convolution of the Liouville and Möbius functions，Theorem 15 | RH+SZ 下给出裸 Möbius 卷积的 Cesàro 零点公式 | 目标整数已经平均；其误差不能靠二阶差分自动变成单点 o(N) |
| Kandhil–Languasco–Moree，Mathematische Annalen 394 (2026), 43，Theorems 2、3 | GRH 下在指定模数、高度范围控制跨字符的非负零点相关矩 | 与本题同字符、奇偶加权的混合矩不同，模数与低高度范围也不直接覆盖 |

### 7.1 固定普通二点结果不能直接覆盖移动反射族

原始稿：[OpenAI 论文 PDF](https://github.com/openai/math/blob/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf)。Theorem 1.1 位于第 3 页，固定 a_1、a_2≥1 和 b_1、b_2≥0，非零行列式，常数允许依赖形式；原文明确不主张系数随 X 增长的一致性。Möbius 的定性适用见 §18.3。发布方的 [结果范围说明](https://github.com/openai/math/blob/main/lean/docs/007.md) 同样注明固定形式。这里核查的是陈述和相关证明段落，没有独立验证整篇证明或形式化证书。

对本题 3d+5e=N 的块，一条斜率为 6，另一条为 −10，反射截距与行列式随 N 增长。即使接受该稿固定形式结论，也不自动得到这一族的一致估计。

进一步检查原稿 Lemma 4.4，第二个 Fourier 区间长度为 (2h+1)D；固定其余分割参数而显式追踪 shift h 后，centering 误差分别带 √h 与 h 的损失。Proposition 8.4 的块长与边长安排也使用固定 h。在 h 与长变量同阶时，原论证的这些误差不再给出节省。本轮未完成反射版本的重新证明。

### 7.2 真实乘法结构的逐点刚性目前只作方法参考

[Mangerel 原文](https://arxiv.org/pdf/2404.12117) 的 Theorem 1.2 证明：

```math
\left|\sum_{1\le n<N}\lambda_{\mathrm L}(n)\lambda_{\mathrm L}(N-n)\right|<N-1
```

对充分大 N 成立，此处 λ_L 是 Liouville 函数，避免与本稿短截断 λ_D 混淆。因为该和与 N−1 同奇偶，这个结论直接保证至少 2 的绝对节省。它依靠完全乘法结构排除极端反射相关，但没有给出本题所需的带权双长和预算。

### 7.3 裸 Möbius 的零点公式不能无误差反演为单点估计

[CGZ 原文](https://arxiv.org/pdf/2603.10241) 的 Theorem 15 明确假设 RH 与 Conjecture 7 的 SZ：

```math
\sum_{0<\gamma<T}\frac1{|\zeta'(\rho)|}\ll T(\log T)^{1/2}.
```

SZ 不能简化为零点简单。该定理对 S^*(n)=Σ_{a+b=n}μ(a)μ(b) 的加权平均 C_μ(x)=Σ_{n≤x}S^*(n)(x−n) 给出带 1/(ζ'(ρ_1)ζ'(ρ_2)) 权的双零点式，误差为 Oε(x^{3/2+ε}+x^ε)。

虽然精确地有 S^*(N)=C_μ(N+1)−2C_μ(N)+C_μ(N−1)，给定大 O 误差的二阶差分仍只能直接估为 O(N^{3/2+ε})，不能假定误差有可微性而节省 N²。本稿整个 R_D 的留数则由第 6 节计算，不据此附加 SZ 假设。

### 7.4 一个零点 pair-correlation 定理的具体参数差别

[Kandhil–Languasco–Moree 原文](https://link.springer.com/article/10.1007/s00208-026-03383-y) 式 (5)–(7) 把 F_q(x,T;a) 写成跨字符的非负平方积分。Theorem 2 在 GRH 下给出 F_q≪φ(q)Tlog x，但要求 q≤x^{1−ε}、x≤T≤exp(√x)。Theorem 3 的渐近式要求 q≤√x/log^{2+ε}x、T≥x/φ(q)。

本题的直接谱参数是 q=N、相位尺度 x=N，并采用在高度上指数衰减的 Mellin 权。这些参数不在上述定理直接覆盖的范围；同时字符权与核不同。此处结论仅是不能直接套用，不声称所有可能的谱变换都会失败。

## 8. 独立备用结果：等余因子块的有理常数证书

以下保留本轮先得到的较弱估计，供独立核验；它已不需要占用新的主线预算。取 a=b=r，原单位条件给出 r 为奇数、r≥3、r|h。写 h=rk，则 d+e=kN，有序对至多 kN，故：

```math
|Q_{N,u}^{\mathrm{fin}}[a=b]|
\le N C_{\mathrm{diag}},\qquad
C_{\mathrm{diag}}=
\sum_{\substack{r\ge3\\r\ \mathrm{odd}}}
(\log r)^2\sum_{k\ge1}\frac{k(rk-2)}{(rk+1)^8}.
```

给出该无穷常数的有理上界。取：

```math
T_2=\frac7{320},\qquad
T_4=\frac1{4^6}+\frac1{5\cdot4^5}=\frac9{20480},\qquad
Z_6=\frac{327}{320}.
```

积分比较给出 Σ_{k≥2}k^{-6}≤T_2、Σ_{k≥4}k^{-6}≤T_4 和 ζ(6)≤Z_6。使用 log3<11/10、log5<13/8、log7<2，以及 log²r≤9r/16，得到：

```math
\begin{aligned}
C_{\mathrm{diag}}\le C_{\mathrm{rat}}
={}&\frac{121}{100}
\left(\frac1{4^8}+\frac8{7^8}+\frac{21}{10^8}+\frac{T_4}{3^7}\right)\\
&+\frac{169}{64}\left(\frac3{6^8}+\frac{T_2}{5^7}\right)
+4\left(\frac5{8^8}+\frac{T_2}{7^7}\right)\\
&+\frac9{16}\frac{327}{320}
\left(\frac1{9^6}+\frac1{10\cdot9^5}\right)\\
={}&
\frac{136868186259424639463}{4647672958279680000000000}
<\frac1{32768}.
\end{aligned}
```

对数上界可用指数级数的五阶部分和验证；log²r/r 的最大值为 4/e²<9/16。最后一个尾部使用奇数步长的积分比较。上述严格不等式的有理余量为：

```math
\frac1{32768}-C_{\mathrm{rat}}
=
\frac{4967536344325360537}{4647672958279680000000000}>0.
```

该孤立块绝对界与第 2 节整块非互素区的有符号消去是不同的结论。主线采用后者，无须把这个常数再减一次。

## 9. 当前完成边界与足够目标

第三轮的主项余量保持：

```math
\mathfrak m_N>\frac{\mathfrak S(N)}{2048},
\qquad
\mathfrak S(N)\ge1.
```

因此仍只需证明对所有充分大偶数 N 的下界：

```math
\mathcal Q_N^{\mathrm{cp,far}}
\ge-\frac{N\mathfrak S(N)}{8192}.
```

该下界尚未证明。若它成立，取 N 足够大使已证 O(N/log^{10}N) 的绝对值不超过 N S(N)/8192，则：

```math
H_N>\frac{N\mathfrak S(N)}{4096},
\qquad
R_\Lambda(N)\ge256H_N>\frac{N\mathfrak S(N)}{16}.
```

再扣除已证明的至多 2√N log²N 的真素数幂贡献，才得到最终的素数对结论。上述是条件蕴含，不是已完成的 Goldbach 证明。

本轮确实完成的新增工作，是整块非互素区消去、长除子近对角的 O(N/log¹⁰N) 界、明确反射子块、初始 Mellin 公式、重数留数与不定核计算，以及最新相关定理的参数核查。下一项数学任务仍是利用真实乘法结构控制完全互素、远离长除子对角的反射和，或等价地控制带字符奇偶权的混合二阶矩。
