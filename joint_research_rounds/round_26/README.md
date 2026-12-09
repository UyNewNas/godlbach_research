# Goldbach Round 26

日期：2026-12-08，Asia/Shanghai。全局状态：**NOT_PROVED**。

## 阅读顺序

1. `Goldbach_Round26_20261208.md`：完整中文结果、证明要点、停止信号和剩余目标。
2. `ledger_round26.json`：区分稿内局部结果、继承条件接口、方法停止与未证目标。
3. 各路线正文及独立审查：`conductor_round26.md`、`route1/`、`route2/`、`route3/`。
4. `review_root_round26.md`：最终版本、审查范围、修正记录和预算核对。
5. `source_cards_round26.md`：原始文献、版本、跨领域迁移和准入边界。

`prior_round25/` 是冻结的完整 126 文件副本，含更早输入。`dependencies/` 补齐本轮直接使用的谱线母式。旧稿中的绝对路径是来源记录；包内对应副本以根目录 README 和冻结目录为准。

## 复现

需要 Python 3.10 或以上，以及谱数值诊断使用的 `numpy`、`mpmath`。其他七份脚本只用标准库。

在解压后的 Round 26 目录执行：

```bash
python verify_manifest.py
python reproduce_round26.py
```

若需要保存本机运行结果，可执行：

```bash
python reproduce_round26.py --output /tmp/round26_reproduced.json
```

复现器把本轮源文件复制到临时目录，再运行八份脚本，避免改动冻结证书和历史文件。每份有限证书只确认其声明的代数、计算和指数范围，不是强哥德巴赫证明或 Lean 内核验证。Gaussian 测试是 Poisson 公式的回归样本，不是紧支撑渐近定理本身。

`verification_round26.json` 是本次实际复现记录。`manifest_round26.json` 的 SHA-256 检查包括全部交付文件，清单自身除外；文件哈希验证不意味着数学真实性已由机器证明。

## 不得混淆的最终数值

- 谱线四软窗最终为 **13/8=130/80**；131/80 是本轮已替代中间界。
- 原行目标是 8/5，仍差 **1/40** 幂；母界 39/20 距所需19/10仍差 **1/20**。
- P5/P7 原九流的全部有限词已在统一阈值以上停止，但没有供应六素数正计数。
- Ratios 实际小因子符号测试已推进，原 κ 与粗糙余因子的条件协方差仍未估计。
- 导子本轮新增已付源为 **0**；**0.000191335** 仍是待证的继承局部目标。R25 的 .00000401 只扣一次。
- 四元数方差停止只适用于稿中明列估计器，不是所有算法的不可能性。
