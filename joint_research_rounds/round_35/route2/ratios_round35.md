# R35 Ratios：移动剩余类、坏 core 选择与乘积权估计的真实费用

日期：2026-12-09（Asia/Shanghai）。

前置版本：`UyNewNas/godlbach_research@ec256c41eb9e0136901d3029aa2e7b66d47bccbe`，`research/joint-rounds-20261209`。主读联合 R32–R34，读取 R29 的原源、粗秩及符号门段落；R28、R30、R31 用于定义回查和关键词去重，不声称逐行重审这些全文。主续研对象是 R34 的原 ABS 和其后的带符号纤维能量。

**结论：本轮没有证明 ABS、原符号能量或强哥德巴赫。** 新增的是一个具体移植方向的严格审查与定量障碍：从大模数素数分布的乘积权估计，转到由真实供应量决定的坏 core，必须支付选择系数的分离费用。即使所有行、列和矩形平均都看起来均匀，这项费用仍可能按维数的平方根增长。该结论是对一个证明接法的限制，不是原算术源的反例。

本轮实际继续了 R34 停止后建议的算术方向：尝试用超过平方根的大模数素数分布估计原 `N-crs` 供应；随后借图论 cut norm、Grothendieck 型半定规划与张量分解分析选坏集合的费用。没有重复优化已经有精确最优式的辅助 Markov 链。

## 1. 固定原量词、权与开放目标

沿用
\[
\alpha=8/27,\quad\beta=19/27,\quad L=\log N,\quad
t=16\log L,\quad\delta=t/L,\quad v=4\log t,
\]
\[
y=e^{v/\delta},\quad u=t/v,\quad\ell=\log u,\quad
\eta=\ell^{-A_0},\qquad A_0>0\text{ 固定}.
\]
正源为
\[
\Omega_N=\{m:N-m\in[\alpha N,\beta N]\cap\mathbb P,
\ \mu^2(m)=1,\ (m,N)=1\},
\]
\[
\omega_m=\log(N-m)\prod_{q\mid m}(1-q^{-\delta}),
\quad Z_N=\sum_{m\in\Omega_N}\omega_m.
\]
对原有效父 core `1<c≤D≤N^(2/3)`，取
\[
A_c=\sum_{\substack{q>y\text{ prime}\\cq\in\Omega_N}}\omega_{cq},\qquad
B_c=\sum_{\substack{y<r<s\text{ prime}\\crs\in\Omega_N}}\omega_{crs}.
\]
原标签不变：
\[
A_c^\kappa=\sum_{\substack{q>y\text{ prime}\\cq\in\Omega_N}}
\omega_{cq}w_N(N-cq)\frac{\log q}{\log(cq)}
\chi_N(N-cq,c,q).
\]
沿用原 `0≤w_N,χ_N≤1`。在有效端点上，标签 `ϑ_c(cq)=w_N(N-cq)(log q/log(cq))χ_N(N-cq,c,q)` 满足 `0≤ϑ_c≤ρ_c:=1−log c/log(βN)<1`，故 `0≤A_c^κ≤ρ_cA_c`。

设 `k_c=Ω(B_y(c))`、`J_c=(k_c+2)(k_c+3)/2`。完整小因子历史 X、原中央窗、平方自由、互素和反射真素数条件均保留。开放目标仍为
\[
\boxed{G_{\rm bad}:=\sum_{c:B_c<\eta A_c}\frac{A_c^\kappa}{J_c}
=o(Z_N/\ell^2).}\tag{35.ABS}
\]
`A_c=0` 时 `A_c^κ=0`，该项直接置零；没有假设 G 或任何标签有正下界。

冻结 R32 的实际区别在本轮尤为关键：裸素数和裸恰二粗素因子候选数之比是 `(1+o(1))ℓ`，但加入 `N-cn` 为素数后的存活率比没有被证明。R34 的最优链亦不能提供这一缺失的算术供应。

## 2. 实际检验大模数分布供应：须先付移动剩余类

