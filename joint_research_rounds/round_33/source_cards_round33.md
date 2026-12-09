# Round 33 原始来源、准入与停止记录

2026-12-08，Asia/Shanghai。本文区分外部定理、外部作者声明、本轮有限推导、候选与未读范围。没有对所有相关数学文献作穷尽检索；没有声称复现外部 Lean 工程。

## 1. 动态入口与去重

- **OpenAI/math**：本轮重新读取 README、history；完整取得 CONTENTS 后做机制检索。HEAD 为 231fff3d84657fd4e36282e32c099d048bbe6b68（2026-12-05T01:03:54Z），与 R32 相同；目录自行报告 736 manuscripts / 376 families。最新提交主题为 exotic four-spheres。对 Kloosterman、large sieve、multiplicative character、decoupling 等词的本轮目录查询没有直接命中；perfect-matching entropy 仍是目录候选。没有把目录获取当成全部论文阅读，没有从中新增数学依赖。元数据见 openai_refresh_round33.json。
- **Alpöge–Claude/Rubinstein**：重新打开作者解释和外部验证记录入口。解释页明确区分已在解释稿证明的归约与仍由形式化承担的 A/B/C 等主定理。外部编译/内核记录是他人报告，不是本项目本轮运行。普通 RH、Dirichlet GRH、逐 N 二元素数相关仍分开。
- **Li–Liu/Fu**：重新取得 Fu 仓库 README（blob b89e559cb018e0eadd5ce73e0d320d368019cf9d）。原 R 的反驳、S 的存在性开放及其 norm criterion 不混为一个结论；本轮未导入 S 的缺失算术输入。
- **Pascadi 2611.34917v1**（2026-11-25）：元数据未见新版本；R31 不等长精确应用的停止保留。
- **Dong–Robles–Zeindler 2601.00292v3**（2026-11-20）：元数据仍注明替代撤回旧版。小分子范围不覆盖原 −Nh；不复用已撤 v2。
- **2611.09007v2**（2026-11-21）：arXiv 原始页明确作者撤回并说明发现漏洞。本轮不把题名中的“证明”当数学输入。

外部原始链接：

https://github.com/openai/math
https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean
https://arxiv.org/abs/2611.34917
https://arxiv.org/abs/2601.00292
https://arxiv.org/abs/2611.09007

## 2. 新的直接哥猜候选：1+1.745928

Jianzhao Wang, Taoyu Zhu, Xidan Song，*The (1 + 1.745928) Bound in Goldbach's Problem via a Quadratic Refinement of Chen's Weight*，arXiv:2612.04863v1，2026-12-03。

原始全文：https://arxiv.org/html/2612.04863v1
元数据：https://arxiv.org/abs/2612.04863

本轮核对 Theorem 1.1、§2 的计数定义/Proposition 2.1、§5 的权重定义与证明边界，路线审查另在 Ratios/P7 文档。其陈述仍为每个充分大偶数的 prime + at-most-two-prime-factors，较强相对因子陈述仍允许 r=1 或真素数。它没有在指定 c、完整小因子历史、原中央窗口内同时给一粗素因子与两粗素因子的条件供应。

因此：

1. 数值“1.745928”不是两真素数结论。
2. 允许 r=1 的总下界不自动是严格 semiprime 的下界。
3. 文中全区间计数不能自动转成原 P5/P7/Quaternion 固定角色窗计数。
4. 该稿的数值归一化与当前 \(Q_N\) 预算不同；不对本项目旧预算作替换、累加或扣费。
5. 本轮不声称独立重放该稿的 Lean 或数值附件。外部候选的完整证明认证与当前迁移准入是两回事。

负面查询包括题名/ID + correction / erratum / proof。本轮未检出改变该陈述的作者勘误；不把这个检索结果写成已获得普遍认可或全文无误。

## 3. 导子工具卡 C33-LS：确定大筛进入实际短频带

