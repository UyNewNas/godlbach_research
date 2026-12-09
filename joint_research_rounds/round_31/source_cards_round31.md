# R31 原始来源、迁移机制与准入

日期：2026-12-08，Asia/Shanghai。所有结论按实际读取范围分级。这里的“局部准入”只表示有可检验的独立中间命题，不表示强哥德巴赫已证。

## 1. Pascadi：跨 level 大筛与不等长 Kloosterman 分式

- 来源：Alexandru Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917v1，2026-11-25，https://arxiv.org/pdf/2611.34917 。
- 核读范围：Theorem 4.1 的相位权和同余集中条件；Theorem 4.7、(4.11)–(4.12) 及相关证明中的互易、共同因子拆分、放大长度优化。
- 外部机制：异常谱的大筛允许特定方式依赖 level 的系数；不等长分式估计保留共同分子大小与自由放大参数。
- 本轮迁移：原裸中心矩的每条非零闭路系数为正。固定真实外参数、共同完整矩形和不同 level 集后，准确证明质量等于“闭路数 × level 数”，从而 R30 的逐闭路除子界可以归一化。复权与稀疏逐模删点的费用另外保留。
- 继续测试：对原子 \(\vartheta=-N,h=1\)、长度指数 .58 与 .55，直接应用的最优放大指数为 \(159/1600\)，总指数 \(701/640>1\)。
- 准入：正聚合为稿内局部证明；直接应用有精确停止。尚未把首加性 Fourier 系数改写成外部定理的谱能量，没有十阶矩结论。
- 证据边界：未在本项目重证整篇谱论结果；没有 Lean 内核证书。

## 2. Pascadi：非交换表示与短 Kloosterman 矩阵

- 来源：*Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA 36 (2026), 1174–1243；https://doi.org/10.1007/s00039-026-00746-0 ；https://arxiv.org/abs/2511.08445 ，v2，2026-06-21 修订。
- 核读范围：Theorem 1.2、Example 1.3、§2.2–2.3、Proposition 5.1/5.5、Theorem 7.1 及相关证明。
- 外部机制：以有限群表示的非交换特征放大，归结为有限群中的字计数；短区间和模数因子结构不可删除。
- 本轮迁移：独立证明 \(\mathcal H_\nu=c^{-1/2}J\mathcal S_\nu F^*\)，精确保留原逆积核。再证明单点 Fourier 平坦性使任意原方向无法免费压缩到短频率窗。
- 第二次尝试：把全部频率分块，保留 \(c^{-1/2}\sqrt{R_AR_B}\) 拼接费用；现成平衡半素数短块界在这种绝对值拼接下无收益。
- 准入：矩阵恒等式、泄漏下界和分块不等式为稿内局部证明；外部短块定理尚未供应原真实方向或原中心矩。
- 反向核查：已查准确题名与 correction/erratum/revision。搜索到非原作者的评论只作检索线索，未当作定理证据；正式期刊和作者 arXiv 版本为采用来源。未检得的内容不作“不存在勘误”的证明。

## 3. 数值线性代数与插值：谱低模的具体正向接法

- 来源：Jakovčević Stor–Slapničar–Barlow, *Forward stable eigenvalue decomposition of rank-one modifications of diagonal matrices*, https://arxiv.org/pdf/1405.7537v2 ；NIST DLMF §3.3，https://dlmf.nist.gov/3.3 。
- 核读：秩一修改的 secular equation 与特征向量；Lagrange 插值节点、余项条件和官方更新记录。
- 本轮迁移：对原 \(D_F-vv^*/(p-1)\) 先辨认活跃行数；仅全行活跃才取零低模。对明确的全 Poisson 原子中心化包络，固定阶时间插值产生非负可分离主控，控制逆平方根低模。
- 实际附加条件：完整分离自由变量块、固定光滑窗口的一致非退化、定义包络前完整非零模频率。Poisson 反演与真实素数／平方自由标签给总正质量下界。
- 准入：这些具体条件下为局部证明；历史原包络同一性与上游正质量费用保持开放。详细来源卡在 route1。