对反射素数序列，`d | n` 等价于
\[
p=N-cn\in[\alpha N,\beta N]\cap\mathbb P,
\qquad p\equiv N\pmod{cd}.\tag{35.R1}
\]
因此分布定理中的剩余类是随尺度增长的 `a=N`。对每个模数选择其最小剩余代表，只会把同一个 a 换成依赖模数的 `a_{cd}`，也不满足固定共同剩余类的定理。

### 2.1 Pascadi 的 5/8 不能按题名直接套入

实读 Pascadi [S1] 的 Definition 1.1、Theorem 1.3 和 §4 的来源安排。Theorem 1.3(i) 的确给
\[
\sum_{\substack{q\le x^{5/8-\varepsilon}\\(q,a)=1}}
\lambda_q\left(\pi(x;q,a)-\frac{\pi(x)}{\varphi(q)}\right)
\ll_{\varepsilon,A,a}\frac{x}{(\log x)^A},\tag{35.R2}
\]
但 a 是固定非零整数，隐常数允许依赖 a；权 `λ` 必须三重 well-factorable。它没有在该声明中给 `a≈x` 的一致版本。Theorem 1.3(ii) 的上界线性筛权范围则是 `3/5−ε`，不能混用为全部任意权的 `5/8`。

这里没有宣称原论文无法改进至移动 a；只是当前读到的定理不能完成本题这一调用。论文关于光滑数的任意有界模数权结论，其计数对象也不是原反射素数，不能移作本源。

### 2.2 真正已写出的移动 a 版本

Lichtman [S2] Theorem 1.7 式 (1.7) 明确统一于 `0<|a|<x^(1+ε)`。若谱参数为 θ，其三重 well-factorable 权水平为
\[
\vartheta_{\rm mov}=\frac{5-\theta}{8}-\varepsilon.
\]
采用该稿明确使用的 `θ=7/32`，得到
\[
\boxed{\vartheta_{\rm mov}=153/256-\varepsilon.}\tag{35.R3}
\]
这是本轮可正确匹配 `a=N` 的声明；`x=αN` 或 `βN` 均最终满足移动 a 范围。本文不把它称为截至今日所有工作的最佳值，只报告实际核读的可用版本。

若 `c=N^γ`，那么 `cd≤N^ϑ` 只容许 `d≤N^(ϑ−γ)`。在余因子尺度 `x_c=N/c` 上，相应形式水平为
\[
\frac{\vartheta-\gamma}{1-\gamma}.\tag{35.R4}
\]
当 `γ≥153/256` 时，这条来源不给正幂的 d 范围。原父 core 上限 `2/3` 比它大
\[
2/3-153/256=53/768.
\]
即使另有一致的 `5/8` 输入，仍与 `2/3` 差 `1/24`。这些是源范围缺口，不是原和的下界或任何不可能性结论。

另外，(35.R3) 并不允许固定任意 c 后对 d 自由使用任意筛权：它作用于完整模数权序列，而三重 well-factorability 对每一种指定尺度分解都要求卷积表示。`c` 本身有许多素因子，只满足“整数可分解”，并不证明包含原 `w,χ` 和坏集合选择的系数具有此性质。

## 3. 把坏 core 的选择费用写全

先给一个有限恒等式，不调用新算术假设。对 `s>η`，定义
\[
E_c=B_c-sA_c,\qquad
h_c=1_{\{B_c<\eta A_c\}}\frac{A_c^\kappa}{J_cA_c},\tag{35.R5}
\]
其中 `A_c=0` 时 `h_c=0`。则
\[
\boxed{(s-\eta)G_{\rm bad}\le-\sum_c h_cE_c.}\tag{35.R6}
\]
证明是逐个坏 core 的 `sA_c−B_c>(s−η)A_c`。原标签、原 J 及多标签重数均未删除。

这本身不是新算术估计，也不登记为 ABS 进展。它说明任何希望使用乘积权误差定理的证明，实际要处理的系数是 `h_c`；不能在估计中将其换成原未选择的平滑权。

在一个有唯一编码 `c=c_{ij}` 的有限乘积格上，令 `H=(h_{c_{ij}})`、`E=(E_{c_{ij}})`。只把不同的原 core 分配到不交格；不唯一分解须先规定分配或保留重数，不能静默双计。

