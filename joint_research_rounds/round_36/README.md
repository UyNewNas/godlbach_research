# 联合研究 R36

**NOT_PROVED：本轮不含强哥德巴赫的完整无条件证明。**

主报告：[Goldbach_Round36_20261209.md](Goldbach_Round36_20261209.md)。本轮接续 R35 固定提交 `9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed`，不修改旧轮次。

| 内容 | 文件 |
|---|---|
| 原平方尾的三次矩改进及方法停止界 | [spectral_round36.md](route1/spectral_round36.md) |
| 原端点二值相位掩码障碍、关键带定价 | [conductor_round36.md](conductor_round36.md) |
| 全core包络、原二阶重合项与剩余供应 | [ratios_round36.md](route2/ratios_round36.md) |
| 原返回素数形式的有限复杂度审计 | [p7_round36.md](route3/p7_round36.md) |
| 模3分量、短窗星图与杠杆必要门 | [quaternion_round36.md](route3/quaternion_round36.md) |
| 各方法停止和重开条件 | [stopping_signals_round36.json](stopping_signals_round36.json) |
| 来源版本、准入和阅读范围 | [source_audit_round36.json](source_audit_round36.json) |
| 根代理交叉复核 | [review_root_round36.md](review_root_round36.md) |
| 精确有限重放和绑定结果 | [verification_round36.json](verification_round36.json) |

在仓库根执行：

```bash
python3 joint_research_rounds/round_36/reproduce_round36.py
```

脚本只依赖 Python 3.9+ 标准库，不联网，在临时副本重放并比较冻结 JSON。完整轮次也可用仓库原有 `tools/restore_joint_round.py` 和全局 `ARCHIVE_INDEX.json` 恢复。manifest及索引核验文件身份；有限诊断核验明确实例，不认证无限参数算术估计，不运行Lean，不把局部结果计作全局证明百分比。
