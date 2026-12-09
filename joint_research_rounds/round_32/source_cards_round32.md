# R32 来源准入卡与检索边界

日期：2026-12-08，Asia/Shanghai。使用 goldbach-research-search 技能的正文及 SOURCES、ADMISSION、SEARCH、OUTPUT 指南；实际联网检索使用 system1。以下区分全文中的定理核读、版本状态核查、目录筛选和仅候选检索。没有声称覆盖所有学科或阅读整个文献库。

## 1. 本轮导子线实际接入的机制

| 来源 | 实际核读与版本 | 原对象映射 | 准入结论及未供应内容 |
|---|---|---|---|
| Drineas–Kannan，FOCS 2001 原稿 | 作者论文在 Princeton 课程镜像的全文 §§2–3，Lemmas 1–4、7 | 原 K=Σu_jv_j 的重标定采样；独立样本和均匀无放回分别计算 | 抽样恒等式在本稿重新证明；不提供算术相位均值小 |
| Drineas–Kannan–Mahoney，SIAM J. Comput. 36 (2006), 132–157，DOI 10.1137/S0097539704442684 | 26页出版论文副本，Lemma 4 及 §§4.3–4.4，原始出版记录 | Frobenius 方差、按列行乘积范数的重要性分布 | 本轮得到准确 φ(c)−1；没有把低 Frobenius 误差自动当作同等算子误差 |
| Tropp，User-Friendly Tail Bounds for Sums of Random Matrices | arXiv:1004.4389v7，2011-06-15，全文 Theorem 5.1、Corollary 5.2、§5.1；出版 DOI 10.1007/s10208-011-9099-z | PSD 单次样本 c v_j* v_j，范数b、均值I | 允许原 V 的输入范数嵌入；不允许直接推 UDV 的同精度 |
| Batson–Spielman–Srivastava，Twice-Ramanujan Sparsifiers | SIAM Review 56 (2014), 315–334 作者 PDF，Theorem 1.2、§3 Theorem 3.1 及一般PSD归约；另核 arXiv:0808.0163v3 | 块PSD Σz_jz_j*；复实化并用复结构共轭平均 | 有非负稀疏保真权；不保证短频率支撑或有符号小均值。复值迁移在本稿给出证明 |

原始全文/记录：

1. https://www.cs.princeton.edu/courses/archive/spr04/cos598B/bib/DrineasK-montecarlo.pdf
2. https://perso.ens-lyon.fr/loris.marchal/docs-data-aware/papers/paper9.pdf
3. https://doi.org/10.1137/S0097539704442684
4. https://arxiv.org/pdf/1004.4389
5. https://doi.org/10.1007/s10208-011-9099-z
6. https://cs-www.cs.yale.edu/homes/spielman/PAPERS/sirev56-2_315.pdf
7. https://epubs.siam.org/doi/10.1137/130949117

反向检索分别使用上述三组准确标题及 erratum/correction。检索出现 Tropp 2010 早期报告的“Corrected 29 April 2010”标记、另一篇矩阵鞅文章的修正及参考文献中 Ruskai 的勘误；没有把它们误判成所用2011v7 Chernoff定理的反例。未检得改变所用DKM或BSS机制的独立正式勘误，不将未检得视为不存在。

访问失败记录：Caltech 记录页可读，其下载链接在本轮部分尝试失败，随后用 arXiv v7 正文完成核读；BSS 作者 PDF 的无片段链接曾失败，经已检得的页片段/原PDF取得正文。不根据失败页面推断内容。

## 2. 谱线平方尾的新增定理核查

Nunes arXiv:1602.00311v1 与 arXiv:1605.03347v1 是不同论文，不混用其指数、定理编号。根代理核读前者 Theorems1.1–1.3；谱代理核读后者 Theorem1.1、Lemma1.3、式(19)。Mangerel 2021 的正式出版社全文 Theorem1.1 及平方除数展开也已核读。

- https://arxiv.org/pdf/1602.00311
- https://arxiv.org/pdf/1605.03347
- https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/squarefree-integers-in-arithmetic-progressions-to-smooth-moduli/775AB0CC7F91196125280810A63F0FD1

直接单剩余类渐近不在当前 p=M_i^(13/10) 的范围。Mangerel 的光滑模数条件也不由当前大素数p满足。Nunes 的固定h盒上界按原尺度结算仍不足；根补稿进一步保留h平均，用普通乘法能量得到明确幂次停止。没有把这些外部定理登记成已付 (32.SQTAIL)。

