# Goldbach Research Round 25

日期：2026-12-08，Asia/Shanghai。

**强哥德巴赫：NOT_PROVED。** 这是续接 Round 24 的研究、局部解析证明、停止定理及交叉审查包。有限证书不证明无限渐近式，不构成 Lean 内核验收。

## 阅读顺序

1. `Goldbach_Round25_20261208.md`：五路线完整报告，核心公式、来源、停止和重开条件。
2. `ledger_round25.json`：机器可读状态；已付新源与未证预算明确分开。
3. `route1/highmoment_audit.md`、`route2/ratios_round25.md`、`route1/spectral_round25.md`、`route3/quaternion_round25.md`、`route3/p7_round25.md`：五路线详细证明。
4. 各 `review_*` 文件：独立交审；包括导子报价优化、Ratios、P5/P7 和四元数。
5. `route1/literature_admission_round25.md`：Lichtman 与 Runbo Li 指定定理的准确准入审查。

`round24/` 是此前交付的原始 R24 包快照；`dependencies/` 收录本轮新增读取的导子旧输入。旧稿内的原绝对路径为历史出处，未改写。并非本包出现的每条旧解析输入都在本轮重新证明。

## 最终有效数字

- 新 E25 同源局部绝对费用：严格小于 `0.00000401 * Q_N`。
- 原保守 `0.00002813` 已被替换，不再重复扣除。
- 同一继承局部账本的剩余待证目标：`0.000191335 * Q_N`。
- 该剩余目标没有被证明；盒外、高阶导子、完整来源及最终逐偶数正性仍开放。

## 复算有限证书

只需 Python 3 标准库。在解压后的本目录运行：

```bash
python3 reproduce_round25.py
```

脚本逐项运行本轮八份有限诊断／独立证书，并核对原稿的交审 hash、导子有理价格及账本状态。输出 `verification_round25.json`。其中 Rayleigh 证书是旧远程路线补充审计，不是本轮 Ratios 主结果，也不否定实际渐近产品律。

允许分别运行各 `.py` 文件。新脚本用 `__file__` 定位，不依赖本次工作区的绝对路径。`round24/` 中旧证书原样保留，未包含在这个一键重跑范围。

## 发布快照核对

`manifest_round25.json` 包含各文件的 SHA256。它是发布时快照，不包含自身。用以下命令核对下载／解压后的原始文件：

```bash
python3 verify_manifest.py
```

重跑证书可能重写诊断输出；比较时应区分原始发布快照与新的复算输出。原主稿的数学陈述与独立审稿 hash 另由复算脚本核对。

## 核验的边界

程序检查有限整数恒等式、源窗包含、严格有理比较、Beta 身份、CRT、Fourier 反演和词递推索引。全整数矩最优分类、任意预定词长、Gamma 极限、PNT／筛法输入、Weil 界及全部渐近结论依赖正文证明与明列输入。不得把 PASS 改写为 Goldbach 已证。
