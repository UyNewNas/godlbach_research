# R28 导子线：相干度反模型、平坦正交门及原相位变换审计

日期：2026-12-08，Asia/Shanghai。R27 文件冻结。**未证明强哥德巴赫；本线新增可支付预算为零。**

## 0. 冻结账本与本轮目的

沿用原坏盒
\[
u\in(.28,.285],\quad v\in(.29,.295],\quad
\Gamma\in(.51,.55],\quad a\le x^u,\ b\le x^v,\ \#\mathcal Q\le x^\Gamma.
\]
核仍为
\[
K_q(s,t)=e_{c_q}(\nu_q\bar s\bar t),\quad c_q=qf,\quad(\nu_q,c_q)=1,
\quad E_q=K_qK_q^*-b_qI.
\tag{28.C1}
\]
真素数支持、原外权、原固定 N 及各 q 上允许变化的单位分子均不改。R27 的候选充分输入
\[
\sum_q\operatorname{tr}(E_q^{10})
\ll x^{\Gamma+6u+5v+\varepsilon}
\tag{28.C2}
\]
仍**未证明**。它在坏盒上角给局部外层指数 \(3997/4000<1\)，但这个数来自“假如 (28.C2) 成立”的计算，不能记为实际节省。

R25 已付的真实 \(1_{B_{25}}E_{25}\) 只计一次，局部价格仍为 \(0.00000401Q_N\)。剩余的继承充分目标 \(0.000191335Q_N\) 未付；不能把本文的新线性代数恒等式兑换成该预算。

本轮把跨领域的压缩感知、相干度、平坦正交与中心矩方法逐项接到同一个原核；同时核查刚修订的 Kloosterman 分式定理。结果是一个严格的“低阶输入不够”定理、一个保留量词的充分门，以及两项精确的原核变换。没有获得新的原算术上界。

## 1. 相干度上界即使理想，也不能单独通过原门

假设比当前已知估计还理想的逐项界
\[
|(E_q)_{s,s'}|\ll\sqrt b\quad(s\ne s')
\tag{28.C3}
\]
已经成立。Gershgorin 或 Schur 仅给
\[
\|E_q\|\ll a\sqrt b,\qquad
\|K_q\|\le\sqrt b+C\sqrt{a\sqrt b}.
\tag{28.C4}
\]
对原有界行列权，Cauchy 付 \(\sqrt{ab}\)；外层付 \(x^\Gamma\)。第二项的总指数为
\[
\Gamma+u+\frac34v.
\tag{28.C5}
\]
在整个坏盒中该数大于 \(403/400>1\)，上角为 \(169/160\)。因此“先把每个非对角项做到平方根级，再直接用范数不等式”并不能支付当前目标。

这里不是说真实核一定饱和 (28.C4)。下面的反模型说明：若只保留单位模条目、相干度和二阶 Frobenius 质量，任何适用于所有这类矩阵的论证都无法排除这种饱和。

### 定理 28.C1：单位模矩阵中的相干积累

取任意整数 \(a\ge2,M\ge1,\ell\ge1\)，令 \(H_a\) 为 \(a\times a\) Fourier 矩阵，\(H_aH_a^*=aI\)。把 M 份 \(H_a\) 和 \(\ell\) 个全一列拼接：
\[
K=[H_a|\cdots|H_a|\mathbf1|\cdots|\mathbf1],
\quad b=Ma+\ell.
\]
每个条目模为1，且
\[
KK^*=MaI+\ell J,\quad E=KK^*-bI=\ell(J-I).
\tag{28.C6}
\]
因此准确有
\[
\begin{aligned}
|E_{ij}|&=\ell\quad(i\ne j),\\
\operatorname{tr}(E^2)&=a(a-1)\ell^2,\\
\operatorname{tr}(E^{2k})
&=\big((a-1)^{2k}+a-1\big)\ell^{2k},\\
\|K\|^2&=b+(a-1)\ell.
\end{aligned}
\tag{28.C7}
\]

**证明。** 拼接的 Gram 矩阵等于各块 Gram 之和。\(J-I\) 在常数向量上特征值为 \(a-1\)，在其正交补上为 \(-1\)。四式立即成立。Fourier 块的正交性由有限几何级数证明；这里无需随机性。证毕。

