# R26 检索、版本和实际准入记录

日期：2026-12-08，Asia/Shanghai。使用 goldbach-research-search 工作流。本文区分检索线索、一般机制、确切准入输入和仍不匹配的定理；没有把目录、摘要或第三方评论当作数学证明。

## 1. OpenAI 原始语料刷新

实际重新读取 openai/math 的 README.md、CONTENTS.md、history.md，并查询 main 的提交。HEAD 为 `231fff3d84657fd4e36282e32c099d048bbe6b68`，提交时间 2026-12-05 01:03:54 UTC，与 R25 相同。最新合并内容是 exotic four-spheres 的六份稿件及伴随形式化。

原始入口：https://github.com/openai/math 。README 明示稿件和证明产物处于不同验证阶段。目录的 affine、Fourier restriction、local smoothing、expander 等机制关键词继续作为线索；本轮未据此导入任何没有全文与量词核对的新结果。逐文件 blob SHA 和读取长度见 openai_refresh_round26.json。

刷新不是新的数学成绩。没有因为出现形式化目录或库文件就宣布原 Goldbach 目标已编译。

## 2. 本轮实际跨领域移植

| 领域与原始来源 | 实际阅读位置 | 本轮使用 | 准入边界 |
|---|---|---|---|
| 概率近似：Le Cam (1960) | 原刊 PDF Theorem 1 与逐坐标差的证明 | Bernoulli/Poisson 全标签耦合；本稿另自证所需 TV 界 | 只比较整个小因子向量；没有自动加入粗糙 Möbius 符号 |
| Chen–Stein：Arratia–Goldstein–Gordon (1989) | 作者 PDF §2、Theorems 1–3、b3 | 明确条件漂移应如何付费；给出正产品律不足的精确反模型 | 没有宣称真实序列的 b3 已小 |
| 算子范数与凸性：Guth–Maynard | 2405.20552v2 §4 Lemma 4.2 | 对原倒数相位矩阵减去确定迹主项，导出真实六圈目标 | 后续 Dirichlet 核的算术估计不随一般矩阵引理迁移 |
| 非交换调和分析：Pascadi | 2511.08445v2 Thm 7.1、第六矩备注 | 检查 SL2 放大与区间支持、模数分解 | Kloosterman 和与原单倒数相位不同；完成变换的支撑/范数仍须付费 |
| 交换图动力系统、ping-pong / 不变区域 | Koberda 原文检索、Belk–Bleak–Matucci 1602.08635 | 真实对数空隙、行列规范修正、正锥、Lyapunov 高度 | 任意词长证明在稿内完成；不依赖外部抽象群忠实性定理 |
| 方差分解与实验设计：Owen (1992/2002) | 原刊与作者稿的 ANOVA、有效维数部分 | 构造实际 CRT 乘积空间的正交分解、识别控制变量系数 | 没有把同基数 scrambled-net 定理套到异素数 CRT 空间 |
| 有限域 incidence / Fourier 乘子 | 谱路线稿所列原始文献与原母能量输入 | 对同一行网格及真实调制的准入检查 | 同一行 incidence 不能代替四列跨纤维母能量 |

原文链接：

- Le Cam：https://msp.org/pjm/1960/10-4/pjm-v10-n4-p11-p.pdf
- Arratia–Goldstein–Gordon：https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/AGG-1.pdf
- Guth–Maynard：https://arxiv.org/html/2405.20552v2
- Pascadi 非交换放大：https://arxiv.org/html/2511.08445v2
- Belk–Bleak–Matucci：https://arxiv.org/abs/1602.08635
- Owen (1992)：https://www3.stat.sinica.edu.tw/statistica/oldpdf/a2n27.pdf
- Owen (2002)：https://artowen.su.domains/reports/necessity.pdf

## 3. 大分子 Kloosterman 分数的版本与负面检索

### Bettin–Chandee

原文 https://arxiv.org/html/1502.00769v1 ，Theorem 1 与 Remark 1；出版于 Advances in Mathematics 328 (2018)。本轮核对 θ 的真实含义、h 的 ℓ2 范数与平滑端点，不把 N 从分子中删除。准确原参数代入见 conductor_round26.md §5.2。

### Dong–Robles–Zeindler

元数据 https://arxiv.org/abs/2601.00292 与全文 https://arxiv.org/html/2601.00292v3 均实际读取。检索包含 withdrawal / correction / erratum。v2 曾撤回，v3 于 2026-11-20 以修正后的新证明替换。本轮仅核读 v3 的 Theorem 1.1、Corollary 1.1 和 §6.3，未援引撤回版本。实际大分子 Nh 不满足所读新界的分子范围。

### Pascadi 的 2026-11 稿

https://arxiv.org/html/2611.34917v1 ，2026-11-25。除 Theorems 1.1–1.2 的简洁范围外，继续核读 §4 的 (4.11)、Corollaries 4.8–4.9。一般 θ 确实被处理；当前问题是其大分子项在原关键频带上不足，不是误称论文只允许固定分子。

### Ratios 固定 K 与增长 K

https://arxiv.org/html/2610.20242v2 ，Lü–Wang–Wu，2026-11-19 版。Ratios 分支实际核读 §2.3 与 Propositions 4.2/4.6，发现其 K 的量词是先固定再令规模增长，不能直接作为 R26 的 K_N≈θ log C_N 一致输入。未审定该稿全证明，未加入依赖链。

## 4. Goldbach / RH / Dirichlet GRH 最新一手范围刷新

本轮从检索入口继续打开了一手记录，避免沿用已经过时的普遍背景表述：

1. Lean FRO / Mathlib 联合声明，2026-11-21：https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ 。该声明记录 RH 陈述匹配与独立内核验证。
2. Andrew Sutherland 的 MIT 核验记录：https://math.mit.edu/~drew/grh/ ，页面记为 2026-11-27 更新。其范围明确列出五条定理，包括全部 Dirichlet 字符的相应零点陈述；不是一般 automorphic GRH。
3. Li–Liu 作者所在机构页面：https://mrc.sdu.edu.cn/english/info/1018/1514.htm ，2026-11-13。其列明 Dirichlet GRH 外还需附加谱假设，目标为充分大偶数及 Hardy–Littlewood 型渐近。

前两项是外部已公布的验证记录，本轮没有重新执行其大规模内核任务；没有把“本轮未重验”表述为“原记录不存在”。第三项所需的附加谱条件也不能从前两项自动得到。

本轮新的解析局部结论不调用 RH/GRH；原项目中未闭合的带符号算术输入、源还原与逐偶数正性没有被这些网页代替。远程 A/B/C 形式化项目与 G19 保持原状，没有用外部声明批量改变节点状态。

## 5. 检索边界

检索词包含方法词、核与权、移动参数/固定参数、correction/withdrawal，以及不局限数论的 Poisson coupling、martingale、ANOVA、control variates、ping-pong、invariant cone、matrix trace deficit 和 incidence。每一项的最终准入以路线稿中的实际假设匹配为准。

本记录不声称穷尽全部跨领域方法。重复搜索只有在带来新的原源估计、合法变换或明确反例时才记为推进；相同标题、目录命中和重复阅读不累计为证明进展。