定义实矩阵的分离测试范数
\[
\|E\|_{\rm sep}:=\sup_{|a_i|,|b_j|\le1}
\left|\sum_{ij}a_iE_{ij}b_j\right|,
\]
以及系数的分离费用
\[
\mathfrak p(H):=\inf\left\{\sum_\nu|z_\nu|:
H_{ij}=\sum_\nu z_\nu a_{\nu i}b_{\nu j},\quad
|a_{\nu i}|,|b_{\nu j}|\le1\right\}.\tag{35.R7}
\]
有限维逐行分解保证该费用有限。对复系数版本同样可定义；下面的 lower bound 也成立。

### 定理35.1：精确与近似乘积测试转移

若 `H=H_0+R`，则
\[
\boxed{\left|\sum_{ij}H_{ij}E_{ij}\right|
\le\mathfrak p(H_0)\|E\|_{\rm sep}
+\sum_{ij}|R_{ij}E_{ij}|.}\tag{35.R8}
\]
任意有限分离表示逐项用 `sep` 定义，三角不等式后对表示取下确界即可。残差项保留原 E，不能由 `R` 的无权 cut norm 自动替代。

所以一个**条件性、已付清选择费用**的续推接口是：对完整原 core 的不交分解，以及确实证明的原误差测试界，令 `s=ℓ`，证明
\[
\sum_{\rm cells}\mathfrak p(H_{0,\rm cell})
\|E_{\rm cell}\|_{\rm sep}
+\sum_{\rm cells,ij}|R_{ij}E_{ij}|
+\left|\sum_{\rm outside}h_cE_c\right|
=o(Z_N/\ell).\tag{35.FACT}
\]
(35.R6)–(35.R8) 随即给 (35.ABS)。这个接口仍未被证明；更不能从一般张量对偶自动得到原 E 的 `sep` 界。即使能付清它，ABS 后的原带符号纤维差仍然开放。

## 4. 自适应掩码可把分离费用放大 √d

下面构造证明：总密度、全部一维边际和小矩形差异，都不足以免费保住选择后的乘积权。它没有假装自己是由实际素数产生的 `A_c,B_c`。

取正整数 `k≥1`，并令
\[
H_4=\begin{pmatrix}
1&1&1&-1\\
1&1&-1&1\\
1&-1&1&1\\
-1&1&1&1
\end{pmatrix},\quad
H=H_4^{\otimes k},\quad d=4^k,\quad r=2^k=\sqrt d.
\]
准确有
\[
H^T=H,\quad H^2=dI,\quad H\mathbf1=r\mathbf1.
\]
记 `J` 为全一矩阵，并设
\[
M=(J+H)/2,\qquad \zeta=(1+1/r)/2.\tag{35.R9}
\]
M 是 0/1 选择矩阵；每行、每列恰有 `(d+r)/2` 个1，即全有相同密度 ζ。

### 定理35.2：相同边际仍有 √d 选择费用

\[
\boxed{\mathfrak p(M)\ge(1+\sqrt d)/2.}\tag{35.R10}
\]
更一般，若 `M=M_0+R` 且 `Σ|R_ij|≤εd²`，则
\[
\boxed{\mathfrak p(M_0)\ge(1+\sqrt d)/2-\varepsilon\sqrt d.}\tag{35.R11}
\]

**证明。** 对任意 `|a_i|,|b_j|≤1`，Cauchy 和 `H^TH=dI` 给
\[
|a^THb|\le\|a\|_2\,\|Hb\|_2\le d\sqrt d.
\]
取 `a=b=1` 达到此值，所以 `‖H‖sep=d√d`。另一方面
\[
\langle M,H\rangle
=\tfrac12(\langle J,H\rangle+\langle H,H\rangle)
=d(d+\sqrt d)/2.
\]
将 H 作为 (35.R8) 的测试见证即给 (35.R10)。又 `|H_ij|=1`，残差配对至多 `εd²`，得到 (35.R11)。这些证明不需计算任何浮点奇异值。

故连误差是固定小比例的逐项 `L¹` 近似，通常也不能将费用降为常数。如果格边长 `d=N^κ`，这里的必要费用是 `N^(κ/2)` 级；固定任意次对数节省并不能自动吸收它。没有断言实际原掩码具有这样的复杂度，未知原掩码需要独立结构定理。

