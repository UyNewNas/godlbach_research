# R27 一手来源、跨领域迁移与准入记录

日期：2026-12-08，Asia/Shanghai。本文记录本轮实际读取和使用的边界。外部材料的目录条目、主定理声明、编译记录以及本轮有限证书，均不被当成强哥德巴赫猜想的无条件证明。

## 1. 共同准入要求

每个外部工具都要回答：它控制哪个真实对象；是否保持同一偶数 N、原素数标签、Möbius 符号、删点和原权；假设是否已核实；常数、平均区间和参数范围是否够用。发现来源后继续读原定理和所用机制，并检索修订／反例。未找到勘误不等于保证不存在勘误。

本轮用到的简单矩阵、产品测度、Mellin 分离、整点流和有限矩压缩均在对应主稿给出自足推导。外部文献主要用于发现可迁移机制和检验适用范围。没有把现成论文中的强结论直接填入仍缺的原算术估计。

## 2. OpenAI 原始目录刷新与 family007 全文机制

本轮实际读取 [README](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/README.md)、[CONTENTS](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、[history](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/history.md) 和提交记录。HEAD 为 `231fff3d84657fd4e36282e32c099d048bbe6b68`，提交时间 2026-12-05T01:03:54Z，与 R26 相同。README 给出的 736 稿件／376 族是目录规模，不是已验证定理数量。history 最新节为 2026-12-04，不能把这个刷新重复记作新的数学进展。

family007 路径为 `preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/`。根代理通过原始 GitHub 文件实际读取：

| 文件 | Git blob SHA | 实际用途 |
|---|---|---|
| introduction.tex | da38786f2b27248f49985c1e7f3d8a95fd152f81 | 主定理的固定仿射形式、函数界和正斜率量词 |
| quantitative/02-finite-law.tex | d85bcb7d6451c6220474513dedd156c24985a7c0 | 有限独立剩余模型与长起点区间转移的误差／复杂度 |
| quantitative/04-paths-trace.tex | 1ef7bf68dc0afb6c6d3c83bdaa77def99ef11c12 | q:trace、q:word-product、q:mixed-difference |
| quantitative/05-rank-witness.tex | ffdc4eb513e44b77b6c08bb87dd2817fb62d9962 | 整数秩见证、独立素数和最大原子质量的节省 |
| quantitative/06-forest.tex | 2b9dc15f10ff514309ecbd328805d49ee8a98fdb | 森林编码、重复边与 padding 机制 |

机器可读读取记录在 `openai_refresh_round27.json`。原文读取缓存不作为交付论文再分发。

**准入：** 单坐标中心化恒等式、非回溯路径和有限复杂度的研究线索。**未准入：** 用其中心化可除性图的迹矩替代固定 N 的倒数相位矩；用长起点区间平均替代逐 N；用固定正斜率的有界乘法函数相关替代反射素数与原 κ 权。family077、079 的 Fourier/restriction 目录只作发现，没有读取全文，未作定理输入。

## 3. 谱线：覆盖平均、Mellin 分离与解耦

| 一手原文 | 阅读位置／版本 | 本轮迁移及停止边界 |
|---|---|---|
| [Montgomery–Vaughan, The large sieve](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) | Mathematika 20 (1973), Theorem 1、(1.1)–(1.6) | 固定复系数和平移频率区间的框架。新 1/R 来自真实输出支持覆盖；没有假称稀疏基数自动改善所有分离常数。 |
| [Bourgain–Demeter](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p09-p.pdf) | Annals 182 (2015), Theorem 1.1 | 正定第二基本形式不覆盖 xy 的鞍面；不能直接借此删掉 h 的 Cauchy 费用。 |
| [Bennett–Carbery–Tao](https://arxiv.org/pdf/math/0509262) | v1, (1)、(2)、Theorem 1.16 | 原参数中没有已付的统一横截性；相应常数不能省略。 |
| [Guth–Maldague–Oh](https://arxiv.org/html/2403.18431v2) | v2，2025-01-22；Theorems 1.2、1.8，Corollary 1.3，Appendix 5 | 一般曲面的有限重叠解耦确实包括 xy，因此不能否决全部解耦路线；离散推论另要求曲面无线段，原 jh 结构含线族，且原范数映射仍未支付。 |
| [BD 版本记录](https://arxiv.org/abs/1403.5335)、[Tao 作者勘误页](https://www.math.ucla.edu/~tao/preprints/kakeya.html) | v3 修正 Proposition 5.5；作者列明的旧文修正 | 没有把旧双线性文章勘误误贴到 BCT Theorem 1.16。 |

新增的参数一致 Mellin 系数包络、两层固定模式、覆盖平均和有理指数核算，见 `route1/spectral_round27.md`。结论是指定 R23/R24 尾—尾来源的软窗门可付，并允许 κ<1/40 的渐缩过渡。硬窗差、其它历史来源及尾—主项并未因而成立。

## 4. Ratios：布尔谱、信息论与交换对

| 一手原文 | 阅读位置／版本 | 准入情况 |
|---|---|---|
| [Gorodetsky, A Kubilius model for sieve-theoretic sequences](https://arxiv.org/html/2608.14190v1)；[正式刊本](https://link.springer.com/content/pdf/10.1007/s10476-026-00178-w.pdf) | 一般 Theorem 2.3；刊本新增 Remark 5.2 后相关 Corollary 为5.3 | 核对旧正模型的真实参数，不把固定移位推论直接替换成 −N。 |
| [Henriot 正式勘误](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf) | 2014，跨坐标局部条件 | 继续按修正版消费旧输入。 |
| [Benjamini–Kalai–Schramm](https://www.numdam.org/article/PMIHES_1999__90__5_0.pdf) | IHÉS 90 (1999), §§1.5–1.7 | Fourier–Walsh、噪声和影响的机制；原文明确不处理 p 随 n 变化，本轮不齐次且趋零参数的身份重新证明。 |
| [Chatterjee, Stein’s method for concentration inequalities](https://arxiv.org/html/math/0604352v2) | v2，Theorem 1.5、独立重抽例子 | 原源尚无保持中央窗口与反射素数的所需交换对，因此未移植其概率上界。 |

新桥为原真实条件均值的影响预算 I(F)=o(λ)，对偶常数 V∼1/(4λ)。该预算尚未有算术证明。单坐标信息量小、高维秩低、小因子边际接近产品律，都不能自行推出原奇偶相消；主稿给出精确反模型和中央窗口无边障碍。

## 5. 导子：中心 Gram 矩与非回溯算子

| 一手原文 | 实际阅读 | 准入情况 |
|---|---|---|
| [Sodin, Random matrices, non-backtracking walks, and orthogonal polynomials](https://arxiv.org/pdf/math-ph/0703043) | v3，§2.3 Lemma2.7、§3.3 Lemma3.13 | 正交多项式和双正则图机制；不把随机边矩估计当成原相位结果。 |
| [Dumitriu–Zhu](https://arxiv.org/html/2209.12271v4) | v4，2024-12-12；§3 Lemmas3.1–3.3、§4 Theorem4.1 | 确定性 Ihara–Bass 桥在稿内重证；独立、中心化条目假设不能由行列相位随机化取得。 |
| [Sodin 勘误页](https://webspace.maths.qmul.ac.uk/a.sodin/corrections.html) | 本轮实际打开 | 其他文章的问题未被误转移到上述确定性身份。 |

矩阵条目经行列相位随机化后可以三重独立而仍秩1，故该嫁接有精确停止信号。中心十阶 Gram 矩是当前这一族估计的首个未被既有下限否决的候选；它的原算术上界仍未证明。完整真素数子族的基数下限与任意删点族的上界量词已明确区分。

## 6. P5/P7：代数群与有理整点轨道

[Arzhantsev–Flenner–Kaliman–Kutzschebauch–Zaidenberg, Flexible varieties and automorphism groups](https://arxiv.org/pdf/1011.5375)，v2，2012-12-05，Introduction 和 Theorem 0.1。原文在代数闭特征零域上讨论特殊自同构群及无限传递性，不提供原问题的整数分母、素数角色或窄窗计数。本轮只据此转向有理参数；精确条件 v|gcd(A_i,B_j)、分母闸门和三步例均自行证明。

一般有理整点三步可以中央返回，故不能把 R26 的全部整数词停止直接推广。但本轮例子不在原 P5/P7 指数窗；固定大 b1 的两列矩形停止还要求相应固定因子与 N 互素。没有从域上传递性推出原素数供应。

## 7. 四元数：条件积分与正权有限矩求积

[Bayer–Teichmann, The proof of Tchakaloff’s theorem](https://arxiv.org/pdf/math/0502473)，v2，2005-05-04，Corollary 2，第3–4页；作者镜像 [tchakaloff120405.pdf](https://people.math.ethz.ch/~jteichma/tchakaloff120405.pdf)。有限可积特征可以用不超过特征维数个正权节点精确匹配。主稿给出有理消元和逐素数分裂／压缩的可执行构造，没有将存在性替代算法。

[Owen, Orthogonal arrays for computer experiments, integration and visualization](https://www3.stat.sinica.edu.tw/statistica/oldpdf/a2n27.pdf)，Statistica Sinica 2 (1992), §2。本轮沿独立 CRT 坐标明确实施条件积分；不同素数基数不被换成未经证明的等基数数组。

新构造需要已知终端因子或覆盖终端因子的有限素数全集。它们确实绕开某些旧抽样器下界，却没有供应未知原 P/S2 支持和同一 N 的正联合权。三因子模数超出二阶求积精度，证书明确展示这一边界。

## 8. 实时外部完成声明的核查

本轮打开 [GRH 项目的作者说明与验证记录](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)。页面报告多内核和 Comparator 检查；本轮没有重跑这些内核，也未将其作为新取得的 Goldbach 输入。即使使用 GRH，所检查的 Goldbach 谱桥仍需要自己的额外算术条件。

[Goldbach 谱桥主站](https://shoal.club/shoal/goldbach-spectral-bridge) 的任务状态必须继续追到原 issue、PR 及明确命题。[S-4 issue15](https://shoal.club/shoal/goldbach-spectral-bridge/issues/15) 的关闭记录不能代替 S(log N) 的分析证明；相关说明仍标明缺口。[S-5 issue16](https://shoal.club/shoal/goldbach-spectral-bridge/issues/16) 本轮读取时仍开放；新加入的“残量界与 some_s 的双向判据”是等价变形，页面明确解析极限仍开放。没有把“判据完成”“编译通过”或任务标题变成无条件证明。

上述网页是项目一手记录，说明该项目自身的状态；本轮没有据此宣称对所有公开稿件作了穷尽审查。

## 9. 结论的证据等级

本轮区分五种状态：稿内自足恒等式／构造；沿冻结输入的局部解析估计；特定机制的停止或反例；未证明的算术输入；全局结论未闭合。复现脚本和 SHA-256 清单只核有限诊断与文件一致性，不能升级上述任何数学量词。