- **来源**：H. L. Montgomery, R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134，DOI 10.1112/S0025579300004708。作者存档 https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf 。
- **正文定位**：Theorem 1；§2 Lemma 1 的有限矩阵对偶性和主证明。
- **原内容**：相隔至少 \(\delta\) 的圆上点对 H 项三角多项式给平方和常数 \(H+\delta^{-1}\)；任意复系数。
- **本轮映射**：固定 c 且 \((N,c)=1\)，原不同乘积残基 z 的频率 \(-N\bar z/c\) 彼此至少 \(1/c\)。真素数不交窗的整数积表示唯一，碰撞重数 \(D_c\le1+3A_0B_0/c\)。
- **所得**：在 h 独立的方向模型内，
  \[
  \sum_{h\in I_H}|S_{c,h}|^2
  \le (H+c)D_c\|\alpha_c\|^2\|\beta_c\|^2.
  \]
- **费用**：关键 \(H_0=A_0B_0c/x\) 的最坏角总指数1.065，未达1；带原未付重组再加 \(\omega\)。
- **准入**：有限 Fourier 方向固定后，原界可以合法迁移；对全真实 h 端点权仍需独立桥；这个现成界不能闭合原目标。
- **证据**：原始正文核对；本轮一般推导与精确 finite Parseval 核验。公共分母 c 的本轮特殊情形另由按 c 周期切分直接自证，无需把外部大筛作为未展开的证明依赖；外部大筛的一般版本未重新形式化。

## 4. 导子工具卡 C33-DEC：概率解耦的精确边界

- **来源**：V. H. de la Peña, S. J. Montgomery-Smith，*Decoupling Inequalities for the Tail Probabilities of Multivariate U-statistics*，Ann. Probab.23 (1995),806–816；作者存档 https://stephenmontgomerysmith.github.io/preprints/decouple_multivariate.pdf ，arXiv:math/9309211。
- **正文定位**：Theorem1 的独立样本与独立副本条件；条件独立/随机符号构造。
- **可用机制**：随机 U-statistics 的尾概率可由独立副本的解耦和控制。
- **尝试迁移**：原 CRT 张量核 \(K_p\otimes K_r\) 经条件均值投影拆为四项。
- **实际新证明**：投影分解和原整数窗重复度控制，令三个非完整导子扇区最高付费 \(x^{.815+\omega+o(1)}\)；非单位 h 与 p/r 整除 N 的分支另以谐波计数付费 \(x^{.93+\omega+o(1)}\)。这些是本稿自证，不是文献直接声称。
- **不能迁移部分**：原同一个整数的 CRT 两坐标不由该定理变独立；原方向双非主投影保留 \(1-o(1)\) 范数。抽象均匀边际反模型说明中心化也不够。
- **准入**：有限条件均值分解准入并已经写出；外部概率尾界到原固定算术对象的迁移暂缓。
- **修正检索**：检到同作者另一篇 moment-generating-function 文章的 correction，不能误归到本篇。

## 5. 旧倒数能量去重

Bourgain–Garaev，*Kloosterman sums in residue rings*，Acta Arith.164 (2014),43–64，DOI10.4064/aa164-1-4，原文 https://www.impan.pl/shop/en/publication/transaction/download/product/83636 。

本轮核对 Theorems1–3。随长度和模数变化的非对角项仍在；与 R26/R29 的倒数能量停止同一机制，本轮不重复登记局部“进展”。也不把素模数结果改写为任意 pr 模数结果。

## 6. 三条并行路线的来源卡

本文件给根线工具与全局刷新。谱线、Ratios、P5/P7/Quaternion 的精确来源、正文定位、迁移范围和勘误查询另见对应 route1/、route2/、route3/ 的 sources 文件及独立审查；总报告只引用已经在根线实际打开核对的外部页面。所有本轮新数学主张最终绑定正文哈希。

## 7. 全局停止规则

- 出现与原同一 N 的 prime-pair 正性等价而无新独立输入的重述，停止该接法。
- 平均 N / h / 模数、有限实验、候选数、无符号上界，不替代原逐 N 有符号主项控制。
- 源对象、原权、原窗口、量词或误差费不匹配时，保留为候选；不静默放宽。
- 上界大于目标只表示这个上界不够，不能说实际和必然大。
- 一条路线的停止不否定其它机制或强哥德巴赫本身；本轮所有全局终点仍为 NOT_PROVED。

