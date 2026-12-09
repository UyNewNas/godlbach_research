# 联合研究第 35 轮

日期：2026-12-09（Asia/Shanghai）。**NOT_PROVED：本轮没有完成强哥德巴赫的无条件证明。**

首读：[本轮综合报告](Goldbach_Round35_20261209.md)。

## 五条当前研究线

| 方向 | 主稿 | 本轮增量 |
|---|---|---|
| 谱线 | [spectral_round35.md](route1/spectral_round35.md) | 八／八／四矩把可控制的平方尾截点 .245 降至 .205；.06 另列附加高矩输入 |
| 导子 | [conductor_round35.md](conductor_round35.md) | 原共同素因子非对角层的误差指数至多1.295 |
| Ratios | [ratios_round35.md](route2/ratios_round35.md) | 原坏集选择费用公式、Hadamard 障碍与移动剩余类核对 |
| P5/P7 | [p7_round35.md](route3/p7_round35.md) | 指定大素因子 P5 中心的 .00020 旧缺口关闭 |
| 四元数 | [quaternion_round35.md](route3/quaternion_round35.md) | 原星度及共同邻点算子比较门；稀疏辅助族 |

停止与重开条件见 [stopping_signals_round35.json](stopping_signals_round35.json)。原实际反射素数供应、全部中心正质量及最终有效阈值均未完成。

## 审查与来源

- [谱线独审](route2/review_spectral_round35.md)
- [导子独审](route1/review_conductor_round35.md)
- [Ratios 独审](route3/review_ratios_round35.md)
- [根线复核](review_root_round35.md)
- [来源更新和准入](source_audit_round35.json)

“独审”指不同工作代理的交叉推导；不是人类同行评审或内核认证。附加 GRH 供应、辅助模型和原算术结果分别标明。

## 可复现检查

在仓库根运行：

```bash
python3 joint_research_rounds/round_35/reproduce_round35.py
```

五个有限检查程序在临时目录执行；冻结证书逐字节比对；主稿哈希绑定检查。无需第三方 Python 库，也无需恢复历史才能运行本轮检查。结果：[verification_round35.json](verification_round35.json)；文件身份清单：[manifest_round35.json](manifest_round35.json)。

若需完整历史目录，从仓库根运行：

```bash
python3 tools/restore_joint_round.py 35 /tmp/goldbach-restored-round35
python3 /tmp/goldbach-restored-round35/reproduce_round35.py
```

恢复目标目录必须为空。哈希保证字节身份，不保证数学命题真伪；有限证书不认证无限参数估计。本轮未执行 Lean。

上一轮冻结提交：[ec256c41](https://github.com/UyNewNas/godlbach_research/commit/ec256c41eb9e0136901d3029aa2e7b66d47bccbe)。联合轮次与旧三条分支的路线轮次分别计数。