其他候选搜索包括平方自由 Bohr 集、短区间模双曲线、平方筛、行列式方法、短复合模字符和双线性 Kloosterman 界。部分只读到摘要或检索片段：不准入任何算术结论。平方尾主结果依靠本轮主稿的逐项证明及普通PNT/平方自由全行平均。

## 3. Ratios、P5/P7 与四元数的来源

完整逐条卡见 route2/ratios_round32_sources.json 和 route3/route3_round32_sources.json；根代理重新打开并定位了以下关键原文：

| 来源 | 读取的核心位置 | 本轮用途 |
|---|---|---|
| Tao，254A Notes 1 (2014-11-23) | Theorem15 第二Mertens定理，随动下端修正记录 | 原裸半素数候选主项；错误的 O(1/log x) 下端记号不使用，正文重算 O(1/log y) |
| Tao，254A Notes 2 (2014-12-09) | Exercise40 的普通PNT计数式及误差 | 统一于所有普通区间参数≥常数N^(1/6)，不供应增长模数或二素数相关 |
| Matomäki–Zuniga Alterman，Weighted sieves with switching (2025)，arXiv:2405.19063v3 | §2粗度范围/level定义，§3 Assumption3.1及Theorem3.2 | 准入检查；原与switched分布假设、原c范围和恰二粗因子目标仍未接通 |
| Holroyd–Soo，EJP18 (2013), paper74 | 插入/删除定义，Theorems1.1–1.5、Example2.3 | Palm/插入容忍度并非自动事实；固定乘积、固定反射素数支持没有所需已证输入 |
| Agrawal–Kayal–Saxena，PRIMES is in P (2004)及正式2019勘误 | 原Theorems4.1、5.1；勘误两页的Lemma4.3修复 | 检验已提取的固定数目候选；不推候选存在、不推整数分解 |
| Green–Tao，Linear equations in primes | arXiv math/0606088v2 Definition1.5、Examples1、Lemma1.6；出版记录 | 仿射相关二式不准入有限复杂度；不沿用旧稿的历史条件状态 |
| Maynard，Dense clusters of primes in subsets | 出版页1518–1519 Hypothesis1、Theorem3.1及说明 | 多素数数量不强迫指定配对。原系数/细窗准入也未认证 |

主要链接：

- https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/
- https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/
- https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C
- https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/2621/2621-14469-1-PB.pdf
- https://annals.math.princeton.edu/2004/160-2/p12
- https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n1-p06-s.pdf
- https://arxiv.org/pdf/math/0606088
- https://compositio.nl/Content/prize2018_maynard.pdf

## 4. 动态来源刷新及负面结果

OpenAI/math 的 README、CONTENTS、history 完整文本及 HEAD 本轮实际刷新。观察到 HEAD 为231fff3d84657fd4e36282e32c099d048bbe6b68，提交时间2026-12-05T01:03:54Z，与R31相同；最新提交关于 exotic four-spheres。目录自述736份稿件、376个主题族；本轮取得652637字符目录并按机制检索，不表示读过736份正文。

Family113 的匹配熵仅筛为候选，未核读完整正文、未准入；Family077 的连续限制理论缺原离散算术接口；Family238 的随机/打乱机制已在旧轮筛查，本轮没有从其目录获得新的实际分布结论。原仓库明确把稿件作为验证程度不一的研究材料，不将目录存在或 Lean 文件存在当成其目标定理已证。

另刷新：

- Pascadi arXiv:2611.34917v1（2026-11-25）版本状态，与上一轮读取一致。
- Dong–Robles–Zeindler arXiv:2601.00292v3（2026-11-20），旧v2撤回及当前小分子范围的边界保持；无新原源价格。
- https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ 的状态/范围说明。
- https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean 的README状态与S接口；没有重跑其外部内核、没有把开放的S接口改记为已证。

这些状态只用于避免重复导入或误读突破，不是本轮局部推导的证明前提。

## 5. 新搜索实际改变了什么

跨领域嫁接带来了三种可审查的实际产物：原完成矩阵的采样方差与复PSD稀疏化费用；原core坏质量的正则化熵充分门；匹配谱包络的准确杠杆概率及稀疏坏行诊断。另有算法素性检验与有限复杂度/配对数量的具体准入检查。

没有任何来源被用来免除同N、原真素数标签、原权、原投影或逐偶数量词。有限实验与外部软件结果不会自动升级成全局证明。

