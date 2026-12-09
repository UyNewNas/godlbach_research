# Goldbach Round 27

日期：2026-12-08，Asia/Shanghai。全局状态：**NOT_PROVED**。

## 阅读顺序

1. `Goldbach_Round27_20261208.md`：中文完整结果、主要证明、跨领域迁移、停止信号和预算。
2. `ledger_round27.json`：29个本轮进度节点及对冻结历史的链接，明确已证局部结果和未证明输入。
3. 五份主稿：`route1/spectral_round27.md`、`route2/ratios_round27.md`、`conductor_round27.md`、`route3/p7_round27.md`、`route3/quaternion_round27.md`。
4. `review_root_round27.md` 与各分支独审：最终版本、证明范围和修正记录。
5. `source_cards_round27.md`、`openai_refresh_round27.json`：一手全文阅读、版本和准入边界。

`prior_round26/` 是完整169文件的冻结副本，含全部此前交付依赖。`dependencies/` 补齐本轮直接重读的 R23 Ratios 稿和独审。旧稿绝对路径是原始来源记录；解压后的对应依赖以冻结目录为准。

## 复现

需要 Python 3.10 或以上及 `sympy`。本轮实际使用 SymPy 1.14.0；另外六个有限诊断脚本仅用标准库。本轮没有重新运行历史轮次的全部脚本，它们已冻结且逐字核对。

在解压后的 Round27 目录执行：

```bash
python verify_manifest.py
python reproduce_round27.py
```

若需保存本次运行结果：

```bash
python reproduce_round27.py --output /tmp/round27_reproduced.json
```

复现器将完整目录复制到临时目录，然后并行运行七份本轮有限证书，核对最终主稿和独审哈希，要求生成的证书与交付证书逐字相同，并检查169个历史文件未改动。`verification_round27.json` 是本轮实际隔离复现的记录，七份全部 PASS。

有限检查包括：母平均覆盖与层指数、Mellin 相位单位、偏置谱和独立 Poisson 方程、矩阵与非回溯身份、有理整点三步返回、条件积分及正权 CRT 求积。它们不认证无限渐近量词、历史来源等式、未证算术输入或强哥德巴赫；没有 Lean 内核运行。

## 最终状态不得混淆

- 固定四软窗的指定尾—尾门为 **127/80**，已低于8/5；R26的13/8是旧界。
- 渐缩软过渡最终费用为 **θ^(-5/2-ε)**，κ<1/40；θ^-16与κ<1/256是本轮已增强的中间界。
- 硬窗、历史完整来源、尾—主项等仍未闭合。
- Ratios 新桥的真实算术输入 **I(F_N)=o(λ_N)** 尚未证明。
- 导子第十中心 Gram 矩上界仍为候选；**本轮新增已付导子源0**，剩余 **0.000191335** 仍是继承局部待证目标。
- 三步有理返回确实存在，但**不在原P5/P7指数窗**。
- 正权 CRT 求积在给定有限素数覆盖的原 P/S2 支持上精确，**不供应未知原联合正性**。
- `manifest_round27.json` 检查全部文件字节，清单自身除外；哈希通过不是数学证明。