## 4. 电网络、最优运输与真实奇偶交换

- 任务对象：保留同 N、真实反射素数、平方自由和完整小素因子模式的三位交换图。
- 实际机制：核心因子分块给可逆核；图 Laplacian 的 Poisson 方程给最小二次 witness 费用；图距离运输给允许边条件下的下界。
- 本轮证明与费用细节、原权边界和一手文献记录：见 route2/ratios_round31.md 及其来源卡。
- 准入边界：图连通、分量零和、割容量和原可观测量的变化必须真实证明。用有限均匀诊断权得到的数值不替换原对数／cutoff 权。

## 5. 光滑数：精确说明新中心类的密度

- 来源：Ofir Gorodetsky, *Smooth numbers and the Dickman ρ function*, arXiv:2211.08973v6，https://arxiv.org/pdf/2211.08973 ；Journal d’Analyse Mathématique 151 (2023), 139–169，DOI 10.1007/s11854-023-0328-6。
- 核读：定义、(1.1)–(1.2)、Theorem 1.2(1) 的无条件范围。只消费固定幂尺度的渐近，不消费需要 RH 的小 y 结果。
- 本轮迁移：先在稿内分类 \(G_H=N/\operatorname{lcm}_{d\mid N,d\le H}d\)。对含 \(P>H\) 的偶数中心，用移动阈值夹逼得到自然密度 \(-\log\nu\)。
- 准入：中心密度陈述；不供应每个中心，更不供应原起点权、目标素因子或真实返回。平方缺口扩展的全称分类另有稿内证明。

## 6. 代数统计：结构零与环流

- 来源：Seth Sullivant, *Toric fiber products*, Journal of Algebra 316 (2007), 560–577，DOI 10.1016/j.jalgebra.2006.10.004，https://arxiv.org/pdf/math/0602052 。
- 核读：Definition 1.1、Theorems 2.8–2.9、Corollary 2.10 及 Example 2.13 的分级限制。
- 本轮迁移：保持原禁止边的整数环分解有自足证明；跨标签只允许真实素因子重排，固定物理端点纤维。
- 准入边界：完整表的四环移动不能直接替代原删边图；理想生成或纤维连通不推出存在原算术非零纤维。三个有限真角色四环检验了相关号而非渐近供应。

## 7. 动态目录与被筛掉的候选

已刷新 openai/math 的 README、完整 CONTENTS.md、history.md，观测头为
`231fff3d84657fd4e36282e32c099d048bbe6b68`。读取和机制检索范围保存在 openai_refresh_round31.json。没有声称逐篇核读目录内全部稿件。

| 候选 | 实际读取级别 | 未接入的精确理由 |
|---|---|---|
| OpenAI family 089：平面图／有界树宽的 L1 嵌入 | 目录级 | 实际反射素数图尚无平面或一致树宽证明 |
| family 077：连续曲面 Fourier restriction | 目录级 | 没有到原有限逆积矩阵和真实权的迁移定理 |
| family 238：坐标 sweep | 继承 R28 已读机制 | 新一轮没有消除原方向正则性义务 |
| Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184v1 | 核读 §2 定理声明，未作全文证明审计 | 原 level 是复合模数，且原闭路混合相位不同；不能直接套素域倒数能量定理 |

Bourgain–Garaev 的官方 arXiv：https://arxiv.org/pdf/1211.4184 。MathNet PDF 的一个链接本轮重定向到首页，随后用 arXiv 读到了真实原文；没有把重定向首页登记为全文。

Rubinstein 的 RH/Dirichlet GRH 状态页与 Shoal #16 亦已刷新：

- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- https://shoal.club/shoal/goldbach-spectral-bridge/issues/16

前者的外部核验说明没有在本轮重新执行；后者仍标 OPEN，新增逆向／等价判据没有提供其未证解析极限。这里没有新增 RH、GRH、ABC 或 Mordell 的项目内核验收，也没有以任何一个名称代替强哥猜中的二素数相关。

**本轮新输入的最终级别：若干自足局部证明、可核查的源接口和明确停止；没有完整无条件强哥德巴赫证明。**
