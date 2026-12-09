# R34 来源卡、动态刷新与准入边界

读取日期：2026-12-09，Asia/Shanghai。目标是每个偶数 N≥4 的两素数表示。本轮没有获得这个无条件全称结论。

本轮研究依照 goldbach-research-search 技能，以 R33 最后未闭合的原不等式为入口。检索跨过数论、调和分析、时间—频率集中、有限概率链、统计检验、非平衡热力学、电阻网络及谱图论。下面逐项区分原作者结果、本轮自证推导和未证明输入；目录命中、外部 Lean 声明、有限检查不混作主定理证明。

## 1. 最新基础源刷新

### OpenAI 原始仓库

- https://github.com/openai/math
- 本轮读取的 HEAD：231fff3d84657fd4e36282e32c099d048bbe6b68；提交时间 2026-12-05 01:03:54 UTC。
- 完整读取 README.md 与 history.md；取得完整 CONTENTS.md 后作机制定向检索。三个 blob 分别为 4b7858421d783b3dcb43c37a180c09949526ffe9、4437c312534cbac5a213f2025c677db21a009a77、dd08e5ea6d80eeb57df1906b93d2f94e20286370。
- 与 R33 的观察相同。README 自报 736 篇稿、376 个 family；这不是本轮独立读完或核验的数量。最后观察到的历史条目为 12 月4日的 exotic four-spheres family381。
- 机制查询及真实命中数见 openai_refresh_round34.json。检索了 prolate、time-frequency、uncertainty、large sieve、Gallagher、Kloosterman、tensor、low rank、Fourier、decoupling、Goldbach、Ratios、ordinary two-point、nonreversible、Schur、resistance、entropy、isoperim、transport、mixing。
- 直接相关旧入口 family007 是普通两点乘法函数相关；family013 是 Ostmann 逆哥德巴赫。二者结论不同于逐 N 的反射素数对正性。family131 以固定度序列图的 switch chain 为状态空间，不能直接提供实际 N−crs 为素数的接受率。目录中的 transport/resistance/entropy 多数属于不同对象。未通过词名相似强行准入任何新论文。
- 本轮没有新导入 OpenAI 稿件为算术输入。已读历史中的修订和撤回条目仍保留；未经正文和假设匹配的目录条目只作召回线索。

### Alpöge–Claude 与 Rubinstein 解说/核验记录

- 作者声明：https://alpo.ge/remark.pdf
- 解说与核验索引：https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- 本轮再次读取作者声明、解说页及其核验摘要。页面仍列短证明解说 v1.5（2026-11-27），以及原证明解说 v2（2026-11-22）。短解说明确区分 A/B/C 的形式化来源与文中证明的推论，长解说明确区分主不等式 M 与其十三项未在该解说中逐一证明的输入。
- 页面报告原档案的完整编译、Lean kernel replay 和 nanoda 检查，以及精简证明的后续核验。它们是该来源的外部核验记录；本工程本轮没有重新运行这些检查。
- 本轮谱线的有限字符与包络引理不依赖 RH/GRH。即使采纳外部 Dirichlet GRH 定理，它本身也没有给出本项目所缺的原二元素数相关、坏尾低模或原反射素数供应。

### Li–Liu R/S 后续

- https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean
- 本轮 README blob 为 b89e559cb018e0eadd5ce73e0d320d368019cf9d，与 R33 相同。
- 作者 README 报告 R 的最终形式化否定没有 GRH 前提；对 S，成功函数的存在性仍以原算子范数极限刻画，首个物理尺度已要求原带截断的 Goldbach 对渐近式。本轮没有重跑形式化，也不把 S 的重述当成新的算术供应。

### 直接数论新稿与修订

| 原始来源 | 本轮观察的版本 | 准入边界 |
|---|---|---|
| https://arxiv.org/abs/2612.04863 | Wang–Zhu–Song，v1，2026-12-03 | 结论仍允许余数有两个素因子及 r=1 或素数；没有排除全部 r>1，也不是原固定 core 的原权下界 |
| https://arxiv.org/abs/2611.34917 | Pascadi，v1，2026-11-25 | 重开正文 Theorems1.1–1.2、一般分子入口及应用范围；原大分子、异长列和 c/h 依赖必须逐一接回，未新增付清来源 |
| https://arxiv.org/abs/2601.00292 | Dong–Robles–Zeindler，v3，2026-11-20 | 页面注明为替换旧撤回版本的修正版；保留原分子范围，不引用旧版更强声明 |
| https://arxiv.org/abs/2611.09007 | v2，2026-11-21，withdrawn | 原页面仍标撤回并注明已发现缺陷；不作为强哥德巴赫输入 |

