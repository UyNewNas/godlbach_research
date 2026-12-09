# 联合研究轮次归档

**NOT_PROVED：本归档不含强哥德巴赫猜想的完整无条件证明。**

这里逐轮保存本会话可恢复的联合研究记录，从第 24 轮开始。每轮单独提交；所有稿件、来源准入、停止信号、账本、独立书面复核及完整性记录保留原字节。追加后续轮次不修改既有轮次。

## 最新归档

当前可恢复的联合轮次为 **24—37**。第 37 轮子轮次：[37.1 谱线（原稿不变）](round_37/Goldbach_Round37_20261209.md) · [37.2 Ratios（原稿不变）](round_37/route2/ratios_round37_2.md) · [37.3 导子冻结审查](round_37/conductor_round37_3.md) · [37.4 P5/P7 冻结审查](round_37/route3/p7_round37_4.md) · [37.5 四元数/实际素数图冻结审查](round_37/route3/quaternion_round37_5.md)。[子轮次清单](round_37/SUBROUNDS.json) · [37.3–37.5 停止与重开信号](round_37/stopping_signals_round37_3_5.json)。旧 37–50 已取消，不继承。保留 37.1、37.2 研究成果；37.3–37.5 暂停，待原算术供应触发重启。37.3 有理费用复算：`python3 joint_research_rounds/round_37/exponent_audit_37_3.py`。

## 编号与旧分支的关系

联合轮次编号与历史各路线分支的编号不同，不能按同号视为相同研究。

| 原分支 | 本次归档开始时的最后路线轮次 | 冻结分支头 |
|---|---:|---|
| `research/route-1-true-direction-spectral-20261128` | 38 | `64c7cca1269290bbaaf85ddaa6a3ddeda4a31952` |
| `research/route-2-goldbach-ratios-20261128` | 31 | `b46776eaa11ae4706b917e74bbc9a66dcb9570e5` |
| `research/route-3-chen-parity-20261128` | 30 | `befe1d77590d44ebec543f32bfed628acf1ddfd0` |

这些旧分支保持原样。这里不声称已恢复不存在于当前冻结树中的第 1—23 联合轮次独立报告。第 24 轮包内保留其原有历史附件，包括继承的形式化材料；这些材料不是后续轮次新增的 Lean 工作。

## 阅读及完整恢复

`round_XX/` 中保存该轮新增的文件。旧完整包以递归目录冻结历史；Git 归档为避免重复，只存每个文件一次。`ARCHIVE_INDEX.json` 记录每个文件的 SHA256、字节数、原轮内路径及历史父目录，足以精确恢复原完整包。历史报告和清单中的相对路径保持原字节，直接在平铺目录运行旧验证脚本会找不到父轮次；先恢复即可。

例如从仓库根执行：

```bash
python3 tools/restore_joint_round.py 36 /tmp/goldbach-restored-round36
python3 /tmp/goldbach-restored-round36/reproduce_round36.py
```

目标目录必须为空。恢复和验证检查文件身份、依赖记录及限定审查绑定，不认证未证的算术命题，不运行 Lean，不把节点数当作证明完成百分比。

所有“停止”均限定在稿件列出的工具、尺度和输入；重启条件随轮次记录。完整原来源付款为零的轮次不得改称完成证明。

