# R35 谱线交付

日期：2026-12-09，Asia/Shanghai。强哥德巴赫仍未证明。

本轮接续联合 R34 的原坏尾输出门。全部无条件结论保留 canonical matching、共同非退化窗口 ND、固定时间、原 F/Q/Z、原 ν 权、真实 Λ/μ 标签及近 δ 真素数硬窗范围。

## 实际新增

对真 d 标签、素数平方 ℓ 标签分别使用含模 p 绕回的八次矩，对完整 Schwartz h 权用四次矩，得到原极大平方异常行数

\[
|\mathcal B_{>X^\beta}(p)|\ll_\epsilon X^{13/20-2\beta+\epsilon}.
\]

因此，同一原硬配对可付扇区的平方截断从 R34 的 \(X^{49/200}\) 降到 \(X^{41/200}\)，总价格仍为 \(V_\nu^2X^{159/100+\epsilon}<V_\nu^2X^{8/5}\)。新的可付集合包含前轮集合；其余较小平方异常仍开放。

另记录 Szabó 非主字符十二次矩的精确适配：若独立供应其 Dirichlet GRH 前提，截断可降至 \(X^{3/50}\)。它单列为供应依赖，不计本轮自足无条件账。

检查了有限群多线性范数方法、最新高矩原文，以及 Shoal S-3 单平均归约。Shoal 保留 FamilyGRH 与密度一量词；不能充当本文固定偶数的有符号硬窗估计。原四硬窗零对角给出一个明确正性障碍，阻止免费套正 Gram 的混合块支配。

## 文件与复核

- spectral_round35.md：完整一般证明、量词、阈值、条件迁移与停止信号。
- spectral_round35_certificate.py：纯 Python 标准库有限精确检验。
- spectral_round35_certificate.json：20 个八次矩、12 个方差/Hölder、36 个同 Z 低模和 1 个硬窗正性诊断。
- sources_round35.json：原始来源、版本、实读范围、正反检索与准入。
- review_conductor_round35.md：独立审查根导子原共同坐标层，绑定被审稿 SHA256。

运行命令：

    python joint_research_rounds/round_35/route1/spectral_round35_certificate.py

脚本以自身目录寻找主稿，不要求固定工作目录。有限检查只验证列明的有限恒等式和不等式；渐近结论依据主稿的一般证明，未运行 Lean。

## 保留缺口

全部较小平方坏输出、历史完整 SOURCE、原 ν 权供应、其它 δ、完整素数幂硬源、上游 F² 总账以及逐偶数素数对正性保持开放。本轮没有把局部幂余量登记成强哥德巴赫闭合。