这些观察只覆盖实际打开的原页面，不能推出所有未读研究均不存在进展。

## 2. 工具卡 A：频率聚集大筛与局部带符号能量

**原始来源。**

1. H. L. Montgomery、R. C. Vaughan, The large sieve, Mathematika20 (1973),119–134，Theorem1 与 §2 Lemma1；https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf ，DOI10.1112/S0025579300004708。
2. Giovanni Coppola、Maurizio Laporta, A generalization of Gallagher's lemma for exponential sums，arXiv:1411.1739v1，§1 Lemma、§2证明；https://arxiv.org/html/1411.1739v1 。
3. D. Slepian, Prolate Spheroidal Wave Functions, Fourier Analysis, and Uncertainty—V: The Discrete Case (1978)，DOI10.1002/j.1538-7305.1978.tb02104.x；本轮取得原出版摘要，并定位作者1983年评论。只将其用作时间—频率集中机制的提示，不调用未核读的 DPSS 定理。

**确切作者输入。** [1] 对间距 δ 的圆频率、任意 H 个连续整数的对偶平方和，常数可取 H+δ⁻¹。[2] 以 Fourier 变换在目标频带的正下界，把频带均方转为局部加权和的能量；其正文是实线版本。

**本轮自证迁移。** 给原频率
\[
\theta_{c,T}(m)=-N\overline{D_0m}/c+T/(cD_0m),\quad H_0=cD_0M/x,
\]
不再要求扰动后仍有1/c间距。局部点数满足
\[
\mathcal D_H\ll(1+M/c)(1+c/H+c/H_0).
\]
图着色加对偶大筛得到实际端点均方。再保留两端点差的微积分恒等式，完成全部调和频带和 Fejér 非零项；关键能量上角仍1.58。圆上 Parseval 另自证实际带符号短窗接口，不能无声从实线积分跳到离散频率。

**实际再推进及停止。** 原短带端点差矩阵的每项模平方≥2−√2，迹/秩迫使展平后的任意 ℓ² 系数类的平均算子常数≥常数·J/H₀，不能统一再省固定幂。这里“展平”指合并积标签，不是等模系数。实际近频率对满足
\[
c\mid N(m_1-m_2)-dm_1m_2,\quad |d|\ll N/M.
\]
精确排除非对角零整数后，除子计数仍给1.58；下一输入必须保留原方向或带符号局部能量。以上停止不排除原乘积系数类，也不是 Goldbach 反例。

**证据。** [1]–[2] 原文声明与相关证明核读；迁移在 conductor_round34.md 逐式给出，另有独立数学审查和准确有理有限核验。没有 Lean 证据。

## 3. 工具卡 B：非主字符四矩与真实平方删量

**来源。** Anwar Ayyad、Todd Cochrane、Zhiyong Zheng, The congruence x₁x₂≡x₃x₄ (mod p), the equation x₁x₂=x₃x₄, and mean values of character sums, Journal of Number Theory59 (1996),398–413，Theorem2(i)，DOI10.1006/jnth.1996.0105。作者扫描原文：https://www.math.k-state.edu/~cochrane/research/xyuvmodp.pdf 。

**作者声明。** 对任意整数 a、正整数 B，非主乘法字符的归一化四矩
\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\left|\sum_{a<n\le a+B}\chi(n)\right|^4
\ll B^2\log^2p.
\]
本轮核读原文第2页定理及第9页由 cube counting 到四矩的推导；根审另查看这两页。不得把此结论扩大成任意未收费权的同样四矩。

**本轮独立机制。** 原素数平方标签在8K²<p时具有准确四阶配对身份；原 Schwartz h 权通过完整 dyadic Minkowski处理，不截掉远 h。原坏行正删量可用可分离正包络控制，乘法 Parseval 先准确减去主字符。