取 \(\ell=\lfloor\sqrt{Ma}\rfloor\)，当 \(Ma\to\infty\) 时
\[
\ell\asymp\sqrt b,\quad
\operatorname{tr}(E^2)\asymp a^2b,\quad
\operatorname{tr}(E^{2k})\asymp a^{2k}b^k.
\]
尤其十阶矩是 \(a^{10}b^5\)，而 (28.C2) 想要的每核自然量级是 \(a^6b^5\)，二者差 \(a^4\)。取 \(a\asymp x^u,M\asymp x^{v-u}\) 可以匹配当前长度指数；因 \(u>v/2\)，坏的最大特征值确实主导。

**边界。** 这是通用线性代数的反模型，不是对实际逆素数核的反例。它准确否决“相干度 + 正确二阶质量自动推出所需高阶矩”，没有否决 (28.C2)。要继续，必须使用原核的更高闭路相关、真实集合结构或另一项没有被这个反模型满足的输入。

## 2. 压缩感知的平坦正交可以转接，但需要新的算术集合和

令 \(I,J\) 是互不相交的真实行子集，定义
\[
C_q(I,J)=\sum_{s\in I}\sum_{s'\in J}
\sum_{t\in\mathcal B_q}
e_{c_q}\!\left(\nu_q(\bar s-\bar s')\bar t\right).
\tag{28.C8}
\]
保留**所有**这种子集的量词，设
\[
|C_q(I,J)|\le \kappa_q\sqrt{|I||J|}.
\tag{28.C9}
\]
把 \(K_q^*/\sqrt b\) 的列看成单位向量，(28.C9) 正是平坦受限正交。Bandeira–Fickus–Mixon–Wong 的 Definition 12、Theorem 13 与 Lemma 11 给
\[
\|E_q\|\ll\kappa_q\log(2a),\quad
\|K_q\|\le\sqrt b+C\sqrt{\kappa_q\log(2a)}.
\tag{28.C10}
\]
该引理对复系数有效；证明先处理集合指示，凸化到 \([0,1]\)，再按系数大小分层，最后分解复相位。没有把任意行子集限制成一个区间后继续使用结论。

所以，如果真的在原全部 q、原全部分子上证明
\[
\kappa_q\ll x^{\zeta+\varepsilon},\qquad
\zeta<2-2\Gamma-u-v,
\tag{28.C11}
\]
第二项就可支付。坏盒上角要求 \(\zeta<8/25=.32\)；第一项原本是 \(79/80<1\)。这是一个合法的跨域入口，但 (28.C9)–(28.C11) **尚无实际原算术供应**。

在定理 28.C1 的模型中，
\[
C(I,J)=\ell |I||J|.
\]
取两组各约 a/2 的行，迫使 \(\kappa\gg a\sqrt b\)。因此新门确实索要超过逐项相干度的集合级消去，而非以不同名称免费重用 (28.C3)。平坦正交论文的 Gaussian 随机矩阵应用还要求独立随机条目；原核没有这个分布。R27 已证明随机行列调相保持奇异值，不能用它制造该独立输入。

一手来源：[论文 v2](https://arxiv.org/pdf/1202.1234)，§§2、4 及附录；[正式刊物记录](https://scholar.afit.edu/facpub/627/)，2013，DOI 10.1007/s00041-013-9293-2。本轮核读上述定义、定理及附录的三步证明，未将 Paley RIP 猜想作为定理使用。

## 3. 原逆积核的精确 Fourier 变换：为何不能直接换成普通 Kloosterman 矩阵

以下都对任意整数 \(c\ge2\) 的单位群 \(U_c\) 成立。

### 单变量乘积展开

定义未归一化 Kloosterman 和
\[
S(k,\nu;c)=\sum_{z\in U_c}e_c(kz+\nu\bar z).
\]
由有限 Fourier 正交性，对 \(s,t\in U_c\) 有
\[
\boxed{e_c(\nu\bar s\bar t)
=\frac1c\sum_{k\bmod c}S(k,\nu;c)e_c(-kst).}
\tag{28.C12}
\]
**证明。** 交换 k、z 和，内和为 c 当且仅当 \(z=st\bmod c\)，否则为0。证毕。

这是一项精确展开，但右侧仍有两变量乘积 \(-kst\)，以及一个完整 k 平均。它不是普通的短区间双线性矩阵 \(S(as,t;c)\)。若进一步 Cauchy 或分离，必须记入相应权范数，不能把展开式中的 Kloosterman 名称当作已有矩阵定理的核匹配。

### 双重加性完备化

定义
\[
\widehat K_\nu(a,b)=
\sum_{s,t\in U_c}e_c(\nu\bar s\bar t+as+bt).
\]
当 \(a,b\in U_c\) 时，作 \(x=as,y=bt\) 得
\[
\boxed{\widehat K_\nu(a,b)
=\sum_{x,y\in U_c}e_c\!\left(x+y+\nu ab\,\overline{xy}\right).}
\tag{28.C13}
\]
这是含两个自由变量的三阶超 Kloosterman 完备和，不是普通的二阶 Kloosterman 和。非单位 a、b 需要另分退化类，(28.C13) 没有覆盖它们。

原区间权的 Fourier 变换也不自动落在短区间。允许任意有界原权时，调相可把 Fourier 峰移到任意频率。因此不能在不支付范数和非单位频率的情况下，声称“双 Fourier 以后已变成某篇普通 Kloosterman 双线性定理”。

这些恒等式与完成本题所需的新估计分开登记；有限证书只核查恒等式的组合实现，不验证无限渐近。

## 4. 新修订 Kloosterman 分式论文的范围核对

本轮发现 Dong–Robles–Zeindler 的 [arXiv:2601.00292v3](https://arxiv.org/html/2601.00292v3) 已于 2026-11-20 取代先前撤回版本；旧版本搜索摘要不能继续作最新结论使用。

实际核读 Theorem 1.1、Corollary 1.1、Theorem 1.3、§6.3 和修订说明。其主双线性核为
\[
\sum_{m\sim M,n\sim N,(m,n)=1}
\alpha_m\beta_n e(a\bar m/n),
\]
\(X_0=\max(M,N)\)，主结果承担 \(a\le X_0^{1/10}\)，单分子界为
\[
\ll_\varepsilon\|\alpha\|_2\|\beta\|_2X_0^{15/16+\varepsilon}a^{3/8}.
\]
§6.3 另给 \(X_0^{1/10}\le A\le X_0^{1/4-\eta}\) 的分子平均估计，并明确说相应的固定分母因子新版本尚待研究。

原导子相位在 R21/R25 来源为
\[
e_{pr e_2}\!\left(-Nh\,\overline{D e_1 s t}\right),
\tag{28.C14}
\]
外加原端点的光滑相位。以互反律把分母换成 \(D e_1st\) 时，共同整数分子仍含 \(Nh\)，大小至少 N；浅因子剥离不使它成为 \(X_0^{1/10}\) 或 \(X_0^{1/4-\eta}\) 内的共同小整数。原局部变量与导子尺度均远小于 N。因此这条直接映射不满足新结果的分子范围。

每对变量各取一个较小同余代表，会产生随变量变化的分子，不能继续套固定 a 或独立 a 权的定理。若未来有新的共同分子消去或一个完全不同的 Cauchy 展开，则须重新完整验算；本文仅停止当前直接互反嫁接。

其行列式应用 Theorem 1.3 中，两个变量只带固定光滑权，另两个才允许任意系数；四长度同阶。它没有直接供应当前四个真素数角色、非平衡指数盒的 P5/P7 联合点数。

Pascadi 的 [正式 GAFA 论文](https://link.springer.com/article/10.1007/s00039-026-00746-0)，2026-08-21，主短双线性核则为普通 \(S(am,n;c)\)。本轮核读 Theorem 7.1 的长度、因子及权范数条件；(28.C12)–(28.C13) 解释了为什么不能据名称相似而直接导入原核。没有声称其方法不可能通过新的推导发挥作用。

## 5. 随机洗牌的条件 Schatten 矩与解析转移：可读机制和未付输入

本轮刷新 OpenAI 数学库，主分支仍是 231fff3d84657fd4e36282e32c099d048bbe6b68。在目录的 Thorp 洗牌组中，实际读取 *Conditional coordinate sweeps and analytic transfer* 的 introduction、paths 和 analytic 三节源文件；没有把目录摘要当成已核全证明，也没有重认证其未读的稀疏估计与归纳主体。

该稿的条件矩定理面对固定有限线长的乘积网格。每条线采用 \((1-z)U_m+zB_m\)，线与线独立；小实参数区间内逐点有 \(\tfrac12U_m\le L_m(z)\le2U_m\)。固定可实现的卡片轨迹后，剩余线律仍独立。新轨迹的条件概率带准确的无放回代价
\[
\phi_m(h)=\log\frac{m^h}{(m)_h},\qquad
p_{\mathcal H}(x,y)\le s^{-t}
\exp\{C(\mathcal H^+)-C(\mathcal H)+(\log4)tb\}.
\]
这些是真实概率核的结构假设。原逆素数矩阵尚无对应独立线律、逐条件轨迹的可实现分解或无放回概率恒等式，因此不能直接继承其 Schatten 矩。

其解析步骤另外可单独理解：矩阵多项式 \(K(z)\) 在一个小实线段有范数节省，并在半径 \(r>1\) 的复圆盘上满足 \(\|K(z)\|\le1\)，则对标量矩阵系数使用次调和最大值原理，可把一部分节省传到 \(z=1\)。复圆盘界来自有限线长上所有非平凡表示的严格谱隙以及线平均的乘积结构。

这给当前问题一个明确的停止条件：只写一个连接“可算模型”和“原核”的全纯族还不够，须同时支付小实线段的节省和整复圆盘的统一范数。将原指数相位连续化并不保持复参数上的单位模；把 \(zK_q\) 归一化到单位圆盘收缩又会先要求未知的 \(\|K_q\|\)。因此本轮不从这项解析技巧认领新的原预算。若未来构造出具有独立局部平均的真实原核分解，这个方法仍可重启。

源定位：[固定版本的研究稿目录](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Conditional-coordinate-sweeps-and-analytic-transfer-September-26-2026)。原仓库说明这些稿件处于不同验证阶段；本文只消费上述明确、已读的机制与假设，未据品牌名把结论视为已审定。

## 6. 搜索范围、停止信号与下一项真实任务

实际查询了：
- “Bandeira Fickus Mixon Wong … flat restricted orthogonality”；
- “restricted isometry flat correction”；
- “Bilinear forms with Kloosterman fractions and applications 2026 correction”；
- “inverse product Kloosterman operator norm”；
- “centered Gram coherence high moments deterministic”。

后两项没有给出能原样满足当前逆积核、固定分子量词和长度预算的一手定理；若搜索返回机器学习中的双中心 Gram，它是 \(HGH\)，与此处 \(KK^*-bI\) 不同。不能用搜索无结果证明数学上不存在方法。

本轮停止信号如下：

| 信号 | 本轮触发原因 | 合法重启输入 |
|---|---|---|
| C28-COHERENCE | 单位模、平方根相干度和正确二阶矩可同时存在相干高阶大特征值 | 原闭路相关的额外消去或能排除显式反模型的原集合结构 |
| C28-FLAT-INPUT | 压缩感知引理接通，但 (28.C9) 的所有真子集量词未付 | 原核的集合相关界，含全部分子和 q；或一项有明确外层预算的平均版本 |
| C28-PHASE | 普通 Kloosterman 核与原逆积核不一致 | 从 (28.C12)/(28.C13) 出发完整支付的权范数与频率分解 |
| C28-NUMERATOR | 修订分式定理的小共同分子范围不匹配 | 真实共同分子降阶，或允许当前大分子的另一项已核定理 |
| C28-ANALYTIC | 洗牌的独立条件线律、实线段节省及复圆盘收缩未接到原核 | 三项同时成立的真实原算术插值族 |
| C28-GLOBAL | (28.C2) 及原剩余局部充分目标未证明 | 实际新上界与全局组合，不是再调 moment 阶数 |

下一项最直接的数学任务仍为真实中心闭路和 (28.C2)，或等价强度但结构更可用的 (28.C8)–(28.C11)。本文只排除了不足的输入组合，未把停止信号扩大为“不可能解决该路线”。