### 4.1 该掩码也能由正供应阈值产生

固定 `ℓ>η>0`。给矩阵每格 A=1，令
\[
b_-=\eta/2,\qquad
b_+=\frac{\ell-\zeta b_-}{1-\zeta},\qquad
B_{ij}=b_-M_{ij}+b_+(1-M_{ij}).\tag{35.R12}
\]
于是全部 B 严格正，且

1. 每行、每列 B 的平均值准确为 ℓ，整个平均亦为 ℓ；
2. `1_{B_ij<ηA_ij}=M_ij`，坏质量比例是 `ζ>1/2`；
3. 令 `κ_0=(b_+−b_-)/2`，则
   \[
   B-\ell J=-\kappa_0(H-J/r).
   \]
   `H−J/r` 消去常向量且其算子范数不超过 r，因此
   \[
   \frac{\|B-\ell J\|_{\rm sep}}{\ell d^2}
   \le\frac{\kappa_0}{\ell\sqrt d}=O(d^{-1/2}).\tag{35.R13}
   \]

这比“平均好仍可一半坏”的两点数例多一个实质条件：所有乘积测试已经具有小的**绝对归一化**误差，仍不排除阈值选出半数坏点。小子矩形的相对误差并没有因此小；本文不混淆这两种结论。

令原形式的标签质量与 J 在这张诊断格上均为常数，则坏标签比例仍为 ζ。该纯有限模型说明已用输入的逻辑不足；它不满足全部原算术定义，不反驳实际 ABS 或渐近 Goldbach。

### 4.2 与实际乘法坐标的关系

取互不相交的真素数列 `p_i∈(P,2P]`、`q_j∈(Q,2Q]`，`2P<Q`，并取 `P` 足够大使 `p_iq_j>2Q`。由唯一分解，`c_ij=p_iq_j` 全不同。在尺度 `(2P,2Q,1)` 的卷积表示中，c 的唯一允许有序分解是 `(p_i,q_j,1)`。因此每一项这样的乘积权在此格上就是一个秩一矩阵；(35.R10) 给拆回乘积权所需的总系数费用。

这里不声称未选择的矩形指示本身满足**所有**尺度分解所要求的三重 well-factorability。恰恰相反，该构造连其中一次指定分解的必要检验都已能看到选择费用。因此“每个 c 有许多因子”远不足以证明实际选坏系数满足更强的全分解定义。

这段映射只是整数分解检验。没有额外声称所选 c 均有 `A_c>0`，没有删除原反射素数条件来认证真实供应；若要在原源上用 (35.FACT)，仍须核对全部真实权与支集。

## 5. 图论和半定规划能带来什么

Alon–Naor [S3] §§1、5.3–5.4 将矩形 cut norm、`∞→1` 范数和 Grothendieck 半定规划联系起来。本文实读其式 (1)–(2)、Lemma 5.2 和 Theorem 5.3。对实 E，`‖E‖sep` 正是其 `∞→1` 范数；其算法可以常数因子逼近一个已经给定的有限矩阵的最坏乘积测试。

这提供一个可用的**诊断机制**：有限原 core 误差矩阵若有大乘积测试，可找出应保留的结构。它没有证明原矩阵误差小。Grothendieck 不等式只改变相应优化值的绝对常数，(35.R10) 的 `√d` 来自选坏系数与测试范数的不同角色；换用 SDP 不会使这项维数费用消失。

同样，先把掩码做成小 cut norm 残差，也不能把它与任意算术 E 配对后免费删除。上述构造中 `M−ζJ=(H−J/r)/2` 的归一化 cut norm 为 `O(d^(−1/2))`，却与同结构的 E 高度相关。两个各自对矩形均匀的对象可能共同相关；还需真正控制二者的联合结构。

## 6. 读到的原始来源及版本边界