**迁移。** 对 ℓ∼K 的平方删量，原尺度方差为
\[
\sum_r|\mathcal R_{K,i}(r)-\overline{\mathcal R}_{K,i}|^2
\ll H_i p B_i^2K^{-3}X^\varepsilon.
\]
由此超过 X^{49/200} 的平方尾只标出 O(X^{6/25+ε}) 行，接原 Z 的低模绝对费用为 X^{159/100+ε}。实际尾原子仍带原 μ，平方因子只用于辅助删量标记事件。中段另试 m/h 四矩，非主 Gauss completion 给所需 X^ε 级自足版本；更锐 log² 原文不冒充本稿自证。具体最终范围和停止指数以 route1 主稿为准。

**边界。** 这是共同非退化窗口 ND、固定 τ*、原 canonical matching块、近δ真标签硬来源的局部闭合；保留原 Vν²。原完整来源、其它δ、上游正质量与全部坏尾仍未付。

## 4. 工具卡 C：非可逆记忆链、排序容量与真实接受率

**来源。**

- Fang Chen、László Lovász、Igor Pak, Lifting Markov Chains to Speed up Mixing，STOC1999；https://www.math.ucla.edu/~pak/papers/stoc2.pdf 。
- Jerzy Neyman、Egon S. Pearson，1933年最优检验原论文，§III(a)；https://www.phys.ens.psl.eu/~nadal/Cours/MVA/Doc/Papers/Decision/StatTests/Neyman_Pearson_MostEfficientTests_1933.pdf 。
- W. K. Hastings, Monte Carlo sampling methods using Markov chains and their applications (1970)，§§2.1–2.2；https://www.probability.ca/hastings/hastings.pdf 。
- Tomohiro Nishiyama、Yoshihiko Hasegawa, Upper bound for entropy production in Markov processes，arXiv:2306.15251v2（2023-10-06）；https://arxiv.org/abs/2306.15251 。

**本轮迁移。** 原带标签质量的最优 H步成功值为原标签排序曲线 \(\mathscr L_c(\min(A_c,HB_c))\)，前提是辅助状态按平稳条件律初始化。若初始化密度≤M，准确上界改为 \(\mathscr L_c(\min(A_c,MHB_c))\)。匹配构造逐状态保持真实权，只用原三因子边和投影自环。

给出新的充分接口 \(MH\eta\to0\) 与原失败质量 \(o(Z/\ell^2)\)，不假设 G/Z 的正下界。还构造裸候选重采样加 Hastings 接受率，真实单步成功概率准确为 \(b_c/(2M_{2,c})\)，因此仍需要同 c 的反射素数存活率。

**停止。** 优化一个读取未知 B 的 clock 不会提供 B 的算术下界；不收费的辅助重置会破坏容量门。真实 N=10⁶ 原权纤维可保持静态质量而令熵产生任意大，说明熵产生本身也不供应缺失的秩质量。该例不证明渐近反例或原 χ 活性。

**证据。** 详细来源位置、负面检索、真实核及一般证明在 route2 主稿和 sources.json；根代理重开 lifting、Hastings与熵产生原入口。一般性由正文证明承担，有限证书仅核对辅助稳态与具体原端点。

## 5. 图与电阻接口

P5/P7 的共激活整除式、校正项抵消及原点关联图全部由本轮文内自证，未借图定理创建不存在的素数端点。四元数线进一步核对谱稀疏化和 Schur 补的实际前提；原始论文、适用定义和真实权边界见 route3_round34_sources.json 与 quaternion_round34.md。理论要求的实际随机抽样、原边流、删边预算或电阻控制仍须由算术提供。

## 6. 覆盖与缺口声明

- 正面、替代术语和 correction/erratum/withdrawn 查询均实际执行；未检到修正不等于证明不存在修正。
- 本轮阅读的是列明的入口、定理、相关证明和指定仓库文件。没有读完世界上的 Goldbach 文献，也没有核验整个 OpenAI 数学语料库。
- 所有“已证”均附原变量、权、支集、统一性和来源范围；所有“候选”均保留未付输入。本轮新增完整来源的数值预算收费仍为0。
- 强哥德巴赫的全称结论、充分大阈值及兼容有限覆盖均未由本轮给出。
