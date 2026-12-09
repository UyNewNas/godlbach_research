# R34 route3 交付与冻结范围

日期：2026-12-09，Asia/Shanghai。状态：**局部结果及独审 PASS；强哥德巴赫 NOT_PROVED。**

## 本轮文件

| 主文件 | 新增内容 | 未付输入 |
|---|---|---|
| `p7_round34.md` | 同点双类型整除排斥；精确参数抵消；指定中心上四类型并图的线图结构及度数≤3 | 原加权跨组覆盖／点对下界；P5 一般大素因子中心尚差 .00020 指数 |
| `quaternion_round34.md` | 候选电阻删除矩阵；原相关的二阶展开；Frobenius 相对谱门的密度限制；已付谱比较的 Schur 传递 | 实际同 N 素性相关、候选与实际质量、原删边谱／割预算 |
| `review_ratios_round34.md` | 独立核对原有限时 Lorenz 容量、辅助初始化费用、原失败量到 ABS 的充分接口 | 真实失败量估计、NEXT32-ABS 及原符号门 |

每份文件附独立运行的 `_certificate.py` 和结果 `_certificate.json`。证书都是标准 Python 整数与 Fraction 运算；P5/P7 阈值使用整数幂，四元数用接地 Laplacian 的有理逆矩阵核查新的电阻及 Schur 公式。有限原素数例不被当作原充分大细窗的存在性样本。

## 复现

从含本目录和冻结 `prior_round33/` 的 R34 包运行：

```bash
python route3/p7_round34_certificate.py
python route3/quaternion_round34_certificate.py
python route3/review_ratios_round34_certificate.py
```

三个脚本均已运行并输出 PASS；均绑定主稿／审稿哈希。旧完整纤维和素性数据按冻结证书哈希复用，没有重复运行大规模枚举。

## 来源准入

`route3_round34_sources.json` 记录三篇实际核读的一手论文、精确版本、所用条件及反向查询：Spielman–Srivastava 的采样改权不准入固定原素性支持；Tropp 的 Chernoff 只用于明确的辅助独立模型；Dörfler–Bullo 的 Schur 接口只传递已经证明的原比较。

反向审查还直接从 Spielman–Srivastava v4 的印刷 Lemma 5 找到 q=1 范围问题；来源卡给出一维两点自足反算。没有把这个全参数辅助式作为输入，也没有据此宣称其大样本主定理失败。Tropp 早期技术报告的修正日期已核作者机构库，使用的是后来的 v7。第三方全文未收入本目录。

## 冻结边界

本目录固定 12 个文件，包括 manifest。两主稿已由根代理独审；本线对 Ratios 的审查绑定其最终 d39a90a5…53b0 版本。总报告的独审另写于 R34 根目录，不修改本目录。

旧 R33 及更早冻结文件、原账本预算、原 12/16 整类型计数、A/B/C/G19、Lean、远程和仪表盘全部保持。没有给未证明的原加权供应扣费。