| 来源 | 实际阅读范围 | 本轮采用内容 | 未采用内容 |
|---|---|---|---|
| [S1] A. Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653v2，2025-06-29 | Definition 1.1、Theorem 1.3、§4 的变量和 a 依赖 | 三重因子权定义；固定 a 的5/8；检查迁移门槛 | 没有假定其固定 a 隐常数对 a=N 一致；没有重跑整个证明 |
| [S2] J. D. Lichtman, appendix with S. Drappeau, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, 实际返回 PDF 为 arXiv:2309.08522v1（2023-08-30） | Definitions1.3–1.4、Theorem1.7 式(1.6)–(1.7)、§2 说明 | `a≈x` 的153/256来源及完整权前提 | 不把此版本宣称为最新正式版或当前最优，也不把 Goldbach 上界改作正下界 |
| [S3] N. Alon–A. Naor, *Approximating the Cut-Norm via Grothendieck's Inequality*, SIAM J. Comput.35(4),787–803 (2006)，作者原稿18页 | §§1、5.3–5.4，式(1)–(2)，Lemma5.2、Theorem5.3 | 有限算子测试及SDP诊断机制 | 没有把算法算出的有限值当渐近算术界；无需使用最佳 Grothendieck 常数 |
| [S4] A. Alsetri–X. Shao, *Density versions of the binary Goldbach problem*, arXiv:2405.18576v2，2024-09-19 | Theorems1.1–1.2、Proposition3.1、Lemmas3.2–3.4 的声明与量词 | 核实稠密模型转移给几乎所有中心的范围 | 没有把几乎处处转为原固定 N，亦不移作本轮供应 |

原始链接：

- [S1] https://arxiv.org/html/2505.00653v2
- [S2] https://arxiv.org/pdf/2309.08522
- [S3] https://web.math.princeton.edu/~naor/homepage%20files/cutnorm.pdf ，DOI https://doi.org/10.1137/S0097539704441629
- [S4] https://arxiv.org/html/2405.18576v2

检索包含四项原题名/编号加 correction、erratum，未检得会改变这里所用声明的权威勘误；这个未检得不证明无修订。S1明确用了v2；S2请求的是无版本PDF而实际头页返回v1，按实读版本登记。第三方机器评论未作为数学证据。全局 OpenAI/math 与 RH/GRH 刷新由根代理统一承担；本稿没有声称自己重新核验那些大型证明。

## 7. 停止信号、已证增量和重启门

| 具体接法 | 本轮判决 | 重启必须补足 |
|---|---|---|
| 用固定 a 的5/8直接供应 `N−crs` | 暂缓：a=N的一致性未给；还有原c范围和权类型缺口 | 核实移动剩余类版本、原模数范围、原全部系数 |
| 先用乘积权误差，再无费用选择坏 core | 否决该推理：定理35.2给明确√d费用 | 对真实选择系数证明足够小的分离费用，或直接证明更强的非分离误差控制 |
| 用粗秩集中、行列边际或小cut norm代替逐core供应 | 否决一般推理：定理35.2和正模型35.R12即反例 | 保留原反射素数支持的联合结构估计 |
| Grothendieck/SDP 本身输出渐近节省 | 暂缓：只优化给定矩阵，不能提供算术矩阵小量 | 实际符号矩阵的独立算术上界和完整费用 |
| 原 ABS、原带符号纤维能量、强哥德巴赫 | OPEN | 本轮未支付新的原正供应或符号误差 |

本轮新增的可核查内容是定理35.1、35.2、严格正的阈值反模型，以及对移动 a、模数水平、权类三项同时匹配的核对。它们不增加已付原算术预算。

下一条值得单独检验的输入是：在真实core的合法因子分格上，能否用保持原 `w,χ,J` 的算术分解控制 (35.FACT) 中的选择费用，并同时给出该格实际误差的合法乘积测试估计。此接口未宣称比原目标容易；若仅重复原 `B_c−ℓA_c` 的换名，或将其正下界藏入“伪随机性”，本轮停止信号立即触发。

有限证书只检查整数 Hadamard 恒等式、严格有理供给模型、选择费用见证、尺度分数，以及一次真实素数乘积坐标的唯一分解。它不验证原 `A_c,B_c` 的渐近关系，不用数值检查替代一般证明，也没有本轮 Lean/kernel 声明。
