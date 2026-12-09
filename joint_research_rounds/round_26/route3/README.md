# Round26 · P5/P7 与四元数续推、Ratios 交审

日期：2026-12-08，Asia/Shanghai。所有文件新建于本轮目录，Round25 只读。

## 结果状态

| 文件 | 新增结果 | 当前审查状态 |
|---|---|---|
| p7_round26.md | 真实对数空隙、行列误差修正和高度归纳；同一固定阈值控制全部九流任意有限词，填上 R25 固定 X 下的无界词长缺口 | 独立解析审查通过，见 ../route2/review_p7_round26.md |
| quaternion_round26.md | 精确 Jacobi 奇偶偏差的带权转换；共享 CRT 抽样协方差及正交方差分解；指定采样与原始截断平均的精度界 | 独立审查通过，见 ../route2/review_quaternion_round26.md |
| review_ratios_round26.md | 核验增长 K 的实际源重构、完整标签 TV、停止时刻、小因子 Möbius 符号以及最终阶梯对角化量词 | 通过；原粗糙因子与 κ 的条件协方差仍未证明 |
| review_spectral_source_round26.md | 核验真实频率源、真素数零输出反例、原 Q/F 边界 | 该局部范围通过；完整母估计与四窗费用另由父代理审查 |

P5/P7 的显式足够阈值是：

\[
X>2^{3200/19}\quad(P7),\qquad
X>2^{160000/1333}\quad(P5).
\]

这是一项任意长局部搬运停止定理，不供应原窗素数点的正计数。

四元数新增的精确式是：

\[
\operatorname{Var}\left(\sum_nW_n\,n\left(\frac{1+t^2}{n}\right)\right)
=\sum_{d>1}\prod_{p\mid d}(pU(p)-1)
\left(\sum_{d\mid n}W_n\mu(n)\right)^2.
\]

它保留了完整 Jacobi 和中的精确奇偶信息，揭示控制变量还需要哪些真实带符号除数和；未宣称“小总变差意味着无信息”。

## 复现

三个脚本只使用 Python 标准库：

- p7_round26_certificate.py
- quaternion_round26_certificate.py
- review_ratios_round26_certificate.py

相应 JSON 均记录所验证主稿的 SHA-256。有限精确检查用于代数诊断；任意长度、统一渐近与原源边界依赖正文的解析证明及明确列出的上游输入，不以样本外推。

**强哥德巴赫猜想未证明。** 本轮未改 A/B/C/G19 或 Lean 项目，未推送远程仓库。
